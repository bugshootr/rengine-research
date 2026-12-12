"""Teste pe componente, fiecare izolata. Ruleaza: python -m unittest discover -s tests -v"""
from __future__ import annotations

import csv
import http.server
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from fakes import (TOPIC, FakeAcademic, FakeSearx, FakeTransport, build_corpus,  # noqa: E402
                   fake_agentreach_runner, pdf_bytes)
from rengine import config as C  # noqa: E402
from rengine.embed import EmbeddingIndex, LexicalEmbedder  # noqa: E402
from rengine.net import Fetched, Http, RequestsTransport  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.util import normalize_url, parse_date  # noqa: E402


def cfg():
    c = C.load_profile("default")
    c["network"]["per_domain_interval"] = 0
    return c


def tmp_store():
    d = tempfile.mkdtemp()
    return Store(Path(d) / "t.db")


def http_fake(corpus=None, sleeps=None):
    c = cfg()
    return Http(c["network"], transport=FakeTransport(corpus or build_corpus()),
                sleep=(sleeps.append if sleeps is not None else (lambda s: None)))


# ================================================================================ util / config
class TestUtil(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_url("http://www.Ex.com/a/?utm_source=x&b=2#frag"),
                         "https://ex.com/a?b=2")
        self.assertEqual(normalize_url("https://ex.com:8443/x/"), "https://ex.com:8443/x")
        self.assertIsNone(normalize_url("mailto:a@b.c"))

    def test_dates(self):
        self.assertEqual(parse_date("2025-03-04T10:00:00Z").year, 2025)
        self.assertEqual(parse_date(1700000000).year, 2023)
        self.assertEqual(parse_date("2019").year, 2019)
        self.assertIsNone(parse_date("nu e data"))


class TestConfig(unittest.TestCase):
    def test_weights_sum_100_per_type(self):
        c = cfg()
        for t in ["article", "forum", "academic", "video", "qa", "news", "code", "commercial"]:
            w = C.weights_for(c, t)
            self.assertAlmostEqual(sum(w.values()), 100.0, places=6)
        self.assertGreater(C.weights_for(c, "forum")["expertise"],
                           C.weights_for(c, "article")["expertise"])
        self.assertEqual(round(C.weights_for(c, "article")["relevance"]), 25)

    def test_profile_extends_and_validation(self):
        d = Path(tempfile.mkdtemp())
        p = d / "medical.toml"
        p.write_text('extends = "default"\n[weights]\nevidence = 30\n[targets]\nraw_results = 800\n',
                     encoding="utf-8")
        c = C.load_profile(str(p))
        self.assertEqual(c["targets"]["raw_results"], 800)
        self.assertEqual(c["weights"]["evidence"], 30)
        self.assertEqual(c["weights"]["relevance"], 25)      # mostenit
        bad = d / "bad.toml"
        bad.write_text("[weights.by_type.forum]\npopularity = 10\n", encoding="utf-8")
        with self.assertRaises(SystemExit):
            C.load_profile(str(bad))

    def test_overrides(self):
        c = C.apply_overrides(cfg(), {"targets.raw_results": 900, "budget.max_queries": None})
        self.assertEqual(c["targets"]["raw_results"], 900)
        self.assertEqual(c["budget"]["max_queries"], 400)


# ================================================================================ net
class _Handler(http.server.BaseHTTPRequestHandler):
    seen_ua = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        _Handler.seen_ua.append(self.headers.get("User-Agent"))
        if self.path == "/robots.txt":
            body, code = b"User-agent: *\nDisallow: /secret\n", 200
        elif self.path.startswith("/secret"):
            body, code = b"secret", 200
        else:
            body, code = b"<html><body>ok</body></html>", 200
        self.send_response(code)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(body)


