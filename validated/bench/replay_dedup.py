"""Experiment controlat: acelasi corpus stocat, deduplicarea rulata cu/fara cele doua corectii.

Brate: vechi | doar_blocaj (paginile de blocaj redevin fragment) | doar_min_cuvinte | corectat.
Totul altceva ramane fix (aceleasi documente, aceleasi decizii de filtrare si LLM, fara retea
si fara apeluri LLM). Lucreaza pe copii temporare ale bazelor.
    python bench/replay_dedup.py bench/v4_hold_preLLM.db bench/v4_hold.db ...
"""
import csv, json, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rengine.config import load_profile
from rengine.embed import EmbeddingIndex, get_embedder
from rengine.extract import is_block_page
from rengine.screen import Screener
from rengine.store import Store
from rengine.cli import rescore

ARMS = {"vechi": (False, 0), "doar_blocaj": (True, 0), "doar_min_cuvinte": (False, 80),
        "corectat": (True, 80)}
DEDUP_KINDS = ("duplicate_of", "near_duplicate_of", "semantic_duplicate_of", "overlaps_with",
               "derived_from")


def replay(db, run_id, fix_block, min_words, emb, tmp, refilter=False):
    copy = Path(tmp) / f"{Path(db).stem}_{run_id}_{int(fix_block)}_{min_words}_{int(refilter)}.db"
    shutil.copy(db, copy)
    st = Store(copy)
    cfg = load_profile(None)
    cfg["screen"]["semantic_min_words"] = min_words
    original = {r["source_id"] for r in st.q(
        "SELECT source_id FROM screening WHERE run_id=? AND stage='dedup' AND decision='reject'", (run_id,))}
    st.x("DELETE FROM screening WHERE run_id=? AND stage='dedup'", (run_id,))
    st.x(f"DELETE FROM relations WHERE run_id=? AND kind IN ({','.join('?' * len(DEDUP_KINDS))})",
         (run_id, *DEDUP_KINDS))
    blocked = []
    for d in st.q("SELECT d.source_id, d.text FROM documents d JOIN run_sources rs ON "
                  "rs.source_id=d.source_id WHERE rs.run_id=? AND d.method!='snippet'", (run_id,)):
        if is_block_page(d["text"] or ""):
            blocked.append(d["source_id"])
    if fix_block:
        for sid in blocked:
            sn = st.one("SELECT snippet FROM raw_results WHERE source_id=? ORDER BY length(snippet) "
                        "DESC LIMIT 1", (sid,))
            text = sn["snippet"] if sn else ""
            st.x("UPDATE documents SET status='failed', reason='pagina_blocaj', method='snippet', "
                 "text=?, words=? WHERE source_id=?", (text, len((text or '').split()), sid))
    st.commit()
    run = st.run(run_id)
    index = EmbeddingIndex(st, emb)
    subs = [(s["id"], s["label"]) for s in st.subdirections(run_id)]
    scr = Screener(cfg, st, run_id, index, run["objective"], subs, run["topic"])
    if refilter and blocked:     # corectia completa: relevanta se judeca pe fragment, nu pe zid
        st.x(f"DELETE FROM screening WHERE run_id=? AND stage='content' AND source_id IN "
             f"({','.join('?' * len(blocked))})", (run_id, *blocked))
        scr.postscreen()
    scr.dedup()
    rejected = {r["source_id"] for r in st.q(
        "SELECT source_id FROM screening WHERE run_id=? AND stage='dedup' AND decision='reject'", (run_id,))}
    info = rescore(st, cfg, run_id, emb)
    selected = {r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=?", (run_id,))}
    cells = {r["status"]: r["n"] for r in st.q(
        "SELECT status, COUNT(*) n FROM coverage WHERE run_id=? AND iteration="
        "(SELECT MAX(iteration) FROM coverage WHERE run_id=?) GROUP BY status", (run_id, run_id))}
    meta = {r["id"]: dict(r) for r in st.q(
        "SELECT s.id, s.url, s.title, (SELECT snippet FROM raw_results r WHERE r.source_id=s.id "
        "ORDER BY length(snippet) DESC LIMIT 1) snippet FROM sources s")}
    st.db.close()
    return {"rejected": rejected, "selected": selected, "covered": cells.get("covered", 0),
            "original": original, "blocked": len(blocked), "meta": meta, "rescore": info}


def main():
    emb = get_embedder("auto")
    out, recovered_rows = [], []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for db in sys.argv[1:]:
            st = Store(db)
            runs = [(r["id"], r["topic"]) for r in st.q("SELECT id, topic FROM runs ORDER BY id")]
            st.db.close()
            for run_id, topic in runs:
                res = {a: replay(db, run_id, fb, mw, emb, tmp) for a, (fb, mw) in ARMS.items()}
                old = res["vechi"]
                row = {"db": Path(db).stem, "run": run_id, "topic": topic, "pagini_blocaj": old["blocked"],
                       "vechi_identic_cu_originalul": len(old["rejected"] ^ old["original"]) == 0,
                       "diferenta_fata_de_original": len(old["rejected"] ^ old["original"])}
                for a, r in res.items():
                    row[a] = {"respinse_dedup": len(r["rejected"]),
                              "recuperate": len(old["rejected"] - r["rejected"]),
                              "nou_respinse": len(r["rejected"] - old["rejected"]),
                              "retinute": len(r["selected"]), "celule_acoperite": r["covered"]}
                full = replay(db, run_id, True, 80, emb, tmp, refilter=True)
                res["corectat_cu_refiltrare"] = full
                row["corectat_cu_refiltrare"] = {
                    "respinse_dedup": len(full["rejected"]),
                    "recuperate": len(old["rejected"] - full["rejected"]),
                    "retinute": len(full["selected"]), "celule_acoperite": full["covered"],
                    "recuperate_retinute": len((old["rejected"] - full["rejected"]) & full["selected"])}
                out.append(row)
                new = res["corectat_cu_refiltrare"]
                for sid in sorted(old["rejected"] - new["rejected"]):
                    m = new["meta"][sid]
                    recovered_rows.append({"db": Path(db).stem, "run": run_id, "source_id": sid,
                                           "selected_after": int(sid in new["selected"]),
                                           "title": m["title"], "url": m["url"],
                                           "snippet": " ".join((m["snippet"] or "").split())[:400],
                                           "label": ""})
                print(json.dumps(row, ensure_ascii=False), flush=True)
    d = ROOT / "bench" / "out_v4" / "replay"
    d.mkdir(parents=True, exist_ok=True)
    (d / "replay.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(d / "recovered.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(recovered_rows[0]))
        w.writeheader(); w.writerows(recovered_rows)
    print(len(recovered_rows), "surse recuperate ->", d / "recovered.csv")


if __name__ == "__main__":
    main()
