"""Setul de evaluare pentru reranking, DOAR din temele de calibrare deja etichetate
(bench/topics.txt). Temele de validare finala nu sunt atinse.

Pentru fiecare sursa etichetata: textul (document integral sau fragmentul de cautare, daca
sursa a fost respinsa inainte de descarcare), pasajele candidate si scorul actual pe
embeddings (cel mai relevant pasaj, ca in motor). Scrie bench/out_v3/rerank_set.jsonl.

Etichete:
  relevanta (judgments.csv): relevant=1, partial=0.5, irrelevant=0
  respingeri (foi run*.csv, kind=rejected): false_reject=1 (era utila), correct=0
Sursele "deosebit de valoroase" = eticheta relevant (1.0)."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bench"))

from evaluate import load_judgments  # noqa: E402
from rengine.embed import EmbeddingIndex, cosine, get_embedder  # noqa: E402
from rengine.plan import subdirection_query_text  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.util import normalize_url  # noqa: E402

CAL_DBS = [ROOT / "bench" / "bench_v2.db", ROOT / "bench" / "v3_cal_win.db"]
SHEETS = {ROOT / "bench" / "bench_v2.db": "run{}.csv", ROOT / "bench" / "v3_cal_win.db": "v3win_run{}.csv"}
LABELS = ROOT / "bench" / "labels"
VAL = {"relevant": 1.0, "partial": 0.5, "irrelevant": 0.0}


def calibration_objectives():
    out = {}
    for line in (ROOT / "bench" / "topics.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            t, o = (x.strip() for x in line.split("|", 1))
            out[o] = t
    return out


def passages(text, size=150, step=120, max_words=3000):
    w = (text or "").split()[:max_words]
    if len(w) <= size:
        return [" ".join(w)] if w else []
    return [" ".join(w[i:i + size]) for i in range(0, len(w) - size // 3, step)]


def main():
    objs = calibration_objectives()
    judg = load_judgments()
    emb = get_embedder("auto")
    items = {}   # (objective, norm_url) -> item
    for dbp in CAL_DBS:
        st = Store(dbp)
        index = EmbeddingIndex(st, emb)
        for run in st.q("SELECT * FROM runs"):
            if run["objective"] not in objs:
                continue
            obj = run["objective"]
            subs = [subdirection_query_text(run["topic"], s["label"])
                    for s in st.subdirections(run["id"])]
            qv = index.encode([obj] + subs)
            # etichete de respingere din foaia rularii
            rej = {}
            sheet = LABELS / SHEETS[dbp].format(run["id"])
            if sheet.exists():
                with sheet.open(encoding="utf-8-sig") as f:
                    for r in csv.DictReader(f):
                        if r["kind"] == "rejected" and r["label"] in ("false_reject", "correct"):
                            rej[normalize_url(r["url"])] = (r["label"], r["stratum"].split("|")[0])
            rows = st.q("SELECT s.id, s.url, s.norm_url, s.title, s.source_type, d.text, "
                        "(SELECT snippet FROM raw_results rr WHERE rr.source_id=s.id AND "
                        " rr.run_id=rs.run_id LIMIT 1) AS snippet "
                        "FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
                        "LEFT JOIN documents d ON d.source_id=s.id WHERE rs.run_id=?",
                        (run["id"],))
            for r in rows:
                key = (obj, r["norm_url"])
                lab = judg.get(key)
                rl = rej.get(r["norm_url"])
                if lab not in VAL and not rl:
                    continue
                if key in items and items[key].get("text_words", 0) >= len((r["text"] or "").split()):
                    if rl:
                        items[key]["reject_label"], items[key]["reject_stage"] = rl
                    continue
                text = r["text"] or ""
                if len(text.split()) < 40:
                    text = f"{r['snippet'] or ''} {text}".strip()
                ps = passages(text)
                lead = f"{r['title'] or ''}. {' '.join(text.split()[:120])}"
                cand = [lead] + ps[:25]
                vecs = index.encode(cand)
                sc = [max([cosine(v, qv[0])] + [0.9 * cosine(v, q) for q in qv[1:]]) for v in vecs]
                order = sorted(range(len(cand)), key=lambda i: -sc[i])
                items[key] = {
                    "objective": obj, "topic": objs[obj], "norm_url": r["norm_url"],
                    "url": r["url"], "title": r["title"], "source_type": r["source_type"],
                    "text_words": len((r["text"] or "").split()),
                    "label": VAL.get(lab), "reject_label": rl[0] if rl else None,
                    "reject_stage": rl[1] if rl else None,
                    "emb_score": max(sc) if sc else 0.0,
                    # pasajele trimise rerankerului: inceputul + cele mai relevante 5 (embeddings)
                    "passages": [cand[0]] + [cand[i] for i in order if i != 0][:5],
                    "all_passages": len(cand)}
    out = ROOT / "bench" / "out_v3" / "rerank_set.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for it in items.values():
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    n_rel = sum(1 for i in items.values() if i["label"] is not None)
    n_rej = sum(1 for i in items.values() if i["reject_label"])
    print(f"{len(items)} surse ({n_rel} cu relevanta, {n_rej} cu eticheta de respingere) -> {out}")
    for o, t in objs.items():
        print(" ", t, sum(1 for i in items.values() if i["objective"] == o))


if __name__ == "__main__":
    main()
