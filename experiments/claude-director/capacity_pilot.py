"""Raw collection capacity pilot, topic T01 (exp/source-budget-benchmark-v2/collection-capacity-pilot.md).

No model calls, no screening. Stops at --minutes, when queries run out, or when every provider pauses.
Run from experimental/. Writes checkpoints.csv and run.log under <director home>/capacity/<run>.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from rengine.claude_director import cli  # noqa: E402
from rengine.claude_director.live import home  # noqa: E402

PROVIDERS = ["searxng", "openalex", "arxiv", "crossref"]
QUERIES = [
    "local LLM inference consumer hardware", "run large language models on a home GPU",
    "llama.cpp performance benchmarks", "vLLM versus llama.cpp single user throughput",
    "Ollama performance tuning", "exllamav2 benchmark tokens per second",
    "MLX inference Apple Silicon LLM", "Apple M series unified memory LLM speed",
    "GGUF quantization quality comparison", "4-bit quantization accuracy loss language models",
    "GPTQ AWQ GGUF comparison", "imatrix quantization evaluation",
    "KV cache quantization memory savings", "VRAM requirements by model size and context length",
    "memory bandwidth bottleneck LLM decoding", "prompt processing speed versus generation speed",
    "speculative decoding consumer GPU", "partial GPU offload CPU inference speed",
    "CPU only LLM inference DDR5", "multi GPU consumer setup LLM PCIe lanes",
    "used RTX 3090 for local LLM", "RTX 4090 LLM inference benchmark",
    "AMD ROCm local LLM performance", "Intel Arc LLM inference",
    "NPU laptop LLM inference performance", "Raspberry Pi LLM inference",
    "Android phone on-device LLM inference", "mini PC LLM inference iGPU Vulkan",
    "Strix Halo local LLM benchmark", "energy consumption per token local inference",
    "power limiting GPU LLM efficiency", "cost of local LLM versus API break even",
    "home LLM server build parts and cost", "noise thermals LLM workstation",
    "mixture of experts models on consumer hardware", "small language models quality evaluation",
    "open weight model comparison coding tasks local", "long context performance degradation local models",
    "flash attention memory usage inference", "batch size concurrency local inference server",
    "edge inference survey large language models", "efficient LLM inference survey quantization pruning",
    "LLM in a flash limited memory inference", "offloading to SSD large model inference",
    "1-bit LLM BitNet CPU performance", "local LLM limitations reliability hallucination",
    "privacy benefits and risks of running models locally", "LLM inference benchmark methodology pitfalls",
    "MLPerf client benchmark LLM", "driver and framework version effect on inference speed",
    "Windows versus Linux LLM inference speed", "WSL2 GPU inference overhead",
    "tensor parallel versus layer split consumer GPUs", "fine tuning on consumer GPU memory requirements",
    "vision language models local inference VRAM", "speech and LLM pipeline on device latency",
    "open source local LLM user interfaces comparison", "model loading time and storage requirements",
    "context caching and prompt cache local server", "real world local LLM setup experience report",
]
FIELDS = ["elapsed_s", "searches", "sources", "full", "abstract", "snippet", "full_words",
          "web", "academic", "provider_errors"]


def snapshot(run: str, started: float, searches: int, errors: int) -> dict:
    engine = cli.open_engine()
    try:
        rows = cli.members(engine, run)
    finally:
        engine.db.close()
    row = {"elapsed_s": round(time.time() - started), "searches": searches, "sources": len(rows),
           "full_words": sum(len(m["body"].split()) for m in rows if m["tier"] == "full"),
           "provider_errors": errors}
    for tier in ("full", "abstract", "snippet"):
        row[tier] = sum(m["tier"] == tier for m in rows)
    for origin in ("web", "academic"):
        row[origin] = sum(m["origin"] == origin for m in rows)
    return row


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", default="capacity-t01")
    p.add_argument("--minutes", type=float, default=60)
    p.add_argument("--max", type=int, default=20)
    p.add_argument("--queries", help="one query per line; default: topic T01")
    p.add_argument("--topic", help="brief for the run; default: topic T01")
    p.add_argument("--exclude-engine", action="append", default=[], help="SearXNG engine to leave out")
    a = p.parse_args()
    out = home() / "capacity" / a.run
    out.mkdir(parents=True, exist_ok=True)
    brief = out / "brief.txt"
    brief.write_text(a.topic or "Local LLM inference on consumer hardware: hardware, engines, models, "
                     "quantization, memory, speed, energy, cost, real configurations, limitations.",
                     encoding="utf-8")
    log = (out / "run.log").open("a", encoding="utf-8")
    with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
        if cli.main(["new", a.run, "--brief-file", str(brief), "--target", "20000",
                     "--origins", "web=10000,academic=10000", "--allow-abstract"]):
            return 1
    started, searches, errors, next_mark = time.time(), 0, 0, 300
    rows, stop = [], "query list exhausted"

    def checkpoint():
        rows.append(snapshot(a.run, started, searches, errors))
        with (out / "checkpoints.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            w.writeheader()
            w.writerows(rows)
        print(json.dumps(rows[-1]), flush=True)

    if a.exclude_engine:
        from rengine import sources
        build = sources.build_sources

        def without(*args, **kwargs):
            out = build(*args, **kwargs)
            if "searxng" in out:
                out["searxng"].exclude_engines = set(a.exclude_engine)
            return out

        sources.build_sources = without
    queries = Path(a.queries).read_text(encoding="utf-8").split("\n") if a.queries else QUERIES
    for query in [q for q in queries if q.strip()]:
        for provider in PROVIDERS:
            if time.time() - started >= a.minutes * 60:
                stop = "time cap"
                break
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                before = log.tell()
                code = cli.main(["search", a.run, "--providers", provider, "--query", query,
                                 "--max", str(a.max), "--preview", "0"])
                log.flush()
            searches += 1
            with (out / "run.log").open("r", encoding="utf-8", errors="replace") as f:
                f.seek(before)
                text = f.read()
            errors += int(bool(code) or '"error"' in text)
            if time.time() - started >= next_mark:
                checkpoint()
                next_mark += 300
        if stop == "time cap":
            break
    checkpoint()
    (out / "final.json").write_text(json.dumps({"stop": stop, "providers": PROVIDERS,
                                                "max_per_search": a.max, **rows[-1]}, indent=2),
                                    encoding="utf-8")
    print("stop:", stop)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
