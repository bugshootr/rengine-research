"""Compara doua rulari (baza vs optimizari API) pe aceleasi query-uri: consum, viteza si ce s-a
pierdut sau castigat la descoperire. Citeste doar bazele SQLite; nu cheama nicio retea.

    python bench/api_compare.py BAZA.db EFICIENT.db [--run-a N] [--run-b N] [--json out.json]

Cheile sursa sunt canonizate (arXiv/DOI) pe ambele parti, deci diferenta de forma a URL-ului
nu conteaza. Un 'regres' = surse academice ale bazei care lipsesc din varianta eficienta."""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rengine.util import canonical_arxiv  # noqa: E402

ACADEMIC = ("openalex", "arxiv", "semanticscholar", "crossref")


def load(path: str, run: int | None) -> dict:
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    run = run or db.execute("SELECT MAX(id) FROM runs").fetchone()[0]
    r = db.execute("SELECT * FROM runs WHERE id=?", (run,)).fetchone()
    q = {"live": {}, "cached": {}, "skipped_redundant": {}, "pending": {}, "failed": {}}
    for row in db.execute("SELECT provider, status, cached, COUNT(*) n FROM queries WHERE run_id=? "
                          "GROUP BY provider, status, cached", (run,)):
        kind = ("skipped_redundant" if row["status"] == "skipped_redundant" else
                "pending" if row["status"] == "pending" else
                "failed" if row["status"] in ("failed", "blocked") else
                "cached" if row["cached"] else "live")
        q[kind][row["provider"]] = q[kind].get(row["provider"], 0) + row["n"]
    src, by_provider = set(), {}
    for row in db.execute("SELECT s.norm_url, rr.provider, s.source_type FROM raw_results rr "
                          "JOIN sources s ON s.id=rr.source_id WHERE rr.run_id=?", (run,)):
        key = canonical_arxiv(row["norm_url"])
        src.add(key)
        by_provider.setdefault(row["provider"], set()).add(key)
    academic = {k for p in ACADEMIC for k in by_provider.get(p, set())}
    retained = {canonical_arxiv(row[0]) for row in db.execute(
        "SELECT s.norm_url FROM selection sel JOIN sources s ON s.id=sel.source_id "
        "WHERE sel.run_id=? AND sel.below_threshold=0", (run,))}
    return {"path": path, "run": run, "topic": r["topic"], "elapsed_s": r["elapsed"] or 0.0,
            "queries": q, "sources": src, "academic": academic, "retained": retained,
            "by_provider": by_provider}


def summarize(a: dict, b: dict) -> dict:
    def reqs(x, kind="live"):
        return sum(v for p, v in x["queries"][kind].items() if p in ACADEMIC)

    out = {"topic_a": a["topic"], "topic_b": b["topic"]}
    for tag, x in (("baza", a), ("eficient", b)):
        mins = max(x["elapsed_s"] / 60, 1e-9)
        out[tag] = {
            "elapsed_min": round(x["elapsed_s"] / 60, 1),
            "academic_requests_live": reqs(x), "academic_served_from_cache": reqs(x, "cached"),
            "academic_skipped_redundant": reqs(x, "skipped_redundant"),
            "academic_pending_or_deferred": reqs(x, "pending"),
            "sources_total": len(x["sources"]), "sources_academic": len(x["academic"]),
            "sources_retained": len(x["retained"]),
            "sources_per_min": round(len(x["sources"]) / mins, 1) if x["elapsed_s"] else None,
            "academic_sources_per_live_request": round(len(x["academic"]) / max(1, reqs(x)), 2),
            "unique_sources_by_provider": {p: len(v) for p, v in sorted(x["by_provider"].items())}}
    lost, gained = a["academic"] - b["academic"], b["academic"] - a["academic"]
    out["discovery"] = {
        "academic_recall_of_baseline": round(1 - len(lost) / max(1, len(a["academic"])), 3),
        "academic_lost": len(lost), "academic_gained": len(gained),
        "retained_recall_of_baseline": round(len(a["retained"] & b["retained"]) /
                                             max(1, len(a["retained"])), 3),
        "retained_lost": len(a["retained"] - b["retained"]),
        "retained_gained": len(b["retained"] - a["retained"]),
        "lost_examples": sorted(lost)[:10]}
    return out


def render(s: dict) -> str:
    a, b, d = s["baza"], s["eficient"], s["discovery"]
    rows = ["elapsed_min", "academic_requests_live", "academic_served_from_cache",
            "academic_skipped_redundant", "academic_pending_or_deferred", "sources_total",
            "sources_academic", "sources_retained", "sources_per_min",
            "academic_sources_per_live_request"]
    lines = [f"# API efficiency: baza vs eficient\n", "| metrica | baza | eficient |", "|---|---|---|"]
    lines += [f"| {k} | {a[k]} | {b[k]} |" for k in rows]
    lines += ["", "## Descoperire (surse canonizate)",
              f"- recall academic fata de baza: {d['academic_recall_of_baseline']:.1%} "
              f"(pierdute {d['academic_lost']}, castigate {d['academic_gained']})",
              f"- recall surse retinute fata de baza: {d['retained_recall_of_baseline']:.1%} "
              f"(pierdute {d['retained_lost']}, castigate {d['retained_gained']})"]
    if d["academic_recall_of_baseline"] < 0.95 or d["retained_recall_of_baseline"] < 0.95:
        lines.append("- **REGRES**: sub 95% din ce gasea baza; nu se promoveaza fara analiza "
                     "surselor pierdute.")
    lines += ["", "Surse unice pe furnizor (baza -> eficient):"]
    for p in sorted(set(a["unique_sources_by_provider"]) | set(b["unique_sources_by_provider"])):
        lines.append(f"- {p}: {a['unique_sources_by_provider'].get(p, 0)} -> "
                     f"{b['unique_sources_by_provider'].get(p, 0)}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("base"), ap.add_argument("efficient")
    ap.add_argument("--run-a", type=int), ap.add_argument("--run-b", type=int)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    s = summarize(load(a.base, a.run_a), load(a.efficient, a.run_b))
    print(render(s))
    if a.json:
        Path(a.json).write_text(json.dumps(s, indent=2, ensure_ascii=False), encoding="utf-8")
    return s


if __name__ == "__main__":
    main()
