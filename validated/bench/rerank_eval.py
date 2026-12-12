"""Compara rerankerele locale (cross-encoder, FastEmbed/ONNX) cu embeddings-urile actuale, pe
setul de calibrare (bench/out_v3/rerank_set.jsonl). Ruleaza in mediul separat:

  C:\\research-pipeline\\rerank-venv\\Scripts\\python.exe bench/rerank_eval.py score
  ...\\python.exe bench/rerank_eval.py metrics
  ...\\python.exe bench/rerank_eval.py timing --n 500 1000 2000

Documentele lungi: rerankerul primeste inceputul + cele mai relevante 5 pasaje (~150 de
cuvinte fiecare, sub limita de 512 tokeni a modelelor, impreuna cu intrebarea); scorul
sursei = maximul pe pasaje. AUC, precision@k si recall se calculeaza IN FIECARE TEMA si apoi
se mediaza (ca diferentele de rata de baza intre teme sa nu umfle rezultatele)."""
from __future__ import annotations

import json
import math
import os
import random
import sys
import time
from pathlib import Path

import truststore

truststore.inject_into_ssl()

ROOT = Path(__file__).resolve().parent.parent
SET = ROOT / "bench" / "out_v3" / "rerank_set.jsonl"
SCORES = ROOT / "bench" / "out_v3" / "rerank_scores.json"
OUT = ROOT / "bench" / "out_v3"
CACHE = "C:/research-pipeline/rerank-models"
MODELS = {"minilm": "Xenova/ms-marco-MiniLM-L-12-v2", "bge": "BAAI/bge-reranker-base"}


def load():
    return [json.loads(l) for l in SET.read_text(encoding="utf-8").splitlines() if l.strip()]


def encoder(key):
    from fastembed.rerank.cross_encoder import TextCrossEncoder
    return TextCrossEncoder(MODELS[key], cache_dir=CACHE)


def cmd_score():
    items = load()
    res = {}
    for key in MODELS:
        enc = encoder(key)
        t = time.time()
        pairs = 0
        scores = []
        for it in items:
            ps = it["passages"] or [it["title"] or ""]
            s = list(enc.rerank(it["objective"], ps, batch_size=16))
            pairs += len(ps)
            scores.append(max(s))
        dt = time.time() - t
        res[key] = {"scores": scores, "seconds": dt, "pairs": pairs}
        print(f"{key}: {len(items)} surse, {pairs} perechi, {dt:.0f}s ({pairs / dt:.1f} perechi/s)")
    res["emb"] = {"scores": [it["emb_score"] for it in items]}
    SCORES.write_text(json.dumps(res), encoding="utf-8")


# ---------------------------------------------------------------- metrici
def auc(pairs):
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


def per_topic(items, scores, fn):
    by = {}
    for it, s in zip(items, scores):
        by.setdefault(it["topic"], []).append((s, it))
    vals = {t: fn(v) for t, v in by.items()}
    ok = [v for v in vals.values() if v is not None]
    return (sum(ok) / len(ok) if ok else None), vals


def p_at(k):
    def f(lst):
        lab = [(s, it["label"]) for s, it in lst if it["label"] is not None]
        lab.sort(key=lambda x: -x[0])
        top = lab[:k]
        return sum(v for _, v in top) / len(top) if top else None
    return f


def recall_keep(frac):
    """Recall-ul surselor utile daca se pastreaza doar fractiunea `frac` cu scorul cel mai mare."""
    def f(lst):
        lab = [(s, it["label"]) for s, it in lst if it["label"] is not None]
        lab.sort(key=lambda x: -x[0])
        keep = lab[:max(1, round(len(lab) * frac))]
        tot = sum(v for _, v in lab)
        return sum(v for _, v in keep) / tot if tot else None
    return f


def drop_at_recall(target):
    """Ce fractiune din surse poate fi scoasa pastrand `target` din utilitate (reducerea
    volumului de evaluat de LLM)."""
    def f(lst):
        lab = [(s, it["label"]) for s, it in lst if it["label"] is not None]
        lab.sort(key=lambda x: -x[0])
        tot = sum(v for _, v in lab)
        acc = 0.0
        for i, (_, v) in enumerate(lab, 1):
            acc += v
            if acc >= target * tot:
                return 1 - i / len(lab)
        return 0.0
    return f


