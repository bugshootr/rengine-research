"""Situation report: built by code, no LLM. This is the only view of the run a director gets.

Hard size cap (`director.report_max_tokens`, estimated tokens). When the report is too long the
least important blocks are shortened in a fixed order, so the same inputs always give the same
report. Web-derived text (titles, snippets) is cleaned and fenced as untrusted."""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter, defaultdict

from ..util import est_tokens
from .untrusted import clean_line, wrap


def _last_call(store, run_id: int):
    return store.one("SELECT * FROM director_calls WHERE run_id=? ORDER BY id DESC LIMIT 1",
                     (run_id,))


def build(engine, run_id: int, checkpoint: int, trigger: str) -> dict:
    st, cfg = engine.store, engine.cfg
    d = cfg.get("director", {})
    run = st.run(run_id)
    last = _last_call(st, run_id)
    wm_raw = int(last["last_raw_id"] or 0) if last else 0
    wm_q = int(last["last_query_id"] or 0) if last else 0
    rng = random.Random(f"{d.get('seed', 1)}:{run_id}:{checkpoint}")

    subs = []
    for s in st.subdirections(run_id):
        c = st.one("SELECT SUM(status!='pending') done, SUM(status='pending') pending FROM "
                   "queries WHERE run_id=? AND subdirection_id=?", (run_id, s["id"]))
        subs.append({"id": s["id"], "label": s["label"], "description": (s["description"] or "")[:160],
                     "origin": s["origin"], "queries_done": int(c["done"] or 0),
                     "queries_pending": int(c["pending"] or 0)})
    total_done = sum(x["queries_done"] for x in subs) or 1
    for x in subs:
        x["share_used"] = round(x["queries_done"] / total_done, 3)

    cov_iter = st.one("SELECT MAX(iteration) m FROM coverage WHERE run_id=?", (run_id,))["m"]
    cov = []
    if cov_iter is not None:
        prev = {(r["subdirection_id"], r["intent"]): r["n_sources"] for r in st.q(
            "SELECT subdirection_id, intent, n_sources FROM coverage WHERE run_id=? AND "
            "iteration=?", (run_id, cov_iter - 1))}
        for r in st.q("SELECT * FROM coverage WHERE run_id=? AND iteration=? ORDER BY "
                      "subdirection_id, intent", (run_id, cov_iter)):
            cov.append({"subdirection_id": r["subdirection_id"], "intent": r["intent"],
                        "n_sources": r["n_sources"], "n_independent": r["n_independent"],
                        "n_concepts": r["n_concepts"], "status": r["status"],
                        "delta_sources": r["n_sources"] - prev.get((r["subdirection_id"],
                                                                    r["intent"]), 0)})

    prov = []
    for r in st.q(
            "SELECT provider, COUNT(*) n, SUM(n_results) res, SUM(n_new) new, "
            "SUM(error IS NOT NULL AND error!='') err, SUM(blocked IS NOT NULL AND blocked!='') "
            "blk FROM queries WHERE run_id=? AND id>? AND status!='pending' GROUP BY provider "
            "ORDER BY provider", (run_id, wm_q)):
        name = r["provider"]
        pend = st.one("SELECT COUNT(*) n FROM queries WHERE run_id=? AND provider=? AND "
                      "status='pending'", (run_id, name))["n"]
        prov.append({"provider": name, "queries": r["n"], "results": int(r["res"] or 0),
                     "new": int(r["new"] or 0),
                     "new_per_query": round((r["new"] or 0) / max(1, r["n"]), 2),
                     "errors": int(r["err"] or 0), "blocked": int(r["blk"] or 0),
                     "pending": pend,
                     "cooldown_s": round(engine.cooldowns.remaining(name)),
                     "disabled": name in engine.disabled, "deferred": name in engine.deferred})

    novelty, nq = engine._novelty(run_id)

    new_rows = st.q(
        "SELECT s.id sid, s.domain, s.source_type, rr.title, rr.snippet, rr.provider, "
        "MIN(rr.id) first_raw, COUNT(*) hits, MIN(rr.rank) best_rank, "
        "COALESCE(rs.relevance_raw, 0) rel FROM raw_results rr JOIN sources s ON "
        "s.id=rr.source_id LEFT JOIN run_sources rs ON rs.run_id=rr.run_id AND "
        "rs.source_id=s.id WHERE rr.run_id=? AND s.id NOT IN (SELECT source_id FROM raw_results "
        "WHERE run_id=? AND id<=?) AND rr.id>? GROUP BY s.id ORDER BY rel DESC, hits DESC, "
        "best_rank ASC, s.id ASC", (run_id, run_id, wm_raw, wm_raw))
    n_new_sources = len(new_rows)
    top = new_rows[:15]
    rest = list(new_rows[15:])
    rng.shuffle(rest)
    sample = rest[:10]

    def item(r):
        return {"id": r["sid"], "domain": r["domain"], "type": r["source_type"],
                "provider": r["provider"], "hits": r["hits"],
                "title": clean_line(r["title"] or "", 120),
                "snippet": clean_line(r["snippet"] or "", 160)}

    known_domains = {r["domain"] for r in st.q(
        "SELECT DISTINCT s.domain FROM raw_results rr JOIN sources s ON s.id=rr.source_id "
        "WHERE rr.run_id=? AND rr.id<=?", (run_id, wm_raw))}
    new_domains = sorted({r["domain"] for r in new_rows} - known_domains)
    type_counts = Counter(r["source_type"] for r in new_rows)

    claims = [{"id": r["id"], "kind": r["kind"], "text": clean_line(r["text"], 200),
               "subdirection": r["subdirection"]} for r in st.q(
        "SELECT id, kind, text, subdirection FROM claims WHERE run_id=? AND quote_verified=1 "
        "ORDER BY id DESC LIMIT 10", (run_id,))]

    events = Counter(r["kind"] for r in st.q(
        "SELECT kind FROM events WHERE run_id=? AND id>? AND kind IN ('rate_limited',"
        "'temporary_error','blocked','provider_disabled')",
        (run_id, int(last["last_event_id"] or 0) if last else 0)))

    queries_done = st.one("SELECT COUNT(*) n FROM queries WHERE run_id=? AND status!='pending'",
                          (run_id,))["n"]
    spend = {
        "queries_executed": queries_done,
        "queries_pending": st.one("SELECT COUNT(*) n FROM queries WHERE run_id=? AND "
                                  "status='pending'", (run_id,))["n"],
        "raw_results": st.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?",
                              (run_id,))["n"],
        "documents": st.one("SELECT COUNT(*) n FROM documents d JOIN run_sources rs ON "
                            "rs.source_id=d.source_id AND rs.run_id=?", (run_id,))["n"],
        "minutes": round((engine.clock() - engine._t0) / 60, 1),
        "ceilings": {k: v for k, v in cfg["budget"].items() if v},
        "director_tokens_used": director_tokens(st, run_id),
        "director_token_budget": int(d.get("llm_token_budget", 0) or 0),
        "director_calls": st.one("SELECT COUNT(*) n FROM director_calls WHERE run_id=?",
                                 (run_id,))["n"],
    }
    prev = ""
    if last:
        dr = st.one("SELECT parsed FROM director_directives WHERE call_id=?", (last["id"],))
        if dr and dr["parsed"]:
            try:
                p = json.loads(dr["parsed"])
                prev = json.dumps({"queries": [q["text"] for q in p.get("queries", [])][:12],
                                   "new_subdirections": [x["label"] for x in
                                                         p.get("new_subdirections", [])],
                                   "continue": p.get("continue", True)}, ensure_ascii=False)[:600]
            except ValueError:
                prev = ""

    last_q = st.one("SELECT COALESCE(MAX(id),0) m FROM queries WHERE run_id=?", (run_id,))["m"]
    last_raw = st.one("SELECT COALESCE(MAX(id),0) m FROM raw_results WHERE run_id=?",
                      (run_id,))["m"]
    last_ev = st.one("SELECT COALESCE(MAX(id),0) m FROM events WHERE run_id=?", (run_id,))["m"]
    return {
        "run_id": run_id, "checkpoint": checkpoint, "trigger": trigger,
        "topic": run["topic"], "objective": run["objective"], "iteration": run["iteration"],
        "allowed_intents": list(cfg["plan"]["intents"]),
        "allowed_providers": sorted(p for p in engine.sources
                                    if p not in engine.disabled and p not in engine.deferred),
        "subdirections": subs, "coverage_iteration": cov_iter, "coverage": cov,
        "providers_since_last": prov, "novelty_recent": round(novelty, 3),
        "novelty_window_queries": nq, "new_sources_count": n_new_sources,
        "new_domains": new_domains[:30], "new_type_counts": dict(type_counts),
        "new_items_top": [item(r) for r in top], "new_items_sample": [item(r) for r in sample],
        "verified_claims": claims, "event_counts": dict(events), "spend": spend,
        "previous_directive": prev,
        "_watermarks": {"last_query_id": last_q, "last_raw_id": last_raw,
                        "last_event_id": last_ev},
    }