class TestNet(unittest.TestCase):
    def test_real_transport_robots_and_honest_ua(self):
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        c = cfg()
        h = Http(c["network"], transport=RequestsTransport(c["network"]["user_agent"]))
        self.assertTrue(h.get(base + "/page", check_robots=True).ok)
        f = h.get(base + "/secret/x", check_robots=True)
        self.assertEqual(f.error, "robots_disallowed")
        self.assertTrue(all(u.startswith("research-pipeline/2.0") for u in _Handler.seen_ua))
        srv.shutdown()

    def test_retry_after_and_domain_interval(self):
        class T:
            n = 0

            def request(self, method, url, **kw):
                T.n += 1
                if T.n == 1:
                    return Fetched(url, url, 429, {"retry-after": "7"}, b"")
                return Fetched(url, url, 200, {"content-type": "text/plain"}, b"ok")
        sleeps = []
        c = cfg()
        c["network"]["per_domain_interval"] = 2.0
        t = [100.0]
        h = Http(c["network"], transport=T(), sleep=lambda s: (sleeps.append(s),
                                                                t.__setitem__(0, t[0] + s)),
                 clock=lambda: t[0])
        self.assertTrue(h.get("http://a.test/x").ok)
        self.assertIn(7.0, sleeps)
        self.assertEqual(h.stats["retries"], 1)
        # a doua cerere imediat pe acelasi domeniu asteapta intervalul
        sleeps.clear()
        h.get("http://a.test/y")
        self.assertTrue(any(abs(s - 2.0) < 1e-6 for s in sleeps))

    def test_retry_after_too_long_is_not_waited(self):
        class T:
            def request(self, method, url, **kw):
                return Fetched(url, url, 429, {"retry-after": "3600"}, b"")
        c = cfg()
        sleeps = []
        h = Http(c["network"], transport=T(), sleep=sleeps.append)
        f = h.get("http://a.test/x")
        self.assertEqual(f.error, "http_429")
        self.assertNotIn(3600.0, sleeps)


# ================================================================================ store
class TestStore(unittest.TestCase):
    def test_basic(self):
        st = tmp_store()
        pid = st.project("p")
        rid = st.create_run(pid, "t", "o", "{}")
        self.assertTrue(st.add_query(rid, "searxng", "a  b"))
        self.assertFalse(st.add_query(rid, "searxng", "a b"))     # duplicat
        sid, new = st.upsert_source("https://x.test/a", "http://x.test/a", "x.test", "T", "article")
        sid2, new2 = st.upsert_source("https://x.test/a", "http://x.test/a", "x.test", "", "")
        self.assertTrue(new)
        self.assertFalse(new2)
        self.assertEqual(sid, sid2)
        sha = st.put_blob(b"original" * 1000, "text/html")
        self.assertEqual(st.get_blob(sha), b"original" * 1000)
        st.screen(rid, sid, "pre", "reject", "x")
        self.assertTrue(st.is_rejected(rid, sid))
        st.x("UPDATE screening SET override='keep' WHERE run_id=?", (rid,))
        st.screen(rid, sid, "pre", "reject", "x")                 # override se pastreaza
        self.assertFalse(st.is_rejected(rid, sid))


# ================================================================================ import
class TestImporter(unittest.TestCase):
    def test_reddit_listing_json(self):
        from rengine.importer import import_file
        st = tmp_store()
        rid = st.create_run(st.project("p"), "t", "o", "{}")
        listing = [{"kind": "Listing", "data": {"children": [{"kind": "t3", "data": {
            "id": "abc", "name": "t3_abc", "title": "Battery after 3 years",
            "selftext": "My LFP battery lost 6 percent capacity in three years of cycling.",
            "permalink": "/r/solar/comments/abc/battery_after_3_years/", "author": "op",
            "created_utc": 1735689600, "score": 50000}}]}},
            {"kind": "Listing", "data": {"children": [{"kind": "t1", "data": {
                "id": "c1", "name": "t1_c1", "parent_id": "t3_abc", "link_id": "t3_abc",
                "body": "Same here, my inverter efficiency measured 91 percent.", "author": "u2",
                "created_utc": 1735700000, "replies": {"kind": "Listing", "data": {"children": [
                    {"kind": "t1", "data": {"id": "c2", "parent_id": "t1_c1", "link_id": "t3_abc",
                                            "body": "What brand of inverter do you have there?",
                                            "author": "u3", "created_utc": 1735710000}}]}}}}]}}]
        p = Path(tempfile.mkdtemp()) / "thread.json"
        p.write_text(json.dumps(listing), encoding="utf-8")
        s = import_file(st, p, label="reddit-export", run_id=rid)
        self.assertEqual(s["imported"], 3)
        self.assertEqual(s["comments"], 2)
        rels = st.q("SELECT a, b FROM relations WHERE kind='comment_of'")
        self.assertEqual(len(rels), 2)
        post = st.one("SELECT * FROM sources WHERE url LIKE '%battery_after_3_years/'")
        self.assertIsNotNone(post)
        doc = st.one("SELECT * FROM documents WHERE source_id=?", (post["id"],))
        self.assertEqual(doc["method"], "import")
        meta = json.loads(doc["meta"])
        self.assertEqual(meta["original_id"], "abc")
        self.assertEqual(meta["extra"]["score"], 50000)            # pastrat, dar nu in scor
        self.assertEqual(st.get_blob(doc["raw_sha"]), p.read_bytes())  # fisier original intact
        c2 = st.one("SELECT url FROM sources WHERE id=(SELECT a FROM relations WHERE "
                    "detail='reddit-export' ORDER BY a DESC LIMIT 1)")
        self.assertIn("/abc/", c2["url"])

    def test_csv_with_mapping_and_jsonl(self):
        from rengine.importer import import_file
        st = tmp_store()
        d = Path(tempfile.mkdtemp())
        p = d / "data.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["link", "headline", "comment_text", "when"])
            w.writerow(["https://forum.test/t/1", "Battery thread",
                        "I measured 5 kWh per day with my storage system", "2025-01-01"])
        s = import_file(st, p, mapping={"url": "link", "title": "headline",
                                        "text": "comment_text", "date": "when"})
        self.assertEqual(s["imported"], 1)
        doc = st.one("SELECT * FROM documents")
        self.assertIn("5 kWh", doc["text"])
        self.assertTrue(doc["published"].startswith("2025-01-01"))
        j = d / "x.jsonl"
        j.write_text('{"url": "https://a.test/1", "text": "alpha beta gamma delta eps"}\n'
                     '{"url": "https://a.test/2", "content": "zeta eta theta iota kappa"}\n',
                     encoding="utf-8")
        self.assertEqual(import_file(st, j)["imported"], 2)


