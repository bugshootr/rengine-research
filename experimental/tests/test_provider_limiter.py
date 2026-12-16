"""Limitator comun per furnizor (ritm minim, o cerere in zbor, intre procese), backoff per
furnizor, cache servit la 429, arXiv id_list. Fara retea: transport simulat, ceas simulat."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine import config as C  # noqa: E402
from rengine import ratelimit  # noqa: E402
from rengine.apistate import ApiState  # noqa: E402
from rengine.net import Fetched, Http  # noqa: E402
from rengine.sources.academic import Arxiv, OpenAlex  # noqa: E402

T0 = 2_000_000.0
FEED = (b"<feed xmlns='http://www.w3.org/2005/Atom'>"
        b"<entry><id>http://arxiv.org/abs/2101.00001v1</id><title>A</title><summary>s</summary>"
        b"<published>2021-01-01</published></entry>"
        b"<entry><id>http://arxiv.org/api/errors#incorrect_id_format_for_x</id>"
        b"<title>Error</title></entry></feed>")


class Clock:
    def __init__(self):
        self.t, self.slept = T0, []

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.slept.append(s)
        self.t += s


class T:
    def __init__(self, status=200, body=FEED, headers=None):
        self.calls, self.status, self.body, self.headers = [], status, body, headers or {}
        self.clock = None
        self.times = []

    def request(self, method, url, **kw):
        self.calls.append(kw.get("params") or {})
        self.times.append(self.clock() if self.clock else 0)
        return Fetched(url, url, self.status, dict(self.headers), self.body)


def cfg(state=None, **kw):
    c = C.load_profile("default")
    c["sources"].update(shared_state_dir=state or tempfile.mkdtemp(), **kw)
    c["network"]["per_domain_interval"] = 0
    return c


def src(cls, c, t, clock, **k):
    t.clock = clock
    return cls(c, Http(c["network"], transport=t, sleep=clock.sleep, clock=clock), **k)


class TestLimiter(unittest.TestCase):
    def test_arxiv_requests_are_spaced_3s_even_across_fresh_processes(self):
        state, clock, t = tempfile.mkdtemp(), Clock(), T()
        for q in ("solar battery", "wind turbine", "heat pump"):    # un "proces" nou pe cautare
            src(Arxiv, cfg(state), t, clock).search(q)
        gaps = [b - a for a, b in zip(t.times, t.times[1:])]
        self.assertEqual(len(t.calls), 3)
        self.assertTrue(all(g >= 3.0 for g in gaps), gaps)

    def test_one_request_in_flight_and_dead_process_expires(self):
        c, clock = cfg(), Clock()
        lim = ratelimit.ProviderLimiter(c, clock=clock, sleep=clock.sleep)
        lim.acquire("arxiv", 3.0)                         # cerere in zbor, nu e eliberata
        self.assertEqual(lim.acquire("arxiv", 3.0), 45.0)  # asteapta expirarea (proces mort)
        lim.release("arxiv", 3.0)
        t0 = clock.t
        lim.acquire("arxiv", 3.0)
        self.assertGreaterEqual(clock.t - t0, 3.0)         # ritm de la SFARSITUL cererii anterioare

    def test_limiter_is_per_provider_and_can_be_switched_off(self):
        c, clock = cfg(), Clock()
        lim = ratelimit.ProviderLimiter(c, clock=clock, sleep=clock.sleep)
        lim.acquire("arxiv", 3.0)
        self.assertEqual(lim.acquire("crossref", 3.0), 0.0)
        c2, clock2, t = cfg(provider_limiter=False), Clock(), T()
        for q in ("a b", "c d"):
            src(Arxiv, c2, t, clock2).search(q)
        self.assertEqual(clock2.slept, [])


class TestBackoff(unittest.TestCase):
    def test_arxiv_429_without_retry_after_doubles_from_120_and_caps(self):
        c = cfg()
        cd = ratelimit.Cooldowns(c, clock=Clock())
        self.assertEqual([round(cd.hit("arxiv")) for _ in range(7)],
                         [120, 240, 480, 960, 1920, 3600, 3600])
        self.assertEqual(round(cd.hit("openalex")), 60)          # ceilalti raman pe 60 s
        self.assertEqual(round(cd.hit("crossref", retry_after=7)), 7)  # Retry-After intocmai

    def test_429_outcome_is_rate_limited_and_not_retried_inside_http(self):
        c, clock, t = cfg(), Clock(), T(status=429, headers={"retry-after": "90"})
        out = src(Arxiv, c, t, clock).search("solar battery")
        self.assertEqual((out.kind, out.retry_after, len(t.calls)),
                         (ratelimit.RATE_LIMITED, 90.0, 1))


class TestStaleCache(unittest.TestCase):
    def test_expired_cache_is_served_on_429_and_cooldown_signal_stays(self):
        state, clock = tempfile.mkdtemp(), Clock()
        c = cfg(state, academic_cache=True, academic_cache_days=1)
        st = ApiState(c, clock)
        ok = T()
        a = src(Arxiv, c, ok, clock, state=st)
        self.assertEqual(len(a.search("solar battery").results), 1)
        clock.t += 86401 * 2
        bad = T(status=429)
        out = src(Arxiv, c, bad, clock, state=st).search("solar battery")
        self.assertEqual(len(bad.calls), 1)                 # s-a incercat live
        self.assertTrue(out.cached)
        self.assertEqual(len(out.results), 1)
        self.assertEqual(out.kind, ratelimit.RATE_LIMITED)  # motorul porneste pauza oricum

    def test_no_stale_without_cache_or_for_other_errors(self):
        c, clock = cfg(academic_cache=True), Clock()
        out = src(Arxiv, c, T(status=429), clock).search("solar battery")
        self.assertEqual((out.results, out.cached), ([], False))
        out = src(Arxiv, cfg(academic_cache=True), T(status=500), clock).search("solar battery")
        self.assertFalse(out.cached)


class TestBatching(unittest.TestCase):
    def test_arxiv_id_list_one_request_per_100_and_error_entries_skipped(self):
        c, clock, t = cfg(), Clock(), T()
        ids = [f"https://arxiv.org/abs/2101.{i:05d}v2" for i in range(1, 151)] + \
              ["2101.00001", "arXiv:cs/0101001", "not an id"]
        res = src(Arxiv, c, t, clock).resolve(ids)
        self.assertEqual(len(t.calls), 2)                               # 100 + 51 unice
        self.assertEqual(len(t.calls[0]["id_list"].split(",")), 100)
        self.assertEqual(t.calls[1]["max_results"], 51)
        self.assertIn("cs/0101001", t.calls[1]["id_list"])
        self.assertEqual(len(res), 2)                                   # intrarea-eroare sarita

    def test_arxiv_resolve_429_stops_and_reports_rate_limit(self):
        c, clock, t = cfg(), Clock(), T(status=429, headers={"retry-after": "30"})
        s = src(Arxiv, c, t, clock)
        s.resolve([f"2101.{i:05d}" for i in range(1, 201)])
        self.assertEqual(len(t.calls), 1)                               # nu insista
        self.assertEqual(s.last_failure.kind, ratelimit.RATE_LIMITED)

    def test_openalex_or_filter_batches_100(self):
        body = b'{"results": []}'
        c, clock, t = cfg(), Clock(), T(body=body)
        ids = [f"https://openalex.org/W{i}" for i in range(1, 231)]
        src(OpenAlex, c, t, clock).resolve(ids)
        self.assertEqual([len(p["filter"].split("|")) for p in t.calls], [100, 100, 30])
        self.assertEqual(t.calls[0]["per-page"], 100)


if __name__ == "__main__":
    unittest.main()
