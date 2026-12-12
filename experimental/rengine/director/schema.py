"""Directive: the only thing a director may return. Strict JSON, unknown keys rejected.

    {"findings": [{"text", "evidence_ids"}], "gaps": [{"subdirection", "intent", "why"}],
     "unexpected": [{"direction", "why", "seed_ids"}],
     "contradictions": [{"claim_ids", "note"}],
     "budget_shares": {"<subdirection label>": 0.0},
     "queries": [{"text", "provider", "subdirection", "intent", "priority", "reason"}],
     "new_subdirections": [{"label", "description"}],
     "deep_dives": [{"question", "source_ids"}],
     "continue": true, "stop_reason": ""}

There is deliberately no field that deletes, hides or demotes a stored source, enables a
provider, or changes a ceiling, delay, robots or filter setting."""
from __future__ import annotations

import json
import re

TOP_KEYS = {"findings", "gaps", "unexpected", "contradictions", "budget_shares", "queries",
            "new_subdirections", "deep_dives", "continue", "stop_reason"}

ITEM_KEYS = {
    "findings": {"text", "evidence_ids"},
    "gaps": {"subdirection", "intent", "why"},
    "unexpected": {"direction", "why", "seed_ids"},
    "contradictions": {"claim_ids", "note"},
    "queries": {"text", "provider", "subdirection", "intent", "priority", "reason"},
    "new_subdirections": {"label", "description"},
    "deep_dives": {"question", "source_ids"},
}
REQUIRED = {
    "findings": {"text"}, "gaps": {"subdirection"}, "unexpected": {"direction"},
    "contradictions": {"claim_ids"}, "queries": {"text", "provider"},
    "new_subdirections": {"label"}, "deep_dives": {"question", "source_ids"},
}
STR_FIELDS = {"text", "subdirection", "intent", "why", "direction", "note", "provider",
              "reason", "label", "description", "question"}
ID_LIST_FIELDS = {"evidence_ids", "seed_ids", "claim_ids", "source_ids"}


class DirectiveError(Exception):
    pass


def extract_json(text: str):
    """The model may wrap the JSON in a fenced block or add a sentence; take the fenced block
    if there is one, else the outermost braces."""
    t = (text or "").strip()
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", t, re.S)
    if m:
        t = m.group(1)
    elif not t.startswith("{"):
        a, b = t.find("{"), t.rfind("}")
        if a < 0 or b <= a:
            raise DirectiveError("no JSON object found")
        t = t[a:b + 1]
    try:
        return json.loads(t)
    except json.JSONDecodeError as e:
        raise DirectiveError(f"invalid JSON: {e.msg}") from None


def parse_directive(text: str) -> dict:
    """Structure and type check. Any unknown key, wrong type or missing required field rejects
    the whole directive (DirectiveError). Value-level rules (providers, caps, duplicates,
    blocked terms) are applied afterwards by the validator and only drop single items."""
    data = extract_json(text)
    if not isinstance(data, dict):
        raise DirectiveError("directive must be a JSON object")
    unknown = sorted(set(data) - TOP_KEYS)
    if unknown:
        raise DirectiveError(f"unknown keys: {', '.join(unknown)}")
    out: dict = {}
    for key in ("findings", "gaps", "unexpected", "contradictions", "queries",
                "new_subdirections", "deep_dives"):
        items = data.get(key, [])
        if not isinstance(items, list):
            raise DirectiveError(f"{key} must be a list")
        clean = []
        for i, it in enumerate(items):
            if not isinstance(it, dict):
                raise DirectiveError(f"{key}[{i}] must be an object")
            bad = sorted(set(it) - ITEM_KEYS[key])
            if bad:
                raise DirectiveError(f"{key}[{i}] unknown keys: {', '.join(bad)}")
            miss = sorted(REQUIRED[key] - set(it))
            if miss:
                raise DirectiveError(f"{key}[{i}] missing: {', '.join(miss)}")
            for f, v in it.items():
                if f in STR_FIELDS and not isinstance(v, str):
                    raise DirectiveError(f"{key}[{i}].{f} must be a string")
                if f in ID_LIST_FIELDS and not (isinstance(v, list) and all(
                        isinstance(x, int) and not isinstance(x, bool) for x in v)):
                    raise DirectiveError(f"{key}[{i}].{f} must be a list of integers")
                if f == "priority" and (isinstance(v, bool) or not isinstance(v, (int, float))):
                    raise DirectiveError(f"{key}[{i}].priority must be a number")
            clean.append(dict(it))
        out[key] = clean
    shares = data.get("budget_shares", {})
    if not isinstance(shares, dict) or not all(
            isinstance(k, str) and isinstance(v, (int, float)) and not isinstance(v, bool)
            for k, v in shares.items()):
        raise DirectiveError("budget_shares must map labels to numbers")
    out["budget_shares"] = dict(shares)
    cont = data.get("continue", True)
    if not isinstance(cont, bool):
        raise DirectiveError("continue must be a boolean")
    out["continue"] = cont
    sr = data.get("stop_reason", "")
    if not isinstance(sr, str):
        raise DirectiveError("stop_reason must be a string")
    out["stop_reason"] = sr
    return out
