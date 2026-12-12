"""Compara formulele de combinare a scorului (relevanta conditioneaza restul) pe surse reale
etichetate. Axele raman separate; se schimba doar scorul folosit la selectie.

  python bench/formulas.py --db bench/bench_v2.db pool 1 2 3     # esantion aleator de etichetat
  python bench/formulas.py --db bench/bench_v2.db compare 1 2 3  # metrici pe formule

Esantionul e ALEATOR SIMPLU din sursele evaluate (cele care ajung la scor), deci estimarile
sunt nedeplasate; judecatile existente (obiectiv, url) sunt refolosite. Etichete:
relevant / partial / irrelevant (o sursa e "utila" daca e relevant sau partial; partial
conteaza 0.5 la precizie)."""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bench"))

from evaluate import load_judgments, wilson  # noqa: E402
from rengine import config as config_mod  # noqa: E402
from rengine.background import relevance_scale  # noqa: E402
from rengine.embed import EmbeddingIndex, get_embedder  # noqa: E402
from rengine.llm import relevant_excerpt  # noqa: E402
from rengine.plan import subdirection_query_text  # noqa: E402
from rengine.score import axes_and_total, final_score  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.embed import cosine  # noqa: E402
from rengine.screen import calibrate  # noqa: E402

LABELS = ROOT / "bench" / "labels"
OUT = ROOT / "bench" / "out"
VAL = {"relevant": 1.0, "partial": 0.5, "irrelevant": 0.0}


def _cfg(store, run_id):
    return json.loads(store.run(run_id)["config"])


def pool(store, run_id: int, embedder) -> list[dict]:
    """Toate sursele evaluate ale rularii, cu relevanta graduala recalculata offline exact
    ca in motor (cel mai relevant pasaj, nivel de fond adaptiv, pozitie in cercetare)."""
    run = store.run(run_id)
    cfg = _cfg(store, run_id)
    index = EmbeddingIndex(store, embedder)
    subs = [(s["id"], subdirection_query_text(run["topic"], s["label"]))
            for s in store.subdirections(run_id)]
    qt = [run["objective"]] + [t for _, t in subs]
    lo, hi = relevance_scale(cfg, index, qt)
    obj = index.encode([run["objective"]])[0]
    svec = index.encode([t for _, t in subs]) if subs else []
    rows = store.q(
        "SELECT a.source_id, a.total, a.relevance, a.credibility, a.information, a.criteria, "
        "a.source_type, s.url, s.norm_url, s.title, d.text, "
        "(SELECT 1 FROM selection sel WHERE sel.run_id=a.run_id AND sel.source_id=a.source_id) "
        "AS selected FROM assessments a JOIN sources s ON s.id=a.source_id JOIN documents d ON "
        "d.source_id=a.source_id WHERE a.run_id=? AND a.method='combined'", (run_id,))
    out = []
    for r in rows:
        words = (r["text"] or "").split()
        passages = [" ".join(words[i:i + 150]) for i in range(0, min(len(words), 3000), 120)]
        lead = f"{r['title'] or ''}. {' '.join(words[:120])}"
        vecs = index.encode([lead] + passages[:25])
        raw = 0.0
        for v in vecs:
            c = max([cosine(v, obj)] + [0.9 * cosine(v, sv) for sv in svec])
            raw = max(raw, c)
        out.append({**dict(r), "raw": raw, "r_abs": calibrate(raw, lo, hi)})
    raws = sorted(x["raw"] for x in out)
    top = raws[int(0.95 * (len(raws) - 1))] if raws else 1.0
    for x in out:
        pct = max(0.0, min(1.0, (x["raw"] - lo) / (top - lo))) if top > lo else x["r_abs"]
        crit = json.loads(x["criteria"])["criteria"]
        crit_old = dict(crit)
        crit = dict(crit, relevance=0.5 * x["r_abs"] + 0.5 * pct)
        ax = axes_and_total(crit, x["source_type"], cfg)
        x["rel_new"] = ax["relevance"]
        x["cred"] = ax["credibility"]
        x["info"] = ax["information"]
        x["add_new"] = ax["total"]
        x["add_old"] = axes_and_total(crit_old, x["source_type"], cfg)["total"]
        x["rel_old"] = 100 * crit_old["relevance"]
        x.pop("text", None)
    store.close() if False else None
    return out