def director_tokens(store, run_id: int) -> int:
    r = store.one("SELECT SUM(input_tokens + output_tokens + reasoning_tokens) t FROM "
                  "director_calls WHERE run_id=?", (run_id,))
    return int(r["t"] or 0)


def render(rep: dict, max_tokens: int = 8000) -> str:
    """Deterministic text form. Order of shrinking when over the cap: sample items, top items,
    claims, coverage rows with no change, then the new-domain list."""
    rep = json.loads(json.dumps(rep))
    for _ in range(40):
        text = _render(rep)
        if est_tokens(text) <= max_tokens:
            return text
        if rep["new_items_sample"]:
            rep["new_items_sample"] = rep["new_items_sample"][:-2] if len(
                rep["new_items_sample"]) > 2 else []
        elif len(rep["new_items_top"]) > 5:
            rep["new_items_top"] = rep["new_items_top"][:-2]
        elif rep["verified_claims"]:
            rep["verified_claims"] = rep["verified_claims"][:-2]
        elif any(c["delta_sources"] == 0 for c in rep["coverage"]) and len(rep["coverage"]) > 12:
            idx = next(i for i in range(len(rep["coverage"]) - 1, -1, -1)
                       if rep["coverage"][i]["delta_sources"] == 0)
            rep["coverage"].pop(idx)
        elif rep["new_domains"]:
            rep["new_domains"] = rep["new_domains"][:-5]
        elif rep["new_items_top"]:
            rep["new_items_top"] = rep["new_items_top"][:-1]
        else:
            break
    return _render(rep)[: int(max_tokens * 3.5)]