def valuable_rank(lst):
    """Pozitia (percentila, 0 = primul) medie a surselor deosebit de valoroase (relevant=1)."""
    lab = [(s, it["label"]) for s, it in lst if it["label"] is not None]
    lab.sort(key=lambda x: -x[0])
    ranks = [i / max(1, len(lab) - 1) for i, (_, v) in enumerate(lab) if v == 1.0]
    return sum(ranks) / len(ranks) if ranks else None


def worst_valuable(lst):
    lab = [(s, it["label"]) for s, it in lst if it["label"] is not None]
    lab.sort(key=lambda x: -x[0])
    ranks = [i / max(1, len(lab) - 1) for i, (_, v) in enumerate(lab) if v == 1.0]
    return max(ranks) if ranks else None


def reject_eval(items, scores, keep_recall=0.95):
    """Ca prefiltru: pragul (pe tema) care pastreaza `keep_recall` din sursele utile etichetate;
    apoi, pe sursele etichetate la respingere: cate respinse gresit de motor ar fi pastrate si
    cate respinse corect ar ramane respinse."""
    out = {}
    by = {}
    for it, s in zip(items, scores):
        by.setdefault(it["topic"], []).append((s, it))
    fr_kept = fr_tot = cr_rej = cr_tot = 0
    for t, lst in by.items():
        useful = sorted([s for s, it in lst if (it["label"] or 0) > 0], reverse=True)
        if not useful:
            continue
        thr = useful[min(len(useful) - 1, math.ceil(keep_recall * len(useful)) - 1)]
        for s, it in lst:
            if it["reject_label"] == "false_reject":
                fr_tot += 1
                fr_kept += s >= thr
            elif it["reject_label"] == "correct":
                cr_tot += 1
                cr_rej += s < thr
    out["false_rejects_recovered"] = (fr_kept, fr_tot)
    out["correct_rejects_kept_rejected"] = (cr_rej, cr_tot)
    return out


def bootstrap_auc_diff(items, a, b, n=1000, seed=5):
    """IC 95% pentru diferenta de AUC (medie pe teme) intre doua scoruri."""
    rnd = random.Random(seed)
    idx_by = {}
    for i, it in enumerate(items):
        if it["label"] is not None:
            idx_by.setdefault(it["topic"], []).append(i)
    diffs = []
    for _ in range(n):
        da = []
        for t, idx in idx_by.items():
            smp = [idx[rnd.randrange(len(idx))] for _ in idx]
            x = auc([(a[i], items[i]["label"]) for i in smp])
            y = auc([(b[i], items[i]["label"]) for i in smp])
            if x is not None and y is not None:
                da.append(x - y)
        if da:
            diffs.append(sum(da) / len(da))
    diffs.sort()
    return diffs[int(0.025 * len(diffs))], diffs[int(0.975 * len(diffs)) - 1]