def cmd_pool(store, runs, n, seed, embedder):
    judg = load_judgments()
    for rid in runs:
        run = store.run(rid)
        items = pool(store, rid, embedder)
        rnd = random.Random(seed + rid)
        sample = rnd.sample(items, min(n, len(items)))
        texts = {r["source_id"]: (r["text"], r["title"]) for r in store.q(
            "SELECT d.source_id, d.text, s.title FROM documents d JOIN sources s ON "
            "s.id=d.source_id WHERE d.source_id IN (%s)" % ",".join(
                str(x["source_id"]) for x in sample))}
        index = EmbeddingIndex(store, embedder)
        qv = index.encode([run["objective"]] + [s["label"] for s in store.subdirections(rid)])
        path = LABELS / f"pool{rid}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["i", "source_id", "url", "title", "type", "passage", "label"])
            for i, x in enumerate(sample):
                t, title = texts[x["source_id"]]
                lab = judg.get((run["objective"], x["norm_url"]), "")
                ex = relevant_excerpt(t or "", title or "", qv, index.encode, 600)
                w.writerow([i, x["source_id"], x["url"], title, x["source_type"], ex, lab])
        pre = sum(1 for x in sample if judg.get((run["objective"], x["norm_url"])))
        print(f"run {rid}: {len(sample)} din {len(items)} evaluate -> {path} "
              f"({pre} deja judecate)")


def auc(pairs):
    """pairs: (scor, valoare 0/0.5/1). AUC util (>=0.5) vs inutil (0); partialele = utile
    pe jumatate (se numara ca pereche cu greutate 0.5)."""
    pos = [(s, v) for s, v in pairs if v > 0]
    neg = [s for s, v in pairs if v == 0]
    if not pos or not neg:
        return None
    num = den = 0.0
    for s, v in pos:
        for t in neg:
            num += v * (1.0 if s > t else 0.5 if s == t else 0.0)
            den += v
    return num / den


FORMULAS = [("aditiv (vechi, relevanta saturata)", "old", {"formula": "additive"}),
            ("aditiv (relevanta graduala)", "new", {"formula": "additive"})]
for k in (1, 2, 3):
    FORMULAS.append((f"multiplicativ k={k}", "new", {"formula": "multiplicative",
                                                      "relevance_exponent": k}))
for tau in (30, 40, 50, 60, 70):
    FORMULAS.append((f"prag {tau}", "new", {"formula": "gate", "relevance_gate": tau}))
for tau in (40, 50, 60):
    for k in (1, 2):
        FORMULAS.append((f"prag {tau} + mult k={k}", "new", {
            "formula": "gate_multiplicative", "relevance_gate": tau, "relevance_exponent": k}))


def score_of(x, mode, sc):
    if mode == "old":
        return x["add_old"]
    return final_score(x["add_new"], x["rel_new"], sc)[0]


