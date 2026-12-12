"""Orchestrarea: plan -> descoperire -> filtrare -> extragere -> scor -> acoperire ->
lacune / contradictii / snowballing -> ... pana la o conditie de oprire.

Fiecare pas scrie in baza de date, deci o cercetare intrerupta (Ctrl+C, inchidere) se
reia cu `resume`. Motivul opririi distinge clar finalizarea de oprirea cauzata de buget,
blocaje sau saturatie cu lacune ramase."""
from __future__ import annotations

import json
import time

from . import config as config_mod
from .classify import classify
from .coverage import compute as compute_coverage
from .embed import EmbeddingIndex, get_embedder
from .extract import Extractor
from .importer import import_file
from .net import Http
from collections import defaultdict

from .plan import (Planner, decompose_auto, load_plan_file, parse_mix, query_group,
                   subdirection_query_text)
from .score import Scorer
from .screen import Screener, calibrate, origin_groups
from .select import select
from . import ratelimit
from .ratelimit import Cooldowns
from .util import canonical_arxiv
from .sources import build_sources
from .util import clean_url, domain_matches, host_of, log as default_log, normalize_url, now_iso

COMPLETE_REASONS = {"completed", "completed_saturated"}
STOP_TEXT = {
    "completed": "FINALIZATA: toate celulele de acoperire sunt acoperite si tinta de rezultate "
                 "brute a fost atinsa",
    "completed_saturated": "FINALIZATA prin saturatie: toate celulele sunt acoperite; cautarile "
                           "noi nu mai aduc informatie noua (tinta de rezultate brute neatinsa)",
    "saturated_with_gaps": "OPRITA (saturatie cu lacune): cautarile nu mai aduc informatie noua, "
                           "dar unele celule au ramas neacoperite",
    "no_queries_left": "OPRITA: nu mai exista query-uri de incercat, au ramas lacune",
    "budget_queries": "OPRITA (buget): limita de query-uri",
    "budget_time": "OPRITA (buget): limita de timp",
    "budget_fetches": "OPRITA (buget): limita de descarcari",
    "budget_iterations": "OPRITA (buget): limita de iteratii",
    "blocked": "OPRITA (blocaje): sursele de cautare refuza sau nu raspund",
    "interrupted": "INTRERUPTA: se poate relua cu `resume`",
    "director_stop": "OPRITA la cererea directorului (director.honor_stop = true)",
    "discovery_deferred": "DESCOPERIRE INCOMPLETA: unele surse au limitat cererile; query-urile "
                          "raman in asteptare (`discover` sau `resume`)",
}


