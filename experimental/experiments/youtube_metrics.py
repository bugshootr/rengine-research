"""Relevanta pe esantion (etichete ale modelului, din titlu si fragment) si estimarea totalurilor."""
import json
from pathlib import Path
W = Path(__file__).resolve().parent / "work" / "yt"
def ids(s): return {int(x) for x in s.split(",")}
OFF = ids("0,2,4,5,11,20,23,27,31,41,43,46,47,52,55,57,65,74,76,"
          "80,82,83,85,86,87,91,93,95,96,98,101,103,108,109,111,115,116,119,120,121,122,125,126,127,130,132,136,137,138,140,141,144,149,150,151,157,159,"
          "167,172,173,175,179,186,193,197,200,201,214,217,221,222,226,232,233,234,239")
PARTIAL = ids("1,6,13,14,16,17,19,21,24,28,29,30,36,37,40,42,44,45,48,51,54,59,62,64,66,67,68,69,71,72,73,75,78,79,"
              "81,88,89,90,92,97,102,104,105,107,112,113,117,118,123,128,129,133,134,143,145,147,148,152,"
              "160,171,176,180,185,187,194,206,207,209,210,213,215,216,218,227,235,237")
(W / "labels.json").write_text(json.dumps({"off": sorted(OFF), "partial": sorted(PARTIAL)}))
rows = json.loads((W / "sample.json").read_text(encoding="utf-8"))
res = json.loads((W / "results.json").read_text(encoding="utf-8"))
tot = {}
for name, r in res.items():
    a = r["routes"]["agentreach:youtube"]["unique"]; b = r["routes"]["searxng:videos"]["unique"]
    sizes = {"AR": len(a), "SXonly": len(set(b) - set(a))}
    for s in ("AR", "SXonly"):
        idx = [i for i, x in enumerate(rows) if x["topic"] == name and x["stratum"] == s]
        n = len(idx); off = sum(i in OFF for i in idx); part = sum(i in PARTIAL for i in idx); rel = n - off - part
        print(f"{name} {s}: esantion {n} din {sizes[s]} | relevante {rel} | partiale {part} | irelevante {off} "
              f"| estimat relevante {round(sizes[s]*rel/n)} | estimat utile {round(sizes[s]*(rel+part)/n)}")
    yt_only = sum(k.startswith("yt:") for k in set(b) - set(a))
    print(f"   SXonly din care YouTube {yt_only} | esantion SX YouTube utile:",
          sum(i not in OFF for i, x in enumerate(rows) if x["topic"] == name and x["stratum"] == "SXonly" and x["id"].startswith("yt:")),
          "/", sum(1 for x in rows if x["topic"] == name and x["stratum"] == "SXonly" and x["id"].startswith("yt:")))
