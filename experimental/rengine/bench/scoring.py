"""Scoring exactly as published.

DRACO (arXiv 2602.11685 Sec 4.2): raw = sum of weight over MET criteria (negative weights
subtract when MET); normalized = clip(raw / sum of positive weights, 0, 1) * 100; pass rate =
share of criteria where (w>0 and MET) or (w<0 and UNMET); per-axis normalized score uses the
same formula within the axis. Mean +- SD over independent judge repeats, then mean over tasks.

ResearchRubrics (scaleapi/researchrubrics calculate_compliance_score.py): per task
sum(score*weight) / sum(positive weights), no clipping in the released script; mean over tasks.
"""
from __future__ import annotations

import statistics
from collections import defaultdict

from .judge import GradeResult
from .types import Task


def _by_cid(g: GradeResult):
    return {v.cid: v for v in g.verdicts}


def draco_score(task: Task, g: GradeResult) -> dict:
    v = _by_cid(g)
    pos = sum(max(0.0, c.weight) for c in task.criteria)
    raw = sum(c.weight for c in task.criteria if v.get(c.cid) and v[c.cid].met)
    norm = 100.0 * max(0.0, min(1.0, raw / pos)) if pos > 0 else 0.0
    ok = sum(1 for c in task.criteria
             if (c.weight > 0 and v.get(c.cid) and v[c.cid].met)
             or (c.weight < 0 and not (v.get(c.cid) and v[c.cid].met)))
    axes = defaultdict(lambda: [0.0, 0.0])
    for c in task.criteria:
        axes[c.axis][0] += c.weight if (v.get(c.cid) and v[c.cid].met) else 0.0
        axes[c.axis][1] += max(0.0, c.weight)
    return {"task_id": task.task_id, "raw": raw, "normalized": norm,
            "pass_rate": 100.0 * ok / len(task.criteria),
            "axis": {a: (100.0 * max(0.0, min(1.0, r / p)) if p > 0 else None)
                     for a, (r, p) in axes.items()},
            "errors": sum(x.error for x in g.verdicts)}


def rr_compliance(task: Task, g: GradeResult) -> dict:
    v = _by_cid(g)
    pos = sum(c.weight for c in task.criteria if c.weight > 0)
    num = sum((v[c.cid].score if c.cid in v else 0.0) * c.weight for c in task.criteria)
    return {"task_id": task.task_id, "compliance": num / pos if pos > 0 else 0.0,
            "errors": sum(x.error for x in g.verdicts)}


def score(task: Task, g: GradeResult) -> dict:
    return rr_compliance(task, g) if task.benchmark == "researchrubrics" else draco_score(task, g)


def summarize(tasks: list[Task], grades: list[GradeResult]) -> dict:
    """Per-task mean and SD over repeats, then the mean over tasks. Empty repeats are skipped."""
    key = "compliance" if tasks and tasks[0].benchmark == "researchrubrics" else "normalized"
    tmap = {t.task_id: t for t in tasks}
    per = defaultdict(list)
    for g in grades:
        per[g.task_id].append(score(tmap[g.task_id], g)[key])
    rows = {tid: {"mean": statistics.fmean(x),
                  "sd": statistics.stdev(x) if len(x) > 1 else None, "n": len(x)}
            for tid, x in per.items()}
    overall = statistics.fmean(r["mean"] for r in rows.values()) if rows else None
    # DRACO reports mean +- SD over independent grading runs: one overall value per repeat.
    reps = defaultdict(list)
    for g in grades:
        reps[g.repeat].append(score(tmap[g.task_id], g)[key])
    by_rep = [statistics.fmean(x) for _, x in sorted(reps.items())]
    return {"metric": key, "overall": overall, "tasks": rows, "overall_by_repeat": by_rep,
            "overall_sd_over_repeats": statistics.stdev(by_rep) if len(by_rep) > 1 else None}
