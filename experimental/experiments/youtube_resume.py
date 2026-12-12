"""Reluare dupa pauza: intai cele amanate (heatpump), apoi celelalte doua subiecte. Se opreste la limita."""
import collections, json, random, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
W = ROOT / "experiments" / "work" / "yt"
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "experiments"))
from rengine import discovery
from rengine.config import load_profile
from rengine.extract import Extractor
from rengine.sources.agentreach import AgentReach
from rengine.store import Store
from youtube_test import video_id

rows = json.loads((W / "sample.json").read_text(encoding="utf-8"))
L = json.loads((W / "labels.json").read_text()); bad = set(L["off"]) | set(L["partial"])
cfg = load_profile(None); cfg["sources"]["youtube_caption_delay"] = 10.0
for name in ("heatpump", "creatine", "music"):
    st = Store(W / f"{name}.db"); rid = 2 if name == "heatpump" else 1
    ex = Extractor(cfg, st, None, {"agentreach:youtube": AgentReach(cfg, "youtube")})
    if ex.caption_wait:
        print(name, "pauza inca activa"); break
    if name == "heatpump":
        srcs = [dict(r) for r in st.q("SELECT s.id,s.url,s.domain,s.source_type FROM documents d JOIN sources s ON s.id=d.source_id WHERE d.reason='rate_limited'")]
    else:
        pool = [x for i, x in enumerate(rows) if x["topic"] == name and x["id"].startswith("yt:") and i not in bad]
        want = {x["id"] for x in random.Random(3).sample(pool, min(8, len(pool)))}
        srcs = list({video_id(r["url"]): dict(r) for r in st.q("SELECT s.id,s.url,s.domain,s.source_type FROM run_sources rs JOIN sources s ON s.id=rs.source_id WHERE rs.run_id=?", (rid,)) if video_id(r["url"]) in want}.values())
    t = time.time(); ex.run(srcs)
    docs = [st.one("SELECT * FROM documents WHERE source_id=?", (s["id"],)) for s in srcs]
    print(name, "cerute", len(srcs), dict(collections.Counter(discovery.video_stage(d) for d in docs)),
          "| cuvinte", sorted(d["words"] or 0 for d in docs if d and discovery.video_stage(d) == "transcript"),
          "|", round(time.time() - t), "s", flush=True)
    st.commit(); st.db.close()
    if ex.caption_retry_after:
        print("limitare din nou: opresc"); break
