"""Evidence packs from a corpus folder, no model calls (experimental, nothing here is wired into a run).

The corpus (index.md, numbered NNN.md files) is cut into passages by script, ranked per query with BM25, merged
by reciprocal rank fusion, capped per document, deduplicated and cut to a fixed token budget per pack. The
point is to move the choice of what is read out of the reading agent.

  python -m rengine.bench.packs build --corpus DIR --queries Q.json --out OUT [--pack-tokens 20000]
  python -m rengine.bench.packs recall --packs OUT --gold GOLD.json     # hit rate of known passages

Q.json: {"name": "query text", ...} (one pack per entry). GOLD.json: [{"id": "c1", "doc": "012.md",
"text": "a distinctive phrase that is inside the supporting passage"}]. A gold item is hit when its text
lies inside a passage of the pack for any query."""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9_'\-]*", re.U)
STOP = frozenset("a an and are as at be by for from has have in is it its of on or that the this to was were "
                 "with which what how why when where who will can not no than then their there these those "
                 "into about between over under also more most such".split())
PASSAGE_WORDS, MAX_WORDS, OVERLAP = 220, 330, 0
RRF_K = 60
PER_DOC_CAP = 4          # passages of one document per pack
DEDUPE_JACCARD = 0.8
TOKENS_PER_WORD = 1.35   # rough English estimate, same family as judge.est_tokens


@dataclass
class Passage:
    pid: int
    doc: str
    url: str
    title: str
    start: int            # character offset in the file
    end: int
    text: str
    words: list[str]


def parse_json_obj(text: str):
    """First JSON object in a model reply (plain, fenced or embedded), else None."""
    text = str(text).strip()
    for cand in [text] + re.findall(r"```(?:json)?\s*(.*?)```", text, re.S):
        try:
            v = json.loads(cand)
            return v if isinstance(v, dict) else None
        except ValueError:
            pass
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", text):
        try:
            return dec.raw_decode(text[m.start():])[0]
        except ValueError:
            continue
    return None


def terms(text: str) -> list[str]:
    return [w for w in (m.group(0).lower() for m in WORD.finditer(text)) if w not in STOP and len(w) > 1]


def est_tokens(text: str) -> int:
    return int(len(text.split()) * TOKENS_PER_WORD) + 1


def split_passages(body: str, offset: int = 0, target: int = PASSAGE_WORDS, hard: int = MAX_WORDS) -> list[tuple[int, int]]:
    """Character spans of passages: paragraphs are joined up to `target` words; a paragraph over `hard` words is
    cut at sentence ends. Spans never overlap, so a passage id maps to one place in the file."""
    spans: list[tuple[int, int]] = []
    cur_s = cur_e = None
    cur_w = 0
    for m in re.finditer(r"\S[\s\S]*?(?=\n\s*\n|\Z)", body):
        s, e = m.start(), m.end()
        w = len(m.group(0).split())
        pieces = [(s, e, w)]
        if w > hard:
            pieces, ps, pw = [], s, 0
            for sm in re.finditer(r"[^.!?\n]+[.!?]*\s*", m.group(0)):
                sw = len(sm.group(0).split())
                if pw and pw + sw > target:
                    pieces.append((ps, s + sm.start(), pw))
                    ps, pw = s + sm.start(), 0
                pw += sw
            pieces.append((ps, e, pw))
        for ps, pe, pw in pieces:
            if cur_s is not None and cur_w + pw > hard:
                spans.append((cur_s, cur_e))
                cur_s = None
            if cur_s is None:
                cur_s, cur_w = ps, 0
            cur_e, cur_w = pe, cur_w + pw
            if cur_w >= target:
                spans.append((cur_s, cur_e))
                cur_s = None
    if cur_s is not None:
        spans.append((cur_s, cur_e))
    return [(a + offset, b + offset) for a, b in spans if b > a]


