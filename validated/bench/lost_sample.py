"""Esantion aleator din sursele pastrate de LLM dar neretinute de scorul euristic."""
import csv, random, sqlite3
out = []
for db, rid in (("bench/v4_hold.db", 1), ("bench/v4_hold.db", 2), ("bench/v4_smoke.db", 1)):
    d = sqlite3.connect(f"file:{db}?mode=ro", uri=True); d.row_factory = sqlite3.Row
    rows = d.execute(
        "SELECT s.id, s.url, s.title, d.method, substr(d.text,1,6000) text, sc.reason FROM screening sc "
        "JOIN sources s ON s.id=sc.source_id JOIN documents d ON d.source_id=s.id WHERE sc.run_id=? AND "
        "sc.stage='llm' AND sc.decision='keep' AND s.id NOT IN (SELECT source_id FROM selection WHERE run_id=?) "
        "AND s.id NOT IN (SELECT source_id FROM screening WHERE run_id=? AND decision='reject') ORDER BY s.id",
        (rid, rid, rid)).fetchall()
    topic = d.execute("SELECT topic FROM runs WHERE id=?", (rid,)).fetchone()[0]
    for r in random.Random(5).sample(rows, 15):
        t = " ".join((r["text"] or "").split())
        out.append({"db": db, "run": rid, "topic": topic, "source_id": r["id"], "population": len(rows),
                    "llm": r["reason"].split(":")[0], "method": r["method"], "title": r["title"],
                    "url": r["url"], "passage": t[:900], "label": ""})
with open("bench/out_v4/replay/lost_sample.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for i, r in enumerate(out):
    print(f"#{i} [{r['topic'][:8]}|{r['method'][:7]}] {r['title'][:75]} :: {r['passage'][:170]}")
