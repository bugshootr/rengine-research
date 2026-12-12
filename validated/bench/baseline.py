"""Linia de baza: cautare web obisnuita (ce ar face un om cu un motor de cautare), fara
planificare, filtrare, scor sau selectie. Comparata cu motorul pe aceleasi teme.

  python bench/baseline.py fetch --engine-db bench/v3_cal_win.db [--topics bench/topics.txt]
  python bench/baseline.py pool  --engine-db bench/v3_cal_win.db --n 40
  python bench/baseline.py compare --engine-db bench/v3_cal_win.db

Doua regimuri:
  buget egal          primele N rezultate (in ordinea motorului de cautare) pentru obiectiv si
                      tema, unde N = cate surse a selectat motorul pe acea tema
  capacitate maxima   toate rezultatele (10 pagini x 2 interogari), descarcate integral
Aceleasi etichete (obiectiv, url) se refolosesc intre motor si linia de baza."""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "bench"))

from evaluate import load_judgments, wilson  # noqa: E402
from formulas import VAL  # noqa: E402
from rengine import config as config_mod  # noqa: E402
from rengine.classify import classify  # noqa: E402
from rengine.coverage import _passages, detect_intents  # noqa: E402
from rengine.embed import EmbeddingIndex, cosine, get_embedder  # noqa: E402
from rengine.extract import Extractor  # noqa: E402
from rengine.llm import relevant_excerpt  # noqa: E402
from rengine.net import Http  # noqa: E402
from rengine.plan import subdirection_query_text  # noqa: E402
from rengine.screen import calibrate  # noqa: E402
from rengine.background import relevance_scale  # noqa: E402
from rengine.sources.searxng import SearxNG  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.util import host_of, normalize_url  # noqa: E402

BASE_DB = ROOT / "bench" / "v3_base.db"
LABELS = ROOT / "bench" / "labels"
OUT = ROOT / "bench" / "out_v3"
PAGES = 10


def slug(s: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in s.lower())[:40]


def topics(path) -> list[tuple[str, str]]:
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            t, o = (x.strip() for x in line.split("|", 1))
            out.append((t, o))
    return out


def cmd_fetch(engine_db, topics_file):
    cfg = config_mod.load_profile("default")
    store = Store(BASE_DB)
    http = Http(cfg["network"])
    sx = SearxNG(cfg, http, store)
    err = sx.check()
    if err:
        raise SystemExit(err)
    ex = Extractor(cfg, store, http)
    OUT.mkdir(parents=True, exist_ok=True)
    for topic, objective in topics(topics_file):
        ranked, seen = [], set()
        per_q = {q: [] for q in (objective, topic)}
        for q in per_q:
            for page in range(1, PAGES + 1):
                res = sx.search(q, page)
                if not res.results:
                    break
                per_q[q] += res.results
        # intercalare pe rang: rezultatul 1 al fiecarei interogari, apoi 2, ...
        for i in range(max(len(v) for v in per_q.values())):
            for q, rs in per_q.items():
                if i < len(rs):
                    r = rs[i]
                    nu = normalize_url(r.url)
                    if nu in seen:
                        continue
                    seen.add(nu)
                    ranked.append(r)
        rows = []
        for rank, r in enumerate(ranked, 1):
            stype = classify(r.url, r.source_type or "", "", r.title)
            sid, _ = store.upsert_source(normalize_url(r.url), r.url, host_of(r.url), r.title,
                                         stype)
            rows.append({"id": sid, "url": r.url, "domain": host_of(r.url),
                         "source_type": stype, "rank": rank, "title": r.title,
                         "snippet": r.snippet})
        store.commit()
        stats = ex.run(rows, workers=8)
        store.commit()
        path = OUT / f"baseline_{slug(topic)}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["rank", "source_id", "url", "title", "source_type", "snippet"])
            for r in rows:
                w.writerow([r["rank"], r["id"], r["url"], r["title"], r["source_type"],
                            (r["snippet"] or "")[:300]])
        print(f"{topic}: {len(rows)} rezultate unice -> {path} | extragere {stats}")


def _sets(engine_db, topic):
    """(obiectiv, sel_motor[list sid,url], buget_egal[list], capacitate_maxima[list])"""
    est = Store(engine_db)
    run = est.one("SELECT * FROM runs WHERE topic=? ORDER BY id DESC LIMIT 1", (topic,))
    if not run:
        return None
    eng = [dict(r) for r in est.q(
        "SELECT s.id sid, s.url, s.norm_url, s.title, s.source_type, d.text FROM selection sel "
        "JOIN sources s ON s.id=sel.source_id LEFT JOIN documents d ON d.source_id=s.id "
        "WHERE sel.run_id=? ORDER BY sel.rank", (run["id"],))]
    bst = Store(BASE_DB)
    path = OUT / f"baseline_{slug(topic)}.csv"
    if not path.exists():
        return None
    with path.open(encoding="utf-8-sig") as f:
        brows = list(csv.DictReader(f))
    docs = {r["source_id"]: dict(r) for r in bst.q(
        "SELECT d.source_id, d.text, d.status, s.norm_url FROM documents d JOIN sources s ON "
        "s.id=d.source_id")}
    base = []
    for r in brows:
        d = docs.get(int(r["source_id"]), {})
        base.append({"sid": int(r["source_id"]), "url": r["url"],
                     "norm_url": d.get("norm_url") or normalize_url(r["url"]),
                     "title": r["title"], "source_type": r["source_type"],
                     "text": d.get("text") or r["snippet"], "status": d.get("status")})
    n = len(eng)
    return run, est, eng, base[:n], base