def load_corpus(folder: Path) -> list[Passage]:
    out: list[Passage] = []
    for f in sorted(folder.glob("*.md")):
        if not re.fullmatch(r"\d+\.md", f.name):
            continue
        raw = f.read_text("utf-8", errors="replace")
        head = raw.split("\n", 3)
        title, url = (head[0], head[1]) if len(head) >= 2 else (f.name, "")
        body_at = raw.find("\n\n")
        body_at = 0 if body_at < 0 else body_at + 2
        for a, b in split_passages(raw[body_at:], body_at):
            text = raw[a:b]
            out.append(Passage(len(out), f.name, url, title, a, b, text, terms(text)))
    return out


class BM25:
    def __init__(self, passages: list[Passage], k1: float = 1.2, b: float = 0.75):
        self.p, self.k1, self.b = passages, k1, b
        self.tf = [Counter(p.words) for p in passages]
        self.len = [len(p.words) or 1 for p in passages]
        self.avg = sum(self.len) / max(1, len(self.len))
        df: Counter = Counter()
        for c in self.tf:
            df.update(c.keys())
        n = len(passages)
        self.idf = {t: math.log(1 + (n - d + 0.5) / (d + 0.5)) for t, d in df.items()}
        self.post: dict[str, list[int]] = {}
        for i, c in enumerate(self.tf):
            for t in c:
                self.post.setdefault(t, []).append(i)

    def rank(self, query: str) -> list[int]:
        q = list(dict.fromkeys(terms(query)))
        score: dict[int, float] = {}
        for t in q:
            idf = self.idf.get(t)
            if not idf:
                continue
            for i in self.post[t]:
                f = self.tf[i][t]
                score[i] = score.get(i, 0.0) + idf * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
        return [i for i, _ in sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))]


class Dense:
    """Cosine rank of passages against a query, from an embedder with .encode(list[str]) -> L2-normalised vectors
    (rengine.embed.get_embedder). Passage vectors are computed once. Optional; BM25 alone is the default."""
    TOP = 300

    def __init__(self, passages: list[Passage], embedder, batch: int = 256):
        self.emb = embedder
        self.vecs: list[list[float]] = []
        for i in range(0, len(passages), batch):
            self.vecs += self.emb.encode([p.text for p in passages[i:i + batch]])

    def rank(self, query: str) -> list[int]:
        from ..embed import sim_matrix
        sims = sim_matrix(self.emb.encode([query]), self.vecs)[0]
        return sorted(range(len(sims)), key=lambda i: (-sims[i], i))[:self.TOP]


def fuse(rankings: list[list[int]]) -> list[int]:
    """Reciprocal rank fusion. A passage that several queries rank high comes first."""
    s: dict[int, float] = {}
    for r in rankings:
        for pos, i in enumerate(r[:300]):
            s[i] = s.get(i, 0.0) + 1.0 / (RRF_K + pos + 1)
    return [i for i, _ in sorted(s.items(), key=lambda kv: (-kv[1], kv[0]))]


def shingles(words: list[str], n: int = 5) -> set:
    return {tuple(words[i:i + n]) for i in range(max(1, len(words) - n + 1))}


def build_pack(index: BM25, query: str, budget_tokens: int, extra_queries: list[str] = (),
               per_doc: int = PER_DOC_CAP, exclude: set | None = None, dense: "Dense | None" = None) -> dict:
    """One pack: passages by fused rank, at most `per_doc` per document, near-duplicates dropped, until the
    token budget is full. `exclude` (passage ids used by earlier packs) keeps packs from repeating text."""
    qs = [query] + list(extra_queries)
    ranking = fuse([index.rank(q) for q in qs] + ([dense.rank(q) for q in qs] if dense else []))
    taken, per, seen, used = [], Counter(), [], 0
    for i in ranking:
        p = index.p[i]
        if exclude and i in exclude:
            continue
        if per[p.doc] >= per_doc:
            continue
        sh = shingles(p.words)
        if any(len(sh & o) / max(1, len(sh | o)) >= DEDUPE_JACCARD for o in seen):
            continue
        t = est_tokens(p.text)
        if used + t > budget_tokens:
            continue
        taken.append(i)
        per[p.doc] += 1
        seen.append(sh)
        used += t
        if used >= budget_tokens * 0.98:
            break
    return {"query": query, "tokens": used, "passages": [
        {"pid": i, "doc": index.p[i].doc, "url": index.p[i].url, "title": index.p[i].title,
         "start": index.p[i].start, "end": index.p[i].end, "text": index.p[i].text} for i in taken]}