class Engine:
    def __init__(self, store, cfg: dict, *, http=None, sources=None, embedder=None,
                 log=default_log, agentreach_runner=None, clock=time.time, sleep=time.sleep,
                 director=None):
        self.store, self.cfg, self.log, self.clock = store, cfg, log, clock
        self._director = director            # EXPERIMENTAL: vezi rengine/director (None = nu exista)
        self._cp = None
        self._slice_hit = False
        self.http = http or Http(cfg["network"])
        self.sources = sources if sources is not None else build_sources(
            cfg, self.http, store, runner=agentreach_runner)
        self.embedder = embedder or get_embedder("auto")
        self.index = EmbeddingIndex(store, self.embedder)
        self.disabled: set[str] = set()
        self.fail_streak: dict[str, int] = {}
        self.deferred: set[str] = set()      # limitate in aceasta rulare: raman in asteptare
        self.sleep, self.waited = sleep, 0.0
        self.cooldowns = Cooldowns(cfg, clock)
        self._t0 = clock()
        self._contrib: dict[str, list[int]] = {}   # ultimele n_new pe furnizor (poarta de redundanta)
        self._gated: set[str] = set()
        self._probe_ids: set[int] = set()
        self._gate_seen: dict[str, int] = {}

    # ===================================================================== pornire
    def start(self, topic: str, objective: str = "", project: str = "default",
              subtopics: list[str] | None = None, plan_file: str | None = None,
              imports: list[str] | None = None, reuse: bool = True) -> int:
        objective = objective or topic
        pid = self.store.project(project)
        run_id = self.store.create_run(pid, topic, objective, config_mod.dumps(self.cfg))
        self.log(f"Cercetarea #{run_id}: {topic}")
        self.log(f"  obiectiv: {objective}")
        self.log(f"  surse active: {', '.join(self.sources) or '(niciuna)'} | embeddings: "
                 f"{self.embedder.name}")
        for path in imports or []:
            st = import_file(self.store, path, run_id=run_id)
            self.log(f"  import {path}: {st['imported']} documente ({st['comments']} comentarii)")
            self.store.event(run_id, "import", st)
        if reuse:
            n = self.reuse_previous(run_id, objective)
            if n:
                self.log(f"  reutilizate din cercetari anterioare (reevaluate pentru acest "
                         f"obiectiv): {n}")
        self.plan(run_id, topic, objective, subtopics, plan_file)
        self.store.set_run(run_id, phase="search", iteration=1)
        return self.loop(run_id)

    def resume(self, run_id: int) -> int:
        run = self.store.run(run_id)
        if not run:
            raise SystemExit(f"Cercetarea #{run_id} nu exista.")
        if run["status"] == "finished" and run["complete"]:
            self.log(f"Cercetarea #{run_id} e deja finalizata ({run['stop_reason']}).")
            return run_id
        self._t0 = self.clock() - float(run["elapsed"] or 0)
        self.store.set_run(run_id, status="running", stop_reason=None, finished=None)
        self.log(f"Reiau cercetarea #{run_id} de la iteratia {run['iteration']} "
                 f"(faza {run['phase']}).")
        if run["phase"] == "plan":
            self.plan(run_id, run["topic"], run["objective"], None, None)
            self.store.set_run(run_id, phase="search", iteration=1)
        return self.loop(run_id)

    # ===================================================================== reutilizare
    def reuse_previous(self, run_id: int, objective: str, limit: int = 3000) -> int:
        rows = self.store.q("SELECT d.source_id, d.title, d.text FROM documents d WHERE "
                            "d.status IN ('complete','partial') AND d.source_id NOT IN "
                            "(SELECT source_id FROM run_sources WHERE run_id=?) "
                            "ORDER BY d.extracted_at DESC LIMIT ?", (run_id, limit))
        if not rows:
            return 0
        vecs = self.index.get([(r["source_id"], "text",
                                f"{r['title'] or ''}. {(r['text'] or '')[:3000]}") for r in rows])
        ov = self.index.encode([objective])[0]
        from .background import relevance_scale
        lo, hi = relevance_scale(self.cfg, self.index, [objective])
        min_rel = float(self.cfg["screen"]["min_relevance"])
        n = 0
        for r in rows:
            c = sum(a * b for a, b in zip(vecs[r["source_id"]], ov))
            if calibrate(c, lo, hi) >= min_rel:
                self.store.link_run_source(run_id, r["source_id"], "reuse", 0, provider="reuse")
                n += 1
        self.store.commit()
        return n

    # ===================================================================== plan
    def plan(self, run_id, topic, objective, subtopics, plan_file) -> None:
        st = self.store
        st.add_subdirection(run_id, topic, objective, "topic")
        planner = Planner(self.cfg, st, run_id, topic, self.sources, self.index)
        if plan_file:
            plan = load_plan_file(plan_file)
            for s in plan["subdirections"]:
                sid = st.add_subdirection(run_id, s["label"], s["description"], "llm")
                for q in s["queries"]:
                    planner.add(q, "overview", sid, "plan", 1, 2)
            self.log(f"  plan importat: {len(plan['subdirections'])} subdirectii")
        elif subtopics:
            for s in subtopics:
                st.add_subdirection(run_id, s, "", "user")
        else:
            labels = self.explore(run_id, topic, planner)
            for lab in labels:
                st.add_subdirection(run_id, lab, f"{topic}: {lab}", "auto")
            self.log(f"  subdirectii descoperite automat: {', '.join(labels) or '(niciuna)'}")
        if self.cfg["plan"].get("reddit_first"):
            n = planner.reddit_wave(1)
            st.x("INSERT OR REPLACE INTO meta VALUES(?, ?)", (f"reddit_phase_{run_id}", "pending"))
            self.log(f"  faza Reddit: {n} query-uri (restul planului vine dupa ea)")
        else:
            n = planner.initial_wave(1)
        st.commit()
        self.log(f"  matrice de query-uri: {n} query-uri planificate pe "
                 f"{len(st.subdirections(run_id))} subdirectii x "
                 f"{len(self.cfg['plan']['intents'])} intentii")

    def explore(self, run_id: int, topic: str, planner: Planner) -> list[str]:
        """Val de explorare: cateva cautari generale; din titluri si fragmente se extrag
        subtemele recurente (grupate semantic)."""
        k = int(self.cfg["plan"].get("explore_queries", 6))
        tpl = planner.templates
        qs = [topic] + [tpl[i][1].format(s=topic) for i in
                        ("overview", "criticism", "comparisons", "experiences", "evidence",
                         "recommendations") if i in tpl][:max(0, k - 1)]
        provs = [p for p in self.sources if p == "searxng"] or \
            [p for p, s in self.sources.items() if s.kind == "academic"][:1] or \
            list(self.sources)[:1]
        for q in qs:
            for p in provs:
                st_q = planner._provider_query(p, q, "overview")
                self.store.add_query(run_id, p, st_q, intent="overview", purpose="explore",
                                     priority=0, iteration=0)
        self.store.commit()
        self.run_queries(run_id, 0, only_purpose="explore")
        docs = [(r["domain"], f"{r['title']} {r['snippet']}") for r in self.store.q(
            "SELECT s.domain, rr.title, rr.snippet FROM raw_results rr JOIN sources s ON "
            "s.id=rr.source_id WHERE rr.run_id=?", (run_id,))]
        objective = self.store.run(run_id)["objective"]
        return decompose_auto(topic, docs, self.index,
                              int(self.cfg["plan"].get("auto_subdirections", 6)), objective)

    # ===================================================================== cautare
    def ingest(self, run_id: int, query_id, provider: str, results, iteration: int,
               sub_id=None, intent=None, origin: str = "search") -> int:
        new = 0
        for r in results:
            norm = normalize_url(r.url)
            if not norm:
                continue
            if self.cfg["sources"].get("canonical_arxiv", False):
                norm = canonical_arxiv(norm)
            host = host_of(r.url)
            stype = classify(r.url, r.source_type, title=r.title)
            sid, _ = self.store.upsert_source(norm, clean_url(r.url), host, r.title, stype)
            payload = dict(r.payload or {})
            if r.refs:
                payload["_refs"] = r.refs
            self.store.x("INSERT INTO raw_results(run_id, query_id, source_id, provider, rank, "
                         "title, snippet, published, payload, fetched_at) "
                         "VALUES(?,?,?,?,?,?,?,?,?,datetime('now'))",
                         (run_id, query_id, sid, provider, r.rank, r.title, r.snippet,
                          r.published, json.dumps(payload, ensure_ascii=False, default=str)))
            if self.store.link_run_source(run_id, sid, origin, iteration, sub_id, intent,
                                          provider):
                new += 1
        return new

    def _budget_exceeded(self, run_id: int) -> str:
        b = self.cfg["budget"]
        if b.get("max_queries") and self.store.one(
                "SELECT COUNT(*) n FROM queries WHERE run_id=? AND status!='pending'",
                (run_id,))["n"] >= int(b["max_queries"]):
            return "budget_queries"
        if b.get("max_minutes") and (self.clock() - self._t0) / 60 >= float(b["max_minutes"]):
            return "budget_time"
        return ""

    @property
    def _mix(self) -> dict[str, float]:
        return parse_mix(self.cfg.get("mix"))

    def _next_by_mix(self, run_id: int, pend: list) -> "sqlite3.Row":
        """Alege urmatorul query astfel incat bugetul sa se imparta intre grupuri dupa
        ponderile --mix (grupul cel mai ramas in urma fata de pondere merge primul).
        In fiecare grup se pastreaza ordinea normala (prioritate, iteratie)."""
        mix = self._mix
        if len({query_group(q["provider"], q["text"], self.sources) for q in pend}) <= 1:
            return pend[0]
        done = defaultdict(int)
        for r in self.store.q("SELECT provider, text FROM queries WHERE run_id=? AND "
                              "status != 'pending'", (run_id,)):
            done[query_group(r["provider"], r["text"], self.sources)] += 1
        best, best_key = None, None
        for q in pend:
            g = query_group(q["provider"], q["text"], self.sources)
            key = (q["priority"] if q["purpose"] == "reddit_phase" else 1,
                   done[g] / mix.get(g, 1.0))
            if best_key is None or key < best_key:
                best, best_key = q, key
        return best

    def _attempt(self, query_id: int) -> int:
        key = f"attempts:{query_id}"
        row = self.store.one("SELECT value FROM meta WHERE key=?", (key,))
        n = int(row["value"]) + 1 if row else 1
        self.store.x("INSERT OR REPLACE INTO meta VALUES(?, ?)", (key, str(n)))
        return n

    def _wait_or_defer(self, run_id: int, waiting: list) -> bool:
        """Toate query-urile ramase sunt ale unor surse in pauza. Asteapta daca pauza e scurta
        si in bugetul de asteptare; altfel le lasa in asteptare pentru o rulare urmatoare."""
        s = self.cfg["sources"]
        wait = min(self.cooldowns.remaining(q["provider"]) for q in waiting)
        if wait <= float(s.get("max_wait_seconds", 300)) and \
                self.waited + wait <= float(s.get("max_total_wait_seconds", 900)):
            self.log(f"  astept {wait:.0f}s (limita de ritm)")
            self.sleep(wait + 1)
            self.waited += wait
            return True
        for name in {q["provider"] for q in waiting}:
            self.deferred.add(name)
            self.log(f"  ! {name}: pauza de {self.cooldowns.remaining(name):.0f}s, query-urile "
                     f"raman in asteptare")
        return False

    def _pause_floor(self, provider: str) -> float:
        """Agent Reach opreste singur canalul o ora dupa o limita; nu are sens sa intrebam mai
        devreme."""
        if provider.startswith("agentreach:"):
            return float(self.cfg["sources"].get("agentreach_pause_seconds", 3600))
        return 0.0

    # ---- poarta de redundanta (arXiv / Semantic Scholar) ---------------------------------
    def _gate_cfg(self):
        s = self.cfg["sources"]
        if not s.get("academic_redundancy_gate", False):
            return None
        return (set(s.get("academic_gate_providers", ["arxiv", "semanticscholar"])),
                int(s.get("academic_gate_window", 8)), int(s.get("academic_gate_max_new", 0)),
                max(2, int(s.get("academic_gate_probe_every", 6))))

    def _gate_update(self, run_id: int, name: str, qid: int, out, n_new: int) -> None:
        """Un furnizor e redundant cand ultimele `window` cautari reale nu au adus nicio sursa
        noua fata de tot ce stia deja rularea (de la orice furnizor). Are loc doar dupa ce
        aducerea lui marginala a fost zero, nu dupa o presupunere despre acoperire."""
        cfg = self._gate_cfg()
        if not cfg or name not in cfg[0] or out.error or out.cached:
            return
        _, window, max_new, _k = cfg
        if qid in self._probe_ids:                        # proba: a readus ceva nou?
            self._probe_ids.discard(qid)
            if n_new > max_new:
                self._gated.discard(name)
                self._contrib[name] = []
                self.store.event(run_id, "academic_ungated", {"provider": name, "n_new": n_new})
            return
        hist = self._contrib.setdefault(name, [])
        hist.append(n_new)
        del hist[:-window]
        if name not in self._gated and len(hist) == window and sum(hist) <= max_new:
            self._gated.add(name)
            self.store.event(run_id, "academic_gated", {"provider": name, "window": window})
            self.log(f"  ! {name}: redundant (0 surse noi in ultimele {window} cautari); "
                     f"cautarile urmatoare se sar, cu o proba periodica")

    def _apply_gate(self, run_id: int, pend: list) -> list:
        """Query-urile unui furnizor redundant primesc statusul `skipped_redundant`; fiecare
        al k-lea ramane ca proba (daca readuce surse noi, furnizorul e reactivat)."""
        cfg = self._gate_cfg()
        if not cfg or not self._gated:
            return pend
        k, keep = cfg[3], []
        for q in pend:
            name = q["provider"]
            if name not in self._gated or q["id"] in self._probe_ids:
                keep.append(q)
                continue
            self._gate_seen[name] = self._gate_seen.get(name, 0) + 1
            if self._gate_seen[name] % k == 0:
                self._probe_ids.add(q["id"])
                keep.append(q)
            else:
                self.store.x("UPDATE queries SET status='skipped_redundant' WHERE id=?", (q["id"],))
        self.store.commit()
        return keep

    def deferred_queries(self, run_id: int) -> int:
        return sum(1 for q in self.store.pending_queries(run_id)
                   if q["provider"] in self.deferred)

    def run_queries(self, run_id: int, iteration: int, only_purpose: str | None = None,
                    providers: set | None = None, max_queries: int | None = None) -> str:
        """Ruleaza query-urile in asteptare. Intoarce motivul opririi anticipate sau ''.
        `max_queries` (director): se opreste dupa atatea cautari executate si seteaza
        `_slice_hit`; fara el comportamentul e cel de dinainte."""
        st = self.store
        pages = int(self.cfg["sources"].get("searxng_pages", 2))
        self._slice_hit = False
        executed = 0
        while True:
            pend = [q for q in st.pending_queries(run_id)
                    if only_purpose is None or q["purpose"] == only_purpose]
            pend = [q for q in pend if q["provider"] not in self.disabled
                    and q["provider"] not in self.deferred
                    and q["provider"] in self.sources
                    and (providers is None or q["provider"] in providers)]
            pend = [q for q in pend if self._mix.get(query_group(
                q["provider"], q["text"], self.sources), 1.0) > 0]
            pend = self._apply_gate(run_id, pend)
            if not pend:
                return ""
            reason = self._budget_exceeded(run_id)
            if reason:
                return reason
            if max_queries is not None and executed >= max_queries:
                self._slice_hit = True
                return ""
            paused = {p for p in {q["provider"] for q in pend} if self.cooldowns.remaining(p)}
            ready = [q for q in pend if q["provider"] not in paused]
            if not ready:
                self._wait_or_defer(run_id, pend)
                continue
            q = self._next_by_mix(run_id, ready)
            src = self.sources[q["provider"]]
            out = src.search(q["text"], q["page"])
            executed += 1
            n_new = self.ingest(run_id, q["id"], q["provider"], out.results, iteration,
                                q["subdirection_id"], q["intent"])
            novelty = n_new / max(1, len(out.results))
            self._gate_update(run_id, q["provider"], q["id"], out, n_new)
            status = "done" if not out.error else ("blocked" if out.blocked else "failed")
            name = q["provider"]
            if out.error and out.kind == ratelimit.RATE_LIMITED:
                status = "pending"          # se reia; rezultatele deja primite raman
                delay = self.cooldowns.hit(name, out.retry_after,
                                           floor=self._pause_floor(name))
                st.event(run_id, "rate_limited", {"provider": name, "wait_seconds": round(delay),
                                                  "from_retry_after": out.retry_after is not None,
                                                  "query_id": q["id"]})
                if self.cooldowns.hits(name) >= int(self.cfg["sources"].get("max_rate_hits", 4)):
                    self.deferred.add(name)
            elif out.error and out.kind == ratelimit.TEMPORARY and not out.results:
                attempts = self._attempt(q["id"])
                if attempts < int(self.cfg["sources"].get("max_attempts", 3)):
                    status = "pending"
                st.event(run_id, "temporary_error", {"provider": name, "attempt": attempts,
                                                     "query_id": q["id"], "error": out.error[:200]})
            elif not out.error:
                self.cooldowns.ok(name)
            st.x("UPDATE queries SET status=?, n_results=?, n_new=?, novelty=?, cached=?, "
                 "error=?, blocked=?, executed=strftime('%Y-%m-%d %H:%M:%f','now') WHERE id=?",
                 (status, len(out.results), n_new, novelty, int(out.cached), out.error,
                  ",".join(out.blocked), q["id"]))
            if out.blocked:
                st.event(run_id, "blocked", {"provider": q["provider"], "engines": out.blocked})
            # surse care esueaza repetat sunt scoase din aceasta rulare (nu insistam)
            if out.error and not out.results and out.kind != ratelimit.RATE_LIMITED:
                self.fail_streak[q["provider"]] = self.fail_streak.get(q["provider"], 0) + 1
                if self.fail_streak[q["provider"]] >= 5:
                    self.disabled.add(q["provider"])
                    if out.kind == ratelimit.TEMPORARY:       # reluabil mai tarziu
                        self.deferred.add(q["provider"])
                    st.event(run_id, "provider_disabled", {"provider": q["provider"],
                                                           "last_error": out.error})
                    self.log(f"  ! {q['provider']} dezactivat pentru aceasta rulare "
                             f"(5 erori la rand: {out.error[:80]})")
            elif not out.error:
                self.fail_streak[q["provider"]] = 0
            if src.supports_pages and n_new >= 8 and q["page"] < pages:
                st.add_query(run_id, q["provider"], q["text"], page=q["page"] + 1,
                             subdirection_id=q["subdirection_id"], intent=q["intent"],
                             purpose=q["purpose"], priority=q["priority"], iteration=iteration)
            for s in (out.suggestions or [])[:2]:
                st.add_query(run_id, q["provider"], s, subdirection_id=q["subdirection_id"],
                             intent=q["intent"], purpose="suggestion", priority=7,
                             iteration=iteration)
            st.commit()
            raw_total = st.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?",
                               (run_id,))["n"]
            tag = "cache" if out.cached else "live"
            self.log(f"[{q['id']:4}] {tag:5} {q['provider'][:18]:18} p{q['page']} +{n_new:3} nou "
                     f"| brute {raw_total:5} | {q['text'][:55]}"
                     + (f" | blocat: {', '.join(out.blocked)}" if out.blocked else "")
                     + (f" | eroare: {out.error[:50]}" if out.error else ""))
            self.store.set_run(run_id, elapsed=self.clock() - self._t0)

    # ===================================================================== procesare
    def process(self, run_id: int, iteration: int) -> dict:
        st, cfg = self.store, self.cfg
        run = st.run(run_id)
        subs = [(s["id"], subdirection_query_text(run["topic"], s["label"]) + ". " +
                 (s["description"] or "")) for s in st.subdirections(run_id)]
        scr = Screener(cfg, st, run_id, self.index, run["objective"], subs, run["topic"])
        pre = scr.prescreen()
        # extragere: candidatii pastrati, cei mai relevanti primii, in limita bugetului
        b = cfg["budget"]
        fetched = st.one("SELECT COUNT(*) n FROM documents d JOIN run_sources rs ON "
                         "rs.source_id=d.source_id AND rs.run_id=?", (run_id,))["n"]
        room = int(b.get("fetch_per_iteration", 250))
        if b.get("max_fetches"):
            room = min(room, max(0, int(b["max_fetches"]) - fetched))
        cand = st.q("SELECT s.id, s.url, s.domain, s.source_type, (SELECT json_extract(rr.payload,"
                    " '$.oa_url') FROM raw_results rr WHERE rr.source_id=s.id AND "
                    " json_extract(rr.payload, '$.oa_url') != '' LIMIT 1) AS oa_url "
                    "FROM screening sc JOIN sources s "
                    "ON s.id=sc.source_id WHERE sc.run_id=? AND sc.stage='pre' AND "
                    "sc.decision='keep' AND s.id NOT IN (SELECT source_id FROM documents) "
                    "ORDER BY sc.value DESC", (run_id,))
        reused = st.q("SELECT s.id, s.url, s.domain, s.source_type FROM screening sc JOIN sources "
                      "s ON s.id=sc.source_id WHERE sc.run_id=? AND sc.stage='pre' AND "
                      "sc.decision='keep' AND s.id IN (SELECT source_id FROM documents) AND "
                      "s.id NOT IN (SELECT source_id FROM screening WHERE run_id=? AND "
                      "stage='content')", (run_id, run_id))
        ex = Extractor(cfg, st, self.http, {k: v for k, v in self.sources.items()
                                            if k.startswith("agentreach:")})
        waiting = []        # motivele pentru care pauza a expirat si merita cerut din nou
        if not self.cooldowns.remaining("captions:youtube"):
            waiting += ["rate_limited", "http_429", "cooldown"]
        if not self.cooldowns.remaining("ncbi"):
            waiting += ["rate_limited_ncbi"]
        retry = st.q(
            "SELECT s.id, s.url, s.domain, s.source_type FROM documents d JOIN sources s ON "
            "s.id=d.source_id JOIN run_sources rs ON rs.source_id=s.id AND rs.run_id=? WHERE "
            f"d.reason IN ({','.join('?' * len(waiting))})", (run_id, *waiting)) if waiting else []
        for r in retry:       # verdictul pe fragment se reface pe continutul obtinut
            st.x("DELETE FROM screening WHERE run_id=? AND source_id=? AND stage IN "
                 "('content','dedup') AND (override IS NULL OR override='')", (run_id, r["id"]))
        todo = [dict(r) for r in cand[:room]] + [dict(r) for r in reused] + [dict(r) for r in retry]
        ext = ex.run(todo, progress=lambda d, n: self.log(f"  extragere {d}/{n}")) if todo else {}
        budget_hit = bool(b.get("max_fetches")) and len(cand) > room and room < len(cand)
        # PDF-urile descoperite la extragere isi schimba tipul
        st.x("UPDATE sources SET source_type=CASE WHEN source_type='academic' THEN 'academic' "
             "ELSE 'report' END WHERE id IN (SELECT source_id FROM documents WHERE method='pypdf')")
        post = scr.postscreen()
        dd = scr.dedup()
        deps = scr.link_dependencies()
        groups = origin_groups(st, run_id)
        Scorer(cfg, st, run_id, groups).run()
        sel = select(cfg, st, run_id, self.index, groups)
        cov = compute_coverage(cfg, st, run_id, iteration, self.index, groups)
        self.log(f"  iteratia {iteration}: pre-filtrare {pre} | extragere "
                 f"{ {k: v for k, v in ext.items() if k != 'reasons'} } | continut {post} | "
                 f"duplicate {dd} | dependente {deps} | retinute {sel.get('selected', 0)} | "
                 f"acoperire {cov['covered']}/{cov['cells']}")
        st.event(run_id, "iteration", {"iteration": iteration, "prescreen": pre,
                                       "extract": ext, "content": post, "dedup": dd,
                                       "selection": sel,
                                       "coverage": {k: cov[k] for k in ("covered", "cells",
                                                                        "concepts_total")}})
        st.commit()
        return {"coverage": cov, "selection": sel, "fetch_budget_hit": budget_hit}

    # ===================================================================== snowballing
    def snowball(self, run_id: int, iteration: int, top: int = 15) -> int:
        st = self.store
        rows = st.q("SELECT sel.source_id, d.links, s.domain FROM selection sel JOIN documents d "
                    "ON d.source_id=sel.source_id JOIN sources s ON s.id=sel.source_id "
                    "WHERE sel.run_id=? ORDER BY sel.rank LIMIT ?", (run_id, top))
        no_fetch = set(self.cfg["network"].get("no_fetch_domains", []))
        from .sources.base import RawResult
        n = 0
        for r in rows:
            picked = 0
            for link in json.loads(r["links"] or "[]"):
                host = host_of(link)
                path = link.split(host, 1)[-1] if host else ""
                if (not host or host == r["domain"] or domain_matches(host, no_fetch)
                        or path.count("/") < 2 or len(path) < 12):
                    continue
                n += self.ingest(run_id, None, "snowball:link", [RawResult(url=link)], iteration,
                                 origin="snowball")
                picked += 1
                if picked >= 5:
                    break
        # referinte academice (OpenAlex)
        oa = self.sources.get("openalex")
        if oa is not None and "openalex" not in self.disabled \
                and not self.cooldowns.remaining("openalex"):
            refs = []
            for row in st.q("SELECT rr.payload FROM raw_results rr JOIN selection sel ON "
                            "sel.source_id=rr.source_id AND sel.run_id=rr.run_id WHERE "
                            "rr.run_id=? AND rr.provider='openalex' ORDER BY sel.rank LIMIT ?",
                            (run_id, top)):
                refs += [x for x in json.loads(row["payload"] or "{}").get("_refs", [])
                         if "openalex.org/W" in x][:10]
            if refs:
                n += self.ingest(run_id, None, "snowball:openalex", oa.resolve(refs[:100]),
                                 iteration, origin="snowball")
                fail = getattr(oa, "last_failure", None)
                if fail is not None and fail.kind == ratelimit.RATE_LIMITED:
                    delay = self.cooldowns.hit("openalex", fail.retry_after)
                    st.event(run_id, "rate_limited", {"provider": "openalex", "query_id": None,
                                                      "wait_seconds": round(delay),
                                                      "from_retry_after": fail.retry_after is not None,
                                                      "stage": "snowball"})
        st.commit()
        return n

    # ===================================================================== bucla
    def _novelty(self, run_id: int) -> tuple[float, int]:
        """Noutatea recenta, pe grupuri de surse (reddit/web/academic/...): pentru fiecare
        grup, ultimele `novelty_window` cautari. Cercetarea e saturata doar daca TOATE
        grupurile active sunt saturate (un grup epuizat nu opreste celelalte). Intoarce
        noutatea maxima intre grupuri si cate cautari are cel mai bogat grup."""
        w = int(self.cfg["stop"].get("novelty_window", 20))
        rows = self.store.q(
            "SELECT provider, text, n_results, n_new FROM queries WHERE run_id=? AND "
            "status='done' AND cached=0 AND purpose!='explore' ORDER BY executed DESC, id DESC",
            (run_id,))
        by = defaultdict(list)
        mix = self._mix
        for r in rows:
            g = query_group(r["provider"], r["text"], self.sources)
            if mix.get(g, 1.0) > 0 and len(by[g]) < w:
                by[g].append(r)
        if not by:
            return 1.0, 0
        pending = {query_group(q["provider"], q["text"], self.sources)
                   for q in self.store.pending_queries(run_id)}
        best, n_max = 0.0, 0
        for g, rs in by.items():
            res = sum(r["n_results"] or 0 for r in rs)
            nov = (sum(r["n_new"] or 0 for r in rs) / res) if res else 1.0
            # un grup cu prea putine cautari, dar inca cu cautari in asteptare, nu e saturat
            if len(rs) < w and g in pending:
                nov = 1.0
            best = max(best, nov)
            n_max = max(n_max, len(rs))
        return best, n_max

    def loop(self, run_id: int) -> int:
        st, cfg = self.store, self.cfg
        reason, detail = "", {}
        try:
            while True:
                run = st.run(run_id)
                it = int(run["iteration"] or 1)
                st.set_run(run_id, phase="search")
                rp = st.one("SELECT value FROM meta WHERE key=?", (f"reddit_phase_{run_id}",))
                if rp and rp["value"] == "pending":
                    early = self.reddit_phase(run_id, it)
                    if early:
                        reason = early
                        break
                early = self._discover(run_id, it)
                st.set_run(run_id, phase="process")
                res = self.process(run_id, it)
                cov = res["coverage"]
                raw_total = st.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?",
                                   (run_id,))["n"]
                target = int(cfg["targets"].get("raw_results", 500))
                novelty, nq = self._novelty(run_id)
                saturated = nq >= int(cfg["stop"]["novelty_window"]) and \
                    novelty < float(cfg["stop"]["novelty_threshold"])
                gaps = cov["gaps"]
                live_providers = [p for p in self.sources if p not in self.disabled]
                detail = {"raw_results": raw_total, "raw_target": target,
                          "coverage": f"{cov['covered']}/{cov['cells']}",
                          "novelty_recent": round(novelty, 3), "iteration": it,
                          "gaps": [{"subdirection_id": s, "intent": i} for s, i in gaps]}
                self.log(f"  brute {raw_total}/{target} | noutate recenta {novelty:.1%} | "
                         f"lacune {len(gaps)}")
                if early:
                    reason = early
                elif not live_providers and self.sources:
                    reason = "blocked"
                elif not gaps and raw_total >= target:
                    reason = "completed"
                elif saturated:
                    reason = "completed_saturated" if not gaps else "saturated_with_gaps"
                elif res["fetch_budget_hit"]:
                    reason = "budget_fetches"
                elif cfg["budget"].get("max_iterations") and it >= int(
                        cfg["budget"]["max_iterations"]):
                    reason = "budget_iterations"
                if reason:
                    break
                # urmatorul val: lacune, contradictii, snowballing, apoi extindere
                planner = Planner(cfg, st, run_id, run["topic"], {
                    k: v for k, v in self.sources.items() if k not in self.disabled}, self.index)
                n = planner.gap_queries(gaps, it + 1, self.refine_terms(run_id, run["topic"]))
                claims = [(None, r["text"]) for r in st.q(
                    "SELECT text FROM claims WHERE run_id=? AND quote_verified=1 AND "
                    "kind IN ('evidence','observation') "
                    "ORDER BY id DESC LIMIT 15", (run_id,))]
                n += planner.contradiction_queries(it + 1, claims)
                sb = self.snowball(run_id, it + 1)
                if raw_total < target and not gaps:
                    all_cells = [(s["id"], i) for s in st.subdirections(run_id)
                                 for i in cfg["plan"]["intents"]]
                    n += planner.gap_queries(all_cells, it + 1)
                cpr = self._checkpoint(run_id, it + 1, "iteration_end")
                n += cpr["queries_added"]
                st.commit()
                self.log(f"  iteratia {it + 1}: {n} query-uri noi, {sb} candidati din "
                         f"snowballing")
                if cpr["stop_requested"] and cfg.get("director", {}).get("honor_stop"):
                    reason = "director_stop"
                    break
                if n == 0 and sb == 0 and \
                        len(st.pending_queries(run_id)) <= self.deferred_queries(run_id):
                    reason = "no_queries_left" if gaps else "completed_saturated"
                    break
                st.set_run(run_id, iteration=it + 1)
        except KeyboardInterrupt:
            reason = "interrupted"
            st.set_run(run_id, status="interrupted", stop_reason=reason,
                       stop_detail=json.dumps(detail, ensure_ascii=False),
                       elapsed=self.clock() - self._t0)
            self.log("\nIntrerupt. Reiei cu: research.py resume " + str(run_id))
            return run_id
        if self.deferred_queries(run_id):
            detail["deferred_queries"] = self.deferred_queries(run_id)
            if reason in COMPLETE_REASONS or reason in ("no_queries_left", "blocked"):
                reason = "discovery_deferred"
        complete = reason in COMPLETE_REASONS
        st.set_run(run_id, status="finished", phase="done", stop_reason=reason,
                   stop_detail=json.dumps(detail, ensure_ascii=False), complete=int(complete),
                   finished=now_iso(),
                   elapsed=self.clock() - self._t0)
        self.log(f"\n{STOP_TEXT.get(reason, reason)}")
        return run_id

    # ===================================================================== director (experimental)
    def _checkpointer(self):
        """None in `programmatic` mode: the engine then runs exactly as before the director."""
        from .director import Checkpointer, build_director, enabled
        if not enabled(self.cfg):
            return None
        if self._cp is None:
            self._cp = Checkpointer(self, self._director or build_director(self.cfg, self.store))
        return self._cp

    def _discover(self, run_id: int, it: int) -> str:
        cp = self._checkpointer()
        if cp is None:
            return self.run_queries(run_id, it)
        from .director import slice_size
        every = slice_size(self.cfg)
        while True:
            early = self.run_queries(run_id, it, max_queries=every)
            if early or not self._slice_hit:
                return early
            r = cp.run(run_id, it, "queries")
            self.log(f"  director: punct de control {r.get('call_id', '-')}: "
                     f"{r['queries_added']} query-uri adaugate" +
                     (f" (omis: {r['skipped']})" if r["skipped"] else ""))
            if r["stop_requested"] and self.cfg["director"].get("honor_stop"):
                return "director_stop"

    def _checkpoint(self, run_id: int, iteration: int, trigger: str) -> dict:
        cp = self._checkpointer()
        if cp is None or not self.cfg["director"].get("checkpoint_at_iteration_end", True):
            return {"queries_added": 0, "stop_requested": False}
        r = cp.run(run_id, iteration, trigger)
        self.log(f"  director: {trigger}: {r['queries_added']} query-uri adaugate")
        return r

    def reddit_phase(self, run_id: int, it: int) -> str:
        """--reddit-first: ruleaza si proceseaza intai cautarile Reddit; apoi adauga planul
        independent (aceleasi sabloane, fara nimic preluat de pe Reddit) si un numar plafonat
        de cautari care VERIFICA in alte surse temele ridicate pe Reddit."""
        st = self.store
        early = self.run_queries(run_id, it, only_purpose="reddit_phase")
        if early:
            return early
        st.x("UPDATE run_sources SET phase='reddit' WHERE run_id=? AND phase IS NULL",
             (run_id,))
        res = self.process(run_id, it)
        run = st.run(run_id)
        planner = Planner(self.cfg, st, run_id, run["topic"], {
            k: v for k, v in self.sources.items() if k not in self.disabled}, self.index)
        n_ind = planner.initial_wave(it, exclude_groups=("reddit",))
        share = float(self.cfg["plan"].get("reddit_guided_share", 0.3))
        cap = int(n_ind * share / max(1e-9, 1 - share))
        terms = self.refine_terms(run_id, run["topic"], phase="reddit")
        n_g = planner.guided_queries(terms, it, cap)
        st.x("INSERT OR REPLACE INTO meta VALUES(?, ?)", (f"reddit_phase_{run_id}", "done"))
        st.event(run_id, "reddit_phase", {"independent": n_ind,
                                          "guided": n_g, "terms": terms})
        st.commit()
        self.log(f"  faza Reddit gata | urmeaza {n_ind} cautari independente + {n_g} ghidate "
                 f"de temele de pe Reddit (verificare in alte surse)")
        return ""

    def refine_terms(self, run_id: int, topic: str, phase: str | None = None) -> dict[int, list[str]]:
        from .plan import candidate_phrases
        out = {}
        extra = " AND rs.phase=?" if phase else ""
        for s in self.store.subdirections(run_id):
            args = (run_id, s["id"]) + ((phase,) if phase else ())
            docs = [(r["domain"], f"{r['title']} {(r['text'] or '')[:1500]}") for r in self.store.q(
                "SELECT s.domain, s.title, d.text FROM run_sources rs JOIN sources s ON "
                "s.id=rs.source_id JOIN documents d ON d.source_id=s.id WHERE rs.run_id=? AND "
                "rs.subdirection_id=?" + extra + " LIMIT 200", args)]
            label_kw = set(s["label"].lower().split())
            out[s["id"]] = [p for p, _ in candidate_phrases(f"{topic} {s['label']}", docs)
                            if not set(p.split()) & label_kw][:4]
        return out
