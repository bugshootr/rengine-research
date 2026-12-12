"""(1) precizia pe motor video, pe esantionul etichetat; (2) subtitrari pentru 8 videoclipuri utile
pe subiect, cu pauza intre cereri; la prima limitare se opreste tot."""
import collections, json, random, re, sqlite3, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
W = ROOT / "experiments" / "work" / "yt"
sys.path.insert(0, str(ROOT))
from rengine import discovery
from rengine.config import load_profile
from rengine.extract import Extractor
from rengine.sources.agentreach import AgentReach
from rengine.store import Store
sys.path.insert(0, str(ROOT / "experiments"))
from youtube_test import video_id

rows = json.loads((W / "sample.json").read_text(encoding="utf-8"))
L = json.loads((W / "labels.json").read_text()); off, part = set(L["off"]), set(L["partial"])
eng = {}
for name in ("heatpump", "creatine", "music"):
    c = sqlite3.connect(W / f"{name}.db")
    for url, payload in c.execute("SELECT s.url, rr.payload FROM raw_results rr JOIN sources s ON s.id=rr.source_id "
                                  "WHERE rr.provider='searxng:videos'"):
        eng.setdefault((name, video_id(url)), set()).update(json.loads(payload).get("engines") or [])
stat = collections.defaultdict(lambda: [0, 0])
for i, x in enumerate(rows):
    if x["stratum"] == "SXonly":
        for e in eng.get((x["topic"], x["id"]), ()):
            stat[e][0] += 1; stat[e][1] += i not in off
print("motor: utile/esantion (doar ce gaseste SearXNG)", {e: f"{u}/{n}" for e, (n, u) in sorted(stat.items())})
allc = collections.Counter(e for v in eng.values() for e in v)
print("videoclipuri unice pe motor:", dict(allc))

if "--captions" in sys.argv:
    cfg = load_profile(None)
    total, t0, stop = collections.Counter(), time.time(), False
    for name in ("heatpump", "creatine", "music"):
        pool = [x for i, x in enumerate(rows) if x["topic"] == name and x["id"].startswith("yt:") and i not in off and i not in part]
        pick = random.Random(3).sample(pool, min(8, len(pool)))
        if stop:
            print(name, "sarit: limitare activa"); continue
        st = Store(W / f"{name}.db")
        rid = 2 if name == "heatpump" else 1
        want = {x["id"] for x in pick}
        srcs = {video_id(r["url"]): dict(r) for r in st.q(
            "SELECT s.id, s.url, s.domain, s.source_type FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
            "WHERE rs.run_id=?", (rid,)) if video_id(r["url"]) in want}
        ex = Extractor(cfg, st, None, {"agentreach:youtube": AgentReach(cfg, "youtube")})
        t = time.time()
        ex.run(list(srcs.values()))
        stages = collections.Counter(discovery.video_stage(st.one("SELECT * FROM documents WHERE source_id=?", (s["id"],)))
                                     for s in srcs.values())
        words = [r["words"] for s in srcs.values() for r in st.q("SELECT words FROM documents WHERE source_id=?", (s["id"],))]
        print(name, "cerute", len(srcs), dict(stages), "| cuvinte", sorted(words), "|", round(time.time() - t), "s", flush=True)
        total.update(stages); total["requested"] += len(srcs)
        stop = bool(ex.caption_retry_after)
        st.db.close()
    print("total", dict(total), round(time.time() - t0), "s")