def render(pack: dict) -> str:
    parts = [f"# Evidence pack: {pack['query']}", ""]
    for p in pack["passages"]:
        parts += [f"[{p['doc']}:{p['start']}-{p['end']}] {p['title']} | {p['url']}", p["text"].strip(), ""]
    return "\n".join(parts)


def build_all(corpus: Path, queries: dict, out: Path, pack_tokens: int = 20_000, share_text: bool = False,
              embedder=None) -> dict:
    """`embedder` (optional): adds a dense (embedding) ranking per query, fused with BM25 by RRF at equal weight."""
    passages = load_corpus(corpus)
    index = BM25(passages)
    dense = Dense(passages, embedder) if embedder is not None else None
    out.mkdir(parents=True, exist_ok=True)
    used: set = set()
    summary = {"passages": len(passages), "corpus_tokens": sum(est_tokens(p.text) for p in passages), "packs": [],
               "dense": getattr(embedder, "name", "none") if embedder is not None else "off"}
    for n, (name, q) in enumerate(queries.items(), 1):
        pack = build_pack(index, q, pack_tokens, exclude=None if share_text else used, dense=dense)
        used |= {p["pid"] for p in pack["passages"]}
        pack["name"] = name
        (out / f"pack-{n:02d}.json").write_text(json.dumps(pack, ensure_ascii=False), "utf-8")
        (out / f"pack-{n:02d}.md").write_text(render(pack), "utf-8")
        summary["packs"].append({"name": name, "tokens": pack["tokens"], "passages": len(pack["passages"]),
                                 "docs": len({p["doc"] for p in pack["passages"]})})
    summary["pack_tokens_total"] = sum(p["tokens"] for p in summary["packs"])
    (out / "summary.json").write_text(json.dumps(summary, indent=1), "utf-8")
    return summary


def recall(packs: Path, gold: list[dict], corpus: Path | None = None) -> dict:
    """Share of gold items whose text lies inside any pack passage. Whitespace is normalized on both sides."""
    norm = lambda s: " ".join(s.lower().split())
    texts = []
    for f in sorted(packs.glob("pack-*.json")):
        for p in json.loads(f.read_text("utf-8"))["passages"]:
            texts.append((p["doc"], norm(p["text"])))
    hits, rows = 0, []
    for g in gold:
        t = norm(g["text"])
        hit = any(t in x and (not g.get("doc") or g["doc"] == d) for d, x in texts)
        hits += hit
        rows.append({"id": g.get("id"), "hit": hit})
    return {"gold": len(gold), "hits": hits, "recall": round(hits / max(1, len(gold)), 3), "items": rows}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m rengine.bench.packs", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--corpus", required=True)
    b.add_argument("--queries", required=True)
    b.add_argument("--out", required=True)
    b.add_argument("--pack-tokens", type=int, default=20_000)
    b.add_argument("--dense", action="store_true", help="add an embedding rank fused with BM25 (default off)")
    b.add_argument("--embedder", default="model2vec", help="with --dense: model2vec (local, offline) or lexical")
    r = sub.add_parser("recall")
    r.add_argument("--packs", required=True)
    r.add_argument("--gold", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "build":
        q = json.loads(Path(a.queries).read_text("utf-8"))
        emb = None
        if a.dense:
            import os
            os.environ.setdefault("HF_HUB_OFFLINE", "1")   # the model must already be on this PC, no downloads
            from ..embed import get_embedder
            emb = get_embedder(a.embedder)
        print(json.dumps(build_all(Path(a.corpus), q, Path(a.out), a.pack_tokens, embedder=emb), indent=1))
    else:
        res = recall(Path(a.packs), json.loads(Path(a.gold).read_text("utf-8")))
        print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
