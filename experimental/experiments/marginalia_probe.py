"""Aceleasi query-uri pe Marginalia (cheia publica din documentatie, rezultate CC BY-NC-SA) si pe
SearXNG local. Numarat: ce aduce Marginalia in plus. Se opreste la prima limitare si o retine."""
import json, sqlite3, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from rengine.config import load_profile
from rengine.ratelimit import Cooldowns, retry_after_seconds

MAIN = ROOT.parent / "research-pipeline" / "bench"
OUT = ROOT / "experiments" / "work" / "marginalia"
cd = Cooldowns(load_profile(None))
norm = lambda u: u.split("//")[-1].replace("www.", "").split("#")[0].rstrip("/").lower()
topics = {"heatpump": ("v4_hold", 2), "creatine": ("v4_smoke", 1), "music": None}
music = ["music theory for beat making", "chord progressions for beats", "drum patterns programming",
         "writing melodies over beats", "scales and keys for producers", "beat arrangement structure"]


def get(url, headers):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=40))


res = {}
for name, src in topics.items():
    have = set()
    if src:
        db = sqlite3.connect(f"file:{MAIN / (src[0] + '.db')}?mode=ro", uri=True)
        qs = [r[0] for r in db.execute("SELECT text FROM queries WHERE run_id=? AND provider='searxng' "
              "AND text NOT LIKE '%site:%' AND page=1 ORDER BY id LIMIT 6", (src[1],))]
        have = {norm(u) for (u,) in db.execute("SELECT s.url FROM sources s JOIN run_sources r ON "
                "r.source_id=s.id WHERE r.run_id=?", (src[1],))}
    else:
        qs = music
    mg, sx, errors = {}, set(), []
    for q in qs:
        if cd.remaining("marginalia"):
            errors.append("in pauza"); break
        try:
            d = get("https://api2.marginalia-search.com/search?" + urllib.parse.urlencode(
                {"query": q, "count": 20}), {"API-Key": "public", "User-Agent": "research-eval"})
            for r in d.get("results", []):
                mg.setdefault(norm(r["url"]), (r.get("title", ""), (r.get("description") or "")[:80]))
        except urllib.error.HTTPError as e:
            errors.append(f"HTTP {e.code}")
            if e.code in (429, 503):
                cd.hit("marginalia", retry_after_seconds(e.headers.get("Retry-After"))); break
        except Exception as e:
            errors.append(type(e).__name__)
        s = get("http://127.0.0.1:8888/search?" + urllib.parse.urlencode(
            {"q": q, "format": "json", "categories": "general"}), {})
        sx.update(norm(r["url"]) for r in s.get("results", []))
        time.sleep(6)
    new = {u: v for u, v in mg.items() if u not in have and u not in sx}
    res[name] = {"queries": len(qs), "marginalia": len(mg), "searxng_same_queries": len(sx),
                 "new": new, "errors": errors}
    print(f"{name}: {len(qs)} query-uri | Marginalia {len(mg)} | SearXNG (aceleasi) {len(sx)} | "
          f"comune {len(set(mg) & sx)} | doar Marginalia (si absente din rularea pastrata) {len(new)} "
          f"| domenii noi distincte {len({u.split('/')[0] for u in new})} | erori {errors}")
(OUT / "results.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
import random
for name, r in res.items():
    keys = sorted(r["new"])
    for u in random.Random(5).sample(keys, min(14, len(keys))):
        print(name[0], "|", r["new"][u][0][:62], "::", u[:55])
