"""Evidence packs: chunking, ranking, caps, dedupe, budget, recall. No model, no network."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine.bench import packs as P  # noqa: E402


def doc(root: Path, name: str, title: str, paras: list[str]):
    (root / name).write_text(f"{title}\nhttps://x.org/{name}\n(full)\n\n" + "\n\n".join(paras), "utf-8")


def filler(n: int, seed: str) -> str:
    return " ".join(f"{seed}{i % 40}" for i in range(n)) + "."


class PackTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.root = Path(self.t.name)
        self.c = self.root / "corpus"
        self.c.mkdir()
        doc(self.c, "001.md", "Key", [filler(320, "aa"), "Colliders open a backdoor path when conditioned on, "
            "which biases the estimate of the causal effect in Bayesian models.", filler(320, "bb")])
        doc(self.c, "002.md", "Noise", [filler(200, "cc") for _ in range(12)])
        doc(self.c, "003.md", "Copy", ["Colliders open a backdoor path when conditioned on, which biases the "
            "estimate of the causal effect in Bayesian models."])
        (self.c / "index.md").write_text("# Collected documents\n", "utf-8")

    def tearDown(self):
        self.t.cleanup()

    def test_passages_are_disjoint_and_cover_offsets(self):
        ps = P.load_corpus(self.c)
        for a, b in zip(ps, ps[1:]):
            if a.doc == b.doc:
                self.assertLessEqual(a.end, b.start)
        for p in ps:
            self.assertEqual((self.c / p.doc).read_text("utf-8")[p.start:p.end], p.text)
        self.assertEqual({p.doc for p in ps}, {"001.md", "002.md", "003.md"})

    def test_ranking_finds_the_key_passage_and_dedupes_copy(self):
        idx = P.BM25(P.load_corpus(self.c))
        pack = P.build_pack(idx, "collider backdoor path bias causal effect", 2000)
        docs = [p["doc"] for p in pack["passages"]]
        self.assertEqual(docs[0] in ("001.md", "003.md"), True)
        self.assertEqual(sum("Colliders open" in p["text"] for p in pack["passages"]), 1)

    def test_budget_and_per_doc_cap(self):
        idx = P.BM25(P.load_corpus(self.c))
        pack = P.build_pack(idx, "cc1 cc2 cc3", 600, per_doc=2)
        self.assertLessEqual(pack["tokens"], 600)
        self.assertLessEqual(sum(p["doc"] == "002.md" for p in pack["passages"]), 2)

    def test_build_all_and_recall(self):
        out = self.root / "out"
        s = P.build_all(self.c, {"q1": "collider backdoor bias", "q2": "cc1 cc2"}, out, 1500)
        self.assertEqual(len(s["packs"]), 2)
        self.assertTrue((out / "pack-01.md").exists())
        gold = [{"id": "g1", "doc": "001.md", "text": "Colliders open a backdoor path"},
                {"id": "g2", "doc": "001.md", "text": "never present phrase"}]
        r = P.recall(out, gold)
        self.assertEqual((r["hits"], r["gold"]), (1, 2))

    def test_packs_do_not_repeat_passages(self):
        out = self.root / "out2"
        P.build_all(self.c, {"a": "collider backdoor", "b": "collider backdoor"}, out, 1500)
        a = {p["pid"] for p in json.loads((out / "pack-01.json").read_text("utf-8"))["passages"]}
        b = {p["pid"] for p in json.loads((out / "pack-02.json").read_text("utf-8"))["passages"]}
        self.assertFalse(a & b)


if __name__ == "__main__":
    unittest.main()