# ================================================================================ classify
class TestClassify(unittest.TestCase):
    def test_types(self):
        from rengine.classify import classify
        cases = {"https://www.reddit.com/r/x/comments/1/": "forum",
                 "https://arxiv.org/abs/2401.0001": "academic",
                 "https://stackoverflow.com/q/1": "qa", "https://youtu.be/abc": "video",
                 "https://github.com/a/b": "code", "https://en.wikipedia.org/wiki/X": "reference",
                 "https://data.gov/x": "docs", "https://shop.test/products/x": "commercial",
                 "https://x.test/files/a.pdf": "report", "https://blog.test/post": "article"}
        for u, t in cases.items():
            self.assertEqual(classify(u), t, u)


# ================================================================================ plan
class TestPlan(unittest.TestCase):
    def test_decompose_finds_subtopics(self):
        from rengine.plan import decompose_auto
        corpus = build_corpus()
        docs = [(u.split("/")[2], p["title"] + " " + " ".join(p["paras"][:2]))
                for u, p in corpus.items()]
        subs = decompose_auto(TOPIC, docs, LexicalEmbedder(), k=6)
        self.assertGreaterEqual(len(subs), 3)
        joined = " ".join(subs)
        self.assertTrue(any(w in joined for w in ("degradation", "payback", "inverter",
                                                  "metering", "tariffs", "capacity")), subs)

    def test_matrix_routing_and_gaps(self):
        from rengine.plan import Planner
        from rengine.sources.agentreach import AgentReach
        st = tmp_store()
        c = cfg()
        rid = st.create_run(st.project("p"), TOPIC, TOPIC, "{}")
        st.add_subdirection(rid, TOPIC, "", "topic")
        sid = st.add_subdirection(rid, "battery degradation", "", "auto")
        srcs = {"searxng": FakeSearx({}), "openalex": FakeAcademic(),
                "agentreach:reddit": AgentReach(c, "reddit", runner=fake_agentreach_runner([]))}
        pl = Planner(c, st, rid, TOPIC, srcs, EmbeddingIndex(st, LexicalEmbedder()))
        n = pl.initial_wave(1)
        self.assertGreater(n, 20)
        rows = st.q("SELECT provider, intent, text FROM queries WHERE run_id=?", (rid,))
        intents = {r["intent"] for r in rows if r["provider"] == "searxng"}
        self.assertEqual(intents, set(c["plan"]["intents"]))
        acad = {r["intent"] for r in rows if r["provider"] == "openalex"}
        self.assertTrue(acad <= set(c["sources"]["academic_intents"]))
        red = {r["intent"] for r in rows if r["provider"] == "agentreach:reddit"}
        self.assertIn("experiences", red)
        self.assertNotIn("evidence", red)
        self.assertFalse(any("site:" in r["text"] for r in rows if r["provider"] != "searxng"))
        before = len(rows)
        added = pl.gap_queries([(sid, "criticism")], 2)
        self.assertGreater(added, 0)
        plan_texts = {r["text"] for r in rows if r["provider"] == "searxng"}
        gap = st.q("SELECT text FROM queries WHERE run_id=? AND purpose='gap' AND "
                   "provider='searxng'", (rid,))
        self.assertTrue(gap)
        self.assertTrue(all(r["text"] not in plan_texts for r in gap))   # sabloane nefolosite
        self.assertGreater(len(st.q("SELECT 1 FROM queries WHERE run_id=?", (rid,))), before)
        self.assertGreater(pl.contradiction_queries(2), 0)


