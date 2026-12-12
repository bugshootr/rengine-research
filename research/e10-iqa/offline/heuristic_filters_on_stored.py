"""E10 Stage 0 probe: what do pretraining-style quality heuristics do to OUR stored sources?

Runs the heuristic (no model, no network) quality filters of datatrove 0.x
(GopherQuality, GopherRepetition, C4Quality, FineWebQuality) on the stored fetched texts and
reports pass rates per source type, and agreement with the stored source-aware LLM review.
It reads databases, writes nothing into them, and keeps nothing but aggregate numbers.

Usage (datatrove[processing] installed in a scratch venv, not in the repo environment):
  python -I heuristic_filters_on_stored.py <db> [<db> ...] > out.txt
Databases: gunzip data/bench__v4_hold.db.gz and data/bench__v4_smoke.db.gz first.
"""
import json
import sqlite3
import statistics as st
import sys
from collections import Counter, defaultdict

from datatrove.data import Document
from datatrove.pipeline.filters import (C4QualityFilter, FineWebQualityFilter,
                                        GopherQualityFilter, GopherRepetitionFilter)

FILTERS = {"gopher_quality": GopherQualityFilter(), "gopher_repetition": GopherRepetitionFilter(),
           "c4_quality": C4QualityFilter(), "fineweb_quality": FineWebQualityFilter()}

rows = []
for path in sys.argv[1:]:
    c = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    q = ("SELECT s.id, s.source_type, d.status, d.method, d.words, d.text, "
         "(SELECT criteria FROM assessments a WHERE a.source_id=s.id AND a.method='llm' LIMIT 1) "
         "FROM sources s JOIN documents d ON d.source_id=s.id WHERE d.words>0")
    for sid, typ, status, method, words, text, crit in c.execute(q):
        rows.append((path, sid, typ, status, method, words, text or "", json.loads(crit) if crit else None))
print(f"documents with text: {len(rows)}")

res = []
for path, sid, typ, status, method, words, text, crit in rows:
    doc = Document(text=text, id=f"{path}:{sid}", metadata={})
    out = {}
    for name, f in FILTERS.items():
        r = f.filter(doc)
        out[name] = (r is True) or (isinstance(r, tuple) and r[0] is True)
        if not out[name] and isinstance(r, tuple):
            out[name + "_reason"] = str(r[1])
    res.append((typ, status, words, out, crit))

def pct(a, b):
    return f"{100*a/b:5.1f}%" if b else "  n/a"

print("\nPass rate per filter, by source type (all documents with text):")
types = sorted({r[0] for r in res}, key=lambda t: -sum(1 for r in res if r[0] == t))
print(f"{'type':11s}{'n':>5s}" + "".join(f"{n[:16]:>18s}" for n in FILTERS) + f"{'all four':>10s}")
for t in types:
    rs = [r for r in res if r[0] == t]
    line = f"{t:11s}{len(rs):5d}"
    for n in FILTERS:
        line += f"{pct(sum(1 for r in rs if r[3][n]), len(rs)):>18s}"
    line += f"{pct(sum(1 for r in rs if all(r[3][n] for n in FILTERS)), len(rs)):>10s}"
    print(line)

print("\nTop failure reasons (any filter):")
reasons = Counter()
for r in res:
    for k, v in r[3].items():
        if k.endswith("_reason"):
            reasons[(k.replace("_reason", ""), v)] += 1
for (n, v), k in reasons.most_common(12):
    print(f"  {k:4d}  {n}: {v}")

# agreement with the stored source-aware review on the same documents
paired = [(r, r[4]) for r in res if r[4]]
print(f"\nDocuments that also have a stored LLM review: {len(paired)}")
if paired:
    def mean_crit(sel, key):
        v = [r[4][key] for r in sel if key in r[4]]
        return st.mean(v) * 10 if v else float("nan")
    allpass = [r for r, _ in paired if all(r[3][n] for n in FILTERS)]
    anyfail = [r for r, _ in paired if not all(r[3][n] for n in FILTERS)]
    print(f"{'':28s}{'n':>5s}{'depth':>8s}{'evidence':>10s}{'expertise':>11s}")
    for label, sel in (("pass all four filters", allpass), ("fail at least one", anyfail)):
        print(f"  {label:26s}{len(sel):5d}{mean_crit(sel,'depth'):8.2f}{mean_crit(sel,'evidence'):10.2f}{mean_crit(sel,'expertise'):11.2f}")
    # high-evidence documents rejected by the heuristics
    hi = [r for r, _ in paired if r[4].get("evidence", 0) >= 0.7]
    print(f"\nDocuments with LLM evidence >= 7: {len(hi)}; failing at least one heuristic filter: "
          f"{sum(1 for r in hi if not all(r[3][n] for n in FILTERS))} "
          f"({pct(sum(1 for r in hi if not all(r[3][n] for n in FILTERS)), len(hi))})")
    by = defaultdict(lambda: [0, 0])
    for r in hi:
        by[r[0]][0] += 1
        by[r[0]][1] += (not all(r[3][n] for n in FILTERS))
    for t, (n, f) in sorted(by.items(), key=lambda kv: -kv[1][0]):
        print(f"    {t:11s} high-evidence n={n:3d} rejected={f:3d}")
