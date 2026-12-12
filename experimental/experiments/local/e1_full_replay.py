"""PubMed abstracts off/on, full offline pipeline replay on the three stored runs.

Differs from experiments/e1_pipeline.py in three ways:
  1. content screening and dedup are re-run for EVERY document in both arms, not only PubMed ones;
  2. reranker scores of PubMed sources are recomputed from the text of the arm being measured
     (the earlier replay kept scores computed on the blocked page or snippet);
  3. each source removed by dedup in the "on" arm is checked against its retained copy.
Arm "on_stale_rerank" reproduces the earlier behaviour so the effect of (2) is visible.
No LLM. Abstracts come from the local article cache filled by the earlier E1 run.
"""
from __future__ import annotations

import collections
import json
import re
import statistics
import time

from common import (ENGINE, EXP, RESULTS, RUNS, peak_rss_mb, prepare, title_key)

from rengine import keepall, pubmed
from rengine.cli import rescore
from rengine.config import load_profile
from rengine.embed import EmbeddingIndex, get_embedder
from rengine.extract import Extractor
from rengine.net import Http
from rengine.rerank import load as load_reranker, passages_for
from rengine.screen import Screener
from rengine.store import Store

ARMS = ("off", "on", "on_stale_rerank")
KS = (60, 150)
DEDUP_KINDS = ("duplicate_of", "near_duplicate_of", "derived_from", "semantic_duplicate_of")
LABELS = json.load(open(EXP / "labels.json", encoding="utf-8"))


def words_of(text):
    return re.findall(r"\w+", (text or "").lower())


def shingles(text, n=5):
    w = words_of(text)
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def measure(name, st, ids, pm_ids):
    info = {}
    for r in st.q("SELECT s.id, s.url, s.title, s.source_type, s.domain FROM sources s"):
        info[r["id"]] = r
    lab = lambda i: LABELS.get(f"{name}:{i}")
    known = [i for i in ids if lab(i)]
    useful = [i for i in known if lab(i) != "irrelevant"]
    return {
        "n": len(ids), "unlabelled": len(ids) - len(known), "labelled": len(known),
        "useful": len(useful),
        "distinct": len({title_key(info[i]["title"], info[i]["url"]) for i in useful}),
        "weighted": sum(1 if lab(i) == "relevant" else .5 for i in useful),
        "domains": len({info[i]["domain"].removeprefix("www.") for i in useful}),
        "reddit": sum(keepall.origin_of(info[i]["url"], info[i]["source_type"]) == "reddit" for i in useful),
        "youtube": sum(keepall.origin_of(info[i]["url"], info[i]["source_type"]) == "youtube" for i in useful),
        "pubmed": sum(i in pm_ids for i in ids),
    }


