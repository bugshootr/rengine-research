"""One checkpoint: build report, ask the director, parse, validate, apply, record.

Everything is recorded in `director_calls`, `director_directives` and `director_findings` so a
run can be replayed offline. A failing or over-budget director never stops the run: the engine
carries on programmatically."""
from __future__ import annotations

import json
import time

from ..plan import Planner
from ..util import fold, now_iso
from . import report as R
from .directors import Ctx, Director, Response
from .schema import DirectiveError, parse_directive
from .validator import DirectiveValidator

USAGE_KEYS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_tokens")


def enabled(cfg: dict) -> bool:
    return cfg.get("director", {}).get("mode", "programmatic") != "programmatic"


def slice_size(cfg: dict) -> int:
    d = cfg["director"]
    return int(d.get("agentic_batch", 5)) if d["mode"] == "agentic" else int(
        d.get("every_queries", 25))


class Checkpointer:
    def __init__(self, engine, director: Director):
        self.eng, self.director = engine, director
        self.cfg = engine.cfg
        self.d = engine.cfg["director"]

    # ---------------------------------------------------------------- budget guard
    def _over_budget(self, run_id: int) -> str:
        st = self.eng.store
        n = st.one("SELECT COUNT(*) n FROM director_calls WHERE run_id=?", (run_id,))["n"]
        if int(self.d.get("max_calls", 0) or 0) and n >= int(self.d["max_calls"]):
            return "max_calls"
        cap = int(self.d.get("llm_token_budget", 0) or 0)
        if cap and R.director_tokens(st, run_id) >= cap:
            return "llm_token_budget"
        return ""

    # ---------------------------------------------------------------- main
    def run(self, run_id: int, iteration: int, trigger: str) -> dict:
        eng, st = self.eng, self.eng.store
        why = self._over_budget(run_id)
        if why:
            st.event(run_id, "director_budget_exhausted", {"reason": why, "trigger": trigger})
            st.commit()
            return {"queries_added": 0, "skipped": why, "stop_requested": False}
        checkpoint = st.one("SELECT COUNT(*) n FROM director_calls WHERE run_id=?",
                            (run_id,))["n"] + 1
        rep = R.build(eng, run_id, checkpoint, trigger)
        marks = rep.pop("_watermarks")
        text = R.render(rep, int(self.d.get("report_max_tokens", 8000)))
        sha = R.sha(text)
        planner = Planner(self.cfg, st, run_id, st.run(run_id)["topic"],
                          {k: v for k, v in eng.sources.items() if k not in eng.disabled},
                          eng.index)
        ctx = Ctx(eng, run_id, checkpoint, trigger, rep, text, planner)
        t0 = time.time()
        status, error, resp = "ok", "", Response("{}")
        try:
            resp = self.director.decide(ctx)
        except Exception as e:                     # a director must never stop the run
            status, error = "failed", f"{type(e).__name__}: {e}"[:300]
        secs = time.time() - t0
        u = resp.usage
        cur = st.x(
            "INSERT INTO director_calls(run_id, checkpoint, kind, trigger, director, report_sha, "
            "report_tokens, prompt_blob, response_blob, input_tokens, cached_input_tokens, "
            "output_tokens, reasoning_tokens, seconds, status, error, last_query_id, "
            "last_raw_id, last_event_id, created) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (run_id, checkpoint, "interpret_direct", trigger, self.director.name, sha,
             R.est_tokens(text), st.put_blob(text.encode("utf-8"), "text/plain"),
             st.put_blob(resp.text.encode("utf-8"), "application/json"),
             *(int(u.get(k, 0)) for k in USAGE_KEYS), float(u.get("seconds", 0) or secs),
             status, error, marks["last_query_id"], marks["last_raw_id"],
             marks["last_event_id"], now_iso()))
        call_id = cur.lastrowid
        result = {"queries_added": 0, "skipped": "", "stop_requested": False,
                  "call_id": call_id, "status": status}
        if status != "ok":
            st.event(run_id, "director_failed", {"checkpoint": checkpoint, "error": error})
            st.commit()
            return result
        try:
            parsed = parse_directive(resp.text)
        except DirectiveError as e:
            st.x("INSERT INTO director_directives(call_id, run_id, parsed, valid, errors, "
                 "accepted, dropped, n_enqueued, created) VALUES(?,?,?,?,?,?,?,?,?)",
                 (call_id, run_id, None, 0, json.dumps([str(e)]), "{}", "[]", 0, now_iso()))
            st.event(run_id, "director_rejected", {"checkpoint": checkpoint, "error": str(e)})
            st.commit()
            result["status"] = "rejected"
            return result
        unavailable = eng.disabled | eng.deferred
        val = DirectiveValidator(self.cfg, st, run_id, eng.sources, unavailable).validate(parsed)
        n = self.apply(run_id, iteration, planner, val, call_id)
        st.x("INSERT INTO director_directives(call_id, run_id, parsed, valid, errors, accepted, "
             "dropped, n_enqueued, created) VALUES(?,?,?,?,?,?,?,?,?)",
             (call_id, run_id, json.dumps(parsed, ensure_ascii=False), 1, "[]",
              json.dumps(val.summary(), ensure_ascii=False),
              json.dumps(val.drops, ensure_ascii=False), n, now_iso()))
        for kind, items in (("finding", val.findings), ("gap", val.gaps),
                            ("unexpected", val.unexpected), ("contradiction", val.contradictions),
                            ("deep_dive_request", val.deep_dives)):
            for it in items:
                st.x("INSERT INTO director_findings(call_id, run_id, kind, text, detail) "
                     "VALUES(?,?,?,?,?)", (call_id, run_id, kind,
                                           it.get("text") or it.get("direction") or
                                           it.get("note") or it.get("question") or
                                           it.get("subdirection") or "",
                                           json.dumps(it, ensure_ascii=False)))
        result["queries_added"] = n
        result["stop_requested"] = (not val.cont)
        st.event(run_id, "director_checkpoint", {
            "checkpoint": checkpoint, "trigger": trigger, "director": self.director.name,
            "queries_added": n, **val.summary(), "continue": val.cont,
            "stop_reason": val.stop_reason})
        st.commit()
        return result

    # ---------------------------------------------------------------- apply
    def apply(self, run_id: int, iteration: int, planner: Planner, val, call_id: int) -> int:
        st = self.eng.store
        for ns in val.new_subdirections:
            st.add_subdirection(run_id, ns["label"], ns["description"], "director")
        ids = {fold(s["label"]): s["id"] for s in st.subdirections(run_id)}
        n = 0
        for q in val.queries:
            sub_id = ids.get(fold(q["subdirection"])) if q["subdirection"] else None
            added = planner.add(q["text"], q["intent"], sub_id, "director", iteration,
                                q["priority"], providers=[q["provider"]])
            n += added
            if not added:
                val.drop("too_similar_to_existing", "queries", q)
        self._tilt_priorities(run_id, ids, val.budget_shares)
        return n

    def _tilt_priorities(self, run_id: int, ids: dict, shares: dict) -> None:
        """Budget shares only reorder the pending queue: sub-directions with a larger share get
        a smaller priority number (served earlier), by at most 3 steps. Nothing else changes."""
        if not shares:
            return
        st = self.eng.store
        n_subs = len(st.subdirections(run_id)) or 1
        for label, share in shares.items():
            sid = ids.get(fold(label))
            if sid is None:
                continue
            delta = max(-3, min(3, round((share * n_subs - 1.0) * 2)))
            if delta == 0:
                continue
            st.x("UPDATE queries SET priority=MIN(9, MAX(1, priority - ?)) WHERE run_id=? AND "
                 "subdirection_id=? AND status='pending' AND purpose!='reddit_phase'",
                 (delta, run_id, sid))
