"""Descriptive look at the stored source-aware review (R0) answers. No LLM, no network, read-only.

Usage: python -I analyze_stored_reviews.py <repo_root>

Joins each stored review answer to the prompt entry it answered (source type, extraction label,
domain) and reports: score distributions, correlations between criteria (halo), and mean scores
by source type. Source type is confounded with true quality here, so differences are NOT a bias
estimate; they show only how large the origin pattern in R0 is, which the benchmark must separate
into content and origin. Standard library only.
"""
import json
import math
import re
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

root = Path(sys.argv[1])
CRIT = ["relevance", "depth", "evidence", "expertise", "independence"]
recs = []
for f in sorted((root / "validated/bench/out_v4").glob("**/llm/review_[0-9][0-9].md")):
    txt = f.read_text(encoding="utf-8")
    m = re.search(r"LOT \d+/\d+ \(cercetarea #\d+, sarcina review\)\n\n", txt)
    meta = {}
    for ent in txt[m.end():].split("\n\n---\n\n"):
        ent = re.sub(r"^-{3}\n\n", "", ent)
        mm = re.match(r"\[(\d+)\] (.*)\nURL: (.*)\nTip: (\S+) \| extragere: (\S+) \| (\d+) cuvinte", ent, re.S)
        if mm:
            sid, title, url, typ, extr, words = mm.groups()
            meta[int(sid)] = dict(type=typ, extr=extr, words=int(words),
                                  domain=urlparse(url.strip()).netloc.lower().removeprefix("www."),
                                  topic=f.parts[-3])
    a = f.with_name(f.name.replace(".md", ".answer.md"))
    if not a.exists():
        continue
    for b in re.findall(r"```(?:json)?\s*(.*?)```", a.read_text(encoding="utf-8"), re.S):
        try:
            items = json.loads(b)
        except ValueError:
            continue
        for it in items:
            sid = int(it["id"])
            if sid in meta and all(isinstance(it.get(c), (int, float)) for c in CRIT):
                recs.append({**meta[sid], **{c: it[c] for c in CRIT}})

print(f"joined records: {len(recs)}")

def spearman(x, y):
    def rank(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")

print("\nscore distribution (0-10):")
for c in CRIT:
    v = [r[c] for r in recs]
    hist = {k: sum(1 for x in v if x == k) for k in range(0, 11)}
    print(f"  {c:12s} mean={st.mean(v):.2f} sd={st.pstdev(v):.2f} distinct={len(set(v))} "
          f"share in 6-8={sum(1 for x in v if 6 <= x <= 8)/len(v):.0%}")
print("\nSpearman between criteria (halo check):")
print("              " + " ".join(f"{c[:5]:>6s}" for c in CRIT))
for a in CRIT:
    print(f"  {a:12s}" + " ".join(f"{spearman([r[a] for r in recs], [r[b] for r in recs]):6.2f}" for b in CRIT))

print("\nmean score by source type (n; confounded with true quality):")
by = defaultdict(list)
for r in recs:
    by[r["type"]].append(r)
print(f"  {'type':10s} {'n':>4s} " + " ".join(f"{c[:6]:>7s}" for c in CRIT))
for t, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print(f"  {t:10s} {len(rs):4d} " + " ".join(f"{st.mean(r[c] for r in rs):7.2f}" for c in CRIT))

print("\nmean score by extraction label:")
by = defaultdict(list)
for r in recs:
    by[r["extr"]].append(r)
for t, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print(f"  {t:10s} {len(rs):4d} " + " ".join(f"{st.mean(r[c] for r in rs):7.2f}" for c in CRIT))

# length as a confound: Spearman between words and each criterion
print("\nSpearman(words in full text, criterion):",
      {c: round(spearman([r['words'] for r in recs], [r[c] for r in recs]), 2) for c in CRIT})
# how much of expertise/independence variance is explained by source type alone (eta^2)
def eta2(key, c):
    allv = [r[c] for r in recs]; m = st.mean(allv)
    groups = defaultdict(list)
    for r in recs:
        groups[r[key]].append(r[c])
    ssb = sum(len(g) * (st.mean(g) - m) ** 2 for g in groups.values())
    sst = sum((x - m) ** 2 for x in allv)
    return ssb / sst if sst else float("nan")
print("variance share explained by source type (eta^2):", {c: round(eta2('type', c), 2) for c in CRIT})