# ================================================================================ extract
class TestExtract(unittest.TestCase):
    def setUp(self):
        from rengine.extract import Extractor
        self.st = tmp_store()
        self.c = cfg()
        self.corpus = build_corpus()
        self.calls = []
        from rengine.sources.agentreach import AgentReach

        def runner(cmd, timeout):
            self.calls.append(cmd)
            return {"ok": True, "items": [{"title": "Video", "text": "subtitle text " * 200}]}, ""
        self.ex = Extractor(self.c, self.st, http_fake(self.corpus),
                            {"agentreach:youtube": AgentReach(self.c, "youtube", runner=runner)})

    def _src(self, url):
        from rengine.classify import classify
        from rengine.util import host_of
        sid, _ = self.st.upsert_source(normalize_url(url), url, host_of(url), "", classify(url))
        self.st.x("INSERT INTO raw_results(run_id, source_id, provider, snippet) VALUES(1,?,?,?)",
                  (sid, "t", f"snippet for {url} home solar battery"))
        return {"id": sid, "url": url, "domain": host_of(url), "source_type": classify(url)}

    def test_statuses(self):
        srcs = {k: self._src(k) for k in [
            "http://site1.test/article/1", "http://site3.test/files/battery-report.pdf",
            "http://site7.test/private/report", "https://www.reddit.com/r/solar/comments/x/y/",
            "http://thin.test/solar-battery", "http://slow.test/a",
            "https://www.youtube.com/watch?v=abc", "http://missing.test/404"]}
        stats = self.ex.run(list(srcs.values()), workers=4)
        doc = lambda u: self.st.one("SELECT * FROM documents WHERE source_id=?",  # noqa: E731
                                    (srcs[u]["id"],))
        self.assertEqual(doc("http://site1.test/article/1")["status"], "complete")
        self.assertIn("Home solar battery storage", doc("http://site1.test/article/1")["text"])
        self.assertGreater(doc("http://site1.test/article/1")["words"], 120)
        pdf = doc("http://site3.test/files/battery-report.pdf")
        self.assertEqual(pdf["method"], "pypdf")
        self.assertIn("LFP degradation", pdf["text"])
        self.assertTrue(pdf["raw_sha"])
        self.assertEqual(self.st.get_blob(pdf["raw_sha"])[:5], b"%PDF-")
        r = doc("http://site7.test/private/report")
        self.assertEqual((r["status"], r["reason"], r["method"]),
                         ("failed", "robots_disallowed", "snippet"))
        self.assertIn("snippet for", r["text"])                    # fallback pe fragment
        red = doc("https://www.reddit.com/r/solar/comments/x/y/")
        self.assertEqual((red["status"], red["reason"]), ("skipped", "politica_platformei"))
        self.assertEqual(doc("http://thin.test/solar-battery")["status"], "partial")
        self.assertEqual(doc("http://slow.test/a")["reason"], "timeout")
        self.assertEqual(doc("http://missing.test/404")["reason"], "http_404")
        yt = doc("https://www.youtube.com/watch?v=abc")
        self.assertEqual(yt["method"], "agentreach-subtitle")
        self.assertIn("--lang", self.calls[0])
        self.assertEqual(sum(stats[k] for k in ("complete", "partial", "failed", "skipped")), 8)
        # a doua rulare reutilizeaza documentele proaspete
        again = self.ex.run([srcs["http://site1.test/article/1"]])
        self.assertEqual(again["reused"], 1)

    def test_links_kept(self):
        s = self._src("http://site2.test/article/2")
        self.ex.run([s])
        links = json.loads(self.st.one("SELECT links FROM documents WHERE source_id=?",
                                       (s["id"],))["links"])
        self.assertTrue(any("article" in l for l in links))


# ================================================================================ screen
class TestScreen(unittest.TestCase):
    def test_promo_and_minhash(self):
        from rengine.screen import Sketch, jaccard, promo_score, shingles
        corpus = build_corpus()
        shop = " ".join(corpus["http://shop.test/products/solar-battery-deal"]["paras"])
        normal = " ".join(corpus["http://site1.test/article/1"]["paras"])
        self.assertGreater(promo_score(shop, "", ["http://x/go/a?tag=1"] * 5)[0], 0.65)
        self.assertLess(promo_score(normal)[0], 0.2)
        a = Sketch(shingles(normal))
        self.assertAlmostEqual(jaccard(a, Sketch(shingles(normal))), 1.0)
        b = Sketch(shingles(normal + " completely different ending words here now"))
        self.assertGreater(jaccard(a, b), 0.8)
        other = " ".join(corpus["http://site2.test/article/2"]["paras"])
        self.assertLess(jaccard(a, Sketch(shingles(other))), 0.3)


