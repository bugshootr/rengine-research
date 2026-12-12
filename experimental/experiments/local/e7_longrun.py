"""E7 long search-only run: frozen query plan, resumable runner.

  python e7_longrun.py plan      build the frozen 600-query plan (12 blocks of 50) into the run
                                 database and write results/e7_frozen.json (criteria + plan hash)
  python e7_longrun.py run [provider]
                                 execute pending queries; safe to stop and start again

Design: every 50-query block has the same provider quotas and the three topics in equal shares, so a
change in provider mix cannot look like saturation. Blocks are defined by the plan, not by the clock:
a paused provider falls behind and fills its own slots when it is allowed again. Search only: no page
is fetched and no LLM is called. Provider pauses are shared with the engine (~/.rengine/cooldowns.db).
"""
from __future__ import annotations

import collections
import hashlib
import json
import sqlite3
import sys
import time
from urllib.parse import urlsplit

from common import RESULTS, RUNS, WORK, stored_db, peak_rss_mb

from rengine import ratelimit
from rengine.config import dumps, load_profile
from rengine.embed import get_embedder
from rengine.engine import Engine
from rengine.net import Http, RequestsTransport, enable_truststore
from rengine.plan import CONTRADICTION, Planner, subdirection_query_text
from rengine.ratelimit import Cooldowns
from rengine.sources import build_sources
from rengine.store import Store

DB = WORK / "e7_long.db"
FROZEN = RESULTS / "e7_frozen.json"
SEARX = "http://127.0.0.1:8888"
N_BLOCKS = 12
QUOTA = {"searxng": 14, "searxng:videos": 4, "agentreach:reddit": 8, "agentreach:youtube": 4,
         "agentreach:github": 3, "openalex": 5, "crossref": 5, "arxiv": 4, "semanticscholar": 3}
# minimum seconds between two requests to the same service
PACE = {"searxng": 10.0, "agentreach:reddit": 8.0, "agentreach:youtube": 8.0, "agentreach:github": 8.0,
        "openalex": 3.0, "crossref": 3.0, "arxiv": 4.0, "semanticscholar": 5.0}
WEB_ENGINES = {"google", "google cse", "duckduckgo", "brave", "startpage", "mojeek", "bing", "yahoo"}
MAX_RATE_HITS = 12            # consecutive refusals after which a provider is left alone
MAX_WAIT = 65 * 60            # if every remaining provider is paused longer than this, exit

CRITERIA = {
    "rules": {   # same settings as experiments/e7_e8/e7_replay.py PRE (branch exp/e7-e8)
        "engine_novelty": {"window": 20, "threshold": 0.04},
        "marginal_yield": {"eps": 0.01, "k": 2},
        "asymptote": {"tau": 0.95, "min_points": 4},
        "est_recall": {"tau": 0.95, "min_stable_iterations": 2, "max_drift": 0.05},
        "budget_yield": {"min_yield_per_100": 1.0},
    },
    "go": "a rule passes if it fires before the run ends, saves >=20% of the queries and the sources "
          "found after its stop point are <=5% of all distinct useful sources",
    "rounds": {"primary": "the whole stream, rounds = 50-query plan blocks (12 rounds)",
               "secondary": "each topic alone, rounds = 50 of its queries in plan order (4 rounds)"},
    "useful": "stored label (relevant/partial) when the URL was labelled earlier; otherwise the frozen "
              "local reranker proxy in e7_proxy.json on title + snippet",
    "distinct": "first time a normalised URL appears; distinct useful also by the engine title key",
    "order_sensitivity": "1000 shuffles of query order inside each block, seed 7",
}
HANDLING = {
    "rate_limit": "query stays pending; pause = Retry-After if given, else 60 s doubling to 3600 s "
                  "(Agent Reach: at least 3600 s); after 12 consecutive refusals the provider is left alone",
    "captcha_or_refusal": "provider is left alone for the rest of the run, never worked around",
    "searxng_without_web_engines": "if no general web engine answered and one reported a refusal, wait "
                                   "10 minutes and ask again, at most 3 times, then keep and flag",
    "other_errors": "3 attempts per query; after 5 consecutive failures the provider pauses 10 minutes",
}


