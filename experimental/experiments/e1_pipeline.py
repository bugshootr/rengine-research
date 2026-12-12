"""E1 cap la cap: aceleasi trei rulari stocate, trecute prin acelasi flux offline, o data cu
extragerea actuala (pagina PubMed blocata -> fragment) si o data cu rezumatele din API.
Singura diferenta intre variante sunt documentele PubMed."""
import collections, json, shutil, statistics, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))
exec(open(ROOT / "experiments" / "replay_keepall.py", encoding="utf-8").read().rsplit("\nmain()", 1)[0])
from rengine import pubmed
from rengine.embed import EmbeddingIndex
from rengine.extract import Extractor
from rengine.net import Http
from rengine.screen import Screener

emb = get_embedder("auto")
total = collections.defaultdict(collections.Counter)
words = {"A": [], "B": []}
cells = collections.Counter()
fetch_seconds, requests = 0.0, 0
for name, stem, rid in RUNS:
    base = prepare(name, stem, rid)
    for variant in "AB":
        path = base.with_name(f"e1_{name}_{variant}.db")
        for f in path.parent.glob(path.name + "*"):
            f.unlink()
        shutil.copy(base, path)
        st = Store(path)
        cfg = json.loads(st.run(rid)["config"])
        cfg["select"] = dict(load_profile(None)["select"])
        cfg["select"]["order"] = "fusion"
        cfg["sources"] = {**load_profile(None)["sources"], **cfg["sources"]}
        st.x("UPDATE runs SET config=? WHERE id=?", (json.dumps(cfg), rid))
        pm = [dict(r) for r in st.q("SELECT s.id, s.url, s.domain, s.source_type, d.status FROM run_sources rs "
                                    "JOIN sources s ON s.id=rs.source_id JOIN documents d ON d.source_id=s.id "
                                    "WHERE rs.run_id=?", (rid,)) if pubmed.pmid_of(r["url"])]
        todo = [s for s in pm if s["status"] != "complete"]
        if variant == "B":
            ex = Extractor(cfg, st, Http(cfg["network"]))
            t = time.time()
            ex.run(todo)
            fetch_seconds += time.time() - t
            requests += ex.pubmed.requests
        ids = [s["id"] for s in pm]
        for s in ids:
            st.x("DELETE FROM screening WHERE run_id=? AND source_id=? AND stage IN ('content','dedup') "
                 "AND (override IS NULL OR override='')", (rid, s))
        run = st.run(rid)
        subs = [(r["id"], r["label"]) for r in st.subdirections(rid)]
        scr = Screener(cfg, st, rid, EmbeddingIndex(st, emb), run["objective"], subs, run["topic"])
        scr.postscreen()
        scr.dedup()
        st.commit()
        res = rescore(st, cfg, rid, emb)
        cells[variant] += int(res["coverage"].split("/")[0])
        for s in todo:
            d = st.one("SELECT words, method FROM documents WHERE source_id=?", (s["id"],))
            snip = st.one("SELECT MAX(length(snippet) - length(replace(snippet,' ',''))+1) n FROM raw_results "
                          "WHERE source_id=?", (s["id"],))["n"] or 0
            words[variant].append(d["words"] if d["method"] != "snippet" else snip)
        sel = [r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=? ORDER BY rank", (rid,))]
        total[variant, "retinute"].update(measure(name, st, rid, sel))
        for k in (60, 150):
            total[variant, f"primele {k}"].update(measure(name, st, rid, sel[:k]))
        setids = set(ids)
        for k in (60, 150, len(sel)):
            key = "retinute" if k == len(sel) else f"primele {k}"
            total[variant, key]["pubmed"] += sum(i in setids for i in sel[:k])
        total[variant, "retinute"]["pubmed_total"] += len(ids)
        total[variant, "retinute"]["pubmed_fara_text_integral"] += len(todo)
        st.db.close()

print(f"cereri API {requests}, timp {fetch_seconds:.1f} s")
for v in "AB":
    w = words[v]
    print(v, f"surse PubMed fara text integral: {len(w)} | >=80 cuvinte: {sum(x >= 80 for x in w)} | "
             f"mediana cuvinte: {statistics.median(w)} | total cuvinte: {sum(w)} | celule acoperite: {cells[v]}/147")
    for (vv, k), c in total.items():
        if vv == v:
            print("   ", k, dict(c), f"precizie {c['weighted_precision'] / max(1, c['n'] - c['unlabelled']):.1%}")