# ================================================================================ score
class TestScore(unittest.TestCase):
    base = {"text": "", "words": 0, "source_type": "article", "method": "trafilatura",
            "status": "complete", "published": "2025-06-01", "links": [], "url": "https://a.test/x",
            "title": "t", "author": "", "relevance": 0.8, "venue": "", "derived": 0}

    def crit(self, **kw):
        from rengine.score import heuristic_criteria
        return heuristic_criteria({**self.base, **kw}, cfg())[0]

    def test_popularity_not_in_score(self):
        from rengine.score import axes_and_total
        t = "I measured 5 kWh per day; a 2025 study with 1200 participants shows 31% savings. " * 20
        a = self.crit(text=t, words=len(t.split()))
        b = self.crit(text=t, words=len(t.split()), cited_by_count=10 ** 6, engines=["a"] * 50,
                      score=99999)
        self.assertEqual(a, b)
        self.assertEqual(axes_and_total(a, "article", cfg())["total"],
                         axes_and_total(b, "article", cfg())["total"])

    def test_type_specific(self):
        exp = ("I've been using this battery for 2 years. In my experience after 18 months the "
               "capacity is 94% and I measured 5.2 kWh per day. ") * 10
        forum = self.crit(text=exp, words=len(exp.split()), source_type="forum")
        plain = "Batteries are a popular product that many people like to buy for homes. " * 10
        article = self.crit(text=plain, words=len(plain.split()), source_type="article")
        self.assertGreater(forum["expertise"], article["expertise"])
        acad_t = ("Abstract. Methods: we evaluate 40 households. Results show capacity fade. "
                  "Discussion and limitations. doi.org/10.1/x [1] [2]") * 5
        acad = self.crit(text=acad_t, words=len(acad_t.split()), source_type="academic",
                         venue="Journal of Energy Storage")
        self.assertGreater(acad["evidence"], article["evidence"])
        self.assertGreater(acad["expertise"], article["expertise"])
        snip = self.crit(text=exp, words=len(exp.split()), method="snippet")
        self.assertLessEqual(snip["depth"], 0.35)

    def test_axes_separate(self):
        from rengine.score import axes_and_total
        c = {k: 0.5 for k in C.CRITERIA}
        a = axes_and_total(c, "article", cfg())
        c2 = dict(c, evidence=1.0, expertise=1.0)
        b = axes_and_total(c2, "article", cfg())
        self.assertEqual(a["relevance"], b["relevance"])
        self.assertGreater(b["credibility"], a["credibility"])
        self.assertEqual(a["information"], b["information"])
        self.assertAlmostEqual(axes_and_total({k: 1.0 for k in C.CRITERIA}, "forum",
                                              cfg())["total"], 100.0)

    def test_commercial_and_derived_independence(self):
        t = "Buy now, use code SAVE20, limited time offer, add to cart. " * 10
        com = self.crit(text=t, words=len(t.split()), source_type="commercial")
        ok = self.crit(text="Neutral measured report 5 kWh. " * 30, words=150)
        der = self.crit(text="Neutral measured report 5 kWh. " * 30, words=150, derived=2)
        self.assertLess(com["independence"], 0.4)
        self.assertLess(der["independence"], ok["independence"])

    def test_recency(self):
        from rengine.score import recency
        new, _ = recency("2026-11-01", 730, 0.4)
        old, _ = recency("2010-01-01", 730, 0.4)
        unk, why = recency("", 730, 0.4)
        self.assertGreater(new, old)
        self.assertEqual((unk, why), (0.4, "data_necunoscuta"))


