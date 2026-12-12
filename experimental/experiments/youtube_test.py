"""Descoperire video pe 3 subiecte, aceleasi query-uri pe ambele drumuri. Fara LLM."""
import json, random, re, shutil, sqlite3, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT.parent / "research-pipeline"
WORK = ROOT / "experiments" / "work" / "yt"
sys.path.insert(0, str(ROOT))
from rengine.config import load_profile
from rengine.embed import LexicalEmbedder
from rengine.engine import Engine
from rengine.sources import build_sources
from rengine.net import Http
from rengine.store import Store
from rengine import discovery

ROUTES = ("agentreach:youtube", "searxng:videos")
MUSIC = ("music theory for beat making",
         ["chord progressions for beats", "drum patterns programming", "writing melodies over beats",
          "scales and keys for producers", "beat arrangement structure"])


def video_id(url):
    m = re.search(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|live/)|youtu\.be/)([\w-]{11})", url)
    return ("yt:" + m.group(1)) if m else url.split("#")[0].rstrip("/")


class Polite:
    """Fara sugestii (sa ramana aceleasi query-uri), o pauza scurta intre apeluri, timp masurat."""
    def __init__(self, src, pause):
        self.src, self.pause, self.seconds, self.calls, self.errors = src, pause, 0.0, 0, []
        self.name, self.kind, self.supports_pages = src.name, src.kind, False

    def search(self, q, page=1):
        time.sleep(self.pause)
        t = time.time()
        out = self.src.search(q, page)
        self.seconds += time.time() - t
        self.calls += 1
        if out.error:
            self.errors.append((out.kind, out.error[:120]))
        out.suggestions = []
        return out


def prepare(name):
    WORK.mkdir(parents=True, exist_ok=True)
    path = WORK / f"{name}.db"
    for f in WORK.glob(f"{name}.db*"):
        f.unlink()
    cfg = load_profile(None)
    if name == "music":
        st = Store(path)
        rid = st.create_run(st.project("yt-test"), MUSIC[0], MUSIC[0], json.dumps(cfg))
        texts = [t.format(s=s) for s in MUSIC[1] for t in ("{s} for beginners", "{s} my experience")]
        for t in texts:
            st.add_query(rid, "agentreach:youtube", t, intent="overview")
    else:
        stem, rid = {"heatpump": ("v4_hold", 2), "creatine": ("v4_smoke", 1)}[name]
        src = sqlite3.connect(MAIN / "bench" / f"{stem}.db"); dst = sqlite3.connect(path)
        src.backup(dst); src.close(); dst.close()
        st = Store(path)
        # reluare: cautarile YouTube esuate revin in asteptare
        st.x("UPDATE queries SET status='pending' WHERE run_id=? AND provider='agentreach:youtube'", (rid,))
        texts = [r["text"] for r in st.q("SELECT text FROM queries WHERE run_id=? AND "
                                         "provider='agentreach:youtube' ORDER BY id", (rid,))]
    for t in texts:
        st.add_query(rid, "searxng:videos", t, intent="overview")
    st.commit()
    return cfg, st, rid, len(texts)


def main():
    out = {}
    for name in ("heatpump", "creatine", "music"):
        cfg, st, rid, nq = prepare(name)
        base = build_sources(cfg, Http(cfg["network"]), st)
        src = {"agentreach:youtube": Polite(base["agentreach:youtube"], 3.0),
               "searxng:videos": Polite(base["searxng:videos"], 0.0)}
        eng = Engine(st, cfg, sources=src, embedder=LexicalEmbedder(), log=lambda *a: None)
        res = {"queries": nq, "routes": {}}
        since = st.one("SELECT COALESCE(MAX(id),0) n FROM raw_results")["n"]
        for route in ROUTES:
            t0 = time.time()
            eng.run_queries(rid, 1, providers={route})
            rows = st.q("SELECT s.url, s.title, rr.snippet FROM raw_results rr JOIN sources s ON "
                        "s.id=rr.source_id WHERE rr.run_id=? AND rr.provider=? AND rr.id>?", (rid, route, since))
            uniq = {}
            for r in rows:
                uniq.setdefault(video_id(r["url"]), (r["title"], (r["snippet"] or "")[:200]))
            q = st.q("SELECT status, COUNT(*) n FROM queries WHERE run_id=? AND provider=? GROUP BY status", (rid, route))
            res["routes"][route] = {"wall_seconds": round(time.time() - t0), "calls": src[route].calls,
                                    "errors": src[route].errors, "raw": len(rows), "unique": uniq,
                                    "statuses": {r["status"]: r["n"] for r in q}}
            st.commit()
        rep = discovery.report(st, rid)
        res["refusals"] = rep["engine_refusals"]
        res["rate_limited"] = {k: v.get("rate_limited", 0) for k, v in rep["providers"].items() if k in ROUTES}
        out[name] = res
        st.db.close()
        for route, r in res["routes"].items():
            print(name, route, "| query", nq, "| apeluri", r["calls"], "| brute", r["raw"], "| unice", len(r["unique"]),
                  "| youtube", sum(k.startswith("yt:") for k in r["unique"]), "| erori", len(r["errors"]),
                  "|", r["wall_seconds"], "s |", r["statuses"], flush=True)
            for e in r["errors"][:3]:
                print("    ", e)
        a, b = (set(res["routes"][x]["unique"]) for x in ROUTES)
        print(name, "comune", len(a & b), "| doar AR", len(a - b), "| doar SearXNG", len(b - a),
              "| total unice", len(a | b), "| refuzuri", res["refusals"], "| limitari", res["rate_limited"], flush=True)
    (WORK / "results.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