def cmd_metrics():
    items = load()
    sc = json.loads(SCORES.read_text(encoding="utf-8"))
    names = {"emb": "embeddings actuale (model2vec)", "minilm": "MiniLM-L-12 (0,12 GB)",
             "bge": "bge-reranker-base (1 GB)"}
    rows = {}
    for key in ("emb", "minilm", "bge"):
        s = sc[key]["scores"]
        r = {"auc": per_topic(items, s, lambda l: auc([(x, it["label"]) for x, it in l
                                                       if it["label"] is not None]))}
        for k in (10, 50, 100):
            r[f"p@{k}"] = per_topic(items, s, p_at(k))
        for fr in (0.9, 0.75, 0.5, 0.25):
            r[f"recall@keep{int(fr * 100)}"] = per_topic(items, s, recall_keep(fr))
        for tg in (0.95, 0.9):
            r[f"drop@recall{int(tg * 100)}"] = per_topic(items, s, drop_at_recall(tg))
        r["valuable_rank"] = per_topic(items, s, valuable_rank)
        r["worst_valuable"] = per_topic(items, s, worst_valuable)
        r["reject"] = reject_eval(items, s)
        rows[key] = r
    diffs = {k: bootstrap_auc_diff(items, sc[k]["scores"], sc["emb"]["scores"])
             for k in ("minilm", "bge")}
    labelled = [it for it in items if it["label"] is not None]
    base = {t: (sum(1 for it in labelled if it["topic"] == t),
                sum(it["label"] for it in labelled if it["topic"] == t) /
                max(1, sum(1 for it in labelled if it["topic"] == t)))
            for t in {it["topic"] for it in labelled}}

    def f(x, pct=True):
        if x is None:
            return "–"
        return f"{x:.0%}" if pct else f"{x:.2f}"
    L = ["# Reranking local vs embeddings (date de calibrare etichetate)", "",
         "Surse etichetate pe tema (n, utilitate medie): " + "; ".join(
             f"{t}: n={n}, {u:.0%}" for t, (n, u) in base.items()),
         "Metricile se calculeaza in fiecare tema si se mediaza. Precision@k e calculat pe "
         "sursele etichetate (nu pe toata populatia).", "",
         "| metrica | " + " | ".join(names[k] for k in rows) + " |",
         "|---|" + "---|" * len(rows)]
    order = [("AUC", "auc", False), ("Precision@10", "p@10", True), ("Precision@50", "p@50", True),
             ("Precision@100", "p@100", True),
             ("Recall daca pastrezi 90%", "recall@keep90", True),
             ("Recall daca pastrezi 75%", "recall@keep75", True),
             ("Recall daca pastrezi 50%", "recall@keep50", True),
             ("Recall daca pastrezi 25%", "recall@keep25", True),
             ("Surse scoase la recall 95% (economie LLM)", "drop@recall95", True),
             ("Surse scoase la recall 90% (economie LLM)", "drop@recall90", True),
             ("Pozitia medie a surselor valoroase (0%=sus)", "valuable_rank", True),
             ("Cea mai slaba pozitie a unei surse valoroase", "worst_valuable", True)]
    for label, key, pct in order:
        L.append(f"| {label} | " + " | ".join(f(rows[k][key][0], pct) for k in rows) + " |")
    L.append("| Respinse gresit de motor, recuperate (prag la recall 95%) | " + " | ".join(
        "{}/{}".format(*rows[k]["reject"]["false_rejects_recovered"]) for k in rows) + " |")
    L.append("| Respinse corect, care raman respinse | " + " | ".join(
        "{}/{}".format(*rows[k]["reject"]["correct_rejects_kept_rejected"]) for k in rows) + " |")
    L += ["", "AUC pe teme: " + "; ".join(
        f"{names[k]}: " + ", ".join(f"{t[:18]} {v:.2f}" for t, v in rows[k]["auc"][1].items()
                                    if v is not None) for k in rows)]
    L += ["", "Diferenta de AUC fata de embeddings (IC 95%, bootstrap pe teme): " + "; ".join(
        f"{names[k]}: {rows[k]['auc'][0] - rows['emb']['auc'][0]:+.2f} "
        f"({d[0]:+.2f} … {d[1]:+.2f})" for k, d in diffs.items())]
    for k in ("minilm", "bge"):
        if "seconds" in sc[k]:
            L.append(f"- {names[k]}: {sc[k]['pairs']} perechi in {sc[k]['seconds']:.0f}s "
                     f"({sc[k]['pairs'] / sc[k]['seconds']:.1f} perechi/s, benchmarkul rula in paralel)")
    (OUT / "rerank.md").write_text("\n".join(L), encoding="utf-8")
    (OUT / "rerank_metrics.json").write_text(json.dumps(
        {k: {m: v[0] if isinstance(v, tuple) and not isinstance(v[0], int) else v
             for m, v in r.items()} for k, r in rows.items()}, default=str, indent=1),
        encoding="utf-8")
    print("\n".join(L))


def cmd_timing(ns, models):
    import psutil
    items = load()
    proc = psutil.Process(os.getpid())
    L = []
    for key in models:
        base_rss = proc.memory_info().rss
        enc = encoder(key)
        load_rss = proc.memory_info().rss
        for n in ns:
            peak = proc.memory_info().rss
            t = time.time()
            pairs = 0
            for i in range(n):
                it = items[i % len(items)]
                ps = (it["passages"] or [""])[:6]
                for _ in enc.rerank(it["objective"], ps, batch_size=16):
                    pass
                pairs += len(ps)
                if i % 50 == 0:
                    peak = max(peak, proc.memory_info().rss)
            dt = time.time() - t
            peak = max(peak, proc.memory_info().rss)
            line = (f"{key} n={n}: {pairs} perechi, {dt:.0f}s ({dt / 60:.1f} min), "
                    f"RAM model {(load_rss - base_rss) / 2**20:.0f} MB, varf proces "
                    f"{peak / 2**20:.0f} MB")
            print(line, flush=True)
            L.append(line)
    with (OUT / "rerank_timing.md").open("a", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "score":
        cmd_score()
    elif cmd == "metrics":
        cmd_metrics()
    elif cmd == "timing":
        args = sys.argv[2:]
        ns = [int(x) for x in args if x.isdigit()]
        models = [x for x in args if x in MODELS] or list(MODELS)
        cmd_timing(ns or [500, 1000, 2000], models)
