"""Value-level validation of a parsed directive. Code, not prompt: the director cannot change
what this module enforces.

Enforced here:
- providers must be in the run's enabled source set and not disabled or deferred this run;
- query text length, control characters, URLs, blocked terms, exact duplicates;
- per-directive caps (queries, new subdirections, deep-dives);
- subdirection labels and intents must exist (or be created by the same directive);
- evidence ids must exist in this run;
- budget shares are clamped, unknown labels dropped, then normalised.
The keep-all invariant needs no rule: the schema has no field that could remove or demote a
source (see schema.py), and `apply` only touches queue priorities and queue contents."""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..util import fold

URL_RE = re.compile(r"https?://|www\.", re.I)
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


@dataclass
class Validated:
    queries: list = field(default_factory=list)
    new_subdirections: list = field(default_factory=list)
    deep_dives: list = field(default_factory=list)
    findings: list = field(default_factory=list)
    gaps: list = field(default_factory=list)
    unexpected: list = field(default_factory=list)
    contradictions: list = field(default_factory=list)
    budget_shares: dict = field(default_factory=dict)
    cont: bool = True
    stop_reason: str = ""
    drops: list = field(default_factory=list)       # [{"code", "where", "item"}]

    def drop(self, code: str, where: str, item) -> None:
        self.drops.append({"code": code, "where": where, "item": item})

    def summary(self) -> dict:
        codes: dict[str, int] = {}
        for d in self.drops:
            codes[d["code"]] = codes.get(d["code"], 0) + 1
        return {"queries": len(self.queries), "new_subdirections": len(self.new_subdirections),
                "deep_dives": len(self.deep_dives), "dropped": codes}


