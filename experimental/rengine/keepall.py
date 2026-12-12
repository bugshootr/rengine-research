"""EXPERIMENTAL: pastreaza fiecare sursa care trece de filtre si de screeningul LLM.

Scorul euristic si rerankerul stabilesc DOAR ordinea de evaluare. Bugetul de review limiteaza
cate surse sunt evaluate intr-o rulare, nu cate sunt retinute; restul raman "in asteptare"
si sunt preluate de rularile urmatoare. Ordinea nu depinde de evaluarea LLM de review, deci nu
se schimba dupa o runda de evaluare."""
from __future__ import annotations

import collections
import json

from .embed import sim_matrix
from .score import axes_and_total, final_score
from .screen import calibrate
from .util import registrable

ORDERS = ("heuristic", "fusion", "balanced")
DEFAULTS = {"mode": "keep_screened", "order": "fusion", "review_budget": 100}


def settings(cfg: dict) -> dict:
    return {**DEFAULTS, **(cfg.get("select") or {})}


def enabled(cfg: dict) -> bool:
    return settings(cfg)["mode"] == "keep_screened"


def parse_budget(value) -> int:
    """'all'/'unlimited'/0 -> 0 (fara limita); altfel un numar pozitiv."""
    s = str(value).strip().lower()
    if s in ("all", "unlimited", "0"):
        return 0
    n = int(s)
    if n < 0:
        raise ValueError("bugetul de review nu poate fi negativ")
    return n


def origin_of(url: str, source_type: str) -> str:
    d = registrable((url.split("/") + ["", "", ""])[2])
    if d == "reddit.com":
        return "reddit"
    if d in ("youtube.com", "youtu.be"):
        return "youtube"
    if d == "github.com":
        return "github"
    if source_type == "academic":
        return "academic"
    if source_type in ("forum", "qa"):
        return "other forums"
    return "web"


def order_rows(cfg: dict, rows: list[dict]) -> list[dict]:
    """rows: source_id, url, source_type, criteria (JSON), total, rerank. Intoarce aceleasi
    randuri, toate, in ordinea de procesare."""
    mode = settings(cfg)["order"]
    if mode not in ORDERS:
        raise ValueError(f"ordine necunoscuta: {mode} (alege din {', '.join(ORDERS)})")
    scfg = cfg.get("score", {})

    def heur_key(r):
        h = json.loads(r["criteria"]).get("heuristic")
        if not h:
            return (-(r["total"] or 0.0), 0.0, r["source_id"])
        ax = axes_and_total(h, r["source_type"], cfg)
        total = final_score(ax["total"], ax.get("relevance") or 0.0, scfg)[0]
        return (-total, -ax["total"], r["source_id"])

    by_heur = sorted(rows, key=heur_key)
    if mode == "heuristic":
        return by_heur
    hr = {r["source_id"]: i for i, r in enumerate(by_heur)}
    scored = sorted((r for r in rows if r["rerank"] is not None),
                    key=lambda r: (-r["rerank"], r["source_id"]))
    rr = {r["source_id"]: i for i, r in enumerate(scored)}
    fused = sorted(by_heur, key=lambda r: -(1 / (60 + hr[r["source_id"]]) +
                                            1 / (60 + rr.get(r["source_id"], hr[r["source_id"]]))))
    if mode == "fusion":
        return fused
    # balanced: origini intercalate proportional cu marimea lor; nicio cota, nimic exclus
    size = collections.Counter(origin_of(r["url"], r["source_type"]) for r in fused)
    pos, key = collections.Counter(), {}
    for r in fused:
        o = origin_of(r["url"], r["source_type"])
        pos[o] += 1
        key[r["source_id"]] = pos[o] / size[o]
    return sorted(fused, key=lambda r: key[r["source_id"]])


