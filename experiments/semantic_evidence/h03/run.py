"""Run H03 development arms from local artifacts. Predictions are private."""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import resource
import secrets
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "experimental"))
from rengine.embed import EmbeddingIndex, LexicalEmbedder, cosine
from rengine.llm import export_review, import_review, relevant_excerpt
from rengine.screen import Screener
from rengine.config import load_profile
from rengine.store import Store

CONFIG = json.loads((HERE / "config.json").read_bytes())


def load_corpus(path):
    corpus = json.loads(path.read_bytes())
    by_id = {}
    for row in corpus["sources"]:
        ident = row["id"]
        if ident in by_id or hashlib.sha256(row["text"].encode()).hexdigest() != row["text_sha256"]:
            raise ValueError("Duplicate record or body hash mismatch")
        by_id[ident] = row["text"]
    return corpus["objective"], by_id


def occurrences(text, quote):
    if not isinstance(quote, str) or not quote.strip():
        return []
    return [(m.start(), m.end()) for m in re.finditer(re.escape(quote), text)]


def proposal(text, category, quote, start=None, end=None):
    if type(start) is int and type(end) is int and 0 <= start < end <= len(text):
        if text[start:end] == quote:
            return dict(category=category, quote=quote, start=start, end=end)
        return dict(category=category, quote=quote, start=None, end=None)
    spans = occurrences(text, quote)
    start, end = spans[0] if len(spans) == 1 else (None, None)
    return dict(category=category, quote=quote, start=start, end=end)


def record(ident, claims):
    unique = {tuple(c.items()): c for c in claims}
    return dict(id=ident, state="succeeded" if unique else "empty", claims=list(unique.values()))


def baseline(objective, sources, model=None):
    cfg = load_profile("default")
    emb = model or LexicalEmbedder()
    with_store = Store(":memory:")
    try:
        project = with_store.project("h03")
        run = with_store.create_run(project, "h03", objective, "{}")
        for ident, text in sources.items():
            source_id, _ = with_store.upsert_source(ident, ident, "", "", "reddit")
            with_store.link_run_source(run, source_id, "import", 1)
            with_store.x(
                "INSERT INTO documents(source_id,method,status,text,text_sha,words,links) VALUES(?,?,?,?,?,?,?)",
                (source_id, "import", "ok", text, hashlib.sha256(text.encode()).hexdigest(),
                 len(text.split()), "[]"),
            )
        index = EmbeddingIndex(with_store, emb)
        engine = Screener(cfg, with_store, run, index, objective, [])
        stats = engine.dedup()
        query = emb.encode([objective])
        excerpts = {ident: relevant_excerpt(text, "", query, emb.encode, int(cfg["llm"]["excerpt_chars"]))
                    for ident, text in sources.items()}
        return {
            "dedup_stats": stats,
            "records_in_store": len(with_store.q("SELECT source_id FROM documents")),
            "text_eligible_counts": {str(n): sum(len(text.split()) >= n for text in sources.values())
                                     for n in (30, 60, engine.sc.get("semantic_min_words", 80))},
            "excerpts": excerpts,
        }
    finally:
        with_store.close()


def source_windows(text, width, stride):
    words = list(re.finditer(r"\S+", text))
    for first in range(0, len(words), stride):
        left = words[first].start()
        right = words[min(first + width, len(words)) - 1].end()
        yield left, text[left:right]
        if first + width >= len(words):
            break


def gliner(sources, model_path):
    import torch
    from gliner2 import AutoExtractor

    torch.set_num_threads(CONFIG["threads"])
    torch.set_num_interop_threads(1)
    model = AutoExtractor.from_pretrained(str(model_path), map_location="cpu")
    settings = CONFIG["gliner"]
    labels = list(CONFIG["categories"].values())
    output = []
    for ident, text in sources.items():
        claims = []
        for offset, chunk in source_windows(text, settings["window_words"], settings["stride_words"]):
            result = model.extract_entities(chunk, labels, threshold=settings["threshold"],
                                            include_spans=True)
            for category, label in CONFIG["categories"].items():
                for match in result["entities"].get(label, []):
                    if isinstance(match, str):
                        claims.append(proposal(text, category, match))
                    else:
                        claims.append(proposal(text, category, match["text"],
                                               offset + match["start"], offset + match["end"]))
        output.append(record(ident, claims))
    return {"predictions": output}


def request(port, path, token, body=None, timeout=1):
    client = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        client.request("POST" if body is not None else "GET", path,
                       body=json.dumps(body) if body is not None else None,
                       headers={"Content-Type": "application/json", "Authorization": "Bearer " + token})
        response = client.getresponse()
        if response.status != 200:
            raise ConnectionError(f"Local server HTTP {response.status}")
        return json.load(response)
    finally:
        client.close()



