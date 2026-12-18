"""Semantic Scholar: ritm, reincercari scurte la 429, cheie optionala in antet si pauza
proportionala (nu o ora fixa). Fara retea: transport simulat."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from test_rate_limit_apis import Clock, cfg, http_for, T0  # noqa: E402
from rengine import credentials, ratelimit  # noqa: E402
from rengine.net import Fetched  # noqa: E402
from rengine.sources.academic import SemanticScholar  # noqa: E402

PAPER = {"data": [{"paperId": "p1", "title": "T", "abstract": "A", "url": "https://s2/p1",
                   "year": 2024, "externalIds": {"DOI": "10.1/x"}, "authors": []}]}


class Seq:
    """Raspunde cu statusurile date, pe rand; ultimul se repeta."""

    def __init__(self, statuses, headers=None):
        self.statuses, self.headers, self.calls, self.sent = list(statuses), headers or {}, [], []

    def request(self, method, url, **kw):
        i = min(len(self.calls), len(self.statuses) - 1)
        self.calls.append(url)
        self.sent.append(kw.get("headers"))
        st = self.statuses[i]
        if st == 200:
            return Fetched(url, url, 200, {}, json.dumps(PAPER).encode())
        return Fetched(url, url, st, dict(self.headers), b"slow")


def make(transport, **kw):
    c, clock = cfg(**kw), Clock()
    return SemanticScholar(c, http_for(c, transport, clock)), clock


class TestRetries(unittest.TestCase):
    def setUp(self):
        os.environ.pop("SEMANTIC_SCHOLAR_API_KEY", None)

    def test_short_429_is_retried_with_exponential_pauses_and_succeeds(self):
        t = Seq([429, 429, 200])
        src, clock = make(t)
        out = src.search("graph neural nets")
        self.assertFalse(out.error)
        self.assertEqual(len(out.results), 1)
        self.assertEqual(len(t.calls), 3)
        self.assertEqual([s for s in clock.slept if s in (2.0, 4.0)], [2.0, 4.0])

    def test_retries_are_bounded_then_reports_rate_limited(self):
        t = Seq([429])
        src, clock = make(t, semanticscholar_retries=2)
        out = src.search("q")
        self.assertEqual(len(t.calls), 3)
        self.assertEqual(out.kind, ratelimit.RATE_LIMITED)

    def test_retry_after_is_honoured_when_small(self):
        t = Seq([429, 200], headers={"retry-after": "7"})
        src, clock = make(t)
        self.assertFalse(src.search("q").error)
        self.assertIn(7, clock.slept)

    def test_long_retry_after_is_left_to_the_engine_pause(self):
        t = Seq([429], headers={"retry-after": "600"})
        src, clock = make(t)
        out = src.search("q")
        self.assertEqual(len(t.calls), 1)
        self.assertEqual((out.kind, out.retry_after), (ratelimit.RATE_LIMITED, 600))

    def test_non_429_errors_are_not_retried(self):
        t = Seq([500])
        src, _ = make(t)
        src.search("q")
        self.assertEqual(len(t.calls), 1)


class TestKey(unittest.TestCase):
    def tearDown(self):
        os.environ.pop("SEMANTIC_SCHOLAR_API_KEY", None)

    def test_no_key_no_header_and_slow_interval(self):
        os.environ.pop("SEMANTIC_SCHOLAR_API_KEY", None)
        t = Seq([200])
        src, _ = make(t, academic_delay=0, semanticscholar_key_env="NO_SUCH_VAR_S2")
        src.search("q")
        self.assertIsNone(t.sent[0])
        self.assertGreaterEqual(src._interval(), 3.0)

    def test_key_goes_in_header_never_in_url_and_interval_is_one_per_second(self):
        os.environ["SEMANTIC_SCHOLAR_API_KEY"] = "s2-secret-key-123456"
        t = Seq([200])
        src, _ = make(t)
        src.search("q")
        self.assertEqual(t.sent[0], {"x-api-key": "s2-secret-key-123456"})
        self.assertNotIn("s2-secret", t.calls[0])
        self.assertAlmostEqual(src._interval(), 1.1, places=2)
        self.assertNotIn("s2-secret-key-123456", credentials.redact("err s2-secret-key-123456 x"))


class TestProportionalCooldown(unittest.TestCase):
    def cd(self, **kw):
        c = cfg(**kw)
        clock = Clock()
        return ratelimit.Cooldowns(c, clock), clock

    def test_first_s2_429_without_retry_after_is_short_not_an_hour(self):
        cd, _ = self.cd()
        self.assertEqual(cd.hit("semanticscholar"), 30)
        self.assertEqual(cd.hit("semanticscholar"), 60)

    def test_s2_cooldown_is_capped_at_five_minutes(self):
        cd, clock = self.cd()
        for _ in range(10):
            d = cd.hit("semanticscholar")
            clock.t += d + 1          # la fiecare pauza urmatoarea limitare vine imediat dupa
        self.assertLessEqual(d, 300)

    def test_old_hits_decay_so_a_new_run_does_not_inherit_the_cap(self):
        cd, clock = self.cd()
        for _ in range(8):
            clock.t += cd.hit("semanticscholar") + 1
        clock.t += 3600                       # ore mai tarziu, alta rulare
        self.assertEqual(cd.hit("semanticscholar"), 30)

    def test_other_providers_keep_their_default_base(self):
        cd, _ = self.cd()
        self.assertGreaterEqual(cd.hit("arxiv"), 60)

    def test_retry_after_still_wins(self):
        cd, _ = self.cd()
        self.assertEqual(cd.hit("semanticscholar", retry_after=45), 45)


if __name__ == "__main__":
    unittest.main()
