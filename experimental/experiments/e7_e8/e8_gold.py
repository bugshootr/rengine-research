"""E8: gold-list evaluation in the style of WideSearch (item-level precision / recall / F1, success rate).

WideSearch (ByteDance-Seed/WideSearch @9825ba7, src/evaluation/evaluation.py) scores a returned table against a
gold table: rows are matched on unique key columns, then precision/recall/F1 are computed by row and by item, and
"success" means the whole table is identical. Our "table" is a list of resources with one key column (the resource),
so row-level and item-level metrics coincide; both are reported once. Matching is deterministic (normalised title
key, as in validated/experiments/2026-12-12-ranking/unique.py); WideSearch's LLM judge is not used.

Part A (pooled gold, stored corpus): gold = distinct resources labelled relevant/partial in the 835-source
  ranking corpus; each variant in results.json is a "system" returning its retained set. Sliced by origin and
  by format (sources.source_type). Pool bias: gold only contains what some variant surfaced AND the labeller saw.
Part B (independent probe): a short list of landmark documents taken from an independent search engine's results,
  checked against EVERY stored source (labelled or not) by identifier.

Usage: python e8_gold.py --ranking validated/experiments/2026-12-12-ranking --data DIR --out results/e8.json
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

RUNS = (("standing", "bench__v4_hold.db", 1), ("heatpump", "bench__v4_hold.db", 2),
        ("creatine", "bench__v4_smoke.db", 1))
SYSTEMS = ["validated", "validated+pubmed fix", "threshold, heuristics only", "rank, keep all screened",
           "top 100 by heuristic", "top 100 by reranker", "top 100 by fusion", "top 100 by screen+fusion"]

# Part B. Identifiers returned by web searches run for this experiment (not curated for relevance,
# not produced by our engine). One entry = one document; any identifier hit counts as found.
PROBE = {
    "standing": [
        ("Cochrane review: workplace interventions for reducing sitting at work (CD010912)",
         ["CD010912", "29926475", "PMC6517221"])],
    "creatine": [
        ("Avgerinos 2018, creatine and cognition systematic review", ["29704637"]),
        ("creatine paper PMC9999677", ["PMC9999677"]),
        ("creatine paper PMC6093191", ["PMC6093191"]),
        ("creatine paper PubMed 38582412", ["38582412"]),
        ("creatine paper PubMed 35984306", ["35984306"]),
        ("Creatine and cognitive function in adults, meta-analysis 2024", ["PMC11275561", "39070254"])],
    "heatpump": [
        ("NREL field validation of ASHP for cold climates", ["fy23osti/84745", "osti/1973090", "osti.gov/servlets/purl/2000471", "osti.gov/biblio/2000471", "nrel-field-validation-air-source"]),
        ("NREL fy24osti/89413", ["fy24osti/89413"]),
        ("NREL fy22osti/82346", ["fy22osti/82346"]),
        ("ACEEE 2016 cold climate heat pump paper", ["proceedings/2016/data/papers/1_700"]),
        ("NREL field performance of inverter-driven heat pumps in cold climates", ["nrel-field-performance-inverter-driven"])],
}


def key(title, url):
    t = re.sub(r"\s*[-|:]\s*[^-|:]{0,25}$", "", title or "")
    return re.sub(r"\W+", "", t.lower())[:50] or url


def prf(ret: set, gold: set):
    tp = len(ret & gold)
    p = tp / len(ret) if ret else 0.0
    r = tp / len(gold) if gold else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return {"returned": len(ret), "gold": len(gold), "tp": tp, "precision": round(p, 3), "recall": round(r, 3),
            "f1": round(f, 3), "success": int(ret == gold)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ranking", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rk = Path(a.ranking)
    corpus = json.load(open(rk / "corpus.json", encoding="utf-8"))
    L = json.load(open(rk / "labels.json"))
    res = json.load(open(rk / "results.json"))
    fmt = {}
    for name, db, rid in RUNS:
        c = sqlite3.connect(str(Path(a.data) / db))
        for sid, st in c.execute("SELECT id, source_type FROM sources"):
            fmt[(name, sid)] = st or "unknown"
    R = {(r["run"], r["source_id"]): r for r in corpus}
    lab = lambda r: L[f"{r['run']}:{r['source_id']}"]
    item = lambda r: (r["run"], key(r["title"], r["url"]))
    gold = {"useful (relevant+partial)": {item(r) for r in corpus if lab(r) != "irrelevant"},
            "strict (relevant only)": {item(r) for r in corpus if lab(r) == "relevant"}}
    # attributes of gold items: origin and format of any of its sources (first seen wins)
    attr = {}
    for r in corpus:
        attr.setdefault(item(r), (r["origin"], fmt[(r["run"], r["source_id"])]))
    out = {"gold_sizes": {g: len(s) for g, s in gold.items()}, "systems": {}, "by_origin": {}, "by_format": {}}
    for sysname in SYSTEMS:
        ret = {item(R[(n, i)]) for n in res for i in res[n][sysname]["ids"]}
        out["systems"][sysname] = {g: prf(ret, s) for g, s in gold.items()}
        out["systems"][sysname]["per_topic_f1_useful"] = {
            n: prf({item(R[(n, i)]) for i in res[n][sysname]["ids"]}, {x for x in gold["useful (relevant+partial)"] if x[0] == n})["f1"]
            for n in res}
        # slices: recall of gold items of each origin / format; precision of returned items of that slice
        for dim, idx, store in (("origin", 0, out["by_origin"]), ("format", 1, out["by_format"])):
            vals = sorted({v[idx] for v in attr.values()})
            for v in vals:
                g = {x for x in gold["useful (relevant+partial)"] if attr[x][idx] == v}
                rr = {x for x in ret if attr.get(x, ("", ""))[idx] == v}
                store.setdefault(v, {})[sysname] = prf(rr, g)
    # Part B
    probe = {}
    for name, db, rid in RUNS:
        c = sqlite3.connect(str(Path(a.data) / db))
        urls = [u for (u,) in c.execute("SELECT DISTINCT s.url FROM sources s JOIN raw_results r ON r.source_id=s.id WHERE r.run_id=?", (rid,))]
        labelled_urls = {R[k]["url"] for k in R if k[0] == name}
        rows = []
        for desc, ids in PROBE[name]:
            hit = [u for u in urls if any(i.lower() in u.lower() for i in ids)]
            rows.append({"item": desc, "found": bool(hit), "url": hit[:1], "labelled": bool(set(hit) & labelled_urls)})
        probe[name] = {"found": sum(r["found"] for r in rows), "of": len(rows), "items": rows}
    out["probe"] = probe
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("written", a.out)


if __name__ == "__main__":
    main()