# ================================================================================ select
class TestSelect(unittest.TestCase):
    def test_adaptive_domain_diversity_no_fixed_cap(self):
        from rengine.select import select
        st = tmp_store()
        c = cfg()
        c["targets"]["retain_min_score"] = 20
        rid = st.create_run(st.project("p"), "t", "o", "{}")
        corpus = build_corpus(120)
        words = ["degradation", "payback", "inverter", "metering", "warranty", "chemistry",
                 "winter", "heat", "roof", "tariff", "grid", "export", "fire", "recycling"]

        def add(url, text, total):
            from rengine.util import host_of
            sid, _ = st.upsert_source(normalize_url(url), url, host_of(url), url, "article")
            st.link_run_source(rid, sid, "search", 1)
            st.x("INSERT INTO documents(source_id, status, method, text, words) VALUES(?,?,?,?,?)",
                 (sid, "complete", "x", text, len(text.split())))
            crit = {k: 0.6 for k in C.CRITERIA}
            st.x("INSERT INTO assessments(run_id, source_id, method, source_type, relevance, "
                 "total, criteria) VALUES(?,?,?,?,?,?,?)",
                 (rid, sid, "combined", "article", 80, total,
                  json.dumps({"criteria": crit, "weights": C.weights_for(c, "article")})))
            return sid
        # domeniul "novel.test": 14 pagini FOARTE diferite intre ele
        for i, w in enumerate(words):
            add(f"https://novel.test/{i}", f"{w} " * 40 + f"unique{i} " * 40, 70)
        # domeniul "farm.test": 14 pagini aproape identice
        for i in range(14):
            add(f"https://farm.test/{i}", "solar battery generic content repeated " * 20 + str(i),
                70)
        res = select(c, st, rid, EmbeddingIndex(st, LexicalEmbedder()), {})
        per = {d: st.one("SELECT COUNT(*) n FROM selection sel JOIN sources s ON s.id="
                         "sel.source_id WHERE s.domain=?", (d,))["n"] for d in ("novel.test",
                                                                                 "farm.test")}
        self.assertGreater(per["novel.test"], 8)          # fara plafonul fix de 8
        self.assertLess(per["farm.test"], per["novel.test"])
        self.assertGreater(res["selected"], 0)

    def test_platform_threads_not_penalized_as_one_domain(self):
        """Sute de discutii independente de pe aceeasi platforma (autori diferiti, continut
        diferit) trec; aceleasi pagini sub un singur domeniu editorial sunt penalizate."""
        from rengine.select import select
        from rengine.util import host_of
        st = tmp_store()
        c = cfg()
        c["targets"]["retain_min_score"] = 60
        c["score"]["formula"] = "additive"      # aici se testeaza diversitatea, nu formula
        rid = st.create_run(st.project("p"), "t", "o", "{}")
        import random
        rnd = random.Random(3)
        vocab = [f"w{i}" for i in range(4000)]

        def add(url, stype, author, text):
            sid, _ = st.upsert_source(normalize_url(url), url, host_of(url), url, stype)
            st.link_run_source(rid, sid, "search", 1)
            st.x("INSERT INTO documents(source_id, status, method, text, words, author) "
                 "VALUES(?,?,?,?,?,?)", (sid, "complete", "x", text, len(text.split()), author))
            crit = {k: 0.6 for k in C.CRITERIA}
            st.x("INSERT INTO assessments(run_id, source_id, method, source_type, relevance, "
                 "total, criteria) VALUES(?,?,?,?,?,?,?)",
                 (rid, sid, "combined", stype, 80, 66,
                  json.dumps({"criteria": crit, "weights": C.weights_for(c, stype)})))
        for i in range(120):
            add(f"https://www.reddit.com/r/solar/comments/{i}/t", "forum", f"user{i}",
                " ".join(rnd.sample(vocab, 150)))
            add(f"https://onesite.test/post/{i}", "article", "",
                " ".join(rnd.sample(vocab, 150)))
        select(c, st, rid, EmbeddingIndex(st, LexicalEmbedder()), {})
        n = lambda d: st.one("SELECT COUNT(*) n FROM selection sel JOIN sources s ON "
                             "s.id=sel.source_id WHERE s.domain=?", (d,))["n"]
        self.assertGreaterEqual(n("reddit.com"), 110)
        self.assertLess(n("onesite.test"), n("reddit.com"))


# ================================================================================ coverage
class TestCoverage(unittest.TestCase):
    def test_detect_intents_from_content(self):
        from rengine.coverage import detect_intents
        t = ("I've been using it. In my experience the main problem is cost; another downside "
             "is warranty. Compared with a generator vs grid, alternatives exist.")
        it = detect_intents(t)
        self.assertTrue({"experiences", "criticism", "comparisons"} <= set(it))
        # tipul sursei sau query-ul nu mai demonstreaza nimic: text gol => nicio intentie
        self.assertEqual(detect_intents(""), {})

    def test_evidence_depends_on_source_type_not_quantity(self):
        from rengine.coverage import detect_intents
        forum = ("After 3 years my battery shows 91% in the app. I've measured it twice with a "
                 "full discharge; my readings are 12.1 kWh of 13.5. In my experience heat matters.")
        self.assertIn("evidence", detect_intents(forum, "forum"))     # experienta directa
        spec = "Capacity 95%, efficiency 90%, 6000 cycles, 10 years, 80% retained, 4.5 kW."
        # cifre fara masurare/sursa: nu sunt dovada, oricare ar fi tipul
        for t in ("forum", "article", "academic", "commercial"):
            self.assertNotIn("evidence", detect_intents(spec, t))
        study = ("In this randomized trial of 120 participants, results show lean mass loss was "
                 "similar; we measured body composition by DXA.")
        self.assertIn("evidence", detect_intents(study, "academic"))