def engine_review_prompt(store, objective, sources):
    run_id = store.create_run(store.project("h03"), "h03", objective, "{}")
    ids = {}
    for number, (ident, text) in enumerate(sources.items(), 1):
        sid, _ = store.upsert_source(ident, "", "", "", "reddit")
        ids[sid] = ident
        store.link_run_source(run_id, sid, "import", 1)
        store.x("INSERT INTO documents(source_id,method,status,text,words) VALUES(?,?,?,?,?)",
                (sid, "import", "ok", text, len(text.split())))
        store.x("INSERT INTO selection(run_id,source_id,rank) VALUES(?,?,?)",
                (run_id, sid, number))
    config = load_profile("default")
    config["llm"]["batch_tokens"] = CONFIG["engine_review_batch_tokens"]
    with tempfile.TemporaryDirectory(prefix="h03-review-") as directory:
        prompts = export_review(store, config, run_id, Path(directory),
                                top=len(sources), encode=LexicalEmbedder().encode)
        return run_id, ids, [path.read_text(encoding="utf-8") for path in prompts]


def review_with_local_model(port, token, objective, sources, model_path, settings):
    store = Store(":memory:")
    try:
        run_id, ids, prompts = engine_review_prompt(store, objective, sources)
        tokens = {"prompt_tokens": 0, "completion_tokens": 0}
        stats = {"sources": 0, "claims": 0, "quotes_verified": 0, "quotes_rejected": 0}
        finishes, replies = [], []
        for prompt in prompts:
            try:
                response = request(port, "/v1/chat/completions", token, {
                    "messages": [{"role": "user", "content": prompt}],
                    "model": str(model_path), "temperature": settings["temperature"],
                    "max_tokens": settings["max_tokens"], "seed": settings["seed"],
                }, timeout=180)
                choice = response["choices"][0]
                reply = choice["message"]["content"]
                finishes.append(choice["finish_reason"])
                replies.append(reply)
                for key in tokens:
                    tokens[key] += response["usage"].get(key, 0)
                imported = import_review(store, run_id, reply)
                for key in ("sources", "claims", "quotes_verified", "quotes_rejected"):
                    stats[key] += imported[key]
            except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
                stats["error"] = type(exc).__name__
                store.db.rollback()
        reviewed = {row["source_id"] for row in store.q("SELECT source_id FROM assessments")}
        predictions = []
        for sid, ident in ids.items():
            items = [proposal(sources[ident], row["kind"], row["quote"])
                     for row in store.q("SELECT kind,quote FROM claims WHERE source_id=?", (sid,))]
            predictions.append(record(ident, items) if sid in reviewed else
                               dict(id=ident, state="failed", claims=[]))
        return {"predictions": predictions, "import_stats": stats,
                "finish_reason": ",".join(finishes), "tokens": tokens,
                "private_replies": replies}
    finally:
        store.close()


def nuextract(sources, model_path, executable, port, log_path, review_objective=None, legacy=False):
    settings = CONFIG["nuextract"]
    keys = CONFIG["categories"] if legacy else settings["quote_keys"]
    template = {key: ["verbatim-string"] for key in keys.values()}
    output = []
    usage = {"prompt_tokens": 0, "completion_tokens": 0}
    command = [str(executable), "-m", str(model_path), "--host", "127.0.0.1",
               "--port", str(port), "--ctx-size", str(settings["context"]), "--n-gpu-layers", "0",
               "--threads", str(CONFIG["threads"]), "--parallel", "1", "--no-warmup",
               "--cors-origins", "localhost", "--no-cors-credentials", "--no-ui", "--no-ui-mcp-proxy"]
    token = secrets.token_urlsafe(32)
    with log_path.open("x", encoding="utf-8") as log:
        proc = subprocess.Popen(command, stdout=log, stderr=log,
                                env=os.environ | {"LLAMA_API_KEY": token})
        try:
            until = time.monotonic() + 60
            while True:
                if proc.poll() is not None or time.monotonic() > until:
                    raise RuntimeError("Local model server did not start")
                try:
                    health = request(port, "/health", token)
                    if health.get("status") == "ok":
                        break
                except (OSError, http.client.HTTPException):
                    pass
                time.sleep(0.2)
            models = request(port, "/v1/models", token)
            if models["data"][0]["id"] != str(model_path):
                raise RuntimeError("Unexpected local server model")
            if review_objective is not None:
                return review_with_local_model(port, token, review_objective, sources, model_path, settings)
            for ident, text in sources.items():
                prompt = "# Template:\n" + json.dumps(template, indent=4) + "\n" + text
                response = request(port, "/v1/chat/completions", token, {
                    "messages": [{"role": "user", "content": prompt}],
                    "model": str(model_path), "temperature": settings["temperature"],
                    "max_tokens": settings["max_tokens"], "seed": settings["seed"],
                }, timeout=180)
                choice = response["choices"][0]
                reply = choice["message"]["content"]
                for key in usage:
                    usage[key] += response.get("usage", {}).get(key, 0)
                try:
                    result = json.loads(reply)
                    if choice["finish_reason"] != "stop" or not isinstance(result, dict):
                        raise ValueError("Truncated or non-object response")
                    claims = []
                    for category, label in keys.items():
                        values = result.get(label) if legacy else result[label]
                        if values is None:
                            continue
                        if not isinstance(values, list) or not all(isinstance(q, str) for q in values):
                            raise ValueError("Expected verbatim-string array")
                        claims.extend(proposal(text, category, q) for q in values)
                    output.append(record(ident, claims) | {"private_reply": reply})
                except (ValueError, KeyError) as exc:
                    output.append(dict(id=ident, state="failed", claims=[],
                                       error=type(exc).__name__, private_reply=reply))
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
    return {"predictions": output, "tokens": usage}


