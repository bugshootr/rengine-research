"""Scrie etichete in foaie: python bench/label.py run1.csv "0:relevant,1:partial,..." """
import csv, sys
path, spec = sys.argv[1], sys.argv[2]
lab = {int(k): v for k, v in (x.split(":", 1) for x in spec.split(",") if x)}
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
for i, v in lab.items():
    rows[i]["label"] = v
with open(path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(len(lab), "etichete;", sum(1 for r in rows if not r["label"]), "fara eticheta")
