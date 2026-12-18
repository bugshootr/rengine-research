"""Gap-driven hybrid with a scripted model: no network, no tokens."""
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

from rengine.bench import hybrid as H  # noqa: E402


def make(root: Path) -> Path:
    c = root / "corpus"
    c.mkdir(parents=True)
    (c / "001.md").write_text("Key\nhttps://x.org/key\n(full)\n\nFront-door adjustment identifies causal effects "
                              "through mediators when back-door paths are blocked by unobserved confounders.", "utf-8")
    (c / "002.md").write_text("Other\nhttps://x.org/other\n(full)\n\n" + " ".join(f"filler{i}" for i in range(80)), "utf-8")
    (c / "index.md").write_text("# Collected documents\n", "utf-8")
    return c


class HybridTests(unittest.TestCase):
    def test_pipeline_with_scripted_model(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            c = make(root)
            calls = []

            def run(prompt, work, cap):
                calls.append(prompt[:20])
                if prompt.startswith("Below are a task"):
                    return json.dumps({"gaps": [{"gap": "identification strategies", "query": "front-door adjustment"}]}), 1000
                if prompt.startswith("For each numbered"):
                    return json.dumps({"1": ["do-calculus mediators"]}), 100
                if prompt.startswith("The evidence packs"):
                    return "1. [001.md:0-10] Front-door adjustment identifies ... https://x.org/key", 2000
                return "# Revised\nFront-door adjustment, https://x.org/key\nOld claim kept.", 3000

            rep, log = H.run_hybrid("causal methods", "Old claim kept.", c, root / "w", run,
                                    briefs={"b1": "front-door adjustment mediators"})
            self.assertIn("Revised", rep)
            self.assertEqual(len(calls), 4)
            self.assertEqual(log["stages"]["gap_list"]["gaps"][0]["query"], "front-door adjustment")
            self.assertTrue((root / "w" / "hybrid.json").exists())
            self.assertGreater(log["tokens_total"], 5000)
            pack = (root / "w" / "packs" / "pack-01.md").read_text("utf-8")
            self.assertIn("Front-door", pack)

    def test_parse_gaps_bad_reply(self):
        self.assertEqual(H.parse_gaps("nope"), [])

    def test_script_flags_flag_uncovered_brief(self):
        with tempfile.TemporaryDirectory() as t:
            c = make(Path(t))
            idx = H.P.BM25(H.P.load_corpus(c))
            fl = H.script_flags({"b": "front-door adjustment mediators confounders"}, "A report about cooking.", idx, set())
            self.assertEqual(len(fl), 1)
            ok = H.script_flags({"b": "front-door adjustment mediators confounders"},
                                "Front-door adjustment mediators confounders identified.", idx, set())
            self.assertEqual(len(ok), 0 if not ok or ok[0]["novel_passages"] < 3 else 1)


if __name__ == "__main__":
    unittest.main()
