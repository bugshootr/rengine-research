import json, random
from pathlib import Path
W = Path(__file__).resolve().parent / "work" / "yt"
res = json.loads((W / "results.json").read_text(encoding="utf-8"))
rows = []
for name, r in res.items():
    a = r["routes"]["agentreach:youtube"]["unique"]; b = r["routes"]["searxng:videos"]["unique"]
    for stratum, pool in (("AR", a), ("SXonly", {k: v for k, v in b.items() if k not in a})):
        for k in random.Random(7).sample(sorted(pool), min(40, len(pool))):
            rows.append({"topic": name, "stratum": stratum, "id": k, "title": pool[k][0], "snippet": pool[k][1]})
random.Random(1).shuffle(rows)
rows.sort(key=lambda x: x["topic"])          # pe subiect, strat ascuns si amestecat
(W / "sample.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
for i, x in enumerate(rows):
    print(i, x["topic"][0], "|", x["title"][:75], "::", " ".join(x["snippet"].split())[:60])