def _render(rep: dict) -> str:
    L = [f"# Situation report, run {rep['run_id']}, checkpoint {rep['checkpoint']} "
         f"({rep['trigger']}), iteration {rep['iteration']}",
         f"Topic: {rep['topic']}", f"Objective: {rep['objective']}",
         f"Allowed intents: {', '.join(rep['allowed_intents'])}",
         f"Allowed providers: {', '.join(rep['allowed_providers'])}", "",
         "## Spend", json.dumps(rep["spend"], ensure_ascii=False), "",
         "## Subdirections (queries done / pending, share of queries used)"]
    for s in rep["subdirections"]:
        L.append(f"- {s['label']} [{s['origin']}]: {s['queries_done']} / {s['queries_pending']}, "
                 f"{s['share_used']:.0%}")
    L += ["", f"## Coverage cells (iteration {rep['coverage_iteration']}; sources, independent, "
          "concepts, status, change)"]
    names = {s["id"]: s["label"] for s in rep["subdirections"]}
    for c in rep["coverage"]:
        L.append(f"- {names.get(c['subdirection_id'], c['subdirection_id'])} / {c['intent']}: "
                 f"{c['n_sources']}, {c['n_independent']}, {c['n_concepts']}, {c['status']}, "
                 f"{c['delta_sources']:+d}")
    L += ["", "## Providers since last checkpoint"]
    for p in rep["providers_since_last"]:
        L.append(f"- {p['provider']}: {p['queries']} queries, {p['results']} results, "
                 f"{p['new']} new ({p['new_per_query']}/query), errors {p['errors']}, blocked "
                 f"{p['blocked']}, pending {p['pending']}, cooldown {p['cooldown_s']}s"
                 + (", DISABLED" if p["disabled"] else "") + (", DEFERRED" if p["deferred"] else ""))
    L += ["", f"## Novelty (recent, max over source groups): {rep['novelty_recent']} over "
          f"{rep['novelty_window_queries']} queries",
          f"Events since last checkpoint: {json.dumps(rep['event_counts'])}",
          f"New distinct sources since last checkpoint: {rep['new_sources_count']}; by type: "
          f"{json.dumps(rep['new_type_counts'])}",
          f"Domains seen for the first time: {', '.join(rep['new_domains']) or '(none)'}", ""]
    items = ["Top new items (by relevance, then hits):"]
    for it in rep["new_items_top"]:
        items.append(f"- #{it['id']} {it['domain']} [{it['type']}] {it['title']} | "
                     f"{it['snippet']}")
    items.append("Random other new items:")
    for it in rep["new_items_sample"]:
        items.append(f"- #{it['id']} {it['domain']} [{it['type']}] {it['title']} | "
                     f"{it['snippet']}")
    L.append(wrap("\n".join(items), f"run{rep['run_id']}-cp{rep['checkpoint']}-new-items"))
    if rep["verified_claims"]:
        cl = ["Verified claims (quote checked):"] + [
            f"- claim {c['id']} [{c['kind']}] {c['text']}" for c in rep["verified_claims"]]
        L += ["", wrap("\n".join(cl), f"run{rep['run_id']}-claims")]
    if rep["previous_directive"]:
        L += ["", f"## Your previous directive (summary): {rep['previous_directive']}"]
    return "\n".join(L)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