class DirectiveValidator:
    def __init__(self, cfg: dict, store, run_id: int, sources: dict, unavailable=()):
        self.cfg, self.store, self.run_id = cfg, store, run_id
        self.d = cfg.get("director", {})
        self.sources = sources
        self.unavailable = set(unavailable)
        self.intents = set(cfg["plan"]["intents"])
        self.blocked_terms = [fold(t) for t in self.d.get("blocked_terms", []) if t]
        self.max_q = int(self.d.get("max_queries_per_directive", 40))
        self.max_new_sub = int(self.d.get("max_new_subdirections", 3))
        self.max_dd = int(self.d.get("max_deep_dives_per_checkpoint", 2))
        self.max_text = int(self.d.get("max_query_chars", 200))

    # ------------------------------------------------------------------ helpers
    def _blocked(self, text: str) -> str:
        f = fold(text)
        for t in self.blocked_terms:
            if t in f:
                return t
        return ""

    def _evidence_ok(self, ids: list[int], table: str) -> list[int]:
        if not ids:
            return []
        marks = ",".join("?" * len(ids))
        if table == "source":
            rows = self.store.q(f"SELECT source_id AS i FROM run_sources WHERE run_id=? AND "
                                f"source_id IN ({marks})", (self.run_id, *ids))
        else:
            rows = self.store.q(f"SELECT id AS i FROM claims WHERE run_id=? AND id IN ({marks})",
                                (self.run_id, *ids))
        ok = {r["i"] for r in rows}
        return [i for i in ids if i in ok]

    # ------------------------------------------------------------------ main
    def validate(self, directive: dict) -> Validated:
        v = Validated(cont=directive.get("continue", True),
                      stop_reason=(directive.get("stop_reason") or "")[:300])
        labels = {fold(s["label"]): s["label"] for s in self.store.subdirections(self.run_id)}

        for i, ns in enumerate(directive.get("new_subdirections", [])):
            label = " ".join(ns["label"].split())
            if not label or len(label) > 80 or CTRL_RE.search(label):
                v.drop("bad_label", f"new_subdirections[{i}]", ns)
            elif fold(label) in labels:
                v.drop("duplicate_subdirection", f"new_subdirections[{i}]", ns)
            elif len(v.new_subdirections) >= self.max_new_sub:
                v.drop("too_many_subdirections", f"new_subdirections[{i}]", ns)
            else:
                v.new_subdirections.append({"label": label,
                                            "description": " ".join(
                                                ns.get("description", "").split())[:300]})
                labels[fold(label)] = label

        seen_q: set[tuple[str, str]] = set()
        existing = {(r["provider"], " ".join(r["text"].split()).lower()) for r in self.store.q(
            "SELECT provider, text FROM queries WHERE run_id=?", (self.run_id,))}
        for i, q in enumerate(directive.get("queries", [])):
            where = f"queries[{i}]"
            text = " ".join(q["text"].split())
            prov = q["provider"].strip()
            if len(v.queries) >= self.max_q:
                v.drop("too_many_queries", where, q)
                continue
            if prov not in self.sources:
                v.drop("provider_not_enabled", where, q)
                continue
            if prov in self.unavailable:
                v.drop("provider_unavailable", where, q)
                continue
            if not text:
                v.drop("empty_query", where, q)
                continue
            if len(text) > self.max_text:
                v.drop("query_too_long", where, q)
                continue
            if CTRL_RE.search(q["text"]):
                v.drop("control_characters", where, q)
                continue
            if URL_RE.search(text):
                v.drop("query_has_url", where, q)
                continue
            term = self._blocked(text)
            if term:
                v.drop("blocked_term", where, {**q, "term": term})
                continue
            key = (prov, text.lower())
            if key in existing or key in seen_q:
                v.drop("duplicate_query", where, q)
                continue
            intent = q.get("intent") or "overview"
            if intent not in self.intents:
                v.drop("unknown_intent", where, q)
                continue
            sub = q.get("subdirection", "")
            if sub and fold(sub) not in labels:
                v.drop("unknown_subdirection", where, q)
                continue
            prio = q.get("priority", 2)
            clamped = min(9, max(1, int(round(prio))))
            if clamped != prio:
                v.drop("priority_clamped", where, {"given": prio, "used": clamped})
            seen_q.add(key)
            v.queries.append({"text": text, "provider": prov, "intent": intent,
                              "subdirection": labels.get(fold(sub), "") if sub else "",
                              "priority": clamped, "reason": (q.get("reason") or "")[:200]})

        for i, dd in enumerate(directive.get("deep_dives", [])):
            ids = self._evidence_ok(dd["source_ids"], "source")
            if len(v.deep_dives) >= self.max_dd:
                v.drop("too_many_deep_dives", f"deep_dives[{i}]", dd)
            elif not ids:
                v.drop("unknown_evidence_id", f"deep_dives[{i}]", dd)
            elif len(dd["question"]) > 400 or self._blocked(dd["question"]):
                v.drop("bad_question", f"deep_dives[{i}]", dd)
            else:
                v.deep_dives.append({"question": " ".join(dd["question"].split()),
                                     "source_ids": ids[:8]})

        for key, table, idkey in (("findings", "source", "evidence_ids"),
                                  ("unexpected", "source", "seed_ids"),
                                  ("contradictions", "claim", "claim_ids")):
            for i, it in enumerate(directive.get(key, [])):
                it = dict(it)
                if idkey in it:
                    ok = self._evidence_ok(it[idkey], table)
                    if len(ok) != len(it[idkey]):
                        v.drop("unknown_evidence_id", f"{key}[{i}]",
                               {"given": it[idkey], "kept": ok})
                    it[idkey] = ok
                for f in ("text", "direction", "note", "why"):
                    if f in it:
                        it[f] = " ".join(it[f].split())[:500]
                getattr(v, key).append(it)
        for i, g in enumerate(directive.get("gaps", [])):
            if fold(g["subdirection"]) not in labels:
                v.drop("unknown_subdirection", f"gaps[{i}]", g)
            elif g.get("intent") and g["intent"] not in self.intents:
                v.drop("unknown_intent", f"gaps[{i}]", g)
            else:
                v.gaps.append(g)

        shares = {}
        for label, val in directive.get("budget_shares", {}).items():
            if fold(label) not in labels:
                v.drop("unknown_subdirection", "budget_shares", {label: val})
            elif val < 0:
                v.drop("negative_share", "budget_shares", {label: val})
            else:
                shares[labels[fold(label)]] = float(val)
        total = sum(shares.values())
        if total > 0:
            v.budget_shares = {k: x / total for k, x in shares.items()}
        return v
