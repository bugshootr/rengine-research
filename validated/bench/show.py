"""Afiseaza o foaie de etichetare compact (pentru evaluare)."""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
path, kind = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 480
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
for i, x in enumerate(rows):
    if x["kind"] != kind:
        continue
    print(f"#{i} [{x['stratum'].split('|')[0]} {x['item_id']}] {x['context'][:90]} | "
          f"{x['title'][:70]} | {x['url'][:80]}\n   {' '.join(x['passage'].split())[:n]}")