def main():
    emb = get_embedder("auto")
    total = collections.defaultdict(collections.Counter)
    out = {"runs": {}, "removed": [], "arms": {}}
    reranker = None
    repro = []                       # |recomputed - stored| rerank score in the "off" arm
    for name, stem, rid in RUNS:
        retained = {}
        for arm in ARMS:
            t0 = time.time()
            path = prepare(name, stem, rid, f"replay_{arm}")
            st = Store(path)
            cfg = json.loads(st.run(rid)["config"])
            cfg["select"] = dict(load_profile(None)["select"])
            cfg["sources"] = {**load_profile(None)["sources"], **cfg["sources"]}
            st.x("UPDATE runs SET config=? WHERE id=?", (json.dumps(cfg), rid))
            pm = [dict(r) for r in st.q(
                "SELECT s.id, s.url, s.domain, s.title, s.source_type, d.status FROM run_sources rs "
                "JOIN sources s ON s.id=rs.source_id JOIN documents d ON d.source_id=s.id "
                "WHERE rs.run_id=?", (rid,)) if pubmed.pmid_of(r["url"])]
            todo = [s for s in pm if s["status"] != "complete"]
            api_requests = 0
            if arm != "off":
                ex = Extractor(cfg, st, Http(cfg["network"]))
                ex.run(todo)
                api_requests = ex.pubmed.requests
            st.x("DELETE FROM screening WHERE run_id=? AND stage IN ('content','dedup') "
                 "AND (override IS NULL OR override='')", (rid,))
            st.x("DELETE FROM relations WHERE run_id=?", (rid,))
            run = st.run(rid)
            subs = [(r["id"], r["label"]) for r in st.subdirections(rid)]
            index = EmbeddingIndex(st, emb)
            scr = Screener(cfg, st, rid, index, run["objective"], subs, run["topic"])
            post = scr.postscreen()
            dd = scr.dedup()
            scr.link_dependencies()
            st.commit()

            reranked = 0
            if arm != "on_stale_rerank":
                reranker = reranker or load_reranker(cfg)
                if reranker is None:
                    raise SystemExit("reranker unavailable; refusing to report stale scores as fresh")
                objective = run["objective"]
                qv = index.encode([objective])[0]
                for s in todo:
                    r = st.one("SELECT d.text, s.title, rs.rerank FROM documents d "
                               "JOIN sources s ON s.id=d.source_id JOIN run_sources rs "
                               "ON rs.source_id=s.id AND rs.run_id=? WHERE s.id=?", (rid, s["id"]))
                    if r["rerank"] is None:
                        continue
                    ps = passages_for(r["text"], r["title"], qv, index.encode)
                    score = float(max(reranker.rerank(objective, ps, batch_size=16)))
                    if arm == "off":
                        repro.append(abs(score - r["rerank"]))
                    st.x("UPDATE run_sources SET rerank=? WHERE run_id=? AND source_id=?",
                         (score, rid, s["id"]))
                    reranked += 1
                st.commit()

            pm_ids = {s["id"] for s in pm}
            cells = None
            res_arm = {"api_requests": api_requests, "pubmed_in_run": len(pm),
                       "pubmed_without_full_text": len(todo), "reranked": reranked,
                       "postscreen": post, "dedup": dd, "orders": {}}
            for order in keepall.ORDERS:
                cfg["select"]["order"] = order
                res = rescore(st, cfg, rid, emb)
                ids = [r["source_id"] for r in st.q(
                    "SELECT source_id FROM selection WHERE run_id=? ORDER BY rank", (rid,))]
                if order == "fusion":
                    cells = res["coverage"]
                    retained[arm] = ids
                for k in ("all",) + KS:
                    m = measure(name, st, ids if k == "all" else ids[:k], pm_ids)
                    res_arm["orders"][f"{order}/{k}"] = m
                    total[arm, f"{order}/{k}"].update(m)
            res_arm["coverage"] = cells
            texts = []
            for s in todo:
                d = st.one("SELECT words, method, text FROM documents WHERE source_id=?", (s["id"],))
                texts.append(d["words"] if d["method"] != "snippet" else len((d["text"] or "").split()))
            res_arm["pubmed_words_median"] = statistics.median(texts) if texts else 0
            res_arm["pubmed_words_total"] = sum(texts)
            res_arm["pubmed_80plus"] = sum(x >= 80 for x in texts)

            if arm == "on":
                on_set = set(retained["on"])
                groups = collections.defaultdict(set)
                for r in st.q("SELECT a, b, kind FROM relations WHERE run_id=?", (rid,)):
                    if r["kind"] in DEDUP_KINDS:
                        groups[r["a"]].add(r["b"])
                        groups[r["b"]].add(r["a"])
                for sid in set(retained["off"]) - on_set:
                    seen, stack = {sid}, [sid]
                    while stack:
                        for n in groups[stack.pop()]:
                            if n not in seen:
                                seen.add(n)
                                stack.append(n)
                    text = lambda i: st.one("SELECT text FROM documents WHERE source_id=?", (i,))["text"]
                    mine = shingles(text(sid))
                    best = max(((len(mine & shingles(text(i))) / max(1, len(mine)), i)
                                for i in (seen - {sid}) & on_set), default=(0.0, None))
                    src = st.one("SELECT url, title FROM sources WHERE id=?", (sid,))
                    why = st.one("SELECT reason FROM screening WHERE run_id=? AND source_id=? AND "
                                 "decision='reject'", (rid, sid))
                    kept = st.one("SELECT url, title FROM sources WHERE id=?", (best[1],)) if best[1] else None
                    out["removed"].append({
                        "run": name, "source_id": sid, "url": src["url"], "title": src["title"],
                        "label": LABELS.get(f"{name}:{sid}"), "reason": why["reason"] if why else None,
                        "retained_copy": best[1], "retained_url": kept["url"] if kept else None,
                        "text_found_in_retained_copy": round(best[0], 3)})
                out["runs"].setdefault(name, {})["added"] = sorted(on_set - set(retained["off"]))
            res_arm["seconds"] = round(time.time() - t0, 1)
            out["runs"].setdefault(name, {})[arm] = res_arm
            st.db.close()
            print(name, arm, "retained", res_arm["orders"]["fusion/all"]["n"], "coverage", cells,
                  "reranked", reranked, "api", api_requests, f"{res_arm['seconds']}s", flush=True)

    for (arm, key), c in total.items():
        c = dict(c)
        c["weighted_precision"] = round(c["weighted"] / max(1, c["labelled"]), 4)
        out["arms"].setdefault(arm, {})[key] = c
    out["rerank_reproduction_abs_diff"] = {
        "n": len(repro), "median": statistics.median(repro) if repro else None,
        "over_0.01": sum(x > 0.01 for x in repro),
        "max": max(repro) if repro else None}
    out["peak_rss_mb"] = round(peak_rss_mb())
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "e1_full_replay.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")

    cols = ("n", "useful", "distinct", "weighted_precision", "domains", "reddit", "youtube", "pubmed")
    print("\narm | order/k | " + " | ".join(cols))
    for order in keepall.ORDERS:
        for k in ("all",) + KS:
            for arm in ARMS:
                c = out["arms"][arm][f"{order}/{k}"]
                print(arm, f"{order}/{k}", *[c.get(x, 0) for x in cols], sep=" | ")
    for r in out["removed"]:
        print("removed", r["run"], r["source_id"], r["reason"], "copy", r["retained_copy"],
              r["text_found_in_retained_copy"], r["label"])
    print("added:", {n: v["added"] for n, v in out["runs"].items()})
    print("rerank reproduction:", out["rerank_reproduction_abs_diff"], "peak MB", out["peak_rss_mb"])


main()
