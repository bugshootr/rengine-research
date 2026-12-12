"""Corpusul experimentului: copii ale bazelor stocate, cu corectia PubMed, fara retea si fara LLM.
Motorul (rengine/) NU este modificat. Scorurile sunt doar euristice (fara evaluarea LLM),
ca in momentul in care s-ar face prioritizarea."""
import csv, json, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "bench"))
from rengine.config import load_profile
from rengine.embed import EmbeddingIndex, get_embedder
from rengine.store import Store
from rengine.cli import rescore
from rengine.rerank import rerank_run
from rengine.util import registrable
from replay_dedup import replay

RUNS = (("standing", "bench/v4_hold.db", 1), ("heatpump", "bench/v4_hold.db", 2),
        ("creatine", "bench/v4_smoke.db", 1))
WORK = HERE / "work"


def origin(url, stype):
    d = registrable((url.split("/") + ["", "", ""])[2])
    if d == "reddit.com": return "reddit"
    if d in ("youtube.com", "youtu.be"): return "youtube"
    if d == "github.com": return "github"
    if stype == "academic": return "academic"
    if stype in ("forum", "qa"): return "other forums"
    return "web"


def build():
    WORK.mkdir(exist_ok=True)
    emb = get_embedder("auto")
    cfg = load_profile(None)
    rows = []
    for name, db, rid in RUNS:
        replay(str(ROOT / db), rid, True, 80, emb, WORK, refilter=True)
        path = WORK / f"{Path(db).stem}_{rid}_1_80_1.db"
        st = Store(path)
        rr = rerank_run(st, cfg, rid, EmbeddingIndex(st, emb).encode,
                        [dict(r) for r in st.q("SELECT s.id AS source_id, s.url, s.title, s.source_type, d.text, rs.rerank "
                         "FROM run_sources rs JOIN sources s ON s.id=rs.source_id JOIN documents d ON "
                         "d.source_id=s.id WHERE rs.run_id=? AND rs.rerank IS NULL", (rid,))])
        print(name, "rerank nou:", rr)
        # scoruri doar euristice
        st.x("DELETE FROM assessments WHERE run_id=?", (rid,))
        st.commit()
        rescore(st, cfg, rid, emb)
        heur = {r["source_id"]: r["total"] for r in st.q(
            "SELECT source_id, total FROM assessments WHERE run_id=? AND method='combined'", (rid,))}
        rej = {}
        for r in st.q("SELECT source_id, stage, reason FROM screening WHERE run_id=? AND decision='reject' "
                      "AND (override IS NULL OR override='')", (rid,)):
            rej.setdefault(r["source_id"], f"{r['stage']}:{r['reason'].split(':')[0]}")
        llm = {r["source_id"]: r["reason"].split(":")[0] for r in st.q(
            "SELECT source_id, reason FROM screening WHERE run_id=? AND stage='llm'", (rid,))}
        for r in st.q("SELECT s.id, s.url, s.title, s.source_type, rs.rerank, d.text, d.method, "
                      "(SELECT snippet FROM raw_results x WHERE x.source_id=s.id ORDER BY length(snippet) "
                      "DESC LIMIT 1) snip FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
                      "LEFT JOIN documents d ON d.source_id=s.id WHERE rs.run_id=?", (rid,)):
            sid = r["id"]
            if r["method"] is None and sid not in rej:
                continue                     # neextrase din cauza bugetului: neafectate de prag
            text = " ".join((r["text"] or "").split())
            if len(text.split()) < 60:
                text = " ".join((r["snip"] or "").split()) or text
            rows.append({"run": name, "source_id": sid, "url": r["url"], "title": r["title"],
                         "origin": origin(r["url"], r["source_type"]), "rejected": rej.get(sid, ""),
                         "llm": llm.get(sid, ""), "heur": heur.get(sid), "rerank": r["rerank"],
                         "text": text[:600]})
        st.db.close()
    with open(HERE / "corpus.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False)
    import collections
    print(len(rows), "randuri", dict(collections.Counter((r["run"], bool(r["rejected"])) for r in rows)))


if __name__ == "__main__":
    build()
