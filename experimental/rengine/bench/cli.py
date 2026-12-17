"""python -m rengine.bench <command>. Commands that can spend LLM tokens (`grade`) are dry runs
unless --confirm-spend is given, and always enforce --max-calls / --max-est-tokens."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import estimate as E
from . import judge as J
from . import loaders as L
from . import runner as R
from . import scoring as S


def _tasks(a):
    ts = L.load(a.benchmark, a.data)
    if getattr(a, "ids", None):
        want = set(a.ids.split(","))
        ts = [t for t in ts if t.task_id in want]
    elif getattr(a, "n", None):
        ts = L.select(ts, a.n, a.seed)
    return ts


def cmd_inspect(a):
    ts = L.load(a.benchmark, a.data)
    print(f"{a.benchmark}: {len(ts)} tasks, {sum(len(t.criteria) for t in ts)} criteria")
    dom = {}
    for t in ts:
        dom[t.domain] = dom.get(t.domain, 0) + 1
    print(json.dumps(dom, indent=1))
    for w in L.verify_counts(a.benchmark, ts):
        print("WARNING", w)


def cmd_select(a):
    ts = _tasks(a)
    print(json.dumps([t.task_id for t in ts]))


def cmd_estimate(a):
    asm = E.Assumptions(report_tokens=a.report_tokens, cli_overhead=a.cli_overhead,
                        window_tokens=a.window_tokens)
    for n in a.tasks:
        print(f"\n{n} tasks (split evenly across DRACO and ResearchRubrics)")
        print(E.render(E.table(n, asm), asm))
    print("\nAssumptions:", json.dumps(asm.__dict__))


def cmd_produce(a):
    ts = _tasks(a)
    prod = R.CommandProducer(a.label, a.cmd, a.cwd, kill=not a.no_kill)
    R.run_tasks(ts, prod, Path(a.out), a.arm, a.deadline, a.seed)


def _backend(a):
    from ..config import load_profile
    from ..llm_cli import CLIProvider
    prov = CLIProvider(a.judge, load_profile(a.profile), a.model, a.timeout)
    return J.CLIJudgeBackend(prov, f"{a.judge}:{a.model or 'default'}")


def cmd_grade(a):
    ts = _tasks(a)
    out = Path(a.out)
    plan = []
    for t in ts:
        rp = R.report_path(out, t.benchmark, t.task_id, a.arm)
        if not rp.exists():
            print(f"  {t.task_id}: no report at {rp}, skipped")
            continue
        n = len(J.build_prompts(a.protocol, t, rp.read_text(encoding="utf-8")))
        plan.append((t, rp, n))
    calls = sum(n for _, _, n in plan) * a.repeats
    print(f"plan: {len(plan)} tasks x {a.repeats} repeats, {calls} judge calls, "
          f"protocol {a.protocol}, judge {a.judge}")
    if not a.confirm_spend:
        print("DRY RUN. Nothing was sent. Re-run with --confirm-spend after vy approves the budget.")
        return
    backend = _backend(a)
    budget = J.CallBudget(a.max_calls, a.max_est_tokens)
    gdir = out / "grades" / a.arm / a.benchmark
    gdir.mkdir(parents=True, exist_ok=True)
    for t, rp, _ in plan:
        text = rp.read_text(encoding="utf-8")
        for r in range(a.repeats):
            g = J.grade_task(t, text, a.protocol, backend, r, budget, out / "judge-cache")
            (gdir / f"{t.task_id}.{r}.json").write_text(json.dumps(
                {"task_id": t.task_id, "protocol": a.protocol, "repeat": r, "judge": backend.name,
                 "usage": g.usage, "verdicts": [v.__dict__ for v in g.verdicts]}), encoding="utf-8")
            print(f"  {t.task_id} r{r}: {S.score(t, g)}")


def cmd_score(a):
    ts = {t.task_id: t for t in _tasks(a)}
    gdir = Path(a.out) / "grades" / a.arm / a.benchmark
    grades = []
    for f in sorted(gdir.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["task_id"] in ts:
            grades.append(J.GradeResult(d["task_id"], d["protocol"], d["repeat"],
                                        [J.Verdict(**v) for v in d["verdicts"]], d["usage"]))
    print(json.dumps(S.summarize(list(ts.values()), grades), indent=1))


def build() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="rengine.bench", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("--benchmark", required=True, choices=["draco", "researchrubrics"])
        sp.add_argument("--data", required=True, help="local JSONL of the official dataset")
        sp.add_argument("--ids", help="comma-separated task ids")
        sp.add_argument("--n", type=int, help="deterministic domain-balanced subset size")
        sp.add_argument("--seed", type=int, default=0)

    s = sub.add_parser("inspect"); common(s); s.set_defaults(f=cmd_inspect)
    s = sub.add_parser("select"); common(s); s.set_defaults(f=cmd_select)
    s = sub.add_parser("estimate")
    s.add_argument("--tasks", type=int, nargs="+", default=[6, 12])
    s.add_argument("--report-tokens", type=int, default=8000)
    s.add_argument("--cli-overhead", type=int, default=3000)
    s.add_argument("--window-tokens", type=int, default=1_000_000)
    s.set_defaults(f=cmd_estimate)
    s = sub.add_parser("produce", help="feed prompts (only) to a producer command")
    common(s)
    s.add_argument("--out", required=True); s.add_argument("--arm", required=True)
    s.add_argument("--label", default="producer"); s.add_argument("--cwd")
    s.add_argument("--cmd", required=True,
                   help="template with {prompt_file} {out_file} {task_id} {deadline_s}")
    s.add_argument("--deadline", type=float, required=True, help="hard seconds per task")
    s.add_argument("--no-kill", action="store_true",
                   help="never kill the command at the deadline: it only bounds collection, later phases finish")
    s.set_defaults(f=cmd_produce)
    s = sub.add_parser("grade", help="LLM judging; dry run unless --confirm-spend")
    common(s)
    s.add_argument("--out", required=True); s.add_argument("--arm", required=True)
    s.add_argument("--protocol", required=True, choices=J.PROTOCOLS)
    s.add_argument("--repeats", type=int, default=1)
    s.add_argument("--judge", choices=["claude", "codex"], default="claude")
    s.add_argument("--model"); s.add_argument("--profile", default="default")
    s.add_argument("--timeout", type=int, default=600)
    s.add_argument("--max-calls", type=int, required=True)
    s.add_argument("--max-est-tokens", type=int, required=True)
    s.add_argument("--confirm-spend", action="store_true")
    s.set_defaults(f=cmd_grade)
    s = sub.add_parser("score"); common(s)
    s.add_argument("--out", required=True); s.add_argument("--arm", required=True)
    s.set_defaults(f=cmd_score)
    return p


def main(argv=None):
    a = build().parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
