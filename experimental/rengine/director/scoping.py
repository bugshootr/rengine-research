"""T1: implicit-requirements pass at scoping, plus explicit completion criteria per worker.

Source of the idea: research/competitive-gap/GAP-CLOSURE-RANKING.md, candidate T1. ResearchRubrics
attributes roughly 45 to 50% of failures to implicit reasoning and synthesis; evidence that a
scoping step fixes this is weak. This module only builds the mechanism and the controls. It does
not call any model: the caller passes `llm`, a callable prompt -> Response (see directors.py).

Three arms (pre-registered in research/competitive-gap/T1-THREE-ARM-AB-PROTOCOL.md):
  A  baseline scoping: topic + objective unchanged, no extra block.
  B  implicit-requirements pass and per-subdirection completion criteria.
  C  length-matched control: same token count as B's block, generic instructions only.

Invariants:
  * Input is topic and objective only. No rubric text, no evaluator criteria, no source text.
  * Any failure (model error, invalid JSON, nothing survives validation) falls back to arm A
    behaviour and is recorded as such. A scoping failure never stops a run.
  * Output only widens the objective text and the subdirection list. It cannot touch providers,
    ceilings, delays, robots or filters, and it cannot delete or demote stored sources.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from ..util import est_tokens, fold
from .directors import Response
from .schema import DirectiveError, extract_json

ARMS = ("A", "B", "C")

KINDS = ("comparison", "time_frame", "counter_position", "decision_implication",
         "evidence_limits", "scope_boundary", "definition", "stakeholder", "quantification")

MAX_IMPLICIT = 10
MIN_IMPLICIT = 3
MAX_SUBS = 8
MAX_CRITERIA = 4
MAX_TEXT = 300

TOP_KEYS = {"implicit_requirements", "subdirections"}
IMPLICIT_KEYS = {"requirement", "kind", "why_expected"}
SUB_KEYS = {"label", "description", "completion_criteria"}

INSTRUCTION_B = """\
Before planning, list what an expert reader of the final report would expect even though the \
request never states it. Use only the topic and objective below. Do not guess hidden grading \
criteria and do not search.

Cover, where they apply: comparisons the reader will want, the relevant time frame, the strongest \
counter-position, the decision the reader will take from the report, the limits of the evidence, \
scope boundaries, terms that need a definition, and who is affected. Skip any item that does not \
apply to this topic.

Then split the work into sub-directions. For each one, state completion criteria: concrete \
conditions under which a worker may stop, for example "at least two independent primary sources \
on X, one source arguing against Y, a figure for Z with its date".

Return one JSON object and nothing else:
{"implicit_requirements": [{"requirement": "...", "kind": "<one of KINDS>", "why_expected": "..."}],
 "subdirections": [{"label": "...", "description": "...", "completion_criteria": ["...", "..."]}]}
