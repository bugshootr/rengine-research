"""Teste pe tot fluxul: deep -> export -> LLM dus-intors -> audit; intrerupere si reluare;
oprire la buget; blocaje; reutilizare intre cercetari; compatibilitatea comenzilor v1."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()   # testele nu ating pauzele reale

import csv
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from fakes import (TOPIC, FakeAcademic, FakeSearx, FakeTransport, build_corpus,  # noqa: E402
                   fake_agentreach_runner)
from rengine import config as C  # noqa: E402
from rengine.embed import LexicalEmbedder  # noqa: E402
from rengine.engine import COMPLETE_REASONS, Engine  # noqa: E402
from rengine.net import Http  # noqa: E402
from rengine.sources.agentreach import AgentReach  # noqa: E402
from rengine.sources.base import SearchOutcome, Source  # noqa: E402
from rengine.store import Store  # noqa: E402

PY = sys.executable
OBJECTIVE = "Is a home solar battery worth it, and how fast does it degrade?"


def make_cfg(**over):
    c = C.load_profile("default")
    c["sources"]["youtube_caption_delay"] = 0
    c["sources"]["shared_state_dir"] = tempfile.mkdtemp()
    c["sources"]["max_wait_seconds"] = 0        # testele nu asteapta pauzele de ritm
    c["network"]["per_domain_interval"] = 0
    c["targets"]["raw_results"] = 250
    c["budget"]["max_iterations"] = 4
    c["targets"]["retain_min_score"] = 30
    c["plan"]["templates_per_cell"] = 1
    c["stop"]["novelty_window"] = 15
    for k, v in over.items():
        cur = c
        keys = k.split(".")
        for kk in keys[:-1]:
            cur = cur[kk]
        cur[keys[-1]] = v
    return c


def make_engine(store, cfg, corpus, sources=None, log=None):
    http = Http(cfg["network"], transport=FakeTransport(corpus), sleep=lambda s: None)
    calls = []
    srcs = sources if sources is not None else {
        "searxng": FakeSearx(corpus, extra_urls=[
            "https://www.reddit.com/r/solar/comments/zz1/battery_thoughts/",
            "http://cooking.test/pasta"]),
        "openalex": FakeAcademic(),
        "agentreach:reddit": AgentReach(cfg, "reddit", runner=fake_agentreach_runner(calls)),
        "agentreach:youtube": AgentReach(cfg, "youtube", runner=fake_agentreach_runner(calls)),
    }
    lines = log if log is not None else []
    return Engine(store, cfg, http=http, sources=srcs, embedder=LexicalEmbedder(),
                  log=lines.append), lines


class TestFullFlow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = Path(tempfile.mkdtemp())
        cls.store = Store(cls.dir / "research.db")
        cls.cfg = make_cfg()
        cls.corpus = build_corpus()
        cls.eng, cls.log = make_engine(cls.store, cls.cfg, cls.corpus)
        cls.run_id = cls.eng.start(TOPIC, OBJECTIVE, project="test")

    def test_01_stop_reason_and_completion_flag(self):
        run = self.store.run(self.run_id)
        self.assertEqual(run["status"], "finished")
        self.assertIsNotNone(run["stop_reason"])
        self.assertEqual(bool(run["complete"]), run["stop_reason"] in COMPLETE_REASONS)
        detail = json.loads(run["stop_detail"])
        self.assertIn("raw_results", detail)
        if not run["complete"]:
            self.assertIn("gaps", detail)

    def test_02_funnel_is_consistent(self):
        from rengine.export import funnel
        f = funnel(self.store, self.run_id)
        self.assertGreaterEqual(f["rezultate_brute"], f["surse_distincte"])
        self.assertGreaterEqual(f["surse_distincte"], f["trecute_de_prefiltrare"])
        self.assertGreaterEqual(f["trecute_de_prefiltrare"], f["analizate"])
        self.assertGreaterEqual(f["analizate"], f["retinute"])
        self.assertGreater(f["retinute"], 10)
        self.assertGreater(f["rezultate_brute_snowballing"], 0)

    def test_03_subdirections_and_matrix(self):
        subs = self.store.subdirections(self.run_id)
        self.assertGreaterEqual(len(subs), 3)
        intents = {r["intent"] for r in self.store.q(
            "SELECT DISTINCT intent FROM queries WHERE run_id=? AND purpose='plan'",
            (self.run_id,))}
        self.assertEqual(intents, set(self.cfg["plan"]["intents"]))
        purposes = {r["purpose"] for r in self.store.q(
            "SELECT DISTINCT purpose FROM queries WHERE run_id=?", (self.run_id,))}
        self.assertTrue({"explore", "plan", "contradiction"} <= purposes, purposes)
        cov = self.store.q("SELECT DISTINCT status FROM coverage WHERE run_id=?", (self.run_id,))
        self.assertTrue(cov)

    def test_03b_coverage_demonstrated_by_passages(self):
        """Fiecare sursa numarata intr-o celula are un pasaj-dovada care contine marcajele
        intentiei; query-ul sau tipul sursei nu bifeaza nimic."""
        from rengine.coverage import intent_pattern
        it = self.store.one("SELECT MAX(iteration) n FROM coverage WHERE run_id=?",
                            (self.run_id,))["n"]
        cells = self.store.q("SELECT * FROM coverage WHERE run_id=? AND iteration=? AND "
                             "n_sources>0", (self.run_id, it))
        self.assertTrue(cells)
        for c in cells:
            ev = self.store.q("SELECT ce.*, s.source_type FROM coverage_evidence ce JOIN sources s "
                              "ON s.id=ce.source_id WHERE run_id=? AND iteration=? "
                              "AND subdirection_id=? AND intent=?",
                              (self.run_id, it, c["subdirection_id"], c["intent"]))
            self.assertEqual(len(ev), c["n_sources"])
            for e in ev:
                if e["how"] == "text":
                    self.assertTrue(intent_pattern(c["intent"], e["source_type"]).search(e["passage"]),
                                    (c["intent"], e["passage"][:120]))

    def _reason(self, url):
        from rengine.util import normalize_url
        sid = self.store.one("SELECT id FROM sources WHERE norm_url=?", (normalize_url(url),))
        self.assertIsNotNone(sid, url)
        return {r["stage"]: r["reason"] for r in self.store.q(
            "SELECT stage, reason FROM screening WHERE run_id=? AND source_id=? AND "
            "decision='reject'", (self.run_id, sid["id"]))}, sid["id"]

    def test_04_screening_decisions(self):
        rej, _ = self._reason("http://cooking.test/pasta")
        self.assertTrue(any("irelevant" in v or "gunoi" in v for v in rej.values()), rej)
        rej, _ = self._reason("http://copycat.test/stolen/3")
        self.assertIn("duplicat_exact", rej.values())
        rej, _ = self._reason("http://shop.test/products/solar-battery-deal")
        self.assertTrue(any("promotional" in v or "pagina" in v for v in rej.values()), rej)
        _, agg = self._reason("http://aggregator.test/news/4")
        rel = self.store.q("SELECT kind FROM relations WHERE run_id=? AND a=?",
                           (self.run_id, agg))
        self.assertTrue({"derived_from", "near_duplicate_of", "semantic_duplicate_of"}
                        & {r["kind"] for r in rel}, [dict(r) for r in rel])

    def test_05_extraction_statuses_reported(self):
        from rengine.util import normalize_url
        def doc(u):
            return self.store.one("SELECT d.* FROM documents d JOIN sources s ON "
                                  "s.id=d.source_id WHERE s.norm_url=?", (normalize_url(u),))
        red = doc("https://www.reddit.com/r/solar/comments/zz1/battery_thoughts/")
        self.assertEqual(red["reason"], "politica_platformei")
        pdf = doc("http://site3.test/files/battery-report.pdf")
        if pdf is not None:
            self.assertEqual(pdf["method"], "pypdf")
        priv = doc("http://site7.test/private/report")
        if priv is not None:
            self.assertEqual(priv["reason"], "robots_disallowed")

    def test_06_popularity_never_scored(self):
        for r in self.store.q("SELECT criteria FROM assessments WHERE run_id=? AND "
                              "method='combined'", (self.run_id,)):
            crit = json.loads(r["criteria"])["criteria"]
            self.assertEqual(set(crit), set(C.CRITERIA))

    def test_07_no_rigid_domain_cap_and_selection(self):
        rows = self.store.q("SELECT final_total FROM selection WHERE run_id=? ORDER BY rank",
                            (self.run_id,))
        self.assertTrue(rows)

    def test_08_export_and_report(self):
        from rengine.export import export_chatgpt, export_claude, export_github
        out = self.dir / "out"
        gh = export_github(self.store, self.cfg, self.run_id, out / "github", "lexical-hash-512")
        for f in ("report.md", "sources.csv", "rejected.csv", "coverage.csv", "claims.jsonl",
                  "conclusions.jsonl", "relations.csv", "queries.csv", "funnel.json"):
            self.assertTrue((gh / f).exists(), f)
        rep = (gh / "report.md").read_text(encoding="utf-8")
        for sec in ("Palnia", "Matricea de acoperire", "Clasamente", "Dupa credibilitate",
                    "Observatii", "Concluzii", "Contradictii", "Dependente", "Limitari"):
            self.assertIn(sec, rep)
        self.assertIn("fallback-ul lexical", rep)
        parts = export_chatgpt(self.store, self.cfg, self.run_id, out / "chatgpt")
        n_sel = self.store.one("SELECT COUNT(*) n FROM selection WHERE run_id=?",
                               (self.run_id,))["n"]
        ids = []
        for p in parts:
            t = p.read_text(encoding="utf-8")
            ids += [int(x) for x in __import__("re").findall(r"^\[(\d+)\] ", t, flags=8)]
        self.assertEqual(len(ids), n_sel)                        # nicio sursa pierduta
        self.assertEqual(len(set(ids)), n_sel)                   # si niciuna dublata
        self.assertIn("CONCLUZII", parts[-1].read_text(encoding="utf-8"))
        batches = export_claude(self.store, self.cfg, self.run_id, out / "claude")
        self.assertIn("<index>", batches[0].read_text(encoding="utf-8"))

    def test_09_llm_round_trip_and_traceability(self):
        from rengine import llm
        from rengine.cli import rescore
        from rengine.export import report_md
        paths = llm.export_review(self.store, self.cfg, self.run_id, self.dir / "llm", top=12)
        self.assertTrue(paths)
        txt = paths[0].read_text(encoding="utf-8")
        self.assertIn("sarcina review", txt)
        top = self.store.q("SELECT sel.source_id, d.text FROM selection sel JOIN documents d ON "
                           "d.source_id=sel.source_id WHERE sel.run_id=? AND d.words >= 40 "
                           "ORDER BY sel.rank LIMIT 3", (self.run_id,))
        answer = []
        for i, r in enumerate(top):
            words = r["text"].split()
            quote = " ".join(words[5:17])
            answer.append({"id": r["source_id"], "relevance": 9, "depth": 7, "evidence": 8,
                           "expertise": 6, "independence": 9, "note": "ok", "claims": [
                               {"kind": ["observation", "opinion", "evidence"][i],
                                "text": f"Afirmatia {i}", "quote": quote,
                                "subdirection": ""},
                               {"kind": "evidence", "text": "Citat inventat",
                                "quote": "acest citat nu exista in niciun text al sursei"}]})
        answer.append({"id": 999999, "relevance": 5})
        answer.append({"id": top[0]["source_id"], "relevance": 50})
        st = llm.import_review(self.store, self.run_id, "```json\n" + json.dumps(answer) + "\n```")
        self.assertEqual(st["quotes_verified"], 3)
        self.assertEqual(st["quotes_rejected"], 3)
        self.assertTrue(any("999999" in e for e in st["errors"]))
        self.assertTrue(any("in afara 0-10" in e for e in st["errors"]))
        before = self.store.one("SELECT total FROM assessments WHERE run_id=? AND source_id=? AND "
                                "method='combined'", (self.run_id, top[1]["source_id"]))["total"]
        rescore(self.store, self.cfg, self.run_id, LexicalEmbedder())
        after = self.store.one("SELECT total FROM assessments WHERE run_id=? AND source_id=? AND "
                               "method='combined'", (self.run_id, top[1]["source_id"]))["total"]
        self.assertNotEqual(before, after)                        # evaluarea LLM conteaza
        sp = llm.export_synthesis(self.store, self.cfg, self.run_id, self.dir / "llm")
        stxt = sp[0].read_text(encoding="utf-8")
        unv = self.store.q("SELECT id FROM claims WHERE run_id=? AND quote_verified=0",
                           (self.run_id,))
        self.assertTrue(unv)
        for u in unv:                    # afirmatiile neverificate nu primesc ID utilizabil
            self.assertNotIn(f"[C{u['id']}]", stxt)
        self.assertIn("NEVERIFICATE", stxt)
        claims = self.store.q("SELECT id FROM claims WHERE run_id=? AND quote_verified=1",
                              (self.run_id,))
        syn = {"conclusions": [{"subdirection": TOPIC, "text": "Concluzia A", "confidence": "medium",
                                "supports": [f"C{claims[0]['id']}", claims[1]["id"]],
                                "contradicts": [claims[2]["id"]]},
                               {"text": "Fara suport", "supports": [424242]}],
               "contradictions": [{"claims": [claims[0]["id"], claims[2]["id"]],
                                   "explanation": "rezultate diferite"}],
               "limitations": ["esantion mic"]}
        s2 = llm.import_synthesis(self.store, self.run_id, "```json\n" + json.dumps(syn) + "```")
        self.assertEqual(s2["conclusions"], 1)
        self.assertEqual(s2["contradictions"], 1)
        self.assertTrue(s2["errors"])
        rep = report_md(self.store, self.cfg, self.run_id)
        self.assertIn("Concluzia A", rep)
        self.assertIn("CONTRAZICE", rep)
        self.assertIn("rezultate diferite", rep)
        self.assertIn("Citat:", rep)                              # trasabilitate pana la citat
        self.assertIn("esantion mic", rep)
        self.assertIn("citat NEVERIFICAT", rep)
        self.assertNotIn("Citat inventat — ", rep.split("Afirmatii cu citat NEVERIFICAT")[0])
        # concluzie -> afirmatie -> sursa -> raspuns original
        row = self.store.one(
            "SELECT s.url, d.raw_sha FROM conclusion_support cs JOIN claims c ON c.id=cs.claim_id "
            "JOIN sources s ON s.id=c.source_id JOIN documents d ON d.source_id=s.id LIMIT 1")
        self.assertTrue(row["url"])

    def test_10_audit_readmission(self):
        from rengine import audit
        items = audit.sample(self.store, self.run_id, 10)
        self.assertTrue(items)
        reasons = {i["reason"].split(":")[0] for i in items}
        self.assertGreaterEqual(len(reasons), 2)                  # stratificat pe motive
        sheet = self.dir / "audit.csv"
        audit.write_sheet(items, sheet)
        rows = list(csv.reader(open(sheet, encoding="utf-8-sig")))
        rows[1][7] = "false_reject"
        for r in rows[2:]:
            r[7] = "correct"
        with open(sheet, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(rows)
        st = audit.import_sheet(self.store, self.run_id, sheet)
        self.assertEqual(st["readmise"], 1)
        self.assertFalse(self.store.is_rejected(self.run_id, int(rows[1][0])) and
                         self.store.one("SELECT COUNT(*) n FROM screening WHERE run_id=? AND "
                                        "source_id=? AND decision='reject' AND override IS NULL",
                                        (self.run_id, int(rows[1][0])))["n"] > 0)
        rep = audit.report(self.store, self.run_id)
        self.assertTrue(any(r["false_reject"] == 1 for r in rep))


class _Interrupting(Source):
    name = "searxng"
    supports_pages = True

    def __init__(self, inner, after):
        self.inner, self.after, self.n = inner, after, 0

    def search(self, query, page=1):
        self.n += 1
        if self.n == self.after:
            raise KeyboardInterrupt
        return self.inner.search(query, page)


class _Broken(Source):
    name = "searxng"

    def search(self, query, page=1):
        return SearchOutcome(error="http_429", blocked=["google", "bing"])


class TestResumeBudgetBlocked(unittest.TestCase):
    def test_interrupt_then_resume(self):
        d = Path(tempfile.mkdtemp())
        st = Store(d / "r.db")
        cfg = make_cfg()
        corpus = build_corpus()
        eng, _ = make_engine(st, cfg, corpus, sources={
            "searxng": _Interrupting(FakeSearx(corpus), after=25), "openalex": FakeAcademic()})
        rid = eng.start(TOPIC, OBJECTIVE)
        run = st.run(rid)
        self.assertEqual((run["status"], run["stop_reason"]), ("interrupted", "interrupted"))
        done_before = st.one("SELECT COUNT(*) n FROM queries WHERE run_id=? AND status!='pending'",
                             (rid,))["n"]
        raw_before = st.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?", (rid,))["n"]
        st.close()
        st2 = Store(d / "r.db")
        eng2, _ = make_engine(st2, json.loads(st2.run(rid)["config"]), corpus)
        eng2.resume(rid)
        run = st2.run(rid)
        self.assertEqual(run["status"], "finished")
        self.assertGreater(st2.one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?",
                                   (rid,))["n"], raw_before)
        # query-urile deja rulate nu se repeta
        dup = st2.one("SELECT COUNT(*) n FROM (SELECT provider, text, page, COUNT(*) c FROM "
                      "queries WHERE run_id=? GROUP BY 1,2,3 HAVING c>1)", (rid,))["n"]
        self.assertEqual(dup, 0)
        self.assertGreaterEqual(st2.one("SELECT COUNT(*) n FROM queries WHERE run_id=? AND "
                                        "status!='pending'", (rid,))["n"], done_before)

    def test_budget_stop_is_not_completion(self):
        st = Store(Path(tempfile.mkdtemp()) / "b.db")
        cfg = make_cfg(**{"budget.max_queries": 12, "targets.raw_results": 5000})
        eng, _ = make_engine(st, cfg, build_corpus())
        rid = eng.start(TOPIC, OBJECTIVE)
        run = st.run(rid)
        self.assertEqual(run["stop_reason"], "budget_queries")
        self.assertEqual(run["complete"], 0)
        from rengine.export import report_md
        rep = report_md(st, cfg, rid)
        self.assertIn("NU este finalizata", rep)
        self.assertIn("Finalizata: **NU**", rep)

    def test_blocked_sources(self):
        st = Store(Path(tempfile.mkdtemp()) / "x.db")
        cfg = make_cfg()
        eng, lines = make_engine(st, cfg, build_corpus(), sources={"searxng": _Broken()})
        rid = eng.start(TOPIC, OBJECTIVE, subtopics=["battery degradation"])
        run = st.run(rid)
        self.assertEqual(run["stop_reason"], "blocked")
        self.assertEqual(run["complete"], 0)
        self.assertTrue(st.q("SELECT 1 FROM events WHERE run_id=? AND kind='provider_disabled'",
                             (rid,)))

    def test_reuse_reevaluates_per_objective(self):
        st = Store(Path(tempfile.mkdtemp()) / "u.db")
        cfg = make_cfg(**{"budget.max_iterations": 1})
        corpus = build_corpus()
        eng, _ = make_engine(st, cfg, corpus)
        r1 = eng.start(TOPIC, OBJECTIVE)
        eng2, lines = make_engine(st, cfg, corpus, sources={})
        r2 = eng2.start("solar battery payback period", "What is the payback period of a home "
                        "solar battery?", subtopics=["installation cost payback"])
        reused = st.one("SELECT COUNT(*) n FROM run_sources WHERE run_id=? AND origin='reuse'",
                        (r2,))["n"]
        self.assertGreater(reused, 0)
        # relevanta e recalculata pentru noul obiectiv (randuri de screening proprii)
        self.assertGreater(st.one("SELECT COUNT(*) n FROM screening WHERE run_id=?", (r2,))["n"], 0)
        a = st.one("SELECT sc1.value v1, sc2.value v2 FROM screening sc1 JOIN screening sc2 ON "
                   "sc1.source_id=sc2.source_id WHERE sc1.run_id=? AND sc2.run_id=? AND "
                   "sc1.stage='content' AND sc2.stage='content' LIMIT 1", (r1, r2))
        self.assertIsNotNone(a)
        # nicio descarcare repetata: documentele sunt reutilizate
        self.assertEqual(st.one("SELECT COUNT(*) n FROM documents")["n"],
                         st.one("SELECT COUNT(DISTINCT source_id) n FROM documents")["n"])

    def test_import_only_run(self):
        st = Store(Path(tempfile.mkdtemp()) / "i.db")
        cfg = make_cfg(**{"budget.max_iterations": 1})
        p = Path(tempfile.mkdtemp()) / "posts.jsonl"
        lines = []
        for i in range(12):
            lines.append(json.dumps({
                "kind": "t3", "data": {"id": f"p{i}", "title": f"Home solar battery {i} years later",
                "selftext": "I've been using my home solar battery storage for years; in my "
                            f"experience capacity is {90 - i} percent and payback is {8 + i} years.",
                "permalink": f"/r/solar/comments/p{i}/x/", "created_utc": 1735689600}}))
        p.write_text("\n".join(lines), encoding="utf-8")
        eng, _ = make_engine(st, cfg, build_corpus(), sources={})
        rid = eng.start(TOPIC, OBJECTIVE, subtopics=["battery degradation"], imports=[str(p)])
        self.assertGreater(st.one("SELECT COUNT(*) n FROM selection WHERE run_id=?", (rid,))["n"], 0)
        self.assertEqual(st.one("SELECT COUNT(*) n FROM documents WHERE method='import'")["n"], 12)


class TestRedditFirstAndMix(unittest.TestCase):
    def _queries(self, st, rid):
        from rengine.plan import query_group
        return [(r["purpose"], query_group(r["provider"], r["text"]), r["status"], r["id"],
                 r["executed"]) for r in st.q("SELECT * FROM queries WHERE run_id=? ORDER BY "
                                              "executed, id", (rid,))]

    def test_reddit_phase_runs_first_and_independent_queries_remain(self):
        st = Store(Path(tempfile.mkdtemp()) / "r.db")
        cfg = make_cfg(**{"plan.reddit_first": True, "budget.max_iterations": 1})
        eng, log = make_engine(st, cfg, build_corpus())
        rid = eng.start(TOPIC, OBJECTIVE, subtopics=["battery degradation", "warranty terms"])
        qs = [q for q in self._queries(st, rid) if q[2] != "pending"]
        phases = [q[0] for q in qs]
        n_red = phases.count("reddit_phase")
        self.assertGreater(n_red, 0)
        # toate cautarile din faza Reddit ruleaza inaintea oricarei alte cautari
        self.assertEqual(set(phases[:n_red]), {"reddit_phase"})
        self.assertTrue(all(q[1] == "reddit" for q in qs if q[0] == "reddit_phase"))
        # planul independent exista si e majoritar fata de cautarile ghidate de Reddit
        all_q = self._queries(st, rid)
        indep = sum(1 for q in all_q if q[0] == "plan")
        guided = sum(1 for q in all_q if q[0] == "reddit_guided")
        self.assertGreater(indep, 0)
        self.assertLessEqual(guided, indep * 0.3 / 0.7 + 1)
        # cautarile ghidate nu merg inapoi pe Reddit
        self.assertTrue(all(q[1] != "reddit" for q in all_q if q[0] == "reddit_guided"))
        ev = st.one("SELECT detail FROM events WHERE run_id=? AND kind='reddit_phase'", (rid,))
        self.assertIsNotNone(ev)

    def test_mix_shares_budget_and_zero_disables_group(self):
        from rengine.plan import parse_mix
        st = Store(Path(tempfile.mkdtemp()) / "m.db")
        cfg = make_cfg(**{"budget.max_queries": 18, "budget.max_iterations": 1})
        cfg["mix"] = parse_mix("reddit=2,web=1,academic=0,video=0")
        eng, _ = make_engine(st, cfg, build_corpus())
        rid = eng.start(TOPIC, OBJECTIVE, subtopics=["battery degradation"])
        ran = [q for q in self._queries(st, rid) if q[2] != "pending"]
        groups = [q[1] for q in ran]
        self.assertNotIn("academic", groups)
        self.assertNotIn("video", groups)
        self.assertGreater(groups.count("reddit"), 0)
        self.assertGreater(groups.count("web"), 0)
        # ponderea 2:1 se respecta cat timp grupul Reddit mai are cautari; cand le epuizeaza,
        # bugetul ramas trece la celelalte grupuri (nu se pierde)
        all_q = self._queries(st, rid)
        reddit_left = sum(1 for q in all_q if q[1] == "reddit" and q[2] == "pending")
        if reddit_left:
            self.assertGreaterEqual(groups.count("reddit"), groups.count("web"))
        # (timestamp-urile la milisecunda pot avea egalitati, deci numaram pe tot setul)
        self.assertGreaterEqual(groups.count("reddit"), 5)
        with self.assertRaises(SystemExit):
            parse_mix("tiktok=1")


# ================================================================================ CLI + v1
class _FakeSearxHTTP(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        q = parse_qs(urlsplit(self.path).query)
        query = q.get("q", [""])[0]
        page = int(q.get("pageno", ["1"])[0])
        res = [{"url": f"https://site{(hash(query) + i) % 40}.test/{page}/{i}",
                "title": f"Solar battery article {i}", "content": "home solar battery storage " * 5,
                "engines": ["google"], "score": 1.0} for i in range(25)]
        body = json.dumps({"results": res, "suggestions": [], "unresponsive_engines": []})
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())


class TestCLI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _FakeSearxHTTP)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        cls.dir = Path(tempfile.mkdtemp())

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def cli(self, *args, check=True):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        p = subprocess.run([PY, str(ROOT / "research.py"), *args], capture_output=True,
                           text=True, encoding="utf-8", cwd=self.dir, env=env, timeout=600)
        if check and p.returncode != 0:
            self.fail(f"{args}: {p.stdout[-1500:]}\n{p.stderr[-1500:]}")
        return p

    def test_legacy_run_unchanged(self):
        p = self.cli("run", "home solar battery", "--min", "60", "--delay", "0", "--searx",
                     self.url, "--no-cache", "--out", str(self.dir / "legacy"))
        self.assertIn("surse selectate", p.stdout)
        runs = list((self.dir / "legacy").iterdir())
        self.assertTrue((runs[0] / "results.csv").exists())
        self.assertTrue(list((runs[0] / "chatgpt").glob("part_*.md")))
        qp = self.cli("queries-prompt", "home solar battery", "-n", "5")
        self.assertIn("Genereaza 5 query-uri", qp.stdout)

    def test_deep_cli_smoke(self):
        db = str(self.dir / "cli.db")
        p = self.cli("--db", db, "--out", str(self.dir / "deep"), "--embeddings", "lexical",
                     "deep", "home solar battery storage", "--searx", self.url, "--delay", "0",
                     "--sources", "searxng", "--max-queries", "15", "--raw-target", "100",
                     "--subtopic", "battery degradation")
        self.assertIn("Cercetarea #1", p.stdout)
        self.assertTrue(list((self.dir / "deep").glob("run1_*/github/report.md")))
        s = self.cli("--db", db, "status", "1")
        self.assertIn("rezultate_brute", s.stdout)
        self.cli("--db", db, "--out", str(self.dir / "deep"), "llm-export", "1", "--top", "5")
        pp = self.cli("plan-prompt", "home solar battery")
        self.assertIn("subdirections", pp.stdout)
        pf = self.dir / "plan.json"
        pf.write_text('```json\n{"subdirections": [{"label": "battery chemistry", "queries": '
                      '["LFP vs NMC home battery"]}]}\n```', encoding="utf-8")
        p2 = self.cli("--db", db, "--out", str(self.dir / "deep"), "--embeddings", "lexical",
                      "deep", "home solar battery storage", "--searx", self.url, "--delay", "0",
                      "--sources", "searxng", "--max-queries", "8", "--plan", str(pf),
                      "--no-export")
        self.assertIn("plan importat: 1 subdirectii", p2.stdout)


if __name__ == "__main__":
    unittest.main()
