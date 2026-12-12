"""Etichetare oarba: randurile sunt amestecate, fara statut/varianta.
  python labels.py todo A B       -> afiseaza randurile neetichetate A..B (numarul e stabil)
  python labels.py set "run_p=1,2;i=3"  (restul din interval devin relevant):  set A B "p:..;i:.." """
import csv, json, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
corpus = json.load(open(HERE / "corpus.json", encoding="utf-8"))
store = HERE / "labels.json"
lab = json.loads(store.read_text()) if store.exists() else {}
key = lambda r: f"{r['run']}:{r['source_id']}"


def reuse():
    old = {}
    runmap = {("v4_hold", "1"): "standing", ("v4_hold", "2"): "heatpump", ("v4_smoke", "1"): "creatine"}
    for rid, name in (("1", "standing"), ("2", "heatpump")):
        for r in csv.DictReader(open(ROOT / f"bench/labels/v4llm_run{rid}.csv", encoding="utf-8-sig")):
            if r["kind"] == "selected" and r["label"]:
                old[f"{name}:{r['source_id']}"] = r["label"]
    for f in ("lost_sample.csv", "recovered.csv"):
        for r in csv.DictReader(open(ROOT / "bench/out_v4/replay" / f, encoding="utf-8-sig")):
            db = Path(r["db"]).stem.replace("_preLLM", "")
            if r["label"]:
                old[f"{runmap[(db, r['run'])]}:{r['source_id']}"] = r["label"]
    return old


if __name__ == "__main__":
    if not lab:
        have = reuse()
        lab = {key(r): have[key(r)] for r in corpus if key(r) in have}
        store.write_text(json.dumps(lab))
    order_file = HERE / "label_order.json"
    if not order_file.exists():
        todo = [key(r) for r in corpus if key(r) not in lab]
        random.Random(12).shuffle(todo)
        todo.sort(key=lambda k: k.split(":")[0])     # pe subiecte, amestecat in interior
        order_file.write_text(json.dumps(todo))
    order = json.loads(order_file.read_text())
    by = {key(r): r for r in corpus}
    cmd = sys.argv[1]
    if cmd == "todo":
        a, b = int(sys.argv[2]), int(sys.argv[3])
        print(len(lab), "refolosite/etichetate;", len(order), "de facut")
        for i in range(a, min(b, len(order))):
            r = by[order[i]]
            print(f"{i} {r['run'][0]}| {r['title'][:80]} :: {r['text'][:100]}")
    else:
        a, b, spec = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        sets = {}
        for part in spec.split(";"):
            k, v = part.split(":")
            sets[k] = {int(x) for x in v.split(",") if x}
        for i in range(a, min(b, len(order))):
            lab[order[i]] = "irrelevant" if i in sets.get("i", ()) else "partial" if i in sets.get("p", ()) else "relevant"
        store.write_text(json.dumps(lab))
        print(len(lab), "etichetate din", len(corpus))