Limits: 3 to 10 implicit requirements, at most 8 sub-directions, at most 4 criteria each, each \
text under 300 characters."""

INSTRUCTION_A = """\
Split the work into sub-directions. Return one JSON object and nothing else:
{"subdirections": [{"label": "...", "description": "..."}]}
At most 8 sub-directions."""

# Arm C pad: generic quality advice with no topic-specific content and no requirement list. Order
# is fixed; the pad is cut at a word boundary to match the target token count.
_PAD = (
    "Write clearly and keep the structure easy to follow.",
    "Prefer primary sources over summaries of them when both are available.",
    "State each claim with the precision the evidence supports.",
    "Keep terminology consistent from the first section to the last.",
    "Note the date of any source whose age could matter.",
    "Do not repeat a point that an earlier section already made.",
    "Check that every figure carries its unit and its source.",
    "Keep paragraphs focused on one idea each.",
    "Distinguish what a source says from what you infer from it.",
    "Avoid vague wording where a specific one is available.",
    "Make sure the conclusion follows from the evidence presented.",
    "Prefer short sentences when a long one adds nothing.",
    "Cite the exact passage when a number or quotation is used.",
    "Keep the tone neutral and professional throughout.",
    "Re-read the final text once for errors before delivering it.",
    "Give every section a purpose that the reader can state in a sentence.",
)


class ScopingError(Exception):
    pass


# ====================================================================== prompt
def build_prompt(topic: str, objective: str, arm: str, pad: str = "") -> str:
    """Prompt text for the scoping call. Arm C carries `pad` after the arm-A instruction."""
    if arm not in ARMS:
        raise ScopingError(f"unknown arm: {arm}")
    head = f"Topic: {topic}\nObjective: {objective or topic}\n\n"
    if arm == "B":
        return head + INSTRUCTION_B.replace("<one of KINDS>", "|".join(KINDS))
    if arm == "C":
        return head + INSTRUCTION_A + ("\n\n" + pad if pad else "")
    return head + INSTRUCTION_A


def make_pad(target_tokens: int) -> str:
    """Generic padding of at most `target_tokens` (est_tokens, the project's 3.5 chars/token
    rule), within one word of it. Whole sentences first, then words of the next sentence, so
    the length match is tight even for short targets. Deterministic, topic independent."""
    words: list[str] = []
    i = 0
    while i < 10_000:
        for w in _PAD[i % len(_PAD)].split():
            if est_tokens(" ".join(words + [w])) > target_tokens:
                return " ".join(words)
            words.append(w)
        i += 1
    return " ".join(words)


def pad_for_arm_b(topic: str, objective: str, tolerance: float = 0.03) -> str:
    """Arm C pad sized so that prompt(C) is within `tolerance` of prompt(B) in est tokens.
    Arm B's static instruction is longer than arm A's; the pad closes that gap exactly. The
    matching of the *output* block (the rendered requirements) is done per topic by yoking,
    see `yoked_pad`."""
    target = est_tokens(build_prompt(topic, objective, "B"))
    base = est_tokens(build_prompt(topic, objective, "C"))
    pad = make_pad(max(0, target - base))
    got = est_tokens(build_prompt(topic, objective, "C", pad))
    if abs(got - target) > tolerance * target:
        raise ScopingError(f"pad cannot match prompt length within {tolerance:.0%}: "
                           f"{got} vs {target}")
    return pad


def yoked_pad(block_b: str, tolerance: float = 0.05) -> str:
    """Arm C objective block: generic text with the same est-token length (within tolerance)
    as arm B's rendered block on the same topic. Needs B to have run first on that topic."""
    target = est_tokens(block_b)
    pad = make_pad(target)
    if target and abs(est_tokens(pad) - target) > tolerance * target:
        raise ScopingError("yoked pad outside tolerance")
    return pad


# ====================================================================== parse + validate
@dataclass
class Scoped:
    implicit: list = field(default_factory=list)       # [{"requirement","kind","why_expected"}]
    subdirections: list = field(default_factory=list)  # [{"label","description","completion_criteria"}]
    drops: list = field(default_factory=list)          # [{"code","where","item"}]


def _s(v, field_name: str, where: str) -> str:
    if not isinstance(v, str):
        raise ScopingError(f"{where}.{field_name} must be a string")
    return v.strip()


