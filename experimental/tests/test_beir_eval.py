"""BEIR harness on a tiny synthetic dataset: loading, metrics, a run. No model, no network."""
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
from rengine.bench import beir_eval as B  # noqa: E402


class BeirTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        d = Path(self.t.name) / "toy"
        (d / "qrels").mkdir(parents=True)
        docs = {"d1": ("Colliders", "conditioning on a collider opens a backdoor path and biases estimates"),
                "d2": ("Cooking", "boil the pasta in salted water for ten minutes"),
                "d3": ("Mediators", "adjusting for a mediator blocks part of the causal effect"),
                "d4": ("Weather", "rain is expected over the mountains tomorrow")}
        (d / "corpus.jsonl").write_text("\n".join(json.dumps({"_id": k, "title": a, "text": b}) for k, (a, b) in docs.items()), "utf-8")
        (d / "queries.jsonl").write_text("\n".join([json.dumps({"_id": "q1", "text": "collider bias backdoor"}),
                                                    json.dumps({"_id": "q2", "text": "mediator causal effect"}),
                                                    json.dumps({"_id": "q3", "text": "no judged docs"})]), "utf-8")
        (d / "qrels" / "test.tsv").write_text("query-id\tcorpus-id\tscore\nq1\td1\t1\nq2\td3\t2\nq2\td2\t0\n", "utf-8")
        self.root = Path(self.t.name)

    def test_metrics(self):
        self.assertAlmostEqual(B.ndcg_at(["a", "b"], {"a": 1}), 1.0)
        self.assertAlmostEqual(B.ndcg_at(["b", "a"], {"a": 1}), 1 / 1.5849625, places=4)
        self.assertEqual(B.recall_at(["x"] * 99 + ["a"], {"a": 1, "z": 1}, 100), 0.5)
        self.assertEqual(B.recall_at(["x"] * 100 + ["a"], {"a": 1}, 100), 0.0)

    def test_load_skips_unjudged_queries(self):
        docs, q, rel = B.load_beir(self.root / "toy")
        self.assertEqual(sorted(q), ["q1", "q2"])
        self.assertEqual(len(docs), 4)

    def test_run_bm25(self):
        r = B.run(self.root, "toy", "bm25")
        self.assertEqual(r["queries"], 2)
        self.assertEqual(r["ndcg@10"], 1.0)
        self.assertEqual(r["recall@100"], 1.0)


if __name__ == "__main__":
    unittest.main()
