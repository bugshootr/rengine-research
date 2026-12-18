"""Iterative plain-deep arm with a scripted model: no network, no tokens."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rengine.bench import plain_iter as I  # noqa: E402

GAPJ = json.dumps({"gaps": [{"gap": "salary data", "query": "backend ML salary India 2024"}]})


class IterTests(unittest.TestCase):
    def go(self, script, budget=450_000, passes=5):
        calls = []

        def produce(p, d, cap, intro, tools):
            calls.append((p[:12], tools))
            return script(len(calls), p)
        with tempfile.TemporaryDirectory() as t:
            rep, log = I.run_passes("task", Path(t), produce, budget, passes)
        return rep, log, calls

    def test_each_pass_searches_and_stops_on_budget(self):
        base = "x" * 1000

        def script(n, p):
            if n == 1:
                return base, 20_000, 5
            if p.startswith("Below are a research task and the current draft of a report on it. List"):
                return GAPJ, 3_000, 0
            return base + "y" * 300, 150_000, 4
        rep, log, calls = self.go(script)
        self.assertEqual(log["stop"], "budget")
        self.assertTrue(all(c["web_calls"] for c in log["passes"][0:1]))
        self.assertTrue(rep.strip().endswith("y"))
        self.assertGreater(log["tokens_total"], 250_000)

    def test_no_gaps_stops(self):
        def script(n, p):
            return ("draft " * 50, 20_000, 3) if n == 1 else (json.dumps({"gaps": []}), 2_000, 0)
        rep, log, _ = self.go(script)
        self.assertEqual(log["stop"], "nothing material left")
        self.assertTrue(rep.startswith("draft"))

    def test_fill_without_search_is_retried_then_discarded(self):
        def script(n, p):
            if n == 1:
                return "a" * 1000, 20_000, 5
            if "List the" in p:
                return GAPJ, 3_000, 0
            return "z" * 2000, 30_000, 0           # never searches
        rep, log, _ = self.go(script, passes=2)
        self.assertEqual(rep.strip(), "a" * 1000)
        self.assertTrue(log["passes"][1]["no_search"])
        self.assertEqual(len(log["passes"][1]["fill"]), 2)


if __name__ == "__main__":
    unittest.main()