def cmd_pool(engine_db, topics_file, n, seed):
    judg = load_judgments()
    emb = get_embedder("auto")
    for topic, objective in topics(topics_file):
        s = _sets(engine_db, topic)
        if not s:
            print(f"{topic}: lipseste rularea motorului sau linia de baza")
            continue
        run, est, eng, equal, full = s
        index = EmbeddingIndex(est, emb)
        qv = index.encode([objective])
        rnd = random.Random(seed)
        items = {}
        for name, lst in (("engine", eng), ("equal", equal), ("full", full)):
            for x in rnd.sample(lst, min(n, len(lst))):
                items.setdefault(x["norm_url"], (x, set()))[1].add(name)
        path = LABELS / f"base_{slug(topic)}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["i", "sets", "url", "norm_url", "title", "type", "passage", "label"])
            for i, (nu, (x, sets)) in enumerate(items.items()):
                ex = relevant_excerpt(x["text"] or "", x["title"] or "", qv, index.encode, 600)
                w.writerow([i, "+".join(sorted(sets)), x["url"], nu, x["title"],
                            x["source_type"], ex, judg.get((objective, nu), "")])
        pre = sum(1 for nu in items if judg.get((objective, nu)))
        print(f"{topic}: {len(items)} de etichetat -> {path} ({pre} deja judecate)")


def coverage_cells(cfg, est, run, docs, emb) -> int:
    """Celule subdirectie x intentie cu dovezi in text din >=3 surse si >=2 domenii (aceeasi
    regula pentru motor si linia de baza; e euristica, nu validata cu etichete)."""
    index = EmbeddingIndex(est, emb)
    subs = est.subdirections(run["id"])
    texts = [subdirection_query_text(run["topic"], s["label"]) for s in subs]
    if not texts:
        return 0
    lo, hi = relevance_scale(cfg, index, [run["objective"]] + texts)
    min_rel = float(cfg["screen"]["min_relevance"])
    sv = index.encode(texts)
    cells = defaultdict(set)
    for d in docs:
        ps = _passages(d["text"] or "")[:30]
        if not ps:
            continue
        pv = index.encode(ps)
        per = defaultdict(list)
        for k, v in enumerate(pv):
            sims = [cosine(v, x) for x in sv]
            j = max(range(len(sims)), key=sims.__getitem__)
            if calibrate(sims[j], lo, hi) >= min_rel:
                per[j].append(ps[k])
        for j, plist in per.items():
            for intent in detect_intents(" ".join(plist), d["source_type"] or "article"):
                cells[(j, intent)].add(d["url"])
    return sum(1 for urls in cells.values()
               if len(urls) >= 3 and len({host_of(u) for u in urls}) >= 2)


def cmd_compare(engine_db, topics_file, label):
    judg = load_judgments()
    emb = get_embedder("auto")
    # etichetele din foile base_*.csv au prioritate (sunt cele mai noi)
    res = []
    for topic, objective in topics(topics_file):
        s = _sets(engine_db, topic)
        if not s:
            continue
        run, est, eng, equal, full = s
        lab = dict(((objective, k[1]), v) for k, v in judg.items() if k[0] == objective)
        path = LABELS / f"base_{slug(topic)}.csv"
        if path.exists():
            with path.open(encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    if r["label"].strip():
                        lab[(objective, r["norm_url"])] = r["label"].strip()
        cfg = json.loads(run["config"])
        row = {"topic": topic}
        for name, lst in (("motor", eng), ("buget_egal", equal), ("capacitate_max", full)):
            vals = [VAL[lab[(objective, x["norm_url"])]] for x in lst
                    if lab.get((objective, x["norm_url"])) in VAL]
            k = sum(vals)
            p = k / len(vals) if vals else None
            ok = [x for x in lst if (x.get("status") or "complete") in ("complete", "partial")
                  or name == "motor"]
            row[name] = {"n": len(lst), "labelled": len(vals), "precision": p,
                         "ci": wilson(k, len(vals)) if vals else None,
                         "useful_est": p * len(lst) if p is not None else None,
                         "domains": len({host_of(x["url"]) for x in lst}),
                         "cells": coverage_cells(cfg, est, run, ok, emb)}
        res.append(row)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"baseline_{label}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False),
                                                encoding="utf-8")
    L = [f"# Motor vs cautare web obisnuita ({label})", "",
         "| tema | sistem | surse | precizie (IC 95%) | surse utile estimate | domenii | "
         "celule acoperite* |", "|---|---|---|---|---|---|---|"]
    for r in res:
        for name in ("motor", "buget_egal", "capacitate_max"):
            m = r[name]
            p = (f"{m['precision']:.0%} ({m['ci'][0]:.0%}–{m['ci'][1]:.0%}), n={m['labelled']}"
                 if m["precision"] is not None else "–")
            u = f"{m['useful_est']:.0f}" if m["useful_est"] is not None else "–"
            L.append(f"| {r['topic']} | {name} | {m['n']} | {p} | {u} | {m['domains']} | "
                     f"{m['cells']} |")
    L += ["", "*celule subdirectie x intentie cu dovezi in text din >=3 surse si >=2 domenii; "
          "aceeasi regula euristica pentru toate sistemele."]
    (OUT / f"baseline_{label}.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["fetch", "pool", "compare"])
    p.add_argument("--engine-db", required=True)
    p.add_argument("--topics", default=str(ROOT / "bench" / "topics.txt"))
    p.add_argument("--n", type=int, default=40)
    p.add_argument("--seed", type=int, default=202)
    p.add_argument("--label", default="cal_win")
    a = p.parse_args()
    if a.cmd == "fetch":
        cmd_fetch(a.engine_db, a.topics)
    elif a.cmd == "pool":
        cmd_pool(a.engine_db, a.topics, a.n, a.seed)
    else:
        cmd_compare(a.engine_db, a.topics, a.label)


if __name__ == "__main__":
    main()
