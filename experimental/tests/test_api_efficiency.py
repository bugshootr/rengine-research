"""Cache persistent, per_page, cheie API (fara scurgeri), consum/buget, poarta de redundanta,
motoare SearXNG duplicate, canonicalizare arXiv. Fara retea."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from rengine import config as C  # noqa: E402
from rengine import credentials, ratelimit  # noqa: E402
from rengine.apistate import ApiState  # noqa: E402
from rengine.embed import LexicalEmbedder  # noqa: E402
from rengine.engine import Engine  # noqa: E402
from rengine.net import Fetched, Http  # noqa: E402
from rengine.sources import build_sources  # noqa: E402
from rengine.sources.academic import Arxiv, OpenAlex  # noqa: E402
from rengine.sources.base import RawResult, SearchOutcome, Source  # noqa: E402
from rengine.sources.searxng import SearxNG  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.util import canonical_arxiv, normalize_url  # noqa: E402

KEY = "oa_live_SUPERSECRET_0123456789abcdef"
T0 = 2_000_000.0


class Clock:
    def __init__(self):
        self.t = T0
        self.slept = []

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.slept.append(s)
        self.t += s


def work(i):
    return {"id": f"https://openalex.org/W{i}", "doi": f"https://doi.org/10.1/{i}",
            "display_name": f"Paper {i}", "publication_date": "2024-01-01",
            "abstract_inverted_index": {"hello": [0], "world": [1]}, "authorships": [],
            "primary_location": {}, "referenced_works": [], "cited_by_count": 1, "type": "article"}


class Transport:
    def __init__(self, status=200, headers=None, n=3, body=None):
        self.calls, self.status, self.headers, self.n, self.body = [], status, headers or {}, n, body

    def request(self, method, url, **kw):
        self.calls.append({"url": url, **kw})
        body = self.body if self.body is not None else json.dumps(
            {"results": [work(i) for i in range(self.n)], "data": [], "message": {"items": []}}).encode()
        return Fetched(url, url, self.status, dict(self.headers), body,
                       "" if self.status < 400 else f"http_{self.status}")


def cfg(**s):
    c = C.load_profile("default")
    c["sources"].update(shared_state_dir=tempfile.mkdtemp(), academic_delay=0, max_wait_seconds=0)
    c["sources"].update(s)
    c["network"]["per_domain_interval"] = 0
    return c


def http(c, t, clock=None):
    clock = clock or Clock()
    return Http(c["network"], transport=t, sleep=clock.sleep, clock=clock)


class TestCache(unittest.TestCase):
    def test_second_identical_search_makes_no_request_even_in_a_new_process(self):
        c = cfg(academic_cache=True)
        t = Transport()
        a = OpenAlex(c, http(c, t)).search("Solar  Battery", 1)
        self.assertEqual((len(a.results), a.cached, len(t.calls)), (3, False, 1))
        t2 = Transport()
        b = OpenAlex(c, http(c, t2)).search("solar battery", 1)       # alta instanta, aceeasi stare
        self.assertEqual((len(b.results), b.cached, len(t2.calls)), (3, True, 0))
        self.assertEqual([r.url for r in b.results], [r.url for r in a.results])
        self.assertEqual(b.results[0].snippet, "hello world")
        u = {r["provider"]: r for r in ApiState(c).summary()}["openalex"]
        self.assertEqual((u["live"], u["cache"]), (1, 1))

    def test_off_by_default_and_ttl_and_page_and_page_size_in_key(self):
        c = cfg()
        t = Transport()
        s = OpenAlex(c, http(c, t))
        s.search("q"), s.search("q")
        self.assertEqual(len(t.calls), 2)                              # baza: fara cache
        c = cfg(academic_cache=True, academic_cache_days=1)
        clock = Clock()
        t = Transport()
        s = OpenAlex(c, http(c, t), state=ApiState(c, clock))
        s.search("q", 1), s.search("q", 2), s.search("q", 1)
        self.assertEqual(len(t.calls), 2)                              # pagina 2 e alt rezultat
        clock.t += 86401
        s.search("q", 1)
        self.assertEqual(len(t.calls), 3)                              # TTL expirat
        c["sources"]["openalex_per_page"] = 100
        OpenAlex(c, http(c, t), state=s.state).search("q", 1)
        self.assertEqual(len(t.calls), 4)                              # alt per_page, alta cheie

    def test_errors_are_never_cached(self):
        c = cfg(academic_cache=True)
        t = Transport(status=500)
        OpenAlex(c, http(c, t)).search("q"), OpenAlex(c, http(c, t)).search("q")
        self.assertEqual(len(t.calls), 2)


class TestPerPage(unittest.TestCase):
    def test_per_page_100_vs_baseline_25(self):
        for opt, want in (({}, 25), ({"openalex_per_page": 100}, 100)):
            c = cfg(**opt)
            t = Transport()
            OpenAlex(c, http(c, t)).search("q")
            self.assertEqual(t.calls[0]["params"]["per-page"], want)
        c = cfg(openalex_per_page=100)
        t = Transport()
        Arxiv(c, http(c, t)).search("solar battery")
        self.assertEqual(t.calls[0]["params"]["max_results"], 25)      # doar OpenAlex


class TestKey(unittest.TestCase):
    def setUp(self):
        os.environ["OPENALEX_API_KEY"] = KEY
        self.addCleanup(os.environ.pop, "OPENALEX_API_KEY", None)

    def test_key_goes_in_the_header_never_in_url_params_cache_or_state(self):
        c = cfg(academic_cache=True)
        t = Transport()
        OpenAlex(c, http(c, t)).search("q")
        call = t.calls[0]
        self.assertEqual(call["headers"], {"Authorization": f"Bearer {KEY}"})
        self.assertNotIn(KEY, call["url"])
        self.assertNotIn(KEY, json.dumps(call["params"]))
        for p in Path(c["sources"]["shared_state_dir"]).iterdir():
            self.assertNotIn(KEY.encode(), p.read_bytes(), p.name)

    def test_key_can_be_switched_off_and_other_sources_never_get_it(self):
        c = cfg(openalex_use_key=False)
        t = Transport()
        OpenAlex(c, http(c, t)).search("q")
        self.assertIsNone(t.calls[0]["headers"])
        c, t = cfg(), Transport(body=b"<feed xmlns='http://www.w3.org/2005/Atom'></feed>")
        Arxiv(c, http(c, t)).search("solar battery")
        self.assertIsNone(t.calls[0]["headers"])

    def test_key_read_from_dotenv_only_for_the_requested_name(self):
        os.environ.pop("OPENALEX_API_KEY")
        d = Path(tempfile.mkdtemp())
        (d / ".env").write_text(f"SEARXNG_SECRET=abcdefabcdef\nexport OPENALEX_API_KEY='{KEY}'\n")
        os.environ["RENGINE_ENV_FILE"] = str(d / ".env")
        self.addCleanup(os.environ.pop, "RENGINE_ENV_FILE", None)
        self.assertEqual(credentials.get("OPENALEX_API_KEY"), KEY)
        self.assertNotIn("SEARXNG_SECRET", os.environ)                  # nu copiaza nimic in mediu
        self.assertEqual(credentials.get("NOT_THERE"), "")

    def test_redaction_of_errors_urls_and_logs(self):
        self.assertEqual(credentials.get("OPENALEX_API_KEY"), KEY)
        for text in (f"https://api.openalex.org/works?api_key={KEY}&q=x",
                     f"Bearer {KEY}", f"boom {KEY} boom", "https://x.test/?token=abcd1234efgh"):
            out = credentials.redact(text)
            self.assertNotIn(KEY, out)
            self.assertNotIn("abcd1234efgh", out)
        self.assertEqual(credentials.redact("plain text"), "plain text")

        class Leaky:                       # un transport care pune cheia in URL si in eroare
            def request(self, method, url, **kw):
                return Fetched(f"{url}?api_key={KEY}", f"{url}?api_key={KEY}", error="network_error",
                               detail=f"HTTPSConnectionPool: {url}?api_key={KEY} refused")
        c = cfg()
        f = http(c, Leaky()).get("https://api.openalex.org/works")
        self.assertNotIn(KEY, f"{f.url} {f.final_url} {f.detail} {f.error}")
        out = OpenAlex(c, http(c, Leaky())).search("q")
        self.assertNotIn(KEY, json.dumps(out.__dict__, default=str))

    def test_a_full_engine_run_leaves_no_key_in_db_logs_or_state(self):
        c = cfg(academic_cache=True, openalex_per_page=100)
        t, clock, log = Transport(), Clock(), []
        h = http(c, t, clock)
        dbpath = Path(tempfile.mkdtemp()) / "t.db"
        st = Store(dbpath)
        rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(c))
        for i in range(3):
            st.add_query(rid, "openalex", f"alpha beta {i}", intent="overview")
        st.commit()
        eng = Engine(st, c, http=h, sources={"openalex": OpenAlex(c, h)}, embedder=LexicalEmbedder(),
                     log=log.append, clock=clock, sleep=clock.sleep)
        eng.run_queries(rid, 1)
        st.close()
        self.assertEqual(len(t.calls), 3)
        blobs = [p.read_bytes() for p in dbpath.parent.iterdir()]
        for p in Path(c["sources"]["shared_state_dir"]).iterdir():
            blobs.append(p.read_bytes())
        self.assertNotIn(KEY, "\n".join(map(str, log)))
        for b in blobs:
            self.assertNotIn(KEY.encode(), b)


class TestBudget(unittest.TestCase):
    """Antetele OpenAlex sunt in CREDITE (limita 10000, cautare 10, lista 1); dolarii in *-usd."""

    def head(self, remaining, used="10", reset="5000"):
        return {"x-ratelimit-limit": "10000", "x-ratelimit-remaining": str(remaining),
                "x-ratelimit-reset": reset, "x-ratelimit-credits-used": used,
                "x-ratelimit-limit-usd": "1.0", "x-ratelimit-remaining-usd": str(remaining / 10000),
                "x-ratelimit-cost-usd": "0.001"}

    def test_usage_and_remaining_budget_are_recorded_across_runs(self):
        c = cfg()
        clock = Clock()
        t = Transport(headers=self.head(6200))
        s = OpenAlex(c, http(c, t, clock), state=ApiState(c, clock))
        s.search("a"), s.search("b")
        st = ApiState(c, clock)                                        # "alta rulare"
        row = st.summary()[0]
        self.assertEqual((row["provider"], row["live"], row["cache"]), ("openalex", 2, 0))
        self.assertEqual((row["credits"], row["min_remaining"]), (20, 6200))
        self.assertEqual(st.exhausted_for("openalex"), 0)
        with st._db() as db:
            usd = db.execute("SELECT remaining_usd FROM api_budget").fetchone()[0]
            cost = db.execute("SELECT cost_usd FROM api_usage").fetchone()[0]
        self.assertAlmostEqual(usd, 0.62)                              # dolari doar pentru afisare
        self.assertAlmostEqual(cost, 0.001)

    def test_guard_stops_requests_until_reset_and_resumes_after(self):
        c = cfg(api_budget_guard=True)
        clock = Clock()
        t = Transport(headers=self.head(0, used="0"))                  # remaining = 0
        s = OpenAlex(c, http(c, t, clock), state=ApiState(c, clock))
        s.search("a")
        self.assertEqual(len(t.calls), 1)
        out = s.search("b")
        self.assertEqual((out.kind, len(t.calls)), (ratelimit.RATE_LIMITED, 1))   # fara cerere
        self.assertAlmostEqual(out.retry_after, 5000, delta=1)
        self.assertEqual(out.error, "daily_budget_exhausted")
        self.assertEqual(ApiState(c, clock).summary()[0]["guard"], 1)
        clock.t += 5001
        t.headers, t.status = self.head(9000, reset="80000"), 200
        self.assertEqual(len(s.search("b").results), 3)
        self.assertEqual(len(t.calls), 2)

    def test_search_is_skipped_below_its_cost_but_a_list_request_still_fits(self):
        """1-9 credite ramase: o cautare (10) ar primi 429, o cerere de lista (1) trece."""
        for left, sent in ((10, True), (9, False), (1, False), (0, False)):
            c = cfg(api_budget_guard=True)
            clock = Clock()
            state = ApiState(c, clock)
            state.record("openalex", "live", 429, self.head(left, used="0"), "search")
            t = Transport(headers=self.head(left))
            out = OpenAlex(c, http(c, t, clock), state=state).search("a")
            self.assertEqual(len(t.calls), 1 if sent else 0, left)
            if not sent:
                self.assertEqual((out.kind, out.error),
                                 (ratelimit.RATE_LIMITED, "daily_budget_exhausted"))
        c = cfg(api_budget_guard=True)
        state = ApiState(c, Clock())
        state.record("openalex", "live", 429, self.head(5, used="0"), "search")
        t = Transport(headers=self.head(4, used="1"))
        OpenAlex(c, http(c, t), state=state).resolve(["https://openalex.org/W1"])
        self.assertEqual(len(t.calls), 1)                              # lista costa 1, au ramas 5

    def test_observed_cost_beats_the_default_and_reserve_is_in_credits(self):
        c = cfg(api_budget_guard=True, api_budget_reserve=100)
        clock = Clock()
        state = ApiState(c, clock)
        s = OpenAlex(c, http(c, Transport(), clock), state=state)
        self.assertEqual(s.cost("search"), 10)                         # implicit, nimic observat
        state.record("openalex", "live", 200, self.head(120, used="25"), "search")
        self.assertEqual(s.cost("search"), 25)                         # cost observat
        self.assertGreater(state.exhausted_for("openalex", 100, 25), 0)      # 120 < 25 + 100
        state.record("openalex", "live", 200, self.head(125, used="25"), "search")
        self.assertEqual(state.exhausted_for("openalex", 100, 25), 0)        # 125 >= 125

    def test_guard_off_in_baseline(self):
        c = cfg()
        t = Transport(headers=self.head(0, used="0"))
        s = OpenAlex(c, http(c, t))
        s.search("a"), s.search("b")
        self.assertEqual(len(t.calls), 2)

    def test_engine_defers_on_exhausted_budget_without_wasting_a_request(self):
        c = cfg(api_budget_guard=True)
        clock, t = Clock(), Transport(headers=self.head(5, used="10"))   # 5 credite < 10
        h = http(c, t, clock)
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(c))
        for i in range(6):
            st.add_query(rid, "openalex", f"alpha beta {i}", intent="overview")
        st.commit()
        eng = Engine(st, c, http=h, sources={"openalex": OpenAlex(c, h, state=ApiState(c, clock))},
                     embedder=LexicalEmbedder(), log=lambda *a: None, clock=clock, sleep=clock.sleep)
        eng.run_queries(rid, 1)
        self.assertEqual(len(t.calls), 1)                              # a 2-a cerere nu pleaca
        self.assertEqual([r["status"] for r in st.q("SELECT status FROM queries ORDER BY id")],
                         ["done"] + ["pending"] * 5)
        self.assertIn("openalex", eng.deferred)

    def test_usage_report_prints_integer_credits(self):
        import io
        from contextlib import redirect_stdout
        from rengine import apistate
        c = cfg()
        os.environ["RENGINE_STATE_DIR"] = c["sources"]["shared_state_dir"]
        self.addCleanup(os.environ.__setitem__, "RENGINE_STATE_DIR", _tmp.gettempdir())
        s = OpenAlex(c, http(c, Transport(headers=self.head(9990))), state=ApiState(c))
        s.search("a")
        old = C.load_profile
        C.load_profile = lambda *_: c
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                apistate.main(["default"])
        finally:
            C.load_profile = old
        out = buf.getvalue()
        self.assertIn("9990 of 10000 credits left ($0.9990)", out)
        self.assertNotIn("10.0000", out)


class Scripted(Source):
    """Furnizor academic simulat: `new` = cate URL-uri noi intoarce la fiecare cautare."""
    kind = "academic"
    supports_pages = False

    def __init__(self, name, per_query):
        self.name, self.per_query, self.calls = name, list(per_query), 0

    def search(self, query, page=1):
        i = self.calls
        self.calls += 1
        n = self.per_query[i] if i < len(self.per_query) else self.per_query[-1]
        return SearchOutcome(results=[RawResult(url=f"https://x.test/{self.name}/{i}/{k}",
                                                title=f"{query} {k}") for k in range(n)])


class SeenAlready(Scripted):
    """Intoarce mereu URL-uri deja aduse de `other` (redundanta reala)."""

    def __init__(self, name, other):
        super().__init__(name, [1])
        self.other = other

    def search(self, query, page=1):
        i = self.calls
        self.calls += 1
        return SearchOutcome(results=[RawResult(url=f"https://x.test/openalex/{i}/0",
                                                title=query)])


def engine_for(sources, n=14, **s):
    c = cfg(**s)
    clock = Clock()
    st = Store(Path(tempfile.mkdtemp()) / "t.db")
    rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(c))
    for i in range(n):                       # openalex intai (prioritate egala, ordine de inserare)
        for name in sources:
            st.add_query(rid, name, f"alpha beta {name} {i}", intent="overview")
    st.commit()
    eng = Engine(st, c, http=Http(c["network"], transport=Transport(), sleep=clock.sleep),
                 sources=sources, embedder=LexicalEmbedder(), log=lambda *a: None, clock=clock,
                 sleep=clock.sleep)
    return c, st, rid, eng


def by_status(st, provider):
    out = {}
    for r in st.q("SELECT status FROM queries WHERE provider=?", (provider,)):
        out[r["status"]] = out.get(r["status"], 0) + 1
    return out


class TestRedundancyGate(unittest.TestCase):
    def test_off_in_baseline_everything_runs(self):
        oa = Scripted("openalex", [3])
        ax = SeenAlready("arxiv", oa)
        _, st, rid, eng = engine_for({"openalex": oa, "arxiv": ax}, n=14)
        eng.run_queries(rid, 1)
        self.assertEqual(ax.calls, 14)

    def test_gate_skips_after_zero_contribution_but_probes_and_keeps_unique_providers(self):
        oa = Scripted("openalex", [3])
        ax = SeenAlready("arxiv", oa)                      # niciodata nimic nou
        s2 = Scripted("semanticscholar", [2])              # aduce mereu surse noi
        _, st, rid, eng = engine_for({"openalex": oa, "arxiv": ax, "semanticscholar": s2}, n=20,
                                     academic_redundancy_gate=True, academic_gate_window=4,
                                     academic_gate_probe_every=5)
        eng.run_queries(rid, 1)
        self.assertEqual(s2.calls, 20)                     # contributia unica ramane intreaga
        self.assertEqual(oa.calls, 20)
        # primele 4 aduc 'nimic nou' doar dupa ce openalex le-a acoperit (query 0 e nou)
        self.assertLess(ax.calls, 20)
        st_ax = by_status(st, "arxiv")
        self.assertEqual(st_ax.get("done", 0) + st_ax.get("skipped_redundant", 0), 20)
        self.assertGreater(st_ax.get("skipped_redundant", 0), 8)
        self.assertGreaterEqual(ax.calls, 4 + 2)           # fereastra + probe periodice
        gated = [json.loads(r["detail"])["provider"] for r in
                 st.q("SELECT detail FROM events WHERE kind='academic_gated'")]
        self.assertEqual(gated, ["arxiv"])

    def test_probe_that_finds_something_reactivates_the_provider(self):
        oa = Scripted("openalex", [3])

        class Late(SeenAlready):
            def search(self, query, page=1):
                if self.calls >= 8:                         # dupa 8 cautari devine util
                    self.calls += 1
                    return SearchOutcome(results=[RawResult(url=f"https://new.test/{self.calls}",
                                                            title=query)])
                return super().search(query, page)
        ax = Late("arxiv", oa)
        _, st, rid, eng = engine_for({"openalex": oa, "arxiv": ax}, n=30,
                                     academic_redundancy_gate=True, academic_gate_window=4,
                                     academic_gate_probe_every=3)
        eng.run_queries(rid, 1)
        ev = [r["kind"] for r in st.q("SELECT kind FROM events WHERE kind LIKE 'academic_%' "
                                      "ORDER BY id")]
        self.assertEqual(ev[:2], ["academic_gated", "academic_ungated"])
        self.assertNotIn("arxiv", eng._gated)

    def test_openalex_and_crossref_are_never_gated_by_default(self):
        oa = SeenAlready("openalex", None)
        _, st, rid, eng = engine_for({"openalex": oa}, n=14, academic_redundancy_gate=True,
                                     academic_gate_window=3)
        eng.run_queries(rid, 1)
        self.assertEqual(oa.calls, 14)


class TestArxivCanonical(unittest.TestCase):
    def test_same_paper_one_key(self):
        forms = ["https://arxiv.org/abs/2301.00001v2", "http://arxiv.org/abs/2301.00001",
                 "https://arxiv.org/pdf/2301.00001v3.pdf", "https://doi.org/10.48550/arXiv.2301.00001",
                 "https://dx.doi.org/10.48550/ARXIV.2301.00001"]
        keys = {canonical_arxiv(normalize_url(u)) for u in forms}
        self.assertEqual(keys, {"https://arxiv.org/abs/2301.00001"})
        self.assertEqual(canonical_arxiv(normalize_url("https://doi.org/10.48550/arXiv.hep-th/9901001")),
                         "https://arxiv.org/abs/hep-th/9901001")

    def test_other_urls_untouched(self):
        for u in ("https://doi.org/10.1000/xyz", "https://arxiv.org/list/cs.AI/recent",
                  "https://example.com/arxiv.org/abs/2301.00001"):
            n = normalize_url(u)
            self.assertEqual(canonical_arxiv(n), n)

    def test_engine_ingest_merges_only_when_flag_is_on(self):
        for flag, want in ((False, 2), (True, 1)):
            c = cfg(canonical_arxiv=flag)
            st = Store(Path(tempfile.mkdtemp()) / "t.db")
            rid = st.create_run(st.project("p"), "t", "o", json.dumps(c))
            eng = Engine(st, c, http=Http(c["network"], transport=Transport()), sources={},
                         embedder=LexicalEmbedder(), log=lambda *a: None)
            eng.ingest(rid, None, "openalex", [RawResult(url="https://doi.org/10.48550/arXiv.2301.00001")], 1)
            eng.ingest(rid, None, "arxiv", [RawResult(url="http://arxiv.org/abs/2301.00001v2")], 1)
            self.assertEqual(st.one("SELECT COUNT(*) n FROM sources")["n"], want)


class FakeSearx:
    def __init__(self):
        self.calls = []

    def request(self, method, url, **kw):
        self.calls.append((url, kw.get("params") or {}))
        if url.endswith("/config"):
            eng = [{"name": "google", "categories": ["general"], "enabled": True},
                   {"name": "arxiv", "categories": ["science"], "enabled": True},
                   {"name": "semantic scholar", "categories": ["science"], "enabled": True},
                   {"name": "pubmed", "categories": ["science"], "enabled": True},
                   {"name": "crossref", "categories": ["science"], "enabled": False},
                   {"name": "bing news", "categories": ["news"], "enabled": True},
                   {"name": "youtube", "categories": ["videos"], "enabled": True}]
            return Fetched(url, url, 200, {}, json.dumps({"engines": eng}).encode())
        return Fetched(url, url, 200, {}, json.dumps({"results": []}).encode())


class TestSearxExclusion(unittest.TestCase):
    def test_exclusion_only_for_active_direct_providers_and_off_by_default(self):
        c = cfg(enabled=["searxng", "academic"], academic=["openalex", "arxiv", "semanticscholar"],
                searxng_exclude_duplicate_engines=True, searxng_videos=False,
                searxng_categories=["general", "science", "news"])
        t = FakeSearx()
        srcs = build_sources(c, http(c, t))
        self.assertEqual(srcs["searxng"].exclude_engines, {"openalex", "arxiv", "semantic scholar"})
        srcs["searxng"].search("solar battery")
        _, params = t.calls[-1]
        self.assertNotIn("categories", params)
        self.assertEqual(set(params["engines"].split(",")), {"google", "pubmed", "bing news"})
        # baza: categoriile, fara /config
        c2 = cfg(enabled=["searxng", "academic"], academic=["openalex", "arxiv"], searxng_videos=False)
        t2 = FakeSearx()
        s = build_sources(c2, http(c2, t2))["searxng"]
        s.search("solar battery")
        self.assertEqual(s.exclude_engines, set())
        self.assertIn("categories", t2.calls[-1][1])
        self.assertFalse(any(u.endswith("/config") for u, _ in t2.calls))

    def test_keep_list_and_failed_config_fall_back_to_categories(self):
        c = cfg(enabled=["searxng", "academic"], academic=["arxiv"], searxng_exclude_duplicate_engines=True,
                searxng_keep_engines=["arxiv"], searxng_videos=False)
        s = build_sources(c, http(c, FakeSearx()))["searxng"]
        self.assertEqual(s.exclude_engines, set())

        class Down:
            def request(self, method, url, **kw):
                return Fetched(url, error="network_error") if url.endswith("/config") else \
                    Fetched(url, url, 200, {}, b'{"results": []}')
        c = cfg(enabled=["searxng", "academic"], academic=["arxiv"], searxng_exclude_duplicate_engines=True,
                searxng_videos=False)
        t = Down()
        s = build_sources(c, http(c, t))["searxng"]
        out = s.search("solar")
        self.assertEqual(out.error, "")


class TestCompareTool(unittest.TestCase):
    def _run(self, urls_by_provider, queries):
        c = cfg()
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        rid = st.create_run(st.project("p"), "t", "o", json.dumps(c))
        eng = Engine(st, c, http=Http(c["network"], transport=Transport()), sources={},
                     embedder=LexicalEmbedder(), log=lambda *a: None)
        for prov, urls in urls_by_provider.items():
            eng.ingest(rid, None, prov, [RawResult(url=u) for u in urls], 1)
        for i, (prov, status, cached) in enumerate(queries):
            st.add_query(rid, prov, f"q{i}")
            st.x("UPDATE queries SET status=?, cached=? WHERE run_id=? AND text=?",
                 (status, cached, rid, f"q{i}"))
        st.commit()
        st.db.execute("PRAGMA wal_checkpoint(FULL)")
        return str(st.path), rid

    def test_compare_canonicalizes_arxiv_and_flags_a_regression(self):
        sys.path.insert(0, str(ROOT / "bench"))
        import api_compare
        pa, ra = self._run({"openalex": ["https://doi.org/10.48550/arXiv.2301.00001",
                                         "https://doi.org/10.1/a"],
                            "arxiv": ["http://arxiv.org/abs/2301.00002"]},
                           [("openalex", "done", 0), ("arxiv", "done", 0)])
        pb, rb = self._run({"openalex": ["https://doi.org/10.48550/arXiv.2301.00001"],
                            "arxiv": ["http://arxiv.org/abs/2301.00001v1"]},
                           [("openalex", "done", 0), ("openalex", "done", 1),
                            ("arxiv", "skipped_redundant", 0)])
        s = api_compare.summarize(api_compare.load(pa, ra), api_compare.load(pb, rb))
        self.assertEqual((s["baza"]["academic_requests_live"], s["eficient"]["academic_requests_live"]), (2, 1))
        self.assertEqual((s["eficient"]["academic_served_from_cache"],
                          s["eficient"]["academic_skipped_redundant"]), (1, 1))
        d = s["discovery"]
        self.assertEqual((d["academic_lost"], d["academic_gained"]), (2, 0))   # a si 2301.00002
        self.assertLess(d["academic_recall_of_baseline"], 0.95)
        self.assertIn("REGRES", api_compare.render(s))
        # aceeasi lucrare arXiv sub doua forme = o singura sursa in varianta eficienta
        self.assertEqual(s["eficient"]["sources_academic"], 1)


if __name__ == "__main__":
    unittest.main()
