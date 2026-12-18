"""Small BEIR harness for the evidence-pack retrieval stack (experimental, no LLM calls, nothing wired into a run).

Documents are cut with packs.split_passages, ranked as passages (BM25, optional dense, optional cross-encoder over the
fused top-150), and scored at document level (a document's rank is its best passage). Metrics: nDCG@10 and Recall@100,
computed here from the qrels (linear gain, standard definition), test split.

  python -m rengine.bench.beir_eval run --data DIR --dataset scifact --config bm25 [--max-queries N] --out OUT.json
  dataset folder layout (standard BEIR zip): corpus.jsonl, queries.jsonl, qrels/test.tsv

Configs are in CONFIGS and pre-registered in out/ir-audit/PLAN.md."""
from __future__ import annotations

import argparse
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

from . import packs as P

CONFIGS = {
    # name: (chunk_words, dense embedder or None, reranker model or None)
    "bm25": (220, None, None),
    "bm25+m2v": (220, "model2vec", None),
    "bm25+m2v+ce": (220, "model2vec", "minilm"),
    "bm25+bge": (220, "fastembed:BAAI/bge-small-en-v1.5", None),
    "bm25+bge+ce": (220, "fastembed:BAAI/bge-small-en-v1.5", "minilm"),
    "bm25+bge+bgece": (220, "fastembed:BAAI/bge-small-en-v1.5", "bge-reranker-base"),
    **{f"bm25@{n}": (n, None, None) for n in (150, 300, 500)},
    **{f"bm25+m2v@{n}": (n, "model2vec", None) for n in (150, 300, 500)},
}
RERANKERS = {"minilm": "Xenova/ms-marco-MiniLM-L-12-v2", "bge-reranker-base": "BAAI/bge-reranker-base"}
TOP_DOCS = 100


def load_beir(folder: Path, split: str = "test", max_queries: int | None = None):
    docs = {}
    for line in (folder / "corpus.jsonl").open(encoding="utf-8"):
        d = json.loads(line)
        docs[str(d["_id"])] = ((d.get("title") or "").strip(), (d.get("text") or "").strip())
    queries = {}
    for line in (folder / "queries.jsonl").open(encoding="utf-8"):
        q = json.loads(line)
        queries[str(q["_id"])] = q["text"]
    qrels: dict[str, dict[str, int]] = {}
    for i, line in enumerate((folder / "qrels" / f"{split}.tsv").open(encoding="utf-8")):
        parts = line.rstrip("\n").split("\t")
        if i == 0 and not parts[-1].lstrip("-").isdigit():
            continue
        qrels.setdefault(parts[0], {})[parts[1]] = int(parts[-1])
    qids = sorted(q for q in qrels if q in queries and any(v > 0 for v in qrels[q].values()))
    if max_queries:
        qids = qids[:max_queries]
    return docs, {q: queries[q] for q in qids}, {q: qrels[q] for q in qids}


def passages_of(docs: dict, chunk_words: int) -> list[P.Passage]:
    hard = int(chunk_words * P.MAX_WORDS / P.PASSAGE_WORDS)
    out = []
    for did, (title, text) in docs.items():
        body = (title + "\n\n" + text).strip() if title else text
        for a, b in P.split_passages(body, 0, chunk_words, hard):
            t = body[a:b]
            out.append(P.Passage(len(out), did, "", title, a, b, t, P.terms(t)))
    return out


def ndcg_at(ranked: list[str], rel: dict[str, int], k: int = 10) -> float:
    dcg = sum(rel.get(d, 0) / math.log2(i + 2) for i, d in enumerate(ranked[:k]))
    ideal = sorted((v for v in rel.values() if v > 0), reverse=True)[:k]
    idcg = sum(v / math.log2(i + 2) for i, v in enumerate(ideal))
    return dcg / idcg if idcg else 0.0


def recall_at(ranked: list[str], rel: dict[str, int], k: int = 100) -> float:
    pos = {d for d, v in rel.items() if v > 0}
    return len(pos & set(ranked[:k])) / len(pos) if pos else 0.0


def make_embedder(name: str):
    if name.startswith("fastembed:"):
        return P.FastEmbedder(name.split(":", 1)[1])
    from ..embed import get_embedder
    return get_embedder(name)


def run(data: Path, dataset: str, config: str, max_queries: int | None = None, cache: Path | None = None) -> dict:
    os.environ.setdefault("HF_HUB_OFFLINE", "0")
    chunk, emb_name, ce_name = CONFIGS[config]
    t0 = time.time()
    docs, queries, qrels = load_beir(data / dataset, max_queries=max_queries)
    pas = passages_of(docs, chunk)
    t_load = time.time() - t0
    t0 = time.time(); bm = P.BM25(pas); t_index = time.time() - t0
    dense, t_embed = None, 0.0
    if emb_name:
        t0 = time.time()
        emb = make_embedder(emb_name)
        dense = P.Dense.__new__(P.Dense); dense.emb = emb
        cf = cache / f"{dataset}-{emb.name.replace('/', '_').replace(':', '_')}-{chunk}.json" if cache else None
        if cf and cf.exists():
            dense.vecs = json.loads(cf.read_text("utf-8"))
        else:
            dense.vecs = []
            for i in range(0, len(pas), 256):
                dense.vecs += emb.encode([p.text for p in pas[i:i + 256]])
            if cf:
                cf.parent.mkdir(parents=True, exist_ok=True); cf.write_text(json.dumps(dense.vecs), "utf-8")
        t_embed = time.time() - t0
    ce = P.CrossEncoderRerank(model=RERANKERS[ce_name]) if ce_name else None
    t0 = time.time(); nd, rc, per_q = [], [], {}
    for qid, text in queries.items():
        ranking = P.fuse([bm.rank(text)] + ([dense.rank(text)] if dense else []))
        if ce:
            ranking = P.rerank_order(ranking, pas, text, ce)
        seen, ranked = set(), []
        for i in ranking:
            d = pas[i].doc
            if d not in seen:
                seen.add(d); ranked.append(d)
                if len(ranked) >= TOP_DOCS:
                    break
        nd.append(ndcg_at(ranked, qrels[qid])); rc.append(recall_at(ranked, qrels[qid]))
    t_query = time.time() - t0
    return {"dataset": dataset, "config": config, "chunk_words": chunk, "embedder": emb_name, "reranker": ce_name,
            "docs": len(docs), "passages": len(pas), "queries": len(queries),
            "ndcg@10": round(sum(nd) / len(nd), 4), "recall@100": round(sum(rc) / len(rc), 4),
            "seconds": {"load_split": round(t_load, 1), "index": round(t_index, 1), "embed": round(t_embed, 1), "queries": round(t_query, 1)},
            "machine": {"cpu": platform.processor(), "cores": os.cpu_count(), "platform": platform.platform(), "python": sys.version.split()[0]}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m rengine.bench.beir_eval")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--data", required=True); r.add_argument("--dataset", required=True)
    r.add_argument("--config", required=True, choices=sorted(CONFIGS)); r.add_argument("--max-queries", type=int)
    r.add_argument("--cache"); r.add_argument("--out")
    a = ap.parse_args(argv)
    res = run(Path(a.data), a.dataset, a.config, a.max_queries, Path(a.cache) if a.cache else None)
    txt = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(txt, "utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