def config():
    cfg = load_profile(None)
    cfg["sources"]["searxng_url"] = SEARX
    cfg["sources"]["searxng_delay"] = 0.0          # pacing is done here
    cfg["sources"]["academic_delay"] = 0.0
    return cfg


class Recorder(RequestsTransport):
    """Remembers status and Retry-After of the last response; adapters do not pass them on."""
    last = None

    def request(self, *a, **kw):
        f = super().request(*a, **kw)
        self.last = (f.status, f.headers.get("retry-after"))
        return f


def make_sources(cfg):
    enable_truststore()
    transport = Recorder(cfg["network"]["user_agent"])
    # no retries inside the HTTP client: every refusal is handled (and counted) by the runner
    http = Http({**cfg["network"], "max_retries": 0, "per_domain_interval": 0.0}, transport=transport)
    return build_sources(cfg, http, None), transport, http


def build_plan():
    if DB.exists():
        raise SystemExit(f"{DB} exists; the plan is frozen. Move it away to start over.")
    WORK.mkdir(parents=True, exist_ok=True)
    cfg = config()
    sources, _, _ = make_sources(cfg)
    missing = set(QUOTA) - set(sources)
    if missing:
        raise SystemExit(f"providers unavailable: {sorted(missing)}")
    emb = get_embedder("auto")
    from rengine.embed import EmbeddingIndex
    scratch_path = WORK / "e7_plan_scratch.db"
    for f in WORK.glob("e7_plan_scratch.db*"):
        f.unlink()
    scratch = Store(scratch_path)
    store = Store(DB)
    queues = {}
    topics = []
    for name, stem, rid in RUNS:
        old = sqlite3.connect(f"file:{stored_db(stem, rid).as_posix()}?mode=ro", uri=True)
        topic, objective = old.execute("SELECT topic, objective FROM runs WHERE id=?", (rid,)).fetchone()
        labels = [r[0] for r in old.execute("SELECT label FROM subdirections WHERE run_id=? ORDER BY id", (rid,))]
        old.close()
        topics.append((name, topic, objective, labels))
    for name, topic, objective, labels in topics:
        pid = scratch.project(name)
        srun = scratch.create_run(pid, topic, objective, dumps(cfg))
        subs = [(scratch.add_subdirection(srun, lab, "", "user"), lab) for lab in labels]
        planner = Planner(cfg, scratch, srun, topic, sources, EmbeddingIndex(scratch, emb))
        intents = cfg["plan"]["intents"]
        rounds = max(len(planner.templates[i]) for i in intents)
        for t in range(rounds):                       # engine order: first templates first
            for intent in intents:
                if t < len(planner.templates[intent]):
                    for sid, lab in subs:
                        q = planner.templates[intent][t].format(s=subdirection_query_text(topic, lab))
                        planner.add(q, intent, sid, "plan", 1, 2)
        for tpl in CONTRADICTION["en"]:
            for sid, lab in subs:
                planner.add(tpl.format(s=subdirection_query_text(topic, lab)), "criticism", sid,
                            "contradiction", 2, 2)
        sublabel = dict(subs)
        for r in scratch.q("SELECT provider, text, intent, subdirection_id FROM queries WHERE run_id=? "
                           "ORDER BY id", (srun,)):
            queues.setdefault((name, r["provider"]), []).append(
                (r["text"], r["intent"], sublabel[r["subdirection_id"]]))
    for name, topic, objective, labels in topics:
        for p, q in QUOTA.items():
            need = q * N_BLOCKS // len(topics)
            have = len(queues.get((name, p), []))
            if have < need:
                raise SystemExit(f"not enough queries for {name}/{p}: {have} < {need}")

    runs = {}
    for name, topic, objective, labels in topics:
        rid = store.create_run(store.project(name), topic, objective, dumps(cfg))
        runs[name] = (rid, {lab: store.add_subdirection(rid, lab, "", "user") for lab in labels})
    taken = collections.Counter()
    per_provider = collections.Counter()
    plan, index = [], 0
    for block in range(1, N_BLOCKS + 1):
        slots = sorted(((i + 0.5) / q, p) for p, q in QUOTA.items() for i in range(q))
        for _, provider in slots:
            name = topics[per_provider[provider] % len(topics)][0]
            per_provider[provider] += 1
            text, intent, lab = queues[(name, provider)][taken[(name, provider)]]
            taken[(name, provider)] += 1
            index += 1
            rid, subs = runs[name]
            store.add_query(rid, provider, text, subdirection_id=subs[lab], intent=intent,
                            purpose="frozen", priority=index, iteration=block)
            plan.append({"n": index, "block": block, "topic": name, "provider": provider,
                         "intent": intent, "subdirection": lab, "query": text})
    store.x("CREATE TABLE attempts(query_id INTEGER, at REAL, provider TEXT, seconds REAL, n INTEGER, "
            "status TEXT, error TEXT, pause REAL, engines TEXT, unresponsive TEXT)")
    store.commit()
    store.db.close()
    scratch.db.close()

    RESULTS.mkdir(exist_ok=True)
    plan_text = json.dumps(plan, ensure_ascii=False, indent=0)
    (RESULTS / "e7_plan.json").write_text(plan_text, encoding="utf-8", newline="\n")
    proxy = json.loads((RESULTS / "e7_proxy.json").read_text(encoding="utf-8"))
    frozen = {"criteria": CRITERIA, "handling": HANDLING, "quota_per_block": QUOTA, "blocks": N_BLOCKS,
              "pacing_seconds": PACE, "queries": len(plan),
              "plan_sha256": hashlib.sha256(plan_text.encode()).hexdigest(),
              "proxy": {"scorer": proxy["chosen"], "threshold": proxy["scorers"][proxy["chosen"]]["threshold"]},
              "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    FROZEN.write_text(json.dumps(frozen, indent=1), encoding="utf-8", newline="\n")
    print(len(plan), "queries planned;", dict(collections.Counter(q["topic"] for q in plan)))


def service(provider):
    return "searxng" if provider.startswith("searxng") else provider


def run(only=None):
    """`only`: serve one provider, next to or after a main run that has stopped asking it."""
    cfg = config()
    sources, transport, http = make_sources(cfg)
    emb = get_embedder("auto")
    store = Store(DB)
    engine = Engine(store, cfg, http=http, sources=sources, embedder=emb)
    cool = Cooldowns(cfg)
    last = collections.defaultdict(float)      # service -> time of last request
    local = collections.defaultdict(float)     # provider -> own pause (not a refusal)
    fails, refusals, degraded = collections.Counter(), collections.Counter(), collections.Counter()
    stopped = {}
    t_start = time.time()
    while True:
        heads = {}
        for r in store.q("SELECT * FROM queries WHERE status='pending' ORDER BY priority"):
            if r["provider"] not in stopped and (only is None or r["provider"] == only):
                heads.setdefault(r["provider"], r)
        if not heads:
            break
        now = time.time()
        free_at = {p: max(now + cool.remaining(p), local[p], last[service(p)] + PACE[service(p)])
                   for p in heads}
        ready = [p for p in heads if free_at[p] <= now]
        if not ready:
            wait = min(free_at.values()) - now
            if wait > MAX_WAIT:
                print(f"PAUSED: every remaining provider is waiting; earliest in {wait / 60:.0f} min "
                      f"({sorted(heads)})", flush=True)
                break
            time.sleep(min(wait + 0.2, 60))
            continue
        provider = min(ready, key=lambda p: heads[p]["priority"])
        q = heads[provider]
        transport.last = None
        t0 = time.time()
        try:
            out = sources[provider].search(q["text"], q["page"])
        except Exception as e:                        # one bad response must not end the run
            from rengine.sources.base import SearchOutcome
            out = SearchOutcome(error=f"exception {type(e).__name__}: {e}"[:300])
        seconds = time.time() - t0
        last[service(provider)] = time.time()

        status_code, retry_after = transport.last or (0, None)
        error, kind = out.error or "", out.kind
        if error and not provider.startswith(("agentreach:", "searxng")):
            # academic adapters report "http_429" without kind or Retry-After
            if status_code in (429, 503):
                kind = ratelimit.RATE_LIMITED
                out.retry_after = ratelimit.retry_after_seconds(retry_after)
        engines = collections.Counter(e for r in out.results for e in r.engines)
        unresponsive = list(out.blocked or [])
        status, pause = "done", 0.0
        if error and kind == ratelimit.RATE_LIMITED:
            status = "pending"
            floor = 3600.0 if provider.startswith("agentreach:") else 0.0
            pause = cool.hit(provider, out.retry_after, floor=floor)
            refusals[provider] += 1
            if refusals[provider] >= MAX_RATE_HITS:
                stopped[provider] = f"rate limited {MAX_RATE_HITS} times in a row"
        elif error and kind == ratelimit.PERMANENT:
            status = "blocked"
            stopped[provider] = f"refused: {error[:160]}"
        elif error:
            tries = engine._attempt(q["id"])
            status = "pending" if tries < 3 else "failed"
            fails[provider] += 1
            if fails[provider] >= 5:
                local[provider] = time.time() + 600
                fails[provider] = 0
                degraded[("pause", provider)] += 1
                if degraded[("pause", provider)] >= 3:
                    stopped[provider] = f"kept failing: {error[:160]}"
        elif (provider == "searxng" and not (set(engines) & WEB_ENGINES)
              and set(unresponsive) & WEB_ENGINES and degraded[q["id"]] < 3):
            degraded[q["id"]] += 1
            status, pause = "pending", 600.0
            local[provider] = time.time() + pause
        if not error:
            fails[provider] = 0
            refusals[provider] = 0
            cool.ok(provider)

        n_new = 0
        if status == "done":
            n_new = engine.ingest(q["run_id"], q["id"], provider, out.results, q["iteration"],
                                  q["subdirection_id"], q["intent"])
        store.x("UPDATE queries SET status=?, n_results=?, n_new=?, cached=0, error=?, blocked=?, "
                "executed=strftime('%Y-%m-%d %H:%M:%f','now') WHERE id=?",
                (status, len(out.results), n_new, error[:300], ",".join(unresponsive), q["id"]))
        store.x("INSERT INTO attempts VALUES(?,?,?,?,?,?,?,?,?,?)",
                (q["id"], t0, provider, round(seconds, 2), len(out.results), status, error[:300],
                 round(pause), json.dumps(engines), json.dumps(unresponsive)))
        store.commit()
        done = store.one("SELECT COUNT(*) n FROM queries WHERE status='done'")["n"]
        print(f"[{q['priority']:3}] b{q['iteration']:02} {provider:18} {status:7} n={len(out.results):3} "
              f"new={n_new:3} done={done} {error[:60]}" + (f" pause={pause:.0f}s" if pause else ""),
              flush=True)
    counts = {r["status"]: r["n"] for r in store.q("SELECT status, COUNT(*) n FROM queries GROUP BY status")}
    summary = {"counts": counts, "stopped": stopped, "session_seconds": round(time.time() - t_start),
               "peak_rss_mb": round(peak_rss_mb()), "active_pauses": {k: round(v) for k, v in cool.active().items()}}
    print("SUMMARY", json.dumps(summary), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "plan":
        build_plan()
    else:
        run(sys.argv[2] if len(sys.argv) > 2 else None)
