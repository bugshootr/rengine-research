"""Freeze a free, local usefulness proxy BEFORE the long run, using only the existing 835 labels.

New sources found by the long run have no labels and LLM labelling is not approved, so each source
is scored from its title and search snippet. Two scorers are compared on the labelled sources; the
better AUC is kept and its threshold is the one with the highest Youden J (recall - false positive
rate). The result is written to results/e7_proxy.json and is not changed after the run starts.
"""
from __future__ import annotations

import json

from common import EXP, RESULTS, RUNS, ENGINE, stored_db

from rengine.config import load_profile
from rengine.embed import get_embedder
from rengine.rerank import load as load_reranker
from rengine.store import Store

LABELS = json.load(open(EXP / "labels.json", encoding="utf-8"))


def auc(pos, neg):
    ranked = sorted([(s, 1) for s in pos] + [(s, 0) for s in neg])
    rank_sum, i = 0.0, 0
    while i < len(ranked):
        j = i
        while j < len(ranked) and ranked[j][0] == ranked[i][0]:
            j += 1
        rank_sum += (i + j + 1) / 2 * sum(lbl for _, lbl in ranked[i:j])
        i = j
    return (rank_sum - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def main():
    cfg = load_profile(None)
    emb = get_embedder("auto")
    rr = load_reranker(cfg)
    if rr is None:
        raise SystemExit("reranker unavailable")
    rows = []
    for name, stem, rid in RUNS:
        st = Store(stored_db(stem, rid))
        objective = st.run(rid)["objective"]
        qv = emb.encode([objective])[0]
        for r in st.q("SELECT s.id, s.title, (SELECT rr.snippet FROM raw_results rr WHERE "
                      "rr.source_id=s.id AND rr.run_id=? ORDER BY length(rr.snippet) DESC LIMIT 1) snip "
                      "FROM sources s JOIN run_sources rs ON rs.source_id=s.id AND rs.run_id=?",
                      (rid, rid)):
            lab = LABELS.get(f"{name}:{r['id']}")
            if not lab:
                continue
            text = f"{r['title'] or ''}. {r['snip'] or ''}"[:2000]
            rows.append({"run": name, "label": lab, "text": text, "objective": objective,
                         "embed": float(sum(a * b for a, b in zip(emb.encode([text])[0], qv)))})
        st.db.close()
    for name in {r["run"] for r in rows}:
        sub = [r for r in rows if r["run"] == name]
        for r, s in zip(sub, rr.rerank(sub[0]["objective"], [r["text"] for r in sub], batch_size=16)):
            r["rerank"] = float(s)

    out = {"n_labelled": len(rows), "n_useful": sum(r["label"] != "irrelevant" for r in rows), "scorers": {}}
    for key in ("embed", "rerank"):
        pos = [r[key] for r in rows if r["label"] != "irrelevant"]
        neg = [r[key] for r in rows if r["label"] == "irrelevant"]
        best = max(sorted({round(r[key], 4) for r in rows}),
                   key=lambda t: sum(x >= t for x in pos) / len(pos) - sum(x >= t for x in neg) / len(neg))
        tp, fp = sum(x >= best for x in pos), sum(x >= best for x in neg)
        per_run = {}
        for name, _, _ in RUNS:
            p = [r[key] for r in rows if r["run"] == name and r["label"] != "irrelevant"]
            n = [r[key] for r in rows if r["run"] == name and r["label"] == "irrelevant"]
            per_run[name] = {"n_useful": len(p), "n_irrelevant": len(n),
                             "recall": round(sum(x >= best for x in p) / max(1, len(p)), 3),
                             "false_positive_rate": round(sum(x >= best for x in n) / max(1, len(n)), 3),
                             "auc": round(auc(p, n), 3) if p and n else None}
        out["scorers"][key] = {"auc": round(auc(pos, neg), 3), "threshold": best,
                               "precision": round(tp / (tp + fp), 3), "recall": round(tp / len(pos), 3),
                               "false_positive_rate": round(fp / len(neg), 3), "per_run": per_run}
    out["chosen"] = max(out["scorers"], key=lambda k: out["scorers"][k]["auc"])
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "e7_proxy.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


main()
