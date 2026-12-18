"""Query expansion for packs: prompt, parsing, fallback, estimate. Scripted model, no tokens."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rengine.bench import expand as E  # noqa: E402

Q = {"a": "confounders in observational studies", "b": "process tracing tests"}


class ExpandTests(unittest.TestCase):
    def test_expands_and_keeps_query_weight(self):
        out, rec = E.expand(lambda p: json.dumps({"1": ["do-calculus front-door adjustment"], "2": ["hoop test smoking gun"]}), Q, repeat=2)
        self.assertIn("do-calculus", out["a"])
        self.assertEqual(out["a"].count("confounders in observational studies"), 2)
        self.assertEqual(rec["expanded"], 2)

    def test_fenced_and_partial_reply(self):
        out, rec = E.expand(lambda p: "```json\n{\"1\": [\"x y\"]}\n```", Q)
        self.assertEqual(rec["expanded"], 1)
        self.assertEqual(out["b"].split()[:3], Q["b"].split()[:3])

    def test_garbage_reply_keeps_queries(self):
        out, rec = E.expand(lambda p: "sorry", Q, repeat=1)
        self.assertEqual(out, Q)
        self.assertEqual(rec["expanded"], 0)

    def test_estimate_is_small(self):
        e = E.estimate({f"q{i}": "a query of ten words about some topic here ok" for i in range(9)})
        self.assertLess(e["total"], 6000)


if __name__ == "__main__":
    unittest.main()
