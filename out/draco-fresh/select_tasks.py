"""Draws 3 fresh DRACO tasks. Reads only id, domain and problem from each row; the rubric field ('answer') is never
assigned to a variable, printed or written. Method is fixed in SELECTION.md before the draw."""
import json, random, sys
SRC, OUT, EXCLUDE = sys.argv[1], sys.argv[2], "35bc9c48-0853-469d-8bf7-8f6947ec4fb7"
rows = []
with open(SRC, encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        rows.append({"id": row["id"], "domain": row.get("domain", ""), "prompt": row["problem"]})
        del row
cands = [r for r in rows if r["id"] != EXCLUDE]
by = {}
for r in cands: by.setdefault(r["domain"], []).append(r)
domains = sorted(by)
print("rows", len(rows), "excluded", len(rows) - len(cands), "domains", {d: len(by[d]) for d in domains})
rng = random.Random(20261218)
chosen = rng.sample(domains, 3)                      # domains first
picked = [rng.choice(sorted(by[d], key=lambda r: r["id"])) for d in chosen]
json.dump(picked, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("domains drawn", chosen); print([p["id"] for p in picked])
