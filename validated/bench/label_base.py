"""Eticheteaza foile base_*.csv dupa coloana i: python bench/label_base.py foaie "1:relevant,3:partial" """
import csv, sys
path, spec = sys.argv[1], sys.argv[2]
lab = {int(k): v for k, v in (x.split(":") for x in spec.split(",") if x)}
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
for r in rows:
    if int(r["i"]) in lab:
        assert lab[int(r["i"])] in ("relevant", "partial", "irrelevant")
        r["label"] = lab[int(r["i"])]
with open(path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), "randuri;", sum(1 for r in rows if not r["label"]), "fara eticheta")
