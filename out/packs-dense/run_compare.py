"""Build + recall at 8k/16k/25k with and without --dense on the same gold. Settings were fixed before measuring:
equal-weight RRF of BM25 and cosine rank (top 300) from model2vec potion-multilingual-128M (local, offline)."""
import json, subprocess, sys, time, glob, os
corpus, Q, G, OUT = sys.argv[1:5]
gold = json.load(open(G, encoding='utf-8')); rows = []
for T in (8000, 16000, 25000):
    for mode in ("bm25", "dense"):
        d = f"{OUT}/packs-{T}-{mode}"
        cmd = [sys.executable, "-m", "rengine.bench.packs", "build", "--corpus", corpus, "--queries", Q, "--out", d, "--pack-tokens", str(T)]
        if mode == "dense": cmd.append("--dense")
        t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True); secs = time.time() - t
        if r.returncode: print(r.stderr[-800:]); sys.exit(1)
        s = json.load(open(d + "/summary.json"))
        rec = json.loads(subprocess.run([sys.executable, "-m", "rengine.bench.packs", "recall", "--packs", d, "--gold", G], capture_output=True, text=True).stdout)
        json.dump(rec, open(f"{OUT}/recall-{T}-{mode}.json", "w"), indent=1)
        hit = {i["id"]: i["hit"] for i in rec["items"]}; crit = {}
        for g in gold: crit.setdefault(g["criterion"], []).append(hit[g["id"]])
        docs = set(); npass = 0
        for f in glob.glob(d + "/pack-*.json"):
            ps = json.load(open(f, encoding="utf-8"))["passages"]; npass += len(ps); docs |= {p["doc"] for p in ps}
        rows.append(dict(T=T, mode=mode, secs=round(secs, 1), items=f"{rec['hits']}/{rec['gold']}", crit=f"{sum(any(v) for v in crit.values())}/{len(crit)}",
                         crit_detail={c: sum(v) for c, v in crit.items()}, docs=len(docs), passages=npass, tokens=s["pack_tokens_total"], dense=s["dense"]))
        print(rows[-1], flush=True)
json.dump(rows, open(OUT + "/comparison.json", "w"), indent=1)