# ================================================================================ llm
class TestLLM(unittest.TestCase):
    def test_quote_verification(self):
        from rengine.llm import quote_in_text
        text = "The battery lost 6 percent of its capacity after three years of daily cycling."
        self.assertTrue(quote_in_text("lost 6 percent of its capacity after three years", text))
        self.assertFalse(quote_in_text("lost 9 percent of its capacity after three years", text))
        self.assertFalse(quote_in_text("lost 6", text))           # prea scurt pentru verificare

    def test_parse_blocks(self):
        from rengine.llm import detect_task, parse_json_blocks
        txt = 'Aici e:\n```json\n[{"id": 1}]\n```\nsi\n```json\n{"conclusions": []}\n```'
        self.assertEqual(len(parse_json_blocks(txt)), 2)
        self.assertEqual(detect_task("LOT 1/2 (cercetarea #3, sarcina synthesis)"), "synthesis")


    def test_excerpt_uses_relevant_passages_not_beginning(self):
        from rengine.embed import get_embedder
        from rengine.llm import quote_in_text, relevant_excerpt
        emb = get_embedder("auto")
        filler = ("The company history began with a small office and a team of designers who "
                  "liked coffee, music and long walks in the park near the river. ") * 40
        key = ("After four years the home battery retained 88 percent of its usable capacity, "
               "measured with a full discharge test at 25 degrees.")
        text = filler + key + " " + filler
        q = emb.encode(["How fast do home batteries lose capacity?"])
        ex = relevant_excerpt(text, "t", q, emb.encode, 1500)
        self.assertLessEqual(len(ex), 1700)
        self.assertIn("88 percent", ex)
        self.assertTrue(quote_in_text("retained 88 percent of its usable capacity", text))

    def test_unverified_claims_never_support_conclusions(self):
        from rengine import llm
        st = tmp_store()
        rid = st.create_run(st.project("p"), "t", "o", "{}")
        sid, _ = st.upsert_source("https://a.test/x", "https://a.test/x", "a.test", "x", "article")
        for ok in (1, 0):
            st.x("INSERT INTO claims(run_id, source_id, kind, text, quote, quote_verified) "
                 "VALUES(?,?,?,?,?,?)", (rid, sid, "evidence", f"c{ok}", "q", ok))
        ver = st.one("SELECT id FROM claims WHERE quote_verified=1")["id"]
        unv = st.one("SELECT id FROM claims WHERE quote_verified=0")["id"]
        ans = ("```json\n" + json.dumps({"conclusions": [
            {"text": "only unverified", "supports": [unv]},
            {"text": "mixed", "supports": [ver, unv], "contradicts": [unv]}]}) + "\n```")
        r = llm.import_synthesis(st, rid, ans)
        self.assertEqual(r["conclusions"], 1)
        self.assertEqual(r["ignored_unverified"], 3)
        links = st.q("SELECT claim_id FROM conclusion_support")
        self.assertEqual([x["claim_id"] for x in links], [ver])


# ================================================================================ embeddings
class TestEmbeddings(unittest.TestCase):
    def test_lexical(self):
        e = LexicalEmbedder()
        a, b, c = e.encode(["solar battery degradation", "battery degradation in solar homes",
                            "pasta recipe with tomato"])
        cos = lambda x, y: sum(i * j for i, j in zip(x, y))  # noqa: E731
        self.assertGreater(cos(a, b), cos(a, c))

    @unittest.skipUnless((ROOT / ".models").exists(), "modelul model2vec nu e descarcat")
    def test_adaptive_relevance_rejects_other_topic(self):
        """Cu modelul real, un pasaj despre baterii are cosinus ~0,4 fata de o intrebare despre
        post intermitent; pragul adaptiv (din texte de control) trebuie sa-l respinga."""
        from rengine.background import bounds
        from rengine.embed import cosine, get_embedder
        from rengine.screen import calibrate
        e = get_embedder("auto")
        if not e.name.startswith("model2vec"):
            self.skipTest("modelul de embeddings nu e instalat")
        obj = "Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?"
        lo, hi = bounds(e.encode, [obj, "intermittent fasting muscle mass continuous energy restriction"])
        bat = ("Battery energy storage systems and electric vehicle flexibility can support high "
               "photovoltaic penetration in distribution networks. Voltage rise, unbalance and "
               "thermal loading limit the solar resource; storage dispatch and converter control "
               "relieve these constraints while reducing curtailment and energy costs. ") * 4
        fast = ("In this randomized trial, participants on alternate day fasting lost similar "
                "body weight to those on continuous calorie restriction, but lean mass decreased "
                "slightly more in the fasting group when protein intake was low. ") * 4
        ov = e.encode([obj])[0]
        vb, vf = e.encode([bat, fast])
        self.assertLess(calibrate(cosine(vb, ov), lo, hi), 0.2)
        self.assertGreater(calibrate(cosine(vf, ov), lo, hi), 0.6)

    def test_model2vec_conceptual(self):
        from rengine.embed import Model2VecEmbedder
        e = Model2VecEmbedder()
        a, b, c = e.encode(["How long do home batteries last?",
                            "Lithium cells lose capacity with every charge cycle",
                            "Spaghetti carbonara recipe"])
        cos = lambda x, y: sum(i * j for i, j in zip(x, y))  # noqa: E731
        # fara cuvinte comune, dar acelasi concept
        self.assertGreater(cos(a, b), cos(a, c))


