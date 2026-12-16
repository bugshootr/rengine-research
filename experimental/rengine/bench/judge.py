"""LLM judging. Prompts are the published ones, copied verbatim into prompts/ (MIT, see the
LICENSE files there):

- `percriterion` : The-LLM-Data-Company/rubric PerCriterionGrader. DRACO states its grading uses
  this open-source protocol (arXiv 2602.11685 Sec 4.2 footnote). Binary MET/UNMET, the query is
  included, one call per criterion. Equality of the DRACO Appendix C.5 text with this prompt
  was NOT verified (appendix text unavailable from the cloud); see R0-HARNESS.md.
- `oneshot`      : same library, PerCriterionOneShotGrader. One call per task. NOT what DRACO
  published; a cost-saving deviation, scores are not comparable to published numbers.
- `rr-repo`      : scaleapi/researchrubrics evaluate_single_report.py. Binary Satisfied /
  Not Satisfied, one call per criterion, no query in the prompt.

No call is made unless the caller passes a backend, and `grade_task` refuses to exceed the
CallBudget it is given. Responses are cached on disk so an interrupted grading run resumes
without repeating calls.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol

from .types import Criterion, Task

PROMPTS = Path(__file__).parent / "prompts"
PROTOCOLS = ("percriterion", "oneshot", "rr-repo")
MAX_DOC_EST_TOKENS = 150_000   # RR repo chunks above this (200k window - 50k); not implemented


def _p(name: str) -> str:
    return (PROMPTS / name).read_text(encoding="utf-8")


def est_tokens(text: str) -> int:
    return int(len(text) / 3.5) + 1      # same proxy as rengine.util.est_tokens


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


class JudgeBackend(Protocol):
    name: str
    def complete(self, system: str, user: str) -> tuple[str, dict]: ...


class CLIJudgeBackend:
    """Judge through the subscription CLI (llm_cli.CLIProvider, no tools, no paid API). The CLI
    has no separate system slot or temperature control, so system and user text are concatenated
    and sampling settings are the CLI defaults. Both are deviations from the published setup."""
    def __init__(self, provider, label: str):
        self.p, self.name = provider, label

    def complete(self, system: str, user: str) -> tuple[str, dict]:
        before = dict(self.p.usage)
        text = self.p.complete(f"{system}\n\n---\n\n{user}")
        u = {k: self.p.usage[k] - before.get(k, 0)
             for k in ("input_tokens", "output_tokens", "cached_input_tokens")}
        return text, u


# ---- prompt construction ---------------------------------------------------------------
def _percriterion_user(task: Task, report: str, c: Criterion) -> tuple[str, str]:
    ctype = "negative" if c.negative else "positive"
    user = (f"<criterion_type>\n{ctype}\n</criterion_type>\n\n<criterion>\n{c.requirement}\n"
            f"</criterion>\n\n<query>{task.prompt}</query>\n\n<response>\n{report}\n</response>")
    return _p("rubriclib_percriterion_system.txt"), user


def _oneshot_user(task: Task, report: str) -> tuple[str, str]:
    lines = []
    for i, c in enumerate(task.criteria):
        t = ("NEGATIVE (status MET if error IS present, UNMET if error is NOT present)"
             if c.negative else
             "POSITIVE (status MET if requirement IS present, UNMET if requirement is NOT present)")
        lines.append(f"{i}. [{t}] (weight: {c.weight}) {c.requirement}")
    user = ("Evaluate the response against the following criteria:\n<criteria>\n"
            + "\n".join(lines) + f"\n</criteria>\n\n<query>{task.prompt}</query>\n"
            f"<response>\n{report}\n</response>\n\nProvide your evaluation as JSON only.")
    return _p("rubriclib_oneshot_system.txt"), user


def _rr_user(task: Task, report: str, c: Criterion) -> tuple[str, str]:
    tmpl = _p("researchrubrics_user.txt")
    user = tmpl.format(document_content=report, rubric_title=c.requirement,
                       rubric_category=c.axis, rubric_weight=c.weight)
    return _p("researchrubrics_system.txt"), user


def build_prompts(protocol: str, task: Task, report: str) -> list[tuple[str, str, str]]:
    """[(call_key, system, user)] for one pass over the task. Strict about protocol/benchmark."""
    if protocol not in PROTOCOLS:
        raise ValueError(f"protocol must be one of {PROTOCOLS}")
    if (protocol == "rr-repo") != (task.benchmark == "researchrubrics"):
        raise ValueError(f"protocol {protocol} does not belong to benchmark {task.benchmark}")
    if est_tokens(report) > MAX_DOC_EST_TOKENS:
        raise ValueError("report longer than the judge window; the official chunked path "
                         "is not implemented")
    if protocol == "oneshot":
        s, u = _oneshot_user(task, report)
        return [("all", s, u)]
    fn = _percriterion_user if protocol == "percriterion" else _rr_user
    return [(c.cid, *fn(task, report, c)) for c in task.criteria]


# ---- parsing -------------------------------------------------------------------------------
def _json(text: str) -> dict:
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    try:
        return json.loads(t)
    except ValueError:
        a, b = t.find("{"), t.rfind("}")
        if a < 0 or b <= a:
            raise
        return json.loads(t[a:b + 1])


@dataclass
class Verdict:
    cid: str
    met: bool                 # MET / Satisfied
    score: float              # 1.0 / 0.0 (RR repo script multiplies this by weight)
    explanation: str = ""
    error: bool = False


def parse_percriterion(cid: str, text: str) -> Verdict:
    d = _json(text)
    st = str(d["criterion_status"]).strip().upper()
    if st not in ("MET", "UNMET"):
        raise ValueError(f"criterion_status {st!r}")
    return Verdict(cid, st == "MET", 1.0 if st == "MET" else 0.0, str(d.get("explanation", "")))


def parse_oneshot(task: Task, text: str) -> list[Verdict]:
    d = _json(text)
    got = {}
    for e in d["criteria_evaluations"]:
        st = str(e["criterion_status"]).strip().upper()
        if st in ("MET", "UNMET"):
            got[int(e["criterion_idx"])] = Verdict(task.criteria[int(e["criterion_idx"])].cid,
                                                   st == "MET", 1.0 if st == "MET" else 0.0,
                                                   str(e.get("explanation", "")))
    out = []
    for i, c in enumerate(task.criteria):     # library behaviour: missing -> UNMET
        out.append(got.get(i) or Verdict(c.cid, False, 0.0, "Evaluation not found in response",
                                         error=True))
    return out


def parse_rr(cid: str, text: str) -> Verdict:
    d = _json(text)
    score = float(d["score"])
    return Verdict(cid, score >= 1.0, score, str(d.get("reasoning", "")))


# ---- grading with cache and budget -----------------------------------------------------------
class BudgetExceeded(RuntimeError):
    pass


@dataclass
class CallBudget:
    max_calls: int
    max_est_tokens: int
    calls: int = 0
    est_tokens: int = 0

    def charge(self, system: str, user: str) -> None:
        t = est_tokens(system) + est_tokens(user)
        if self.calls + 1 > self.max_calls or self.est_tokens + t > self.max_est_tokens:
            raise BudgetExceeded(f"budget reached after {self.calls} calls / "
                                 f"{self.est_tokens} est tokens")
        self.calls += 1
        self.est_tokens += t


@dataclass
class GradeResult:
    task_id: str
    protocol: str
    repeat: int
    verdicts: list[Verdict]
    usage: dict = field(default_factory=lambda: {"calls": 0, "cached": 0, "input_tokens": 0,
                                                 "output_tokens": 0})


def grade_task(task: Task, report: str, protocol: str, backend: JudgeBackend, repeat: int,
               budget: CallBudget, cache_dir: Path, retries: int = 1) -> GradeResult:
    cache_dir.mkdir(parents=True, exist_ok=True)
    rsha = sha(report)
    res = GradeResult(task.task_id, protocol, repeat, [])
    by_cid: dict[str, Verdict] = {}
    for key, system, user in build_prompts(protocol, task, report):
        ck = sha(f"{protocol}|{task.benchmark}|{task.task_id}|{rsha}|{key}|{repeat}|{backend.name}")
        f = cache_dir / f"{ck}.json"
        text, u = None, {}
        if f.exists():
            text = json.loads(f.read_text(encoding="utf-8"))["text"]
            res.usage["cached"] += 1
        parsed = None
        for attempt in range(retries + 1):
            if text is None:
                budget.charge(system, user)
                text, u = backend.complete(system, user)
                res.usage["calls"] += 1
                res.usage["input_tokens"] += u.get("input_tokens", 0)
                res.usage["output_tokens"] += u.get("output_tokens", 0)
            try:
                if protocol == "oneshot":
                    parsed = parse_oneshot(task, text)
                elif protocol == "percriterion":
                    parsed = [parse_percriterion(key, text)]
                else:
                    parsed = [parse_rr(key, text)]
                if not f.exists():
                    f.write_text(json.dumps({"text": text, "usage": u}), encoding="utf-8")
                break
            except (ValueError, KeyError, TypeError, IndexError):
                text = None            # unparseable: ask again (never cached)
        if parsed is None:
            parsed = [Verdict(key, False, 0.0, "unparseable judge output", error=True)]
        for v in parsed:
            by_cid[v.cid] = v
    res.verdicts = [by_cid[c.cid] for c in task.criteria if c.cid in by_cid]
    return res