def select_all(cfg: dict, store, run_id: int, index) -> dict:
    rows = store.q(
        "SELECT a.source_id, a.total, a.criteria, a.source_type, s.url, s.domain, d.text, "
        "rs.rerank FROM assessments a JOIN sources s ON s.id=a.source_id "
        "JOIN documents d ON d.source_id=a.source_id "
        "JOIN run_sources rs ON rs.run_id=a.run_id AND rs.source_id=a.source_id "
        "WHERE a.run_id=? AND a.method='combined'", (run_id,))
    rows = [dict(r) for r in rows if not store.is_rejected(run_id, r["source_id"])]
    store.x("DELETE FROM selection WHERE run_id=?", (run_id,))
    if not rows:
        store.commit()
        return {"selected": 0, "candidates": 0}
    rows = order_rows(cfg, rows)
    ids = [r["source_id"] for r in rows]
    vecs = index.get([(r["source_id"], "text", f"{(r['text'] or '')[:3000]}") for r in rows])
    M = sim_matrix([vecs[i] for i in ids])
    maxsim = [0.0] * len(rows)
    for rank, r in enumerate(rows, 1):
        i = rank - 1
        store.x("INSERT INTO selection(run_id, source_id, rank, final_total, unique_score, "
                "domain_penalty, below_threshold) VALUES(?,?,?,?,?,0,0)",
                (run_id, ids[i], rank, round(r["total"] or 0.0, 2),
                 round(1.0 - calibrate(maxsim[i], 0.5, 0.95), 3)))
        for j in range(rank, len(rows)):
            if M[i][j] > maxsim[j]:
                maxsim[j] = M[i][j]
    store.commit()
    return {"selected": len(rows), "candidates": len(rows),
            "domains": len({registrable(r["domain"] or "") for r in rows})}


# ------------------------------------------------------------------------------------- stari
def _ids(store, sql: str, run_id: int) -> set[int]:
    return {r["source_id"] for r in store.q(sql, (run_id,))}


def reviewed_ids(store, run_id: int) -> set[int]:
    return _ids(store, "SELECT source_id FROM assessments WHERE run_id=? AND method='llm'", run_id)


def screened_ids(store, run_id: int) -> set[int]:
    return _ids(store, "SELECT source_id FROM screening WHERE run_id=? AND stage='llm'", run_id)


def pending_ids(store, run_id: int, budget: int = 0) -> list[int]:
    """Retinute, neevaluate, in ordinea de procesare. Daca cercetarea a avut screening LLM,
    sursele fara verdict asteapta intai screeningul."""
    done, screened = reviewed_ids(store, run_id), screened_ids(store, run_id)
    out = [r["source_id"] for r in store.q(
        "SELECT source_id FROM selection WHERE run_id=? ORDER BY rank", (run_id,))
        if r["source_id"] not in done and (not screened or r["source_id"] in screened)]
    return out[:budget] if budget else out


def source_states(store, run_id: int) -> list[dict]:
    """Fiecare sursa a cercetarii, cu exact o stare:
    reviewed | pending_review | pending_screen | rejected | not_fetched."""
    done, screened = reviewed_ids(store, run_id), screened_ids(store, run_id)
    rank = {r["source_id"]: r["rank"] for r in store.q(
        "SELECT source_id, rank FROM selection WHERE run_id=?", (run_id,))}
    rejected = {}
    for r in store.q("SELECT source_id, stage, reason FROM screening WHERE run_id=? AND "
                     "decision='reject' AND (override IS NULL OR override!='keep')", (run_id,)):
        rejected.setdefault(r["source_id"], f"{r['stage']}: {r['reason']}")
    out = []
    for r in store.q("SELECT s.id, s.url, s.title, s.source_type FROM run_sources rs "
                     "JOIN sources s ON s.id=rs.source_id WHERE rs.run_id=?", (run_id,)):
        sid = r["id"]
        if sid in rejected:
            state = "rejected"
        elif sid not in rank:
            state = "not_fetched"
        elif sid in done:
            state = "reviewed"
        elif screened and sid not in screened:
            state = "pending_screen"
        else:
            state = "pending_review"
        out.append({"source_id": sid, "state": state, "rank": rank.get(sid, ""),
                    "origin": origin_of(r["url"], r["source_type"]), "url": r["url"],
                    "title": r["title"] or "", "reason": rejected.get(sid, "")})
    return sorted(out, key=lambda x: (x["rank"] == "", x["rank"] or 0, x["source_id"]))


def state_counts(store, run_id: int) -> dict:
    c = collections.Counter(s["state"] for s in source_states(store, run_id))
    return {k: c.get(k, 0) for k in
            ("reviewed", "pending_review", "pending_screen", "rejected", "not_fetched")}
