"""Benchmark pe cercetari reale: foi de etichetare + metrici.

  python bench/evaluate.py sheet RUN_ID            -> bench/labels/runN.csv (de completat)
  python bench/evaluate.py score RUN_ID [RUN_ID..] -> bench/out/benchmark.md

Foaia contine esantioane stratificate din:
  selected   surse retinute (pe treimi de rang)        label: relevant / partial / irrelevant
  rejected   surse respinse automat (pe motive)        label: correct / false_reject
  coverage   pasaje-dovada ale celulelor acoperite     label: yes / no  (pasajul demonstreaza
                                                        intentia + subdirectia celulei?)
  conclusion concluzie + citatele care o sustin        label: supported / partial / unsupported
Fiecare rand arata pasajele relevante (nu inceputul documentului), ca evaluatorul sa judece
pe acelasi material ca motorul. Metricile se extrapoleaza pe straturi (ponderi = marimea
stratului), cu interval de incredere Wilson 95%.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine.embed import EmbeddingIndex, get_embedder  # noqa: E402
from rengine.llm import relevant_excerpt  # noqa: E402
from rengine.store import Store  # noqa: E402

DB = ROOT / "bench" / "bench.db"
LABELS = ROOT / "bench" / "labels"
OUT = ROOT / "bench" / "out"
TAG = ""   # prefix pentru foile de etichete (ex. "v3win_"), ca rularile din baze diferite sa nu se suprascrie
HEAD = ["kind", "stratum", "item_id", "source_id", "url", "title", "context", "passage",
        "label", "note"]


def wilson(k: float, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def _stratified(rows, key, n, rnd, min_per=2):
    groups = defaultdict(list)
    for r in rows:
        groups[key(r)].append(r)
    total = sum(len(g) for g in groups.values()) or 1
    out = []
    for k, g in groups.items():
        rnd.shuffle(g)
        take = max(min(min_per, len(g)), round(n * len(g) / total))
        out += [(k, len(g), r) for r in g[:take]]
    return out


JUDG = LABELS / "judgments.csv"   # (obiectiv, url) -> relevanta, refolosite intre versiuni


def load_judgments() -> dict[tuple[str, str], str]:
    if not JUDG.exists():
        return {}
    with open(JUDG, newline="", encoding="utf-8-sig") as f:
        return {(r["objective"], r["norm_url"]): r["relevance"] for r in csv.DictReader(f)}


def save_judgments(store, run_id: int, path: Path) -> int:
    """Din foaia etichetata: relevanta fiecarei surse pentru obiectiv (independenta de
    decizia motorului), ca o rulare noua pe acelasi obiectiv sa nu fie re-etichetata."""
    from rengine.util import normalize_url
    obj = store.run(run_id)["objective"]
    j = load_judgments()
    n = 0
    for r in _load(path):
        lab = r["label"].strip().lower()
        rel = None
        if r["kind"] == "selected" and lab in ("relevant", "partial", "irrelevant"):
            rel = lab
        elif r["kind"] == "rejected" and not r["stratum"].startswith("dedup"):
            rel = {"false_reject": "relevant", "correct": "irrelevant"}.get(lab)
        if rel and r["url"]:
            j[(obj, normalize_url(r["url"]))] = rel
            n += 1
    with open(JUDG, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["objective", "norm_url", "relevance"])
        for (o, u), v in sorted(j.items()):
            w.writerow([o, u, v])
    return n


def sheet(store, run_id: int, n_sel: int, n_rej: int, n_cov: int, seed: int) -> Path:
    rnd = random.Random(seed)
    run = store.run(run_id)
    index = EmbeddingIndex(store, get_embedder("auto"))
    subs = {s["id"]: s["label"] for s in store.subdirections(run_id)}
    qv = index.encode([run["objective"]] + list(subs.values()))

    def passage(text, title, snippet, chars=700):
        if text and len(text.split()) > 40:
            return relevant_excerpt(text, title, qv, index.encode, chars)
        return (snippet or text or "")[:chars]

    rows_out = []
    sel = store.q("SELECT sel.rank, s.id, s.url, s.title, s.source_type, d.text, "
                  "(SELECT snippet FROM raw_results r WHERE r.source_id=s.id ORDER BY "
                  "length(snippet) DESC LIMIT 1) snip FROM selection sel JOIN sources s ON "
                  "s.id=sel.source_id LEFT JOIN documents d ON d.source_id=s.id WHERE "
                  "sel.run_id=? ORDER BY sel.rank", (run_id,))
    third = max(1, math.ceil(len(sel) / 3))
    for stratum, size, r in _stratified(sel, lambda r: f"rang_{(r['rank'] - 1) // third + 1}/3",
                                        n_sel, rnd):
        rows_out.append(["selected", f"{stratum}|{size}", r["rank"], r["id"], r["url"], r["title"],
                         r["source_type"], passage(r["text"], r["title"], r["snip"]), "", ""])

    rej = store.q("SELECT sc.stage, sc.reason, s.id, s.url, s.title, d.text, (SELECT snippet "
                  "FROM raw_results r WHERE r.source_id=s.id ORDER BY length(snippet) DESC "
                  "LIMIT 1) snip, (SELECT s2.url FROM relations rl JOIN sources s2 ON s2.id=rl.b "
                  "WHERE rl.run_id=sc.run_id AND rl.a=s.id LIMIT 1) other FROM screening sc "
                  "JOIN sources s ON s.id=sc.source_id LEFT JOIN documents d ON "
                  "d.source_id=s.id WHERE sc.run_id=? AND sc.decision='reject' AND "
                  "(sc.override IS NULL OR sc.override='')", (run_id,))
    for stratum, size, r in _stratified(rej, lambda r: f"{r['stage']}:{r['reason'].split(':')[0]}",
                                        n_rej, rnd):
        ctx = r["reason"] + (f" | fata de {r['other']}" if r["other"] else "")
        rows_out.append(["rejected", f"{stratum}|{size}", "", r["id"], r["url"], r["title"], ctx,
                         passage(r["text"], r["title"], r["snip"]), "", ""])

    it = store.one("SELECT MAX(iteration) n FROM coverage WHERE run_id=?", (run_id,))["n"]
    cov = store.q("SELECT ce.*, s.url, s.title FROM coverage_evidence ce JOIN coverage c ON "
                  "c.run_id=ce.run_id AND c.iteration=ce.iteration AND "
                  "c.subdirection_id=ce.subdirection_id AND c.intent=ce.intent JOIN sources s "
                  "ON s.id=ce.source_id WHERE ce.run_id=? AND ce.iteration=? AND "
                  "c.status='covered'", (run_id, it if it is not None else -1))
    for stratum, size, r in _stratified(cov, lambda r: r["intent"], n_cov, rnd, min_per=1):
        rows_out.append(["coverage", f"{stratum}|{size}", "", r["source_id"], r["url"], r["title"],
                         f"{subs.get(r['subdirection_id'], '?')} x {r['intent']} ({r['how']})",
                         r["passage"], "", ""])

    for c in store.q("SELECT * FROM conclusions WHERE run_id=?", (run_id,)):
        ev = store.q("SELECT cs.role, cl.text, cl.quote, cl.source_id FROM conclusion_support cs "
                     "JOIN claims cl ON cl.id=cs.claim_id WHERE cs.conclusion_id=? AND "
                     "cl.quote_verified=1", (c["id"],))
        quotes = "\n".join(f"[{e['role']} S{e['source_id']}] {e['quote']}" for e in ev)
        rows_out.append(["conclusion", c["confidence"] or "-", c["id"], "", "", c["text"],
                         c["subdirection"], quotes, "", ""])

    # etichete deja date pentru acelasi obiectiv si aceeasi sursa
    from rengine.util import normalize_url
    j = load_judgments()
    reused = 0
    for row in rows_out:
        rel = j.get((run["objective"], normalize_url(row[4]) if row[4] else None))
        if not rel:
            continue
        if row[0] == "selected":
            row[8], row[9] = rel, "refolosit"
            reused += 1
        elif row[0] == "rejected" and not row[1].startswith("dedup"):
            row[8] = "correct" if rel == "irrelevant" else "false_reject"
            row[9] = "refolosit"
            reused += 1
    print(f"{reused} etichete refolosite")
    LABELS.mkdir(parents=True, exist_ok=True)
    path = LABELS / f"{TAG}run{run_id}.csv"
    if path.exists():
        raise SystemExit(f"{path} exista deja (nu suprascriu etichete).")
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(HEAD)
        w.writerows(rows_out)
    return path


def _load(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f)]


def score_run(store, run_id: int) -> dict:
    rows = _load(LABELS / f"{TAG}run{run_id}.csv")
    run = store.run(run_id)
    res = {"run_id": run_id, "topic": run["topic"], "objective": run["objective"],
           "stop": run["stop_reason"]}
    val = {"relevant": 1.0, "partial": 0.5, "irrelevant": 0.0}

    def strat(kind, scorefn):
        """Medie ponderata pe straturi + Wilson pe esantionul brut."""
        by = defaultdict(list)
        for r in rows:
            if r["kind"] == kind and r["label"].strip():
                s = scorefn(r["label"].strip().lower())
                if s is not None:
                    name, _, size = r["stratum"].rpartition("|")
                    if not name:      # concluziile nu au strat: toate formeaza unul singur
                        name, size = kind, sum(1 for x in rows if x["kind"] == kind)
                    by[(name, int(size))].append(s)
        n = sum(len(v) for v in by.values())
        if not n:
            return None
        tot = sum(size for (_, size) in by)
        est = sum(size * (sum(v) / len(v)) for (_, size), v in by.items()) / tot
        k = sum(sum(v) for v in by.values())
        return {"estimate": est, "n": n, "ci": wilson(k, n), "population": tot,
                "strata": {name: (sum(v) / len(v), len(v), size) for (name, size), v in by.items()}}

    res["selection_precision"] = strat("selected", lambda l: val.get(l))
    res["false_reject_rate"] = strat("rejected", lambda l: {"false_reject": 1.0,
                                                             "correct": 0.0}.get(l))
    res["coverage_evidence_precision"] = strat("coverage", lambda l: {"yes": 1.0, "no": 0.0}.get(l))
    res["conclusion_support"] = strat("conclusion", lambda l: {"supported": 1.0, "partial": 0.5,
                                                                "unsupported": 0.0}.get(l))
    it = store.one("SELECT MAX(iteration) n FROM coverage WHERE run_id=?", (run_id,))["n"]
    cells = store.q("SELECT status, COUNT(*) n FROM coverage WHERE run_id=? AND iteration=? "
                    "GROUP BY status", (run_id, it if it is not None else -1))
    res["cells"] = {r["status"]: r["n"] for r in cells}
    cov_p = res["coverage_evidence_precision"]
    if cov_p and res["cells"]:
        total = sum(res["cells"].values())
        res["coverage_adjusted"] = res["cells"].get("covered", 0) * cov_p["estimate"] / total
    res["funnel"] = {
        "raw": store.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?", (run_id,))["n"],
        "unique": store.one("SELECT COUNT(*) n FROM run_sources WHERE run_id=?", (run_id,))["n"],
        "complete": store.one("SELECT COUNT(*) n FROM run_sources rs JOIN documents d ON "
                              "d.source_id=rs.source_id WHERE rs.run_id=? AND "
                              "d.status='complete'", (run_id,))["n"],
        "selected": store.one("SELECT COUNT(*) n FROM selection WHERE run_id=?", (run_id,))["n"],
        "rejected": store.one("SELECT COUNT(DISTINCT source_id) n FROM screening WHERE run_id=? "
                              "AND decision='reject'", (run_id,))["n"]}
    res["claims"] = {r["v"]: r["n"] for r in store.q(
        "SELECT quote_verified v, COUNT(*) n FROM claims WHERE run_id=? GROUP BY 1", (run_id,))}
    res["conclusion_independence"] = [
        r["n"] for r in store.q(
            "SELECT c.id, COUNT(DISTINCT cl.source_id) n FROM conclusions c JOIN "
            "conclusion_support cs ON cs.conclusion_id=c.id AND cs.role='supports' JOIN claims cl "
            "ON cl.id=cs.claim_id WHERE c.run_id=? AND cl.quote_verified=1 GROUP BY c.id",
            (run_id,))]
    return res


def fmt_metric(m) -> str:
    if not m:
        return "n/a (neetichetat)"
    lo, hi = m["ci"]
    return f"{m['estimate']:.0%} (n={m['n']} din {m['population']}, IC95 {lo:.0%}-{hi:.0%})"


def report(results: list[dict], evaluator: str) -> str:
    L = ["# Benchmark pe cercetari reale", "",
         f"Evaluator al etichetelor: {evaluator}. Esantioane stratificate; estimarile sunt "
         "ponderate pe straturi, intervalele Wilson sunt pe esantionul brut.", ""]
    L += ["| cercetare | precizie selectie | respingeri gresite | dovezi acoperire valide | "
          "celule acoperite (ajustat) | sprijin concluzii |", "|---|---|---|---|---|---|"]
    for r in results:
        cells = r["cells"]
        total = sum(cells.values()) or 1
        adj = r.get("coverage_adjusted")
        L.append(f"| #{r['run_id']} {r['topic']} | {fmt_metric(r['selection_precision'])} | "
                 f"{fmt_metric(r['false_reject_rate'])} | "
                 f"{fmt_metric(r['coverage_evidence_precision'])} | "
                 f"{cells.get('covered', 0)}/{total}"
                 f"{f' ({adj:.0%})' if adj is not None else ''} | "
                 f"{fmt_metric(r['conclusion_support'])} |")
    for r in results:
        L += ["", f"## #{r['run_id']} {r['topic']}", "", f"Obiectiv: {r['objective']}",
              f"Oprire: {r['stop']} | palnie: {json.dumps(r['funnel'])} | "
              f"afirmatii (1=citat verificat): {json.dumps(r['claims'])}", ""]
        for name in ("selection_precision", "false_reject_rate", "coverage_evidence_precision",
                     "conclusion_support"):
            m = r[name]
            L.append(f"- **{name}**: {fmt_metric(m)}")
            if m:
                for s, (v, n, size) in sorted(m["strata"].items()):
                    L.append(f"  - {s}: {v:.0%} (n={n} din {size})")
        if r["conclusion_independence"]:
            ci = r["conclusion_independence"]
            L.append(f"- surse distincte per concluzie: min {min(ci)}, median "
                     f"{sorted(ci)[len(ci) // 2]}, max {max(ci)}")
    return "\n".join(L) + "\n"


def main():
    global TAG, OUT
    p = argparse.ArgumentParser()
    p.add_argument("--db", default=str(DB))
    p.add_argument("--tag", default="", help="prefix foi de etichete, ex. v3win_")
    p.add_argument("--out", default="")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sheet")
    s.add_argument("run_id", type=int)
    s.add_argument("--n-sel", type=int, default=45)
    s.add_argument("--n-rej", type=int, default=45)
    s.add_argument("--n-cov", type=int, default=30)
    s.add_argument("--seed", type=int, default=7)
    sj = sub.add_parser("judgments", help="salveaza relevanta etichetata pentru refolosire")
    sj.add_argument("run_ids", type=int, nargs="+")
    sc = sub.add_parser("score")
    sc.add_argument("run_ids", type=int, nargs="+")
    sc.add_argument("--evaluator", default="nespecificat")
    a = p.parse_args()
    TAG = a.tag
    OUT = Path(a.out) if a.out else OUT
    store = Store(Path(a.db))
    if a.cmd == "sheet":
        print(sheet(store, a.run_id, a.n_sel, a.n_rej, a.n_cov, a.seed))
    elif a.cmd == "judgments":
        for r in a.run_ids:
            print(r, save_judgments(store, r, LABELS / f"{TAG}run{r}.csv"), "judecati")
    else:
        res = [score_run(store, r) for r in a.run_ids]
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "benchmark.md").write_text(report(res, a.evaluator), encoding="utf-8")
        (OUT / "benchmark.json").write_text(json.dumps(res, indent=1, ensure_ascii=False),
                                            encoding="utf-8")
        print(OUT / "benchmark.md")


if __name__ == "__main__":
    main()
