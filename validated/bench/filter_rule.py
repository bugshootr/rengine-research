"""Calibreaza si verifica regula "doar gunoi" pentru prefiltru si filtrul pe continut.

Regula: o sursa e respinsa local DOAR daca (a) nu e ancorata in termenii subiectului si
(b) relevanta semantica e sub un prag mic (nivel de fond). Altfel ramane (eventual ca
"ambigua", pentru screening LLM).

  python bench/filter_rule.py features      # calculeaza semnalele pe copii ale bazelor
  python bench/filter_rule.py calibrate     # grila de parametri DOAR pe temele de calibrare
  python bench/filter_rule.py check A R1 R2 # aplica parametrii alesi pe temele noi (holdout)

Masuri, separat pentru prefiltru (titlu+fragment) si filtrul pe continut:
  recuperare = cate dintre respingerile gresite etichetate ar fi pastrate (tinta >= 95%)
  retinere_gunoi = cate dintre respingerile corecte etichetate raman respinse
  incarcare = cate surse respinse azi (toate, nu doar etichetate) ar ajunge la LLM
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine.anchors import Anchors  # noqa: E402
from rengine.embed import EmbeddingIndex, get_embedder  # noqa: E402
from rengine.plan import subdirection_query_text  # noqa: E402
from rengine.screen import Screener  # noqa: E402
from rengine.store import Store  # noqa: E402

B = ROOT / "bench"
LABELS = B / "labels"
OUT = B / "out_v3"
# (baza, prefix foaie, embedder, set)
SETS = [
    ("bench_v2.db", "v2_run{}.csv", "auto", "cal"),
    ("v3_cal_win.db", "v3win_run{}.csv", "auto", "cal"),
    ("v3_cal_and.db", "v3and_run{}.csv", "lexical", "cal"),
    ("v3_hold_win.db", "hw_run{}.csv", "auto", "hold"),
]
FEAT = OUT / "filter_features.jsonl"


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return p, max(0.0, c - h), min(1.0, c + h)


def sheet_labels(name: str, run_id: int) -> dict[int, str]:
    p = LABELS / name.format(run_id)
    out = {}
    if not p.exists():
        return out
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        if r["kind"] == "rejected" and r["label"] in ("false_reject", "correct"):
            out[int(r["source_id"])] = r["label"]
    return out


def features():
    rows_out = []
    tmp = Path(tempfile.mkdtemp(prefix="filter_rule_"))
    for db, sheet, emb, which in SETS:
        src = B / db
        if not src.exists():
            continue
        copy = tmp / db
        shutil.copy(src, copy)
        for ext in ("-wal", "-shm"):
            if Path(str(src) + ext).exists():
                shutil.copy(str(src) + ext, str(copy) + ext)
        store = Store(copy)
        index = EmbeddingIndex(store, get_embedder(emb))
        for run in store.q("SELECT * FROM runs ORDER BY id"):
            rid = run["id"]
            cfg = json.loads(run["config"])
            subs_rows = store.subdirections(rid)
            subs = [(s["id"], subdirection_query_text(run["topic"], s["label"]) + ". " +
                     (s["description"] or "")) for s in subs_rows]
            scr = Screener(cfg, store, rid, index, run["objective"], subs)
            anc = Anchors(run["topic"], run["objective"], [s["label"] for s in subs_rows])
            labels = sheet_labels(sheet, rid)
            rej = store.q(
                "SELECT sc.source_id, sc.stage, sc.reason, s.title, s.url, rs.origin, "
                "(SELECT group_concat(snippet, ' ') FROM (SELECT snippet FROM raw_results r "
                " WHERE r.source_id=s.id ORDER BY length(snippet) DESC LIMIT 2)) AS snip, "
                "d.text FROM screening sc JOIN sources s ON s.id=sc.source_id "
                "JOIN run_sources rs ON rs.run_id=sc.run_id AND rs.source_id=sc.source_id "
                "LEFT JOIN documents d ON d.source_id=sc.source_id "
                "WHERE sc.run_id=? AND sc.decision='reject' AND sc.stage IN ('pre','content') "
                "AND sc.reason IN ('irelevant_fragment','irelevant_continut')", (rid,))
            for r in rej:
                short = f"{r['title'] or ''}. {r['snip'] or ''}"
                if r["stage"] == "pre":
                    rel, _, raw = scr.relevance_of(index.encode([short])[0], short=True)
                    a = anc.score(short)
                else:
                    rel, _, raw = scr.text_relevance(r["title"], r["text"] or "")
                    a = anc.score(f"{r['title'] or ''} {(r['text'] or '')[:20000]}")
                rows_out.append({"set": which, "db": db, "run": rid, "sid": r["source_id"],
                                 "stage": r["stage"], "rel": rel, "raw": raw,
                                 "empty": not (r["snip"] or "").strip() and r["stage"] == "pre",
                                 "origin": r["origin"], "url": r["url"],
                                 "label": labels.get(r["source_id"], ""),
                                 "title": (r["title"] or "")[:90], **a})
            print(f"{db} #{rid}: {len(rej)} respingeri, {len(labels)} etichetate", flush=True)
        store.close()
    FEAT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows_out),
                    encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"-> {FEAT} ({len(rows_out)} randuri)")


def is_forum(r):
    u = r["url"] or ""
    return any(d in u for d in ("reddit.com", "news.ycombinator", "stackexchange", "/forum"))


def still_rejected(r, A, R_pre, R_con, obj_hits=2):
    """True = regula noua o respinge in continuare (gunoi evident)."""
    if r["stage"] == "pre" and (r["empty"] or is_forum(r)):
        return False
    anchored = r["topic_frac"] >= A or r["obj_hits"] >= obj_hits
    thr = R_pre if r["stage"] == "pre" else R_con
    return (not anchored) and r["rel"] < thr


def evaluate(rows, A, R_pre, R_con, obj_hits=2):
    out = {}
    for stage in ("pre", "content"):
        rs = [r for r in rows if r["stage"] == stage]
        fr = [r for r in rs if r["label"] == "false_reject"]
        ok = [r for r in rs if r["label"] == "correct"]
        rec = sum(1 for r in fr if not still_rejected(r, A, R_pre, R_con, obj_hits))
        keep_junk = sum(1 for r in ok if still_rejected(r, A, R_pre, R_con, obj_hits))
        load = sum(1 for r in rs if not still_rejected(r, A, R_pre, R_con, obj_hits))
        out[stage] = {"recovered": rec, "false_rejects": len(fr), "junk_kept_rejected": keep_junk,
                      "correct_rejects": len(ok), "to_llm": load, "rejected_today": len(rs)}
    return out


def load(which):
    return [json.loads(l) for l in FEAT.read_text(encoding="utf-8").splitlines()
            if l.strip() and json.loads(l)["set"] == which]


def calibrate():
    rows = load("cal")
    grid = []
    for A in (0.34, 0.5, 0.67, 1.01):
        for oh in (1, 2, 3, 99):
            for R_pre in (0.0, 0.02, 0.05, 0.1, 0.2):
                for R_con in (0.0, 0.05, 0.1, 0.2, 0.32):
                    ev = evaluate(rows, A, R_pre, R_con, oh)
                    fr = sum(ev[s]["false_rejects"] for s in ev)
                    rec = sum(ev[s]["recovered"] for s in ev)
                    ok = sum(ev[s]["correct_rejects"] for s in ev)
                    kept = sum(ev[s]["junk_kept_rejected"] for s in ev)
                    load_ = sum(ev[s]["to_llm"] for s in ev)
                    grid.append((rec / max(1, fr), kept / max(1, ok), -load_, A, oh, R_pre,
                                 R_con, ev))
    ok_grid = [g for g in grid if g[0] >= 0.95]
    ok_grid.sort(key=lambda g: (g[1], g[2]), reverse=True)
    print("Cele mai bune combinatii cu recuperare >= 95% (calibrare):")
    for g in ok_grid[:8]:
        print(f"  A={g[3]} obj_hits>={g[4]} R_pre={g[5]} R_con={g[6]} | recuperare {g[0]:.0%} | "
              f"gunoi inca respins {g[1]:.0%} | surse in plus la LLM {-g[2]}")
    best = ok_grid[0] if ok_grid else max(grid, key=lambda g: (g[0], g[1]))
    print("ALES:", json.dumps({"A": best[3], "obj_hits": best[4], "R_pre": best[5],
                               "R_con": best[6]}))
    report("calibrare", rows, *best[3:7])


def report(name, rows, A, oh, R_pre, R_con):
    ev = evaluate(rows, A, R_pre, R_con, oh)
    lines = [f"## {name}: A={A}, obj_hits>={oh}, R_pre={R_pre}, R_con={R_con}", "",
             "| etapa | respingeri gresite recuperate | gunoi inca respins | "
             "respinse azi -> trimise la LLM |", "|---|---|---|---|"]
    for s, e in ev.items():
        p, lo, hi = wilson(e["recovered"], e["false_rejects"])
        q, lo2, hi2 = wilson(e["junk_kept_rejected"], e["correct_rejects"])
        lines.append(f"| {s} | {e['recovered']}/{e['false_rejects']} ({p:.0%}, IC95 {lo:.0%}-"
                     f"{hi:.0%}) | {e['junk_kept_rejected']}/{e['correct_rejects']} ({q:.0%}, "
                     f"IC95 {lo2:.0%}-{hi2:.0%}) | {e['to_llm']}/{e['rejected_today']} |")
    miss = [r for r in rows if r["label"] == "false_reject"
            and still_rejected(r, A, R_pre, R_con, oh)]
    if miss:
        lines += ["", "Respingeri gresite pe care regula tot le-ar respinge:"]
        lines += [f"- [{r['stage']}] {r['title']} (rel {r['rel']:.2f}, termeni subiect "
                  f"{r['topic_frac']:.0%}, obiectiv {r['obj_hits']})" for r in miss]
    txt = "\n".join(lines) + "\n"
    print(txt)
    with open(OUT / "filter_rule.md", "a", encoding="utf-8") as f:
        f.write(txt + "\n")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "features":
        features()
    elif cmd == "calibrate":
        (OUT / "filter_rule.md").write_text("# Regula \"doar gunoi\" pentru filtre\n\n",
                                            encoding="utf-8")
        calibrate()
    elif cmd == "check":
        A, oh, R_pre, R_con = float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), \
            float(sys.argv[5])
        report("verificare pe temele noi (neatinse la calibrare)", load("hold"), A, oh, R_pre,
               R_con)
