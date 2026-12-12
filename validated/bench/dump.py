"""Afiseaza compact randurile neetichetate: python bench/dump.py foaie.csv tip [chars]"""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
n = int(sys.argv[3]) if len(sys.argv) > 3 else 220
for i, r in enumerate(rows):
    if r["kind"] == sys.argv[2] and not r["label"]:
        p = " ".join(r["passage"].split())
        ctx = f" <{r['context'][:60]}>" if r["kind"] != "selected" else ""
        print(f"#{i} {r['title'][:90]}{ctx} :: {p[:n]}")