def parse_scoping(text: str, arm: str) -> Scoped:
    """Strict structure check (unknown keys, wrong types reject the whole response), then item
    level rules that drop single items: empty or over-long text, duplicates, unknown kind,
    caps. Arm A and C accept only `subdirections` without criteria."""
    try:
        data = extract_json(text)
    except DirectiveError as e:
        raise ScopingError(str(e)) from None
    if not isinstance(data, dict):
        raise ScopingError("response must be a JSON object")
    unknown = sorted(set(data) - TOP_KEYS)
    if unknown:
        raise ScopingError(f"unknown keys: {', '.join(unknown)}")
    if arm != "B" and "implicit_requirements" in data:
        raise ScopingError("implicit_requirements is only allowed in arm B")
    out = Scoped()

    reqs = data.get("implicit_requirements", [])
    subs = data.get("subdirections", [])
    if not isinstance(reqs, list) or not isinstance(subs, list):
        raise ScopingError("implicit_requirements and subdirections must be lists")

    seen: set[str] = set()
    for i, r in enumerate(reqs):
        where = f"implicit_requirements[{i}]"
        if not isinstance(r, dict):
            raise ScopingError(f"{where} must be an object")
        bad = sorted(set(r) - IMPLICIT_KEYS)
        if bad:
            raise ScopingError(f"{where} unknown keys: {', '.join(bad)}")
        if "requirement" not in r:
            raise ScopingError(f"{where} missing: requirement")
        req = _s(r["requirement"], "requirement", where)
        kind = _s(r.get("kind", ""), "kind", where).lower()
        why = _s(r.get("why_expected", ""), "why_expected", where)
        key = fold(req)
        if not req:
            out.drops.append({"code": "empty", "where": where, "item": r})
        elif len(req) > MAX_TEXT or len(why) > MAX_TEXT:
            out.drops.append({"code": "too_long", "where": where, "item": r})
        elif key in seen:
            out.drops.append({"code": "duplicate", "where": where, "item": r})
        elif kind and kind not in KINDS:
            out.drops.append({"code": "unknown_kind", "where": where, "item": r})
        elif len(out.implicit) >= MAX_IMPLICIT:
            out.drops.append({"code": "over_cap", "where": where, "item": r})
        else:
            seen.add(key)
            out.implicit.append({"requirement": req, "kind": kind or "other",
                                 "why_expected": why})

    seen = set()
    for i, s in enumerate(subs):
        where = f"subdirections[{i}]"
        if not isinstance(s, dict):
            raise ScopingError(f"{where} must be an object")
        bad = sorted(set(s) - SUB_KEYS)
        if bad:
            raise ScopingError(f"{where} unknown keys: {', '.join(bad)}")
        if "label" not in s:
            raise ScopingError(f"{where} missing: label")
        if arm != "B" and "completion_criteria" in s:
            raise ScopingError(f"{where}.completion_criteria is only allowed in arm B")
        label = _s(s["label"], "label", where)
        desc = _s(s.get("description", ""), "description", where)
        crit = s.get("completion_criteria", [])
        if not isinstance(crit, list) or not all(isinstance(c, str) for c in crit):
            raise ScopingError(f"{where}.completion_criteria must be a list of strings")
        crit_clean = []
        for c in crit:
            c = c.strip()
            if c and len(c) <= MAX_TEXT and fold(c) not in {fold(x) for x in crit_clean}:
                crit_clean.append(c)
        if len(crit_clean) > MAX_CRITERIA:
            out.drops.append({"code": "criteria_over_cap", "where": where,
                              "item": crit_clean[MAX_CRITERIA:]})
            crit_clean = crit_clean[:MAX_CRITERIA]
        key = fold(label)
        if not label or len(label) > 120 or len(desc) > MAX_TEXT:
            out.drops.append({"code": "bad_label_or_description", "where": where, "item": s})
        elif key in seen:
            out.drops.append({"code": "duplicate", "where": where, "item": s})
        elif len(out.subdirections) >= MAX_SUBS:
            out.drops.append({"code": "over_cap", "where": where, "item": s})
        else:
            seen.add(key)
            out.subdirections.append({"label": label, "description": desc,
                                      "completion_criteria": crit_clean})
    return out


# ====================================================================== rendering
def render_block(sc: Scoped) -> str:
    """Arm B text appended to the objective: implicit requirements only. Completion criteria
    travel with each sub-direction (see worker_brief), not in the objective."""
    if not sc.implicit:
        return ""
    lines = ["Implicit requirements (derived from the topic, not stated in the request):"]
    for i, r in enumerate(sc.implicit, 1):
        tag = f" [{r['kind']}]" if r["kind"] != "other" else ""
        lines.append(f"{i}.{tag} {r['requirement']}")
    return "\n".join(lines)


