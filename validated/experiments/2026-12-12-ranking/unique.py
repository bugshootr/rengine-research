"""Rezumat pe cele 3 subiecte: surse utile distincte (titluri aproape identice numarate o data), domenii, relevanta."""
import json, re, urllib.parse as up
from pathlib import Path
HERE = Path(__file__).resolve().parent
corpus = json.load(open(HERE / "corpus.json", encoding="utf-8"))
L = json.load(open(HERE / "labels.json"))
R = {(r["run"], r["source_id"]): r for r in corpus}
def key(r):
    t = re.sub(r"\s*[-|:]\s*[^-|:]{0,25}$", "", r["title"] or "")
    return (r["run"], re.sub(r"\W+", "", t.lower())[:50] or r["url"])
def useful(r): return L[f"{r['run']}:{r['source_id']}"] != "irrelevant"
pool = [r for r in corpus if useful(r)]
print("pool: utile", len(pool), "distincte", len({key(r) for r in pool}))
for name in ("standing", "heatpump", "creatine"):
    bad = [r for r in corpus if r["run"] == name and not r["rejected"] and re.search(
        r"checking your browser|quick browser check|won't allow us|moved permanently", (r["title"] + " " + r["text"][:200]).lower())]
    print(name, "pagini-bloc/eroare ramase eligibile:", len(bad))

res = json.load(open(HERE / "results.json"))
arms = [a for a in res["standing"] if a != "_info"]
print("varianta | n | relevante | partiale | irelevante | utile distincte | domenii cu surse utile | reddit utile | youtube utile | utile aruncate % | apeluri review | celule")
for a in arms:
    rows = [R[(n, i)] for n in res for i in res[n][a]["ids"]]
    c = [sum(L[f"{r['run']}:{r['source_id']}"] == v for r in rows) for v in ("relevant", "partial", "irrelevant")]
    u = [r for r in rows if useful(r)]
    kept = {(r["run"], r["source_id"]) for r in rows}
    out = [r for r in corpus if (r["run"], r["source_id"]) not in kept]
    print(a, "|", len(rows), "|", " | ".join(map(str, c)), "|", len({key(r) for r in u}), "|",
          len({(r["run"], up.urlparse(r["url"]).netloc.removeprefix("www.")) for r in u}), "|",
          sum(r["origin"] == "reddit" for r in u), "|", sum(r["origin"] == "youtube" for r in u), "|",
          f"{sum(map(useful, out)) / len(out):.0%}", "|",
          sum(res[n][a]["review_calls"] for n in res), "|", sum(res[n][a]["cells"] for n in res))
