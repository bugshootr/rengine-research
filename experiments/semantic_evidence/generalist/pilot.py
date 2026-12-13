"""Plan or run only the authorized 12-record direct development pilot."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from pathlib import Path

from evidence import HERE, PLAN, Loopback, load_corpus, normalize, operational_counts, request_body

DEV_SHA = "27b3d8a279f1de2126686b3666c2876632f4916e24f2b154397ca960afac30ca"
MODEL_SHA = "00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4"
MODEL_BYTES = 2740937888
MODEL_ALIAS = "h03-qwen35-4b-development"


def dev_requests(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DEV_SHA:
        raise ValueError("Only the approved original 12-record development snapshot may be used")
    corpus = load_corpus(path)
    sources = corpus["sources"]
    if len(sources) != PLAN["development_max_records"] or corpus.get("split") != "development":
        raise ValueError("Unexpected development manifest")
    return [(row, condition, pass_name,
             request_body(corpus["objective"], row["text"], MODEL_ALIAS, condition, pass_name))
            for condition, cfg in PLAN["conditions"].items()
            for row in sources for pass_name in cfg["passes"]]


def rendered_length(local, request):
    rendered = local.call("/apply-template", {"messages": request["messages"]})["prompt"]
    # The rendered template already supplies any explicit special tokens.
    return len(local.call("/tokenize", {"content": rendered, "add_special": False,
                                       "parse_special": True})["tokens"])


def run(local, requests, out):
    registered = local.call("/v1/models", None)["data"]
    if [m["id"] for m in registered] != [MODEL_ALIAS]:
        raise ValueError("Expected the dedicated verified development model alias")
    for row, condition, pass_name, request in requests:
        wall, cpu = time.perf_counter(), time.process_time()
        prompt_tokens = rendered_length(local, request)
        if prompt_tokens > PLAN["backend"]["max_prompt_tokens"]:
            result = {"source_id": row["id"], "pass": pass_name, "state": "unsupported",
                      "error": "rendered input exceeded fixed budget", "claims": []}
        else:
            try:
                reply = local.complete(request)
                choice = reply["choices"][0]
                result = normalize(row, pass_name, choice["message"]["content"], choice["finish_reason"])
                usage = reply["usage"]
                result["usage"] = usage
                if (usage["prompt_tokens"] > PLAN["backend"]["max_prompt_tokens"]
                        or usage["completion_tokens"] > request["max_tokens"]):
                    result.update(state="failed", error="provider usage exceeded the planned cap")
            except (OSError, RuntimeError, ValueError, KeyError, TypeError, IndexError) as exc:
                result = {"source_id": row["id"], "pass": pass_name, "state": "failed",
                          "error": type(exc).__name__, "claims": []}
        result.update(condition=condition, rendered_input_tokens=prompt_tokens,
                      request_sha256=hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest(),
                      wall_seconds=time.perf_counter() - wall,
                      runner_cpu_seconds=time.process_time() - cpu)
        out.write(json.dumps(result, ensure_ascii=False) + "\n")
        out.flush()
        os.fsync(out.fileno())
        yield result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, required=True)
    parser.add_argument("--approved-local-model", type=Path)
    parser.add_argument("--private-output", type=Path)
    parser.add_argument("--port", type=int, default=19015)
    args = parser.parse_args()
    requests = dev_requests(args.corpus)
    if args.approved_local_model is None:
        print(json.dumps({"mode": "plan_only", "sources": len({r["id"] for r, *_ in requests}),
                          "planned_calls": len(requests),
                          "max_rendered_input_tokens": len(requests) * PLAN["backend"]["max_prompt_tokens"],
                          "max_generated_tokens": sum(body["max_tokens"] for *_, body in requests),
                          "body_characters_by_condition": {
                              c: sum(len(r["text"]) for r, condition, *_ in requests if c == condition)
                              for c in PLAN["conditions"]}}, indent=2))
        return
    model = args.approved_local_model.resolve()
    with model.open("rb") as f:
        if model.stat().st_size != MODEL_BYTES or hashlib.file_digest(f, "sha256").hexdigest() != MODEL_SHA:
            parser.error("Staged model size or SHA-256 does not match approval")
    if args.private_output is None or args.private_output.resolve().is_relative_to(HERE.parents[2]):
        parser.error("Choose a new private output path outside the repository")
    os.umask(0o077)
    with args.private_output.open("x", encoding="utf-8") as out:
        rows = list(run(Loopback(args.port, os.environ.get("H03_LOCAL_API_TOKEN", "")), requests, out))
    print(json.dumps(operational_counts(rows), indent=2))


if __name__ == "__main__":
    main()