if __name__ == "__main__":
    unittest.main()


class TestBlockPage(unittest.TestCase):
    def test_cookie_wall_is_not_content(self):
        from rengine.extract import is_block_page
        self.assertTrue(is_block_page("Cookies must be enabled\nEnable cookies for\npubmed.ncbi.nlm.nih.gov"))
        self.assertTrue(is_block_page("Checking your browser before accessing the site."))
        self.assertFalse(is_block_page("Standing desks reduced sitting time in a randomized trial."))
        self.assertFalse(is_block_page("We study why sites ask users to enable cookies. " * 40))


class TestLLMRunFiles(unittest.TestCase):
    """llm-run: lotul se trimite, raspunsul se salveaza langa el, iar la reluare nu se retrimite."""

    def test_run_files_saves_answers_and_resumes(self):
        import tempfile
        from rengine.llm_cli import run_files

        class Fake:
            calls = 0

            def complete(self, prompt):
                Fake.calls += 1
                return '```json\n[{"id": 1, "relevance": 8}]\n```'

        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "review_01.md"
            p.write_text("lot", encoding="utf-8")
            seen = []
            imp = lambda t: (seen.append(t), {"sources": 1, "errors": []})[1]
            run_files(Fake(), [p], imp, log=lambda *_: None)
            self.assertTrue((Path(d) / "review_01.answer.md").exists())
            run_files(Fake(), [p], imp, log=lambda *_: None)
            self.assertEqual(Fake.calls, 1)
            self.assertEqual(len(seen), 2)


class TestJunkOnlyFilterAndScreening(unittest.TestCase):
    """Filtrarea "doar gunoi": respinge local doar ce nu are nici termenii subiectului, nici
    relevanta semantica; screeningul LLM decide restul, "no" fiind o respingere reversibila."""

    def test_anchor_rule(self):
        from rengine.anchors import Anchors
        a = Anchors("standing desk health effects",
                    "Do standing desks reduce health risks compared with sitting desks?")
        self.assertTrue(a.anchored("6 Benefits of a Standing Desk - Healthline", 0.34, 1))
        self.assertFalse(a.anchored("Constraints on dark energy from H II starburst galaxies",
                                    0.34, 1))
        # "health" singur e prea general ca sa ancoreze subiectul
        self.assertEqual(a.score("Demographical priors for health conditions")["topic_hits"], 0)

    def test_import_screen_decisions(self):
        import tempfile
        from rengine import llm
        from rengine.store import Store
        with tempfile.TemporaryDirectory() as d:
            st = Store(Path(d) / "t.db")
            rid = st.create_run(1, "t", "o", "{}")
            for sid in (1, 2, 3):
                st.x("INSERT INTO run_sources(run_id, source_id, origin) VALUES(?,?,?)",
                     (rid, sid, "search"))
            stats = llm.import_screen(st, rid, '```json\n[{"id": 1, "decision": "yes"}, '
                                      '{"id": 2, "decision": "no", "reason": "alt subiect"}, '
                                      '{"id": 3, "decision": "poate"}, {"id": 99, '
                                      '"decision": "yes"}]\n```')
            self.assertEqual((stats["yes"], stats["no"], len(stats["errors"])), (1, 1, 2))
            self.assertTrue(st.is_rejected(rid, 2))
            self.assertFalse(st.is_rejected(rid, 1))
            self.assertEqual(llm.detect_task("LOT 1/2 (cercetarea #1, sarcina screen)"), "screen")
            st.close()
