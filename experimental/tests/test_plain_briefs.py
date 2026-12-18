"""Plain-by-briefs arm with a scripted model: no network, no tokens."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rengine.bench import plain_briefs as B  # noqa: E402


class BriefTests(unittest.TestCase):
    def go(self, script, briefs, budget=450_000):
        calls = []

        def produce(p, d, cap, intro):
            calls.append(p[:14])
            return script(len(calls), p, intro)
        with tempfile.TemporaryDirectory() as t:
            rep, log = B.run_briefs("task", "R" * 1000, briefs, Path(t), produce, budget)
        return rep, log, calls

    def test_each_brief_searched_then_revised(self):
        def script(n, p, intro):
            if intro == "":
                return "R" * 1000 + "new", 70_000, 0
            return "notes quote https://x.org", 40_000, 3
        rep, log, calls = self.go(script, {"a": "sub a", "b": "sub b"})
        self.assertEqual(len(calls), 3)
        self.assertEqual(log["stop"], "all briefs")
        self.assertEqual(log["tokens_total"], 150_000)
        self.assertTrue(rep.strip().endswith("new"))

    def test_no_search_is_retried_once_and_flagged(self):
        def script(n, p, intro):
            return ("R" * 1000, 70_000, 0) if intro == "" else ("answer", 10_000, 0)
        rep, log, calls = self.go(script, {"a": "sub a"})
        self.assertEqual(len(calls), 3)
        self.assertTrue(log["briefs"][-1]["no_search"])

    def test_budget_stops_briefs_and_keeps_room_for_revision(self):
        def script(n, p, intro):
            return ("R" * 1000, 70_000, 0) if intro == "" else ("notes", 60_000, 2)
        rep, log, _ = self.go(script, {f"b{i}": "x" for i in range(8)}, budget=300_000)
        self.assertEqual(log["stop"], "budget")
        self.assertLess(len(log["briefs"]), 8)

    def test_shorter_revision_keeps_report(self):
        def script(n, p, intro):
            return ("short", 1, 0) if intro == "" else ("notes", 1, 2)
        rep, _, _ = self.go(script, {"a": "x"})
        self.assertEqual(rep.strip(), "R" * 1000)


if __name__ == "__main__":
    unittest.main()