def pair_scores(ids, vectors):
    return [{"ids": [a, b], "cosine": cosine(vectors[i], vectors[j])}
            for i, a in enumerate(ids) for j, b in enumerate(ids) if i < j]


def linked_records(probe, local_model):
    from semhash import SemHash

    if not probe:
        return {}
    index = SemHash.from_records(probe, columns=["text"], model=local_model)
    comparison = {}
    for level in CONFIG["pair_thresholds"]:
        result = index.self_deduplicate(threshold=level)
        comparison[str(level)] = {
            "representatives": len(result.selected),
            "links": [{"ids": [item.record["id"], item.duplicate_of["id"]],
                       "cosine": float(item.score), "exact": bool(item.exact)}
                      for item in result.filtered],
        }
    return comparison


def model2vec(objective, sources, model_path, prediction_paths):
    from model2vec import StaticModel

    local_model = StaticModel.from_pretrained(str(model_path))

    class LocalEmbedder:
        name = "model2vec:local"

        def encode(self, texts):
            vectors = local_model.encode(texts)
            return [row / (sum(row * row) ** 0.5 or 1) for row in vectors]

    texts = list(sources.values())
    emb = LocalEmbedder()
    scores = pair_scores(list(sources), emb.encode(texts))
    probe = [{"id": ident, "text": text} for ident, text in sources.items()]
    comparison = linked_records(probe, local_model)
    claim_probes = []
    for arm, path in enumerate(prediction_paths):
        rows = json.loads(path.read_bytes())["predictions"]
        for row in rows:
            text = sources[row["id"]]
            for i, claim in enumerate(row["claims"]):
                left, right = claim["start"], claim["end"]
                if left is not None and text[left:right] == claim["quote"]:
                    claim_probes.append({"id": f"{arm}:{row['id']}:{i}", "text": claim["quote"]})
    return {"pairs": scores, "semhash": comparison, "engine": baseline(objective, sources, emb),
            "combined_claim_items": len(claim_probes),
            "combined_claim_links": linked_records(claim_probes, local_model)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=("engine", "engine-review", "gliner", "nuextract", "model2vec"))
    parser.add_argument("--corpus", type=Path, required=True)
    parser.add_argument("--private-output", type=Path, required=True)
    parser.add_argument("--model", type=Path)
    parser.add_argument("--predictions", type=Path, action="append", default=[])
    parser.add_argument("--llama-server", type=Path)
    parser.add_argument("--port", type=int, default=19015)
    parser.add_argument("--nuextract-legacy", action="store_true",
                        help="Reproduce the preliminary template and permissive parser")
    args = parser.parse_args()
    output = args.private_output.resolve()
    if output.is_relative_to(REPO) or output.exists():
        parser.error("Choose a new private output path outside the repository")
    os.umask(0o077)
    for var, value in {"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                       "HF_HUB_DISABLE_TELEMETRY": "1", "OMP_NUM_THREADS": str(CONFIG["threads"]),
                       "OPENBLAS_NUM_THREADS": str(CONFIG["threads"]),
                       "MKL_NUM_THREADS": str(CONFIG["threads"])}.items():
        os.environ[var] = value
    if args.arm != "engine" and (not args.model or not args.model.exists()):
        parser.error("A reviewed local model artifact is required")
    if args.arm in {"nuextract", "engine-review"} and (not args.llama_server or not args.llama_server.is_file()):
        parser.error("A reviewed local llama-server is required")
    objective, sources = load_corpus(args.corpus)
    wall = time.perf_counter()
    if args.arm == "engine":
        result = baseline(objective, sources) | {
            "pairs": pair_scores(list(sources), LexicalEmbedder().encode(list(sources.values())))
        }
    elif args.arm == "model2vec":
        result = model2vec(objective, sources, args.model.resolve(), args.predictions)
    elif args.arm == "gliner":
        result = gliner(sources, args.model.resolve())
    else:
        result = nuextract(sources, args.model.resolve(), args.llama_server.resolve(),
                           args.port, output.with_suffix(".server.log"),
                           objective if args.arm == "engine-review" else None, args.nuextract_legacy)
    self_usage = resource.getrusage(resource.RUSAGE_SELF)
    child_usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    result["resources"] = {
        "wall_seconds": time.perf_counter()-wall,
        "cpu_seconds": self_usage.ru_utime + self_usage.ru_stime + child_usage.ru_utime + child_usage.ru_stime,
        "self_peak_rss_kib": self_usage.ru_maxrss,
        "largest_child_peak_rss_kib": child_usage.ru_maxrss,
    }
    with output.open("x", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
