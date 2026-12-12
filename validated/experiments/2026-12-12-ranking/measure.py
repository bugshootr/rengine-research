"""Variantele de selectie masurate pe corpusul etichetat integral. Fara LLM, fara retea."""
import collections, json, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "bench")); sys.path.insert(0, str(HERE))
from corpus import RUNS, WORK
from replay_dedup import replay
from rengine.config import load_profile
from rengine.coverage import compute
from rengine.embed import EmbeddingIndex, get_embedder
from rengine.llm import export_review
from rengine.screen import origin_groups
from rengine.store import Store

corpus = json.load(open(HERE / "corpus.json", encoding="utf-8"))
labels = json.load(open(HERE / "labels.json"))
VAL = {"relevant": 1.0, "partial": 0.5, "irrelevant": 0.0}
emb = get_embedder("auto")
cfg = load_profile(None)
KS = (60, 100, 150)


def orderings(rows):
    def ranks(f):
        s = sorted(rows, key=f)
        return {r["source_id"]: i for i, r in enumerate(s)}
    h = ranks(lambda r: -(r["heur"] or 0)); rr = ranks(lambda r: -(r["rerank"] if r["rerank"] is not None else -99))
    rrf = lambda r: -(1 / (60 + h[r["source_id"]]) + 1 / (60 + rr[r["source_id"]]))
    tier = lambda r: {"llm_yes": 0, "llm_maybe": 1}.get(r["llm"], 1)
    out = {"heuristic": sorted(rows, key=lambda r: h[r["source_id"]]),
           "reranker": sorted(rows, key=lambda r: rr[r["source_id"]]),
           "fusion": sorted(rows, key=rrf),
           "screen+fusion": sorted(rows, key=lambda r: (tier(r), rrf(r)))}
    # diversitate: se ia pe rand din fiecare origine, in ordinea fuziunii, proportional cu marimea ei
    pos = collections.Counter(); size = collections.Counter(r["origin"] for r in rows); key = {}
    for r in out["screen+fusion"]:
        pos[r["origin"]] += 1
        key[r["source_id"]] = (tier(r), pos[r["origin"]] / size[r["origin"]])
    out["screen+fusion+origins"] = sorted(rows, key=lambda r: key[r["source_id"]])
    return out


def cells_and_calls(path, rid, ids, tmp):
    copy = Path(tmp) / "arm.db"
    shutil.copy(path, copy)
    st = Store(copy)
    marks = ",".join("?" * len(ids))
    st.x(f"DELETE FROM assessments WHERE run_id=? AND source_id NOT IN ({marks})", (rid, *ids))
    st.x("DELETE FROM claims WHERE run_id=?", (rid,))
    st.x("DELETE FROM selection WHERE run_id=?", (rid,))
    for i, sid in enumerate(ids, 1):
        st.x("INSERT INTO selection(run_id, source_id, rank, final_total, unique_score, domain_penalty, "
             "below_threshold) VALUES(?,?,?,0,0,0,0)", (rid, sid, i))
    st.commit()
    idx = EmbeddingIndex(st, emb)
    cov = compute(cfg, st, rid, 99, idx, origin_groups(st, rid))
    batches = len(export_review(st, cfg, rid, Path(tmp) / "exp", top=len(ids), encode=idx.encode))
    st.db.close(); shutil.rmtree(Path(tmp) / "exp", ignore_errors=True); copy.unlink()
    return cov["covered"], batches


def main():
    result = {}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for name, db, rid in RUNS:
            rows = [r for r in corpus if r["run"] == name]
            val = lambda i: VAL[labels[f"{name}:{i}"]]
            useful_total = sum(val(r["source_id"]) for r in rows)
            path = WORK / f"{Path(db).stem}_{rid}_1_80_1.db"
            st = Store(ROOT / db)
            v0 = [r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=?", (rid,))]
            reviewed = {r["source_id"] for r in st.q("SELECT source_id FROM assessments WHERE run_id=? AND method='llm'", (rid,))}
            st.db.close()
            v1 = list(replay(str(ROOT / db), rid, True, 80, emb, tmp, refilter=True)["selected"])
            st = Store(path)
            gate = [r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=?", (rid,))]
            st.db.close()
            elig = [r for r in rows if not r["rejected"]]
            orders = orderings(elig)
            arms = {"validated": v0, "validated+pubmed fix": v1, "threshold, heuristics only": gate,
                    "rank, keep all screened": [r["source_id"] for r in elig]}
            for o, lst in orders.items():
                for k in KS:
                    arms[f"top {k} by {o}"] = [r["source_id"] for r in lst[:k]]
            by_origin = {r["source_id"]: r["origin"] for r in rows}
            res = {}
            for a, ids in arms.items():
                ids = [i for i in ids if f"{name}:{i}" in labels]
                u = sum(val(i) for i in ids)
                out_ids = [r["source_id"] for r in rows if r["source_id"] not in set(ids)]
                cells, batches = cells_and_calls(path, rid, ids, tmp)
                new = [i for i in ids if i not in reviewed]
                res[a] = {"ids": ids, "n": len(ids), "useful": round(u, 1), "relevant": sum(val(i) == 1 for i in ids),
                          "precision": round(u / len(ids), 3), "recall": round(u / useful_total, 3),
                          "discarded_useful_share": round(sum(val(i) > 0 for i in out_ids) / max(1, len(out_ids)), 3),
                          "cells": cells, "review_calls": batches, "not_yet_reviewed": len(new),
                          "origins": {o: [sum(1 for i in ids if by_origin[i] == o),
                                          round(sum(val(i) for i in ids if by_origin[i] == o), 1)]
                                      for o in sorted(set(by_origin.values()))}}
            rej = [r for r in rows if r["rejected"]]
            res["_info"] = {"fetched_or_rejected": len(rows), "useful_total": useful_total,
                            "eligible": len(elig), "unscreened_eligible": sum(1 for r in elig if not r["llm"]),
                            "rejected": len(rej), "rejected_useful": sum(val(r["source_id"]) > 0 for r in rej),
                            "rejected_by": dict(collections.Counter(
                                f"{r['rejected']}|{'useful' if val(r['source_id']) > 0 else 'not'}" for r in rej)),
                            "origin_total": {o: [sum(1 for r in rows if r["origin"] == o),
                                                 round(sum(val(r["source_id"]) for r in rows if r["origin"] == o), 1)]
                                             for o in sorted(set(by_origin.values()))}}
            result[name] = res
    (HERE / "results.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    for name, res in result.items():
        i = res.pop("_info")
        print(f"\n== {name}: {i['fetched_or_rejected']} surse, utile {i['useful_total']}, eligibile {i['eligible']} "
              f"(fara screening {i['unscreened_eligible']}), respinse {i['rejected']} din care utile {i['rejected_useful']}")
        print("   respinse:", i["rejected_by"])
        print("   varianta | n | utile | relevante | precizie | recall | celule | apeluri review | nerevizuite")
        for a, v in res.items():
            print(f"   {a} | {v['n']} | {v['useful']} | {v['relevant']} | {v['precision']:.0%} | {v['recall']:.0%} | "
                  f"{v['cells']} | {v['review_calls']} | {v['not_yet_reviewed']}")
        print("   origine: total [n, utile]", i["origin_total"])
        for a in ("validated+pubmed fix", "rank, keep all screened", "top 100 by screen+fusion", "top 100 by screen+fusion+origins"):
            print(f"     {a}: {res[a]['origins']}")


main()
