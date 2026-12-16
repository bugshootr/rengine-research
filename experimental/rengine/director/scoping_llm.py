"""LLM adapter and offline token estimate for the T1 scoping pass.

The adapter wraps an object with `complete(prompt) -> str` and a cumulative `usage` dict (the
existing llm_cli.CLIProvider fits: subscription CLI, no paid API, no tools). Constructing the
adapter spends nothing; only calling it does. Nothing in this module runs on import, and the
estimate function makes no model call.
"""
from __future__ import annotations

import json
import sys

from ..util import est_tokens
from . import scoping as S
from .directors import Response

USAGE_KEYS = ("input_tokens", "cached_input_tokens", "output_tokens")


def cli_llm(provider, max_calls: int = 0):
    """`llm(prompt) -> Response` over `provider`. Usage is the delta of that single call.
    `max_calls` > 0 is a hard cap on calls through this adapter (raises RuntimeError after it,
    which run_scoping records as a fallback to arm A)."""
    n = {"calls": 0}

    def llm(prompt: str) -> Response:
        if max_calls and n["calls"] >= max_calls:
            raise RuntimeError(f"scoping call cap reached ({max_calls})")
        n["calls"] += 1
        before = {k: provider.usage.get(k, 0) for k in USAGE_KEYS + ("seconds",)}
        text = provider.complete(prompt)
        d = {k: provider.usage.get(k, 0) - before[k] for k in USAGE_KEYS}
        d["reasoning_tokens"] = 0
        d["calls"] = 1
        d["seconds"] = provider.usage.get("seconds", 0.0) - before["seconds"]
        return Response(text, usage=d)
    return llm


def estimate_scoping(topic: str, objective: str, out_tokens_a: int = 400,
                     out_tokens_b: int = 1500) -> dict:
    """Per-topic scoping cost in est tokens (3.5 chars/token proxy; real counts differ, and a
    CLI adds a fixed system overhead per call that this does not include). Output sizes are
    assumptions: A about 6 sub-directions, B adds up to 10 requirements and 3 criteria per
    sub-direction. B and C inputs are matched by construction."""
    pad = S.pad_for_arm_b(topic, objective)
    inp = {a: est_tokens(S.build_prompt(topic, objective, a, pad if a == "C" else ""))
           for a in S.ARMS}
    out = {"A": out_tokens_a, "B": out_tokens_b, "C": out_tokens_a}
    return {"input": inp, "output_assumed": out,
            "total": {a: inp[a] + out[a] for a in S.ARMS}}


def estimate_pilot(topic: str, objective: str, topics: int = 12, repeat_topics: int = 4,
                   extra_seeds: int = 2, producer_tokens: int | None = None,
                   report_tokens: int = 6000, rubric_tokens: int = 3000,
                   graders: int = 2, call_overhead: int = 0) -> dict:
    """Pilot totals per protocol section 4: topics x 3 arms, plus repeat_topics x 3 x
    extra_seeds. `producer_tokens` (per run, whole retrieval and writing) is NOT known here:
    leave None to get scoping and grading only. Grading per report = report + rubric input,
    small output (1500 assumed). `call_overhead` is the CLI fixed overhead per call, unknown."""
    sc = estimate_scoping(topic, objective)
    runs_per_arm = topics + repeat_topics * extra_seeds
    runs = runs_per_arm * 3
    scoping_in = runs_per_arm * sum(sc["input"].values())
    scoping_out = runs_per_arm * sum(sc["output_assumed"].values())
    grade_calls = runs * graders
    grade_in = grade_calls * (report_tokens + rubric_tokens)
    grade_out = grade_calls * 1500
    overhead = (runs + grade_calls) * call_overhead
    res = {"runs": runs, "scoping_calls": runs, "grading_calls": grade_calls,
           "scoping": {"input": scoping_in, "output": scoping_out},
           "grading": {"input": grade_in, "output": grade_out},
           "call_overhead_total": overhead,
           "excluding_producers": scoping_in + scoping_out + grade_in + grade_out + overhead,
           "assumptions": {"report_tokens": report_tokens, "rubric_tokens": rubric_tokens,
                           "grader_output": 1500, "call_overhead_per_call": call_overhead,
                           "producer_tokens_per_run": producer_tokens}}
    if producer_tokens is not None:
        res["producers"] = runs * producer_tokens
        res["total"] = res["excluding_producers"] + res["producers"]
    return res


def main(argv=None) -> int:
    """python -m rengine.director.scoping_llm [producer_tokens_per_run]  (prints, no LLM)."""
    a = sys.argv[1:] if argv is None else argv
    pt = int(a[0]) if a else None
    t, o = "Example topic for sizing", "Example objective for sizing, one or two sentences long."
    print(json.dumps({"per_topic": estimate_scoping(t, o),
                      "pilot": estimate_pilot(t, o, producer_tokens=pt)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
