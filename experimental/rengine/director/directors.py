"""Directors. A director turns a situation report into a directive (JSON text). Everything it
returns goes through the same parser and validator, whichever kind it is.

- ScriptedDirector: fixed, caller-supplied directives (tests, controls).
- ExpansionDirector: control C3 in the benchmark plan. Deterministic breadth-first walk through
  the planner's unused query templates (more queries, no judgment).
- RandomDirector: control C2. Seeded random choice among the same candidates, random budget
  shares (is the LLM's judgment doing anything).
- ReplayDirector: serves responses stored by an earlier run, by checkpoint number.
- LLM director: phase 1, not implemented here (see research/hybrid-architecture/02)."""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field

from ..plan import subdirection_query_text
from ..util import fold


@dataclass
class Ctx:
    engine: object
    run_id: int
    checkpoint: int
    trigger: str
    report: dict
    report_text: str
    planner: object = None


@dataclass
class Response:
    text: str
    usage: dict = field(default_factory=lambda: {
        "calls": 0, "input_tokens": 0, "cached_input_tokens": 0, "output_tokens": 0,
        "reasoning_tokens": 0, "seconds": 0.0})


class Director:
    name = "base"

    def decide(self, ctx: Ctx) -> Response:        # pragma: no cover
        raise NotImplementedError


class ScriptedDirector(Director):
    """`script`: a list of directive dicts (one per checkpoint; the last one repeats unless
    `repeat_last` is False, then the directive is empty) or a callable ctx -> dict."""
    name = "scripted"

    def __init__(self, script, repeat_last: bool = False):
        self.script, self.repeat_last = script, repeat_last

    def decide(self, ctx: Ctx) -> Response:
        if callable(self.script):
            d = self.script(ctx)
        else:
            i = ctx.checkpoint - 1
            if i < len(self.script):
                d = self.script[i]
            elif self.repeat_last and self.script:
                d = self.script[-1]
            else:
                d = {}
        return Response(d if isinstance(d, str) else json.dumps(d, ensure_ascii=False))


def _candidates(ctx: Ctx):
    """(template_index, sub_id, intent_index, label, intent, provider, text) for every unused
    template cell, in a fixed order. Provider routing comes from the planner, so it can never
    name a source the run does not have."""
    pl, st = ctx.planner, ctx.engine.store
    used = {(r["provider"], fold(r["text"])) for r in st.q(
        "SELECT provider, text FROM queries WHERE run_id=?", (ctx.run_id,))}
    out = []
    intents = list(ctx.engine.cfg["plan"]["intents"])
    for sub in st.subdirections(ctx.run_id):
        s = subdirection_query_text(pl.topic, sub["label"])
        for ii, intent in enumerate(intents):
            for ti, tpl in enumerate(pl.templates.get(intent, [])):
                text = tpl.format(s=s)
                for prov in pl.providers_for(intent):
                    if prov in ctx.engine.disabled or prov in ctx.engine.deferred:
                        continue
                    if (prov, fold(pl._provider_query(prov, text, intent))) in used:
                        continue
                    out.append((ti, sub["id"], ii, sub["label"], intent, prov, text))
    return out


def _to_directive(picks, shares=None) -> dict:
    return {"queries": [{"text": t, "provider": p, "subdirection": lab, "intent": it,
                         "priority": 2, "reason": "control director"}
                        for (_, _, _, lab, it, p, t) in picks],
            "budget_shares": shares or {}, "continue": True}


class ExpansionDirector(Director):
    name = "expansion"

    def __init__(self, k: int | None = None):
        self.k = k

    def decide(self, ctx: Ctx) -> Response:
        k = self.k or int(ctx.engine.cfg["director"].get("control_queries", 10))
        picks = sorted(_candidates(ctx), key=lambda c: (c[0], c[1], c[2], c[5]))
        # one query per (sub, intent) cell first, so the walk is breadth-first
        seen, ordered = set(), []
        for c in picks:
            key = (c[1], c[4], c[5])
            if key not in seen:
                seen.add(key)
                ordered.append(c)
        return Response(json.dumps(_to_directive(ordered[:k]), ensure_ascii=False))


class RandomDirector(Director):
    name = "random"

    def __init__(self, seed: int | None = None, k: int | None = None):
        self.seed, self.k = seed, k

    def decide(self, ctx: Ctx) -> Response:
        cfg = ctx.engine.cfg["director"]
        rng = random.Random(f"{self.seed if self.seed is not None else cfg.get('seed', 1)}:"
                            f"{ctx.run_id}:{ctx.checkpoint}")
        k = self.k or int(cfg.get("control_queries", 10))
        cands = _candidates(ctx)
        picks = rng.sample(cands, min(k, len(cands))) if cands else []
        labels = [s["label"] for s in ctx.report["subdirections"]]
        w = {lab: rng.random() + 0.05 for lab in labels}
        tot = sum(w.values()) or 1.0
        return Response(json.dumps(_to_directive(picks, {k_: v / tot for k_, v in w.items()}),
                                   ensure_ascii=False))


class ReplayMismatch(Exception):
    pass


class ReplayDirector(Director):
    """Serves the stored responses of `source_run` in order of checkpoint number. With
    `strict`, the report hash must match too (use it to prove a run is reproducible)."""
    name = "replay"

    def __init__(self, store, source_run: int, strict: bool = False):
        self.strict = strict
        self.rows = {r["checkpoint"]: r for r in store.q(
            "SELECT checkpoint, report_sha, response_blob FROM director_calls WHERE run_id=? "
            "AND status='ok' ORDER BY checkpoint", (source_run,))}
        self.store = store

    def decide(self, ctx: Ctx) -> Response:
        row = self.rows.get(ctx.checkpoint)
        if row is None:
            return Response("{}")
        if self.strict:
            from .report import sha
            if sha(ctx.report_text) != row["report_sha"]:
                raise ReplayMismatch(f"report hash differs at checkpoint {ctx.checkpoint}")
        blob = self.store.get_blob(row["response_blob"]) if row["response_blob"] else b"{}"
        return Response((blob or b"{}").decode("utf-8"))


def build_director(cfg: dict, store=None):
    d = cfg.get("director", {})
    kind = d.get("kind", "scripted")
    if kind == "expansion":
        return ExpansionDirector()
    if kind == "random":
        return RandomDirector()
    if kind == "replay":
        if store is None or not d.get("replay_run"):
            raise SystemExit("director.kind = replay needs director.replay_run")
        return ReplayDirector(store, int(d["replay_run"]), bool(d.get("replay_strict", False)))
    if kind == "scripted":
        return ScriptedDirector([])
    if kind == "llm":
        raise SystemExit("director.kind = llm is phase 1 and is not implemented in phase 0")
    raise SystemExit(f"director.kind unknown: {kind}")
