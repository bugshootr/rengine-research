"""Offline token estimate for grading (and producer cost as a parameter). Uses the real prompt
files for the fixed overhead. Everything else is an assumption printed with the result."""
from __future__ import annotations

from dataclasses import dataclass

from .judge import PROMPTS, est_tokens

# Published averages (DRACO Sec 3: 39.3 criteria/task; ResearchRubrics Sec 4.5: 25.7).
AVG_CRITERIA = {"draco": 39.3, "researchrubrics": 25.7}
MODES = {
    # name: (benchmark protocol, repeats)
    "faithful": {"draco": ("percriterion", 5), "researchrubrics": ("rr-repo", 1)},
    "lite": {"draco": ("percriterion", 1), "researchrubrics": ("rr-repo", 1)},
    "oneshot3": {"draco": ("oneshot", 3), "researchrubrics": ("oneshot", 3)},
}


@dataclass
class Assumptions:
    report_tokens: int = 8000        # final report size (producer output, to be measured)
    query_tokens: int = 150          # task prompt included in DRACO judge calls
    criterion_tokens: int = 60       # one criterion line
    out_per_call: int = 120          # explanation + JSON (per-criterion call)
    out_per_criterion_oneshot: int = 60
    cli_overhead: int = 3000         # fixed CLI system prompt per call (UNMEASURED assumption)
    window_tokens: int = 1_000_000   # repo planning convention for one Pro 5h window (UNMEASURED)


def _sys_tokens(protocol: str) -> int:
    f = {"percriterion": "rubriclib_percriterion_system.txt", "oneshot": "rubriclib_oneshot_system.txt",
         "rr-repo": "researchrubrics_system.txt"}[protocol]
    return est_tokens((PROMPTS / f).read_text(encoding="utf-8"))


def grading_tokens(benchmark: str, n_tasks: int, mode: str, a: Assumptions) -> dict:
    protocol, repeats = MODES[mode][benchmark]
    n = AVG_CRITERIA[benchmark]
    s = _sys_tokens(protocol)
    q = a.query_tokens if protocol != "rr-repo" else 0
    if protocol == "oneshot":
        calls = n_tasks * repeats
        inp = calls * (s + a.report_tokens + q + n * a.criterion_tokens + a.cli_overhead)
        out = calls * n * a.out_per_criterion_oneshot
    else:
        calls = round(n_tasks * n * repeats)
        inp = calls * (s + a.report_tokens + q + a.criterion_tokens + a.cli_overhead)
        out = calls * a.out_per_call
    return {"benchmark": benchmark, "mode": mode, "protocol": protocol, "repeats": repeats,
            "tasks": n_tasks, "calls": calls, "input_tokens": round(inp),
            "output_tokens": round(out), "total": round(inp + out),
            "windows": round((inp + out) / a.window_tokens, 2)}


def table(n_tasks: int, a: Assumptions | None = None, split: bool = True) -> list[dict]:
    """n_tasks total, split evenly between the two benchmarks when split=True."""
    a = a or Assumptions()
    rows = []
    per = n_tasks // 2 if split else n_tasks
    for mode in MODES:
        parts = [grading_tokens(b, per, mode, a) for b in AVG_CRITERIA]
        tot = sum(p["total"] for p in parts)
        rows.append({"mode": mode, "tasks": n_tasks, "draco": parts[0], "rr": parts[1],
                     "total": tot, "windows": round(tot / a.window_tokens, 2)})
    return rows


def render(rows: list[dict], a: Assumptions) -> str:
    L = [f"| mode | tasks | DRACO calls | RR calls | total grading tokens | 1M-token windows |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['mode']} | {r['tasks']} | {r['draco']['calls']} | {r['rr']['calls']} "
                 f"| {r['total']:,} | {r['windows']} |")
    return "\n".join(L)