def worker_brief(sub: dict) -> str:
    """Text a worker sees for one sub-direction. Without criteria (arms A and C) it is just
    label and description."""
    parts = [f"Sub-direction: {sub['label']}"]
    if sub.get("description"):
        parts.append(sub["description"])
    crit = sub.get("completion_criteria") or []
    if crit:
        parts.append("Done when:\n" + "\n".join(f"- {c}" for c in crit))
    return "\n".join(parts)


# ====================================================================== result + run
@dataclass
class ScopingResult:
    arm: str
    status: str                    # ok | fallback_a
    objective: str                 # text to pass to Engine.start(objective=...)
    subtopics: list                # labels to pass to Engine.start(subtopics=...)
    briefs: dict                   # label -> worker brief text
    block: str                     # appended block (B requirements, C pad, A empty)
    block_tokens: int
    prompt_sha: str
    usage: dict
    error: str = ""
    drops: list = field(default_factory=list)
    implicit: list = field(default_factory=list)
    subdirections: list = field(default_factory=list)

    def record(self) -> dict:
        """Everything needed to audit the arm, without the model's raw text."""
        return {"arm": self.arm, "status": self.status, "error": self.error,
                "block_tokens": self.block_tokens, "prompt_sha": self.prompt_sha,
                "n_implicit": len(self.implicit), "n_subdirections": len(self.subdirections),
                "n_criteria": sum(len(s["completion_criteria"]) for s in self.subdirections),
                "drops": len(self.drops), "usage": self.usage}


def _fallback(arm, objective, prompt, usage, error):
    return ScopingResult(arm=arm, status="fallback_a", objective=objective, subtopics=[],
                         briefs={}, block="", block_tokens=0,
                         prompt_sha=hashlib.sha256(prompt.encode()).hexdigest()[:16],
                         usage=usage, error=error)


def run_scoping(llm, topic: str, objective: str, arm: str, pad: str = "",
                yoke_block: str = "") -> ScopingResult:
    """One scoping call for `arm`. `llm(prompt) -> Response`.
    Arm C: pass either `pad` (static prompt-length match, from pad_for_arm_b) or `yoke_block`
    (arm B's rendered block on this topic) to size the objective-side pad."""
    objective = objective or topic
    prompt = build_prompt(topic, objective, arm, pad if arm == "C" else "")
    try:
        resp = llm(prompt)
    except Exception as e:                             # a scoping failure must not stop a run
        return _fallback(arm, objective, prompt, {}, f"{type(e).__name__}: {e}"[:300])
    usage = dict(getattr(resp, "usage", {}) or {})
    try:
        sc = parse_scoping(resp.text, arm)
        if not sc.subdirections and arm != "A":
            raise ScopingError("no valid subdirections")
        if arm == "B" and len(sc.implicit) < MIN_IMPLICIT:
            raise ScopingError(f"fewer than {MIN_IMPLICIT} valid implicit requirements")
    except ScopingError as e:
        return _fallback(arm, objective, prompt, usage, str(e))
    block = ""
    if arm == "B":
        block = render_block(sc)
    elif arm == "C" and yoke_block:
        block = yoked_pad(yoke_block)
    full = objective + ("\n\n" + block if block else "")
    briefs = {s["label"]: worker_brief(s) for s in sc.subdirections}
    return ScopingResult(arm=arm, status="ok", objective=full,
                         subtopics=[s["label"] for s in sc.subdirections], briefs=briefs,
                         block=block, block_tokens=est_tokens(block),
                         prompt_sha=hashlib.sha256(prompt.encode()).hexdigest()[:16],
                         usage=usage, drops=sc.drops, implicit=sc.implicit,
                         subdirections=sc.subdirections)


def record_to_store(store, run_id: int, res: ScopingResult) -> None:
    """Persist the audit record as a run event (no schema change)."""
    store.event(run_id, "scoping_pass", res.record())
    store.commit()


def static_llm(text: str):
    """Offline stand-in for tests and dry runs: returns a fixed response, no tokens."""
    return lambda prompt: Response(text if isinstance(text, str) else json.dumps(text))

