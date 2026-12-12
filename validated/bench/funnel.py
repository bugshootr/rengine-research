"""Unde se pierd sursele (doar citire): python bench/funnel.py baza.db ..."""
import json, sqlite3, sys, collections
for db in sys.argv[1:]:
    d = sqlite3.connect(f"file:{db}?mode=ro", uri=True); d.row_factory = sqlite3.Row
    for run in d.execute("SELECT id, topic FROM runs ORDER BY id"):
        rid = run["id"]
        rej = {}
        for r in d.execute("SELECT source_id, stage FROM screening WHERE run_id=? AND decision='reject' "
                           "AND (override IS NULL OR override='')", (rid,)):
            rej.setdefault(r[0], r[1])
        llm = {r[0]: r[1].split(":")[0] for r in d.execute(
            "SELECT source_id, reason FROM screening WHERE run_id=? AND stage='llm'", (rid,))}
        allids = [r[0] for r in d.execute("SELECT source_id FROM run_sources WHERE run_id=?", (rid,))]
        docs = {r[0]: r[1] for r in d.execute("SELECT source_id, method FROM documents")}
        ass = {r["source_id"]: r for r in d.execute(
            "SELECT * FROM assessments WHERE run_id=? AND method='combined'", (rid,))}
        rev = {r[0] for r in d.execute("SELECT source_id FROM assessments WHERE run_id=? AND method='llm'", (rid,))}
        sel = {r[0] for r in d.execute("SELECT source_id FROM selection WHERE run_id=?", (rid,))}
        c = collections.Counter(); why = collections.Counter(); byllm = collections.Counter()
        for s in allids:
            if s not in docs: c["1 neextrase (peste buget/prefiltru)"] += 1; continue
            if s in rej: c[f"2 respinse: {rej[s]}"] += 1; continue
            if s in sel:
                c["4 retinute"] += 1; byllm[(llm.get(s, "-"), "retinut")] += 1; continue
            byllm[(llm.get(s, "-"), "pierdut")] += 1
            a = ass.get(s)
            if a is None: c["3 fara scor"] += 1; continue
            k = "evaluat LLM" if s in rev else "neevaluat LLM"
            if (a["relevance"] or 0) < 50: why[(k, "relevanta < 50 (poarta)")] += 1
            else: why[(k, "scor total < prag 40")] += 1
            c["3 pastrate dar neretinute"] += 1
        print(f"\n== {db} #{rid} {run['topic']}: {len(allids)} surse unice")
        for k, v in sorted(c.items()): print(f"   {k}: {v}")
        for k, v in sorted(why.items()): print(f"      din care {k[0]} / {k[1]}: {v}")
        print("   decizia de screening LLM -> soarta:", dict(sorted(byllm.items())))
