"""Ruleaza modul keep-all pe copii ale datelor stocate (cu corectia PubMed si evaluarile LLM
existente), fara retea si fara LLM, si il masoara pe etichetele experimentului de prag."""
import collections, json, re, shutil, sqlite3, sys, urllib.parse as up
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT.parent / "research-pipeline"
EXP = MAIN / "experiments" / "2026-12-12-ranking"
sys.path.insert(0, str(ROOT))
from rengine import keepall
from rengine.cli import rescore
from rengine.config import load_profile
from rengine.embed import get_embedder
from rengine.store import Store

RUNS = (("standing", "v4_hold", 1), ("heatpump", "v4_hold", 2), ("creatine", "v4_smoke", 1))
OUT = ROOT / "experiments" / "work"
L = json.load(open(EXP / "labels.json"))


def prepare(name, stem, rid):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.db"
    for f in OUT.glob(f"{name}.db*"):
        f.unlink()
    src = sqlite3.connect(EXP / "work" / f"{stem}_{rid}_1_80_1.db"); dst = sqlite3.connect(path)
    src.backup(dst); src.close()
    dst.execute("ATTACH ? AS o", (str(MAIN / "bench" / f"{stem}.db"),))
    dst.execute("INSERT OR REPLACE INTO assessments SELECT * FROM o.assessments WHERE run_id=? AND method='llm'", (rid,))
    dst.commit(); dst.close()
    return path


def measure(name, st, rid, ids):
    rows = {s["source_id"]: s for s in keepall.source_states(st, rid)}
    lab = lambda i: L.get(f"{name}:{i}")
    known = [i for i in ids if lab(i)]
    u = [i for i in known if lab(i) != "irrelevant"]
    key = lambda i: re.sub(r"\W+", "", re.sub(r"\s*[-|:]\s*[^-|:]{0,25}$", "", rows[i]["title"]).lower())[:50] or rows[i]["url"]
    return {"n": len(ids), "unlabelled": len(ids) - len(known), "useful": len(u),
            "distinct": len({key(i) for i in u}),
            "weighted_precision": sum(1 if lab(i) == "relevant" else .5 for i in u),
            "domains": len({up.urlparse(rows[i]["url"]).netloc.removeprefix("www.") for i in u}),
            "reddit": sum(rows[i]["origin"] == "reddit" for i in u),
            "youtube": sum(rows[i]["origin"] == "youtube" for i in u)}


def main():
    emb = get_embedder("auto")
    total = collections.defaultdict(collections.Counter)
    states, cells = collections.Counter(), 0
    for name, stem, rid in RUNS:
        path = prepare(name, stem, rid)
        st = Store(path)
        cfg = json.loads(st.run(rid)["config"])
        cfg["select"] = dict(load_profile(None)["select"])
        st.x("UPDATE runs SET config=? WHERE id=?", (json.dumps(cfg), rid))
        for order in keepall.ORDERS:
            cfg["select"]["order"] = order
            res = rescore(st, cfg, rid, emb)
            ids = [r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=? ORDER BY rank", (rid,))]
            total[f"{order} / retained"].update(measure(name, st, rid, ids))
            for k in (60, 100, 150):
                total[f"{order} / first {k}"].update(measure(name, st, rid, ids[:k]))
            if order == "fusion":
                cells += int(res["coverage"].split("/")[0])
                s = keepall.state_counts(st, rid)
                states.update(s)
                print(name, "stari:", s)
        cfg["select"]["order"] = "fusion"
        rescore(st, cfg, rid, emb)
        st.db.close()
    print("\nstari total:", dict(states), "| celule acoperite (fusion):", cells, "/ 147")
    print("varianta | n | fara eticheta | utile | distincte | precizie | domenii | reddit | youtube")
    for k, v in total.items():
        print(k, "|", v["n"], "|", v["unlabelled"], "|", v["useful"], "|", v["distinct"], "|",
              f"{v['weighted_precision'] / max(1, v['n'] - v['unlabelled']):.0%}", "|", v["domains"], "|",
              v["reddit"], "|", v["youtube"])


main()
