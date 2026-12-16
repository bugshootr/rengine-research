"""Task loaders for the two official datasets. Both read a local JSONL file (the datasets are
fetched on the PC, the cloud container cannot reach Hugging Face).

DRACO (HF perplexity-ai/draco, test.jsonl): row = {id, domain, problem, answer}. `answer` is a
JSON-encoded rubric {id, sections:[{..., criteria:[{id, weight, requirement}]}]}; the four
sections are the axes. Section naming inside the rubric was not verifiable from the cloud, so
the loader accepts several key spellings and `verify_counts` checks the published totals.

ResearchRubrics (HF ScaleAI/researchrubrics, processed_data.jsonl): row = {sample_id, prompt,
domain, conceptual_breadth, logical_nesting, exploration, rubrics:[{criterion, weight, axis}]}.
"""
from __future__ import annotations

import json
from pathlib import Path

from .types import Criterion, Task

DRACO_EXPECTED = {"tasks": 100, "criteria": 3934, "negative": 415}
RR_EXPECTED = {"tasks": 101, "criteria": 2593}   # paper Sec 3/4.5; the release may differ


class DatasetError(ValueError):
    pass


def _rows(path: str | Path):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if p.suffix == ".json":
        data = json.loads(text)
        return data if isinstance(data, list) else data.get("data", [])
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def _num(v, where: str) -> float:
    try:
        return float(v)
    except (TypeError, ValueError) as e:
        raise DatasetError(f"{where}: weight {v!r} is not a number") from e


def _section_axis(sec: dict, idx: int) -> str:
    for k in ("title", "name", "axis", "id"):
        if isinstance(sec.get(k), str) and sec[k]:
            return sec[k]
    return f"section_{idx}"


def load_draco(path: str | Path) -> list[Task]:
    tasks = []
    for row in _rows(path):
        tid = str(row.get("id") or row.get("task_id") or "")
        prob = row.get("problem") or row.get("prompt")
        if not tid or not prob:
            raise DatasetError(f"DRACO row without id/problem: keys {sorted(row)}")
        ans = row.get("answer")
        rubric = json.loads(ans) if isinstance(ans, str) else ans
        if not isinstance(rubric, dict):
            raise DatasetError(f"DRACO {tid}: answer is not a rubric object")
        crits, seen = [], set()
        for si, sec in enumerate(rubric.get("sections") or []):
            axis = _section_axis(sec, si)
            items = sec.get("criteria") or sec.get("rubrics") or sec.get("items") or []
            for ci, c in enumerate(items):
                cid = str(c.get("id") or f"{si}.{ci}")
                if cid in seen:
                    raise DatasetError(f"DRACO {tid}: duplicate criterion id {cid}")
                seen.add(cid)
                req = c.get("requirement") or c.get("criterion")
                if not req:
                    raise DatasetError(f"DRACO {tid}/{cid}: empty requirement")
                crits.append(Criterion(cid, req, _num(c.get("weight"), f"{tid}/{cid}"), axis))
        if not crits:
            raise DatasetError(f"DRACO {tid}: no criteria parsed")
        tasks.append(Task("draco", tid, str(row.get("domain", "")), prob, tuple(crits)))
    return tasks


def load_researchrubrics(path: str | Path) -> list[Task]:
    tasks = []
    for row in _rows(path):
        tid = str(row.get("sample_id") or row.get("id") or "")
        prob = row.get("prompt")
        if not tid or not prob:
            raise DatasetError(f"ResearchRubrics row without sample_id/prompt: keys {sorted(row)}")
        crits = []
        for i, r in enumerate(row.get("rubrics") or []):
            req = r.get("criterion") or r.get("requirement")
            if not req:
                raise DatasetError(f"ResearchRubrics {tid}[{i}]: empty criterion")
            crits.append(Criterion(f"{tid}:{i}", req, _num(r.get("weight"), f"{tid}[{i}]"),
                                   str(r.get("axis", ""))))
        if not crits:
            raise DatasetError(f"ResearchRubrics {tid}: no rubrics")
        meta = {k: row.get(k) for k in ("conceptual_breadth", "logical_nesting", "exploration")}
        tasks.append(Task("researchrubrics", tid, str(row.get("domain", "")), prob,
                          tuple(crits), meta))
    return tasks


def load(benchmark: str, path: str | Path) -> list[Task]:
    return {"draco": load_draco, "researchrubrics": load_researchrubrics}[benchmark](path)


def verify_counts(benchmark: str, tasks: list[Task]) -> list[str]:
    """Warnings (not errors) when the loaded data differs from the published totals."""
    n_c = sum(len(t.criteria) for t in tasks)
    out = []
    exp = DRACO_EXPECTED if benchmark == "draco" else RR_EXPECTED
    if len(tasks) != exp["tasks"]:
        out.append(f"{benchmark}: {len(tasks)} tasks, published {exp['tasks']}")
    if n_c != exp["criteria"]:
        out.append(f"{benchmark}: {n_c} criteria, published {exp['criteria']}")
    if benchmark == "draco":
        neg = sum(c.negative for t in tasks for c in t.criteria)
        if neg != exp["negative"]:
            out.append(f"draco: {neg} negative criteria, published {exp['negative']}")
    return out


def select(tasks: list[Task], n: int, seed: int = 0, domains: list[str] | None = None) -> list[Task]:
    """Deterministic subset for R0: round-robin over domains in sorted order, within a domain
    ordered by sha256(seed:task_id). The seed goes into the run manifest."""
    import hashlib
    pool = [t for t in tasks if not domains or t.domain in domains]
    by = {}
    for t in sorted(pool, key=lambda t: hashlib.sha256(f"{seed}:{t.task_id}".encode()).hexdigest()):
        by.setdefault(t.domain, []).append(t)
    out, keys = [], sorted(by)
    while len(out) < min(n, len(pool)):
        for k in keys:
            if by[k] and len(out) < n:
                out.append(by[k].pop(0))
    return out
