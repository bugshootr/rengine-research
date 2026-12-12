"""Regresie: un HTTP 429 de la API-urile academice (si cele cu cheie) porneste pauza comuna a
furnizorului, respecta Retry-After (secunde si data HTTP) si nu mai e numarat ca eroare
oarecare (5 erori la rand dezactivau furnizorul, iar clientul HTTP reincerca in ascuns).
Fara retea: transport simulat."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()   # testele nu ating pauzele reale

import json
import sys
import tempfile
import time
import unittest
from email.utils import formatdate
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine import config as C  # noqa: E402
from rengine import ratelimit  # noqa: E402
from rengine.embed import LexicalEmbedder  # noqa: E402
from rengine.engine import Engine  # noqa: E402
from rengine.net import Fetched, Http  # noqa: E402
from rengine.sources.academic import Arxiv, Crossref, OpenAlex, SemanticScholar  # noqa: E402
from rengine.sources.apis import Exa, Tavily  # noqa: E402
from rengine.sources.base import SearchOutcome, failure_outcome  # noqa: E402
from rengine.store import Store  # noqa: E402

T0 = 1_000_000.0
OK_JSON = json.dumps({"results": [], "data": [], "message": {"items": []}}).encode()


class Clock:
    def __init__(self):
        self.t = T0
        self.slept: list[float] = []

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.slept.append(s)
        self.t += s


class Transport:
    """Raspunde cu 429 (cu antetele date) pana la `ok_after` cereri, apoi cu 200."""

    def __init__(self, headers=None, status=429, ok_after=10 ** 9):
        self.headers, self.status, self.ok_after, self.calls = headers or {}, status, ok_after, []

    def request(self, method, url, **kw):
        self.calls.append(url)
        if len(self.calls) > self.ok_after:
            return Fetched(url, url, 200, {"content-type": "application/json"}, OK_JSON)
        return Fetched(url, url, self.status, dict(self.headers), b"slow down")


def cfg(**source_cfg):
    c = C.load_profile("default")
    c["sources"].update(shared_state_dir=tempfile.mkdtemp(), max_wait_seconds=0)
    c["sources"].update(source_cfg)
    c["network"]["per_domain_interval"] = 0
    c["sources"]["academic_delay"] = 0
    return c


def http_for(c, transport, clock):
    return Http(c["network"], transport=transport, sleep=clock.sleep, clock=clock)


def build(source_cls, transport, clock=None, n_queries=8, **source_cfg):
    c = cfg(**source_cfg)
    clock = clock or Clock()
    http = http_for(c, transport, clock)
    name = source_cls.name
    src = source_cls(c, http)
    st = Store(Path(tempfile.mkdtemp()) / "t.db")
    rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(c))
    for i in range(n_queries):
        st.add_query(rid, name, f"alpha beta gamma query {i}", intent="overview")
    st.commit()
    eng = Engine(st, c, http=http, sources={name: src}, embedder=LexicalEmbedder(),
                 log=lambda *a: None, clock=clock, sleep=clock.sleep)
    return c, st, rid, eng, clock, src


def statuses(st):
    return [r["status"] for r in st.q("SELECT status FROM queries ORDER BY id")]


def events(st, kind):
    return [json.loads(r["detail"]) for r in
            st.q("SELECT detail FROM events WHERE kind=?", (kind,))]


class TestHeaders(unittest.TestCase):
    def test_retry_after_seconds_and_http_date(self):
        self.assertEqual(ratelimit.wait_from_headers({"retry-after": "90"}), 90)
        self.assertEqual(ratelimit.wait_from_headers({"Retry-After": " 7 "}), 7)   # majuscule/spatii
        date = formatdate(T0 + 120, usegmt=True)
        self.assertAlmostEqual(ratelimit.wait_from_headers({"retry-after": date}, now=T0), 120, delta=1)
        self.assertEqual(ratelimit.wait_from_headers(
            {"retry-after": formatdate(T0 - 500, usegmt=True)}, now=T0), 0.0)     # data din trecut

    def test_epoch_zero_is_a_valid_now(self):
        self.assertAlmostEqual(ratelimit.retry_after_seconds(
            "Thu, 01 Jan 1970 00:02:00 GMT", now=0.0), 120.0, places=1)

    def test_openalex_daily_limit_headers_only_when_exhausted(self):
        """OpenAlex nu trimite Retry-After: X-RateLimit-Reset (secunde pana la miezul noptii
        UTC) conteaza doar cand X-RateLimit-Remaining e 0."""
        self.assertEqual(ratelimit.wait_from_headers(
            {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "43200"}), 43200)
        self.assertIsNone(ratelimit.wait_from_headers(
            {"x-ratelimit-remaining": "55", "x-ratelimit-reset": "43200"}))
        self.assertEqual(ratelimit.wait_from_headers(
            {"retry-after": "5", "x-ratelimit-remaining": "0", "x-ratelimit-reset": "43200"}), 5)
        self.assertIsNone(ratelimit.wait_from_headers({}))
        self.assertIsNone(ratelimit.wait_from_headers({"retry-after": "nonsens"}))


class TestFailureOutcome(unittest.TestCase):
    def test_429_is_rate_limited_with_the_requested_wait(self):
        o = failure_outcome(Fetched("u", status=429, headers={"retry-after": "75"}, error="http_429"))
        self.assertEqual((o.kind, o.retry_after, o.blocked), (ratelimit.RATE_LIMITED, 75, []))

    def test_429_without_hint_has_no_retry_after(self):
        o = failure_outcome(Fetched("u", status=429, error="http_429"))
        self.assertEqual((o.kind, o.retry_after), (ratelimit.RATE_LIMITED, None))

    def test_503_only_counts_with_retry_after(self):
        o = failure_outcome(Fetched("u", status=503, headers={"retry-after": "30"}, error="http_503"))
        self.assertEqual((o.kind, o.retry_after), (ratelimit.RATE_LIMITED, 30))
        o = failure_outcome(Fetched("u", status=503, error="http_503"))
        self.assertEqual(o.kind, "")

    def test_other_failures_keep_the_old_shape(self):
        o = failure_outcome(Fetched("u", status=403, error="http_403"))
        self.assertEqual((o.kind, o.blocked), ("", ["http_403"]))
        o = failure_outcome(Fetched("u", error="timeout"))
        self.assertEqual((o.kind, o.blocked, o.error), ("", [], "timeout"))


class TestHttpLayer(unittest.TestCase):
    def test_http_date_retry_after_is_waited_in_the_default_path(self):
        c, clock = cfg(), Clock()
        t = Transport({"retry-after": formatdate(T0 + 30, usegmt=True)}, ok_after=1)
        h = http_for(c, t, clock)
        self.assertTrue(h.get("http://a.test/x", interval=0).ok)
        self.assertEqual(len(clock.slept), 1)
        self.assertAlmostEqual(clock.slept[0], 30, delta=1)   # nu 10s fixe

    def test_no_retry_when_the_caller_owns_the_pause(self):
        c, clock = cfg(), Clock()
        t = Transport({"retry-after": "5"}, ok_after=1)
        f = http_for(c, t, clock).get("http://a.test/x", interval=0, retry_rate_limited=False)
        self.assertEqual((f.error, len(t.calls), clock.slept), ("http_429", 1, []))


SOURCES = [OpenAlex, Arxiv, SemanticScholar, Crossref]


class TestEverySourceReportsRateLimit(unittest.TestCase):
    def test_429_with_seconds_or_date_makes_a_rate_limited_outcome_after_one_request(self):
        for cls in SOURCES:
            for header in ("90", formatdate(time.time() + 90, usegmt=True)):
                with self.subTest(source=cls.name, header=header):
                    t = Transport({"retry-after": header})
                    c, clock = cfg(), Clock()
                    out = cls(c, http_for(c, t, clock)).search("solar battery storage")
                    self.assertEqual(out.kind, ratelimit.RATE_LIMITED)
                    self.assertAlmostEqual(out.retry_after, 90, delta=1)
                    self.assertEqual(len(t.calls), 1)       # nu reincearca in ascuns
                    self.assertEqual(clock.slept, [])

    def test_keyed_apis_too(self):
        os.environ["RENGINE_TEST_KEY"] = "k"
        c = cfg(exa_key_env="RENGINE_TEST_KEY", tavily_key_env="RENGINE_TEST_KEY")
        for cls in (Exa, Tavily):
            t, clock = Transport({"retry-after": "45"}), Clock()
            out = cls(c, http_for(c, t, clock)).search("solar")
            self.assertEqual((out.kind, out.retry_after, len(t.calls)),
                             (ratelimit.RATE_LIMITED, 45, 1))

    def test_openalex_daily_limit_without_retry_after(self):
        t = Transport({"x-ratelimit-remaining": "0", "x-ratelimit-reset": "40000"})
        c, clock = cfg(), Clock()
        out = OpenAlex(c, http_for(c, t, clock)).search("solar")
        self.assertEqual((out.kind, out.retry_after), (ratelimit.RATE_LIMITED, 40000))


class TestEngineCooldown(unittest.TestCase):
    def test_429_starts_the_shared_cooldown_and_stops_hammering(self):
        """Inainte: 5 cereri 429 la rand, apoi furnizorul disparea din rulare."""
        t = Transport({"retry-after": "3400"})
        _, st, rid, eng, clock, _ = build(OpenAlex, t, n_queries=8)
        eng.run_queries(rid, 1)
        self.assertEqual(len(t.calls), 1)
        self.assertEqual(statuses(st), ["pending"] * 8)
        self.assertEqual(round(eng.cooldowns.remaining("openalex")), 3400)
        self.assertNotIn("openalex", eng.disabled)
        self.assertIn("openalex", eng.deferred)              # prea lung ca sa asteptam
        self.assertEqual(events(st, "provider_disabled"), [])
        ev = events(st, "rate_limited")
        self.assertEqual((len(ev), ev[0]["wait_seconds"], ev[0]["from_retry_after"]),
                         (1, 3400, True))
        self.assertEqual(events(st, "blocked"), [])          # nu e "blocat", e in pauza

    def test_short_wait_is_slept_exactly_then_work_resumes(self):
        t = Transport({"retry-after": "40"}, ok_after=1)
        c, st, rid, eng, clock, _ = build(OpenAlex, t, n_queries=3, max_wait_seconds=300)
        eng.run_queries(rid, 1)
        self.assertEqual(statuses(st), ["done"] * 3)
        self.assertEqual(len(clock.slept), 1)
        self.assertGreaterEqual(clock.slept[0], 40)          # nu mai devreme decat s-a cerut
        self.assertEqual(len(t.calls), 4)                    # 1x 429 + 3 reusite

    def test_http_date_retry_after_through_the_engine(self):
        t = Transport({"retry-after": formatdate(time.time() + 600, usegmt=True)})
        _, st, rid, eng, clock, _ = build(OpenAlex, t, n_queries=2)
        eng.run_queries(rid, 1)
        self.assertAlmostEqual(eng.cooldowns.remaining("openalex"), 600, delta=3)
        self.assertEqual(len(t.calls), 1)

    def test_without_retry_after_backoff_is_bounded_and_never_disables(self):
        t = Transport()
        _, st, rid, eng, clock, _ = build(OpenAlex, t, n_queries=10, max_rate_hits=4,
                                          max_wait_seconds=1000, max_total_wait_seconds=5000)
        eng.run_queries(rid, 1)
        waits = [e["wait_seconds"] for e in events(st, "rate_limited")]
        self.assertEqual(waits, [60, 120, 240, 480])
        self.assertEqual(len(t.calls), 4)                    # nu 5+, nici 3 x reincercari ascunse
        self.assertNotIn("openalex", eng.disabled)
        self.assertEqual(statuses(st), ["pending"] * 10)

    def test_cooldown_is_shared_with_the_next_run_and_ends_on_time(self):
        t = Transport({"retry-after": "900"})
        c, st, rid, eng, clock, _ = build(OpenAlex, t, n_queries=2)
        eng.run_queries(rid, 1)
        self.assertEqual(len(t.calls), 1)
        # o rulare noua (alt Engine, acelasi context de acces): nicio cerere in pauza
        t2 = Transport(ok_after=0)
        eng2 = Engine(st, c, http=http_for(c, t2, clock), embedder=LexicalEmbedder(),
                      sources={"openalex": OpenAlex(c, http_for(c, t2, clock))},
                      log=lambda *a: None, clock=clock, sleep=clock.sleep)
        eng2.run_queries(rid, 1)
        self.assertEqual(len(t2.calls), 0)
        self.assertEqual(statuses(st), ["pending"] * 2)
        clock.t += 901
        eng3 = Engine(st, c, http=http_for(c, t2, clock), embedder=LexicalEmbedder(),
                      sources={"openalex": OpenAlex(c, http_for(c, t2, clock))},
                      log=lambda *a: None, clock=clock, sleep=clock.sleep)
        eng3.run_queries(rid, 1)
        self.assertEqual(len(t2.calls), 2)
        self.assertEqual(statuses(st), ["done"] * 2)

    def test_other_providers_keep_running_while_one_is_paused(self):
        c = cfg()
        clock = Clock()
        t_oa, t_cr = Transport({"retry-after": "3000"}), Transport(ok_after=0)
        st = Store(Path(tempfile.mkdtemp()) / "t.db")
        rid = st.create_run(st.project("p"), "topic", "objective", json.dumps(c))
        for i in range(3):
            st.add_query(rid, "openalex", f"alpha beta {i}", intent="overview")
            st.add_query(rid, "crossref", f"alpha beta {i}", intent="overview")
        st.commit()
        eng = Engine(st, c, http=http_for(c, t_oa, clock), embedder=LexicalEmbedder(),
                     sources={"openalex": OpenAlex(c, http_for(c, t_oa, clock)),
                              "crossref": Crossref(c, http_for(c, t_cr, clock))},
                     log=lambda *a: None, clock=clock, sleep=clock.sleep)
        eng.run_queries(rid, 1)
        self.assertEqual((len(t_oa.calls), len(t_cr.calls)), (1, 3))
        by = {}
        for r in st.q("SELECT provider, status FROM queries"):
            by.setdefault(r["provider"], []).append(r["status"])
        self.assertEqual(by, {"openalex": ["pending"] * 3, "crossref": ["done"] * 3})

    def test_permanent_refusals_are_not_treated_as_rate_limits(self):
        t = Transport(status=403)
        _, st, rid, eng, _, _ = build(OpenAlex, t, n_queries=8)
        eng.run_queries(rid, 1)
        self.assertEqual(events(st, "rate_limited"), [])
        self.assertEqual(eng.cooldowns.remaining("openalex"), 0)
        self.assertEqual(statuses(st)[:1], ["blocked"])


class TestSnowball(unittest.TestCase):
    def _seed(self, st, rid):
        sid, _ = st.upsert_source("https://doi.org/10.1/x", "https://doi.org/10.1/x", "doi.org", "T", "paper")
        st.x("INSERT INTO raw_results(run_id, source_id, provider, payload) VALUES(?,?,?,?)",
             (rid, sid, "openalex", json.dumps({"_refs": ["https://openalex.org/W1"]})))
        st.x("INSERT INTO selection(run_id, source_id, rank) VALUES(?,?,1)", (rid, sid))
        st.commit()

    def test_resolve_429_starts_cooldown_and_next_snowball_skips_openalex(self):
        t = Transport({"retry-after": "1200"})
        _, st, rid, eng, clock, src = build(OpenAlex, t, n_queries=0)
        self._seed(st, rid)
        eng.snowball(rid, 1)
        self.assertEqual(len(t.calls), 1)
        self.assertEqual(round(eng.cooldowns.remaining("openalex")), 1200)
        self.assertEqual(events(st, "rate_limited")[0]["stage"], "snowball")
        eng.snowball(rid, 2)                                  # in pauza: nicio cerere
        self.assertEqual(len(t.calls), 1)
        clock.t += 1201
        eng.snowball(rid, 3)
        self.assertEqual(len(t.calls), 2)


if __name__ == "__main__":
    unittest.main()
