"""Part B of PLAN.md: DRACO burned-corpus sanity runs (no decision input). Models used: cached only."""
import json, subprocess, sys, time, glob, platform, os
corpus, Q, G, OUT = sys.argv[1:5]
gold = json.load(open(G, encoding="utf-8"))
CFG = {"bm25": [], "m2v": ["--dense"], "m2v+ce": ["--dense", "--rerank"], "ce-only": ["--rerank"],
       "bm25-chunk150": ["--chunk-words", "150"], "bm25-chunk300": ["--chunk-words", "300"], "bm25-chunk500": ["--chunk-words", "500"],
       "bm25-perdoc2": ["--per-doc", "2"], "bm25-perdoc8": ["--per-doc", "8"]}
if len(sys.argv) > 5: CFG.update(json.loads(sys.argv[5]))
rows = []
for name, extra in CFG.items():
    for T in (8000, 16000, 25000):
        d = f"{OUT}/draco/{name}-{T}"
        t = time.time()
        r = subprocess.run([sys.executable, "-m", "rengine.bench.packs", "build", "--corpus", corpus, "--queries", Q, "--out", d, "--pack-tokens", str(T), *extra], capture_output=True, text=True)
        secs = time.time() - t
        if r.returncode: rows.append(dict(config=name, T=T, error=r.stderr[-300:])); print(rows[-1]); continue
        rec = json.loads(subprocess.run([sys.executable, "-m", "rengine.bench.packs", "recall", "--packs", d, "--gold", G], capture_output=True, text=True).stdout)
        hit = {i["id"]: i["hit"] for i in rec["items"]}; crit = {}
        for g in gold: crit.setdefault(g["criterion"], []).append(hit[g["id"]])
        docs = set()
        for f in glob.glob(d + "/pack-*.json"): docs |= {p["doc"] for p in json.load(open(f, encoding="utf-8"))["passages"]}
        rows.append(dict(config=name, T=T, criteria=sum(any(v) for v in crit.values()), items=rec["hits"], docs=len(docs), seconds=round(secs, 1)))
        print(rows[-1], flush=True)
        for f in glob.glob(d + "/pack-*.md"): os.remove(f)      # keep json only, repo size
json.dump({"rows": rows, "cores": os.cpu_count(), "platform": platform.platform()}, open(OUT + "/draco-sanity.json", "w"), indent=1)
