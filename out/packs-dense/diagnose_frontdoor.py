"""Why are the front-door/do-calculus passages not in packs? Replays build_all with instrumentation. No model calls."""
import json, re, sys
from collections import Counter
from pathlib import Path
from rengine.bench import packs as P
corpus = Path(sys.argv[1]); Q = json.load(open(sys.argv[2], encoding='utf-8'))
pas = P.load_corpus(corpus); idx = P.BM25(pas)
rx = re.compile(r"front[- ]door|do[- ]calculus", re.I)
tgt = [p for p in pas if p.doc in ("126.md", "127.md", "128.md") and rx.search(p.text)]
print("passages in corpus", len(pas), "| target passages (docs 126-128 containing front-door/do-calculus):", len(tgt),
      {d: sum(1 for p in tgt if p.doc == d) for d in ("126.md", "127.md", "128.md")})
print("docs:", {d: next(p.title for p in pas if p.doc == d) for d in ("126.md", "127.md", "128.md")})
ranks = {n: idx.rank(q) for n, q in Q.items()}
pos = {n: {i: r for r, i in enumerate(v)} for n, v in ranks.items()}
fused = {n: P.fuse([ranks[n]]) for n in Q}
print("\nBest target passage per doc: BM25 rank per query (1-based, of", len(pas), "passages); '-' = no query term shared")
for d in ("126.md", "127.md", "128.md"):
    ps = [p for p in tgt if p.doc == d]
    best = min(ps, key=lambda p: min(pos[n].get(p.pid, 10**9) for n in Q))
    print(f"\n{d} pid {best.pid} words {len(best.words)} text starts: {best.text.strip()[:110]!r}")
    for n, q in Q.items():
        r = pos[n].get(best.pid)
        shared = sorted(set(P.terms(q)) & set(best.words))
        print(f"  {n:22s} rank {r + 1 if r is not None else '-':>5}  shared terms: {shared}")
# replay packs at each size to see the fate of the target passages
for T in (8000, 16000, 25000):
    used = set(); fate = {p.pid: [] for p in tgt}
    for n, q in Q.items():
        per, seen, spent = Counter(), [], 0
        for i in fused[n]:
            p = pas[i]
            if i in used: why = "excluded (taken by earlier pack)"
            elif per[p.doc] >= P.PER_DOC_CAP: why = "per-doc cap"
            else:
                sh = P.shingles(p.words)
                if any(len(sh & o) / max(1, len(sh | o)) >= P.DEDUPE_JACCARD for o in seen): why = "dedupe"
                elif spent + P.est_tokens(p.text) > T: why = "budget skip"
                else:
                    why = "TAKEN"; per[p.doc] += 1; seen.append(sh); spent += P.est_tokens(p.text); used.add(i)
            if i in fate:
                fate[i].append((n, fused[n].index(i) + 1, why))
            if spent >= T * 0.98: stop_rank = fused[n].index(i) + 1; break
        else: stop_rank = None
        print(f"[{T}] pack {n}: stopped at fused rank {stop_rank}, {len(per)} docs") if n in ("task", "confounders") else None
    taken = {pid for pid, f in fate.items() if any(w == "TAKEN" for _, _, w in f)}
    print(f"[{T}] target passages taken: {len(taken)}/{len(tgt)}; not in fused list at all: {sum(1 for p in tgt if not any(p.pid in ranks[n] for n in Q))}")
    c = Counter(); 
    for pid, f in fate.items():
        if pid in taken: continue
        reached = [w for _, _, w in f]
        c[reached[0] if reached else "never reached (rank beyond stop point in every pack)"] += 1
    print(f"[{T}] fate of the other {len(tgt)-len(taken)} (first event): {dict(c)}")
print("\nAll 49 target passages: best BM25 rank over the 9 queries (1-based), bucketed")
b = sorted(min(pos[n].get(p.pid, 10**9) for n in Q) + 1 for p in tgt)
print("  ranks (sorted):", [x if x < 10**9 else "none" for x in b])
print("  within top 71 / 90 / 199 of some single query (stop ranks of 8k/16k/25k confounders pack):", sum(x <= 71 for x in b), sum(x <= 90 for x in b), sum(x <= 199 for x in b))
print("\nTarget passages taken at 25k (last replay) and the gold phrases they contain:")
gold = json.load(open(Path(sys.argv[2]).parent / "gold.json", encoding="utf-8"))
for pid, f in fate.items():
    if any(w == "TAKEN" for _, _, w in f):
        t = pas[pid].text.lower()
        print("  pid", pid, pas[pid].doc, [(g["text"], g["text"].lower() in t) for g in gold if g["criterion"] == "bayesian-identification-criteria" and g["doc"] == pas[pid].doc])
