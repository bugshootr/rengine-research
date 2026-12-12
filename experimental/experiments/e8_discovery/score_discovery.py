"""E8 independent discovery scoring.

Scores run databases (rengine schema) against the frozen reference set in research/benchmarks/e8/.
Run AFTER the discovery runs have finished. The planner/search side must never read this file's inputs.

  python score_discovery.py --gold research/benchmarks/e8/music-production-gold-v1.json \\
      --arm A_validated:DB:RUN_ID:TOPIC [--arm ...] [--equivalents verified_equivalents.json] --out DIR

Stages (denominators fixed: 12 per topic, 36 overall, community 2 / 6):
  discovered  URL appears in raw_results (or as a source row of the run)
  retained    selection row with below_threshold = 0
  reviewed    a screening row with stage = 'llm'
  cited       at least one claim with quote_verified = 1
  full_text   document extracted with a method other than 'snippet' (a title/snippet proves discovery only)
Each run is scored against its own topic's references only. Hits on other topics' references are listed
as off_topic_hits and not counted. Child-page matches are written to child_candidates.csv and are NOT
counted until a human adds them to the equivalents/confirmations log.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from match import classify

GENERIC_HOSTS = {"youtube.com", "youtube", "reddit.com", "reddit", "github.io", "edu", "open.edu"}
STAGES = ("discovered", "retained", "reviewed", "cited", "full_text")


def wilson(k, n, z=1.96):
    if not n:
        return [0.0, 0.0]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, c - h), 3), round(min(1, c + h), 3)]


def stage_urls(db: str, rid: int):
    c = sqlite3.connect(db)
    c.row_factory = sqlite3.Row
    url = dict(c.execute("SELECT id, url FROM sources"))
    out = {s: defaultdict(set) for s in STAGES}   # stage -> source_id set (kept as url sets below)
    ids = {s: set() for s in STAGES}
    ids["discovered"] = {r[0] for r in c.execute("SELECT DISTINCT source_id FROM raw_results WHERE run_id=?", (rid,))}
    ids["discovered"] |= {r[0] for r in c.execute("SELECT source_id FROM run_sources WHERE run_id=?", (rid,))}
    ids["retained"] = {r[0] for r in c.execute("SELECT source_id FROM selection WHERE run_id=? AND below_threshold=0", (rid,))}
    ids["reviewed"] = {r[0] for r in c.execute("SELECT DISTINCT source_id FROM screening WHERE run_id=? AND stage='llm'", (rid,))}
    ids["cited"] = {r[0] for r in c.execute("SELECT DISTINCT source_id FROM claims WHERE run_id=? AND quote_verified=1", (rid,))}
    ids["full_text"] = {r[0] for r in c.execute(
        "SELECT source_id FROM documents WHERE method IS NOT NULL AND method NOT IN ('snippet','') "
        "AND source_id IN (SELECT source_id FROM run_sources WHERE run_id=?)", (rid,))}
    final = {}
    for r in c.execute("SELECT source_id, final_url FROM documents WHERE final_url IS NOT NULL AND final_url != ''"):
        final[r[0]] = r[1]
    urls = {s: [(i, url[i]) for i in ids[s] if i in url] for s in STAGES}
    # redirects: a fetched page whose final URL is the resource also counts as the same source
    for s in STAGES:
        urls[s] += [(i, final[i]) for i in ids[s] if i in final]
    q = [dict(r) for r in c.execute("SELECT provider, text, status, purpose, iteration, error, blocked FROM queries WHERE run_id=?", (rid,))]
    fails = defaultdict(lambda: defaultdict(int))
    for r in q:
        fails[r["provider"]][r["status"]] += 1
    return urls, q, {p: dict(v) for p, v in fails.items()}, c


def leakage_audit(queries, gold):
    """Flag any query containing a reference title, creator, URL host or ID. Flags need a human look:
    a generic creator name such as 'Ableton' can occur naturally in a topical query."""
    terms = []
    for r in gold["resources"] + gold["community_probes"]:
        terms.append((r["id"], "title", r["title"].lower()))
        if r.get("creator"):
            terms.append((r["id"], "creator", r["creator"].lower()))
        for a in r["identifiers"]:
            terms.append((r["id"], "id", a.split(":")[-1].lower().replace("https://", "")))
            if not a.startswith(("youtube:", "reddit:")):
                host = a.split("/")[0].lower().removeprefix("www.")
                label = host.split(".")[0] if host.count(".") == 1 else host
                for t in {host, label}:
                    if t not in GENERIC_HOSTS:
                        terms.append((r["id"], "host", t))
    hits = []
    for q in queries:
        t = (q["text"] or "").lower()
        for rid, kind, term in terms:
            if len(term) >= 5 and term in t:
                hits.append({"query": q["text"], "ref": rid, "kind": kind, "term": term})
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", required=True)
    ap.add_argument("--arm", action="append", required=True, help="ARM:DBFILE:RUN_ID:TOPIC")
    ap.add_argument("--equivalents", help="JSON {gold_id: [{'url':..., 'support':...}]} confirmed by a human")
    ap.add_argument("--confirmed-children", help="JSON {gold_id: [urls]} child pages confirmed by a human")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sample", type=int, default=40, help="size of the unmatched-retained sample for independent labelling")
    a = ap.parse_args()
    raw = Path(a.gold).read_bytes()
    gold = json.loads(raw)
    gsha = hashlib.sha256(raw).hexdigest()
    equiv = json.load(open(a.equivalents)) if a.equivalents else {}
    kids = json.load(open(a.confirmed_children)) if a.confirmed_children else {}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    refs = gold["resources"]
    comm = gold["community_probes"]
    res = {"gold_sha256": gsha, "gold_version": gold["version"], "arms": {}}
    child_rows, unmatched_rows, leaks = [], [], []
    for spec in a.arm:
        arm, db, rid, topic = spec.split(":")
        rid = int(rid)
        urls, queries, fails, conn = stage_urls(db, rid)
        mine = [r for r in refs if r["topic"] == topic]
        mine_c = [r for r in comm if r["topic"] == topic]
        other = [r for r in refs + comm if r["topic"] != topic]
        found = {}
        for kind, group in (("edu", mine), ("community", mine_c)):
            for r in group:
                rec = {s: None for s in STAGES}
                eq = {s: None for s in STAGES}
                for s in STAGES:
                    for sid, u in urls[s]:
                        m = classify(u, r["identifiers"])
                        if m == "strict":
                            rec[s] = rec[s] or u
                        elif m == "child":
                            if any(k == u for k in kids.get(r["id"], [])):
                                eq[s] = eq[s] or u
                            elif s == "discovered":
                                child_rows.append({"arm": arm, "topic": topic, "ref": r["id"], "title": r["title"], "url": u})
                        if any(e["url"] == u for e in equiv.get(r["id"], [])):
                            eq[s] = eq[s] or u
                found[r["id"]] = {"kind": kind, "format": r["format"], "access": r.get("access"), "strict": rec, "verified_equivalent": eq}
        off = []
        for r in other:
            for sid, u in urls["discovered"]:
                if classify(u, r["identifiers"]) == "strict":
                    off.append({"ref": r["id"], "url": u})
        # unmatched retained, for an independent labelling sample (not false positives)
        matched_urls = {v for f in found.values() for v in f["strict"].values() if v}
        for sid, u in urls["retained"]:
            if u not in matched_urls:
                unmatched_rows.append({"arm": arm, "topic": topic, "url": u})
        leaks += [{"arm": arm, "topic": topic, **h} for h in leakage_audit(queries, gold)]

        def agg(group_ids, stage, mode="strict"):
            if mode == "strict":
                return sum(bool(found[i]["strict"][stage]) for i in group_ids)
            return sum(bool(found[i]["strict"][stage] or found[i]["verified_equivalent"][stage]) for i in group_ids)
        edu = [r["id"] for r in mine]
        free = [r["id"] for r in mine if r["access"] == "free"]
        cm = [r["id"] for r in mine_c]
        fmts = defaultdict(list)
        for r in mine:
            fmts[r["format"]].append(r["id"])
        res["arms"].setdefault(arm, {})[topic] = {
            "run": {"db": Path(db).name, "run_id": rid},
            "n_edu": len(edu), "n_free": len(free), "n_community": len(cm),
            "strict": {s: agg(edu, s) for s in STAGES},
            "verified_equivalent": {s: agg(edu, s, "equiv") for s in STAGES},
            "free_only_strict": {s: agg(free, s) for s in STAGES},
            "community_strict": {s: agg(cm, s) for s in STAGES},
            "by_format_discovered": {f: [agg(v, "discovered"), len(v)] for f, v in sorted(fmts.items())},
            "found": found, "off_topic_hits": off,
            "provider_status": fails,
            "live_queries": sum(1 for q in queries if q["status"] == "done"),
        }
    # roll-up per arm and paired comparison
    for arm, tops in res["arms"].items():
        tot = {"n_edu": 0, "n_free": 0, "n_community": 0,
               **{k: {s: 0 for s in STAGES} for k in ("strict", "verified_equivalent", "free_only_strict", "community_strict")}}
        for t in tops.values():
            for k in ("n_edu", "n_free", "n_community"):
                tot[k] += t[k]
            for k in ("strict", "verified_equivalent", "free_only_strict", "community_strict"):
                for s in STAGES:
                    tot[k][s] += t[k][s]
        tot["recall_discovered_strict"] = round(tot["strict"]["discovered"] / tot["n_edu"], 3) if tot["n_edu"] else None
        tot["wilson95_discovered_strict"] = wilson(tot["strict"]["discovered"], tot["n_edu"])
        tops["_overall"] = tot
    arms = list(res["arms"])
    if len(arms) >= 2:
        A, B = arms[0], arms[1]
        res["paired"] = {"arms": [A, B], "per_topic_delta_discovered": {}, "discordant_items": {"only_" + A: [], "only_" + B: []}}
        for t in res["arms"][A]:
            if t == "_overall" or t not in res["arms"][B]:
                continue
            fa, fb = res["arms"][A][t]["found"], res["arms"][B][t]["found"]
            res["paired"]["per_topic_delta_discovered"][t] = res["arms"][B][t]["strict"]["discovered"] - res["arms"][A][t]["strict"]["discovered"]
            for i in fa:
                xa, xb = bool(fa[i]["strict"]["discovered"]), bool(fb[i]["strict"]["discovered"])
                if xa and not xb:
                    res["paired"]["discordant_items"]["only_" + A].append(i)
                if xb and not xa:
                    res["paired"]["discordant_items"]["only_" + B].append(i)
    json.dump(res, open(out / "e8_discovery_scores.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for name, rows in (("child_candidates.csv", child_rows), ("leakage_flags.csv", leaks)):
        with open(out / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["none"])
            w.writeheader()
            w.writerows(rows)
    import random
    rnd = random.Random(20261212)
    smp = rnd.sample(unmatched_rows, min(a.sample, len(unmatched_rows)))
    with open(out / "unmatched_retained_sample_for_labelling.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["arm", "topic", "url", "label"])
        w.writeheader()
        for r in smp:
            w.writerow({**r, "label": ""})
    print("written", out, "| leakage flags:", len(leaks), "| child candidates:", len(child_rows))


if __name__ == "__main__":
    main()
