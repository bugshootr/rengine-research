"""Iterative plain-deep arm with a scripted model: no network, no tokens."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rengine.bench import plain_iter as I  # noqa: E402


class IterTests(unittest.TestCase):
    def go(self, replies, budget=450_000, passes=5):
        calls = []

        def produce(p, d, cap, intro):
            calls.append((p[:12], cap, intro))
            text, tok = replies[len(calls) - 1]
            return text, tok, 5
        with tempfile.TemporaryDirectory() as t:
            rep, log = I.run_passes("task", Path(t), produce, budget, passes)
        return rep, log, calls

    def test_stops_on_budget(self):
        base = "x" * 1000
        rep, log, calls = self.go([(base, 100_000)] + [(base + "y" * 200, 150_000)] * 5)
        self.assertEqual(log["stop"], "budget")
        self.assertLessEqual(log["tokens_total"], 450_000 + 150_000)
        self.assertTrue(rep.strip().endswith("y"))

    def test_nothing_left_stops_and_keeps_draft(self):
        rep, log, _ = self.go([("draft " * 50, 50_000), ("NOTHING MATERIAL LEFT\n" + "draft " * 50, 30_000)])
        self.assertEqual(log["stop"], "nothing material left")
        self.assertTrue(rep.startswith("draft"))

    def test_shorter_revision_is_discarded(self):
        rep, log, _ = self.go([("a" * 1000, 50_000), ("b" * 100, 50_000), ("NOTHING MATERIAL LEFT", 10_000)])
        self.assertEqual(rep.strip(), "a" * 1000)
        self.assertIn("discarded", log["passes"][1])


if __name__ == "__main__":
    unittest.main()