def cmd_compare(store, runs, embedder, boot=1000, seed=3):
    labelled = []          # (run, item, valoare)
    pools = {}
    for rid in runs:
        items = {x["source_id"]: x for x in pool(store, rid, embedder)}
        pools[rid] = items
        path = LABELS / f"pool{rid}.csv"
        if not path.exists():
            continue
        with path.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                v = VAL.get((r["label"] or "").strip().lower())
                sid = int(r["source_id"])
                if v is not None and sid in items:
                    labelled.append((rid, items[sid], v))
    if not labelled:
        raise SystemExit("Nicio eticheta in bench/labels/pool*.csv")
    retain = float(_cfg(store, runs[0])["targets"].get("retain_min_score", 40))
    rnd = random.Random(seed)
    res = []
    base_rate = sum(v for _, _, v in labelled) / len(labelled)
    for name, mode, sc in FORMULAS:
        def metrics(sample):
            pairs = [(score_of(x, mode, sc), v) for _, x, v in sample]
            kept = [v for s, v in pairs if s >= retain]
            useful = sum(v for _, v in pairs)
            prec = sum(kept) / len(kept) if kept else None
            rec = sum(kept) / useful if useful else None
            # precizia la acelasi numar de surse retinute ca linia de baza (top 50%)
            ranked = sorted(pairs, key=lambda p: -p[0])
            half = ranked[:max(1, len(ranked) // 2)]
            p_half = sum(v for _, v in half) / len(half)
            return {"auc": auc(pairs), "precision": prec, "recall": rec,
                    "kept_share": len(kept) / len(pairs), "p_at_50": p_half}
        m = metrics(labelled)
        bs = {k: [] for k in m}
        for _ in range(boot):
            smp = [labelled[rnd.randrange(len(labelled))] for _ in labelled]
            mm = metrics(smp)
            for k, v in mm.items():
                if v is not None:
                    bs[k].append(v)
        ci = {k: (sorted(v)[int(0.025 * len(v))], sorted(v)[int(0.975 * len(v)) - 1])
              if v else None for k, v in bs.items()}
        kept_n = sum(1 for _, x, _ in labelled if score_of(x, mode, sc) >= retain)
        kept_v = sum(v for _, x, v in labelled if score_of(x, mode, sc) >= retain)
        m["precision_wilson"] = wilson(kept_v, kept_n) if kept_n else None
        res.append({"formula": name, "mode": mode, "params": sc, **m, "ci": ci})
    per_run = {}
    for rid in runs:
        sub = [(r, x, v) for r, x, v in labelled if r == rid]
        per_run[rid] = {"n": len(sub), "base_rate": (sum(v for *_, v in sub) / len(sub))
                        if sub else None}
    # AUC pe fiecare axa separat (diagnostic)
    axes = {}
    for ax in ("rel_old", "rel_new", "cred", "info", "add_old", "add_new"):
        axes[ax] = auc([(x[ax], v) for _, x, v in labelled])
    OUT.mkdir(parents=True, exist_ok=True)
    data = {"n": len(labelled), "base_rate": base_rate, "retain_min_score": retain,
            "per_run": per_run, "axes_auc": axes, "formulas": res}
    (OUT / "formulas.json").write_text(json.dumps(data, indent=1, ensure_ascii=False),
                                       encoding="utf-8")
    L = [f"# Comparatia formulelor de scor (n={len(labelled)} surse etichetate, "
         f"esantion aleator din sursele evaluate)", "",
         f"Rata de baza (utilitate medie a surselor evaluate): {base_rate:.0%}. "
         f"Prag de retinere: {retain:g}/100. IC 95%: bootstrap ({boot} reesantionari).", "",
         "| formula | AUC | precizie retinute | recall utile | % retinute | precizie top 50% |",
         "|---|---|---|---|---|---|"]

    def f(v, c):
        if v is None:
            return "–"
        return f"{v:.0%} ({c[0]:.0%}–{c[1]:.0%})" if c else f"{v:.0%}"
    for r in res:
        a = f"{r['auc']:.2f} ({r['ci']['auc'][0]:.2f}–{r['ci']['auc'][1]:.2f})" \
            if r["auc"] is not None else "–"
        L.append(f"| {r['formula']} | {a} | {f(r['precision'], r['ci']['precision'])} | "
                 f"{f(r['recall'], r['ci']['recall'])} | {r['kept_share']:.0%} | "
                 f"{f(r['p_at_50'], r['ci']['p_at_50'])} |")
    L += ["", "AUC pe axe (separat): " + ", ".join(
        f"{k} {v:.2f}" for k, v in axes.items() if v is not None)]
    L += ["", "Pe rulari: " + ", ".join(f"#{k}: n={v['n']}, utilitate {v['base_rate']:.0%}"
                                        for k, v in per_run.items() if v["n"])]
    (OUT / "formulas.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--db", default=str(ROOT / "bench" / "bench_v2.db"))
    p.add_argument("--embeddings", default="auto")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("pool")
    a.add_argument("runs", type=int, nargs="+")
    a.add_argument("--n", type=int, default=50)
    a.add_argument("--seed", type=int, default=101)
    b = sub.add_parser("compare")
    b.add_argument("runs", type=int, nargs="+")
    a_ = p.parse_args()
    store = Store(a_.db)
    emb = get_embedder(a_.embeddings)
    if a_.cmd == "pool":
        cmd_pool(store, a_.runs, a_.n, a_.seed, emb)
    else:
        cmd_compare(store, a_.runs, emb)


if __name__ == "__main__":
    main()


def merge_pool_judgments(db_path, runs):
    """Adauga etichetele din pool*.csv in judgments.csv (refolosite intre versiuni/sisteme)."""
    from evaluate import JUDG
    store = Store(db_path)
    judg = load_judgments()
    n = 0
    for rid in runs:
        obj = store.run(rid)["objective"]
        path = LABELS / f"pool{rid}.csv"
        if not path.exists():
            continue
        with path.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                lab = (r["label"] or "").strip()
                if lab in VAL:
                    nu = store.one("SELECT norm_url FROM sources WHERE id=?",
                                   (int(r["source_id"]),))["norm_url"]
                    if (obj, nu) not in judg:
                        n += 1
                    judg[(obj, nu)] = lab
    with JUDG.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["objective", "norm_url", "relevance"])
        for (o, u), v in judg.items():
            w.writerow([o, u, v])
    return n
