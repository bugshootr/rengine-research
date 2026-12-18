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

    def test_dense_rank_finds_passage_with_no_shared_words(self):
        class Fake:   # concept space: "spurious" and "backdoor" are the same axis, as a real embedder would put them
            name = "fake"
            def encode(self, texts):
                out = []
                for t in texts:
                    t = t.lower()
                    out.append([1.0 if ("backdoor" in t or "spurious" in t) else 0.0,
                                1.0 if "aa" in t else 0.0, 1.0 if "bb" in t else 0.0, 0.1])
                return [[x / sum(y * y for y in v) ** 0.5 for x in v] for v in out]
        passages = P.load_corpus(self.c)
        q = "spurious association"             # shares no word with the key passage
        self.assertEqual(P.BM25(passages).rank(q), [])
        out = self.root / "dense"
        P.build_all(self.c, {"q": q}, out, 600, embedder=Fake())
        pack = json.loads((out / "pack-01.json").read_text("utf-8"))
        self.assertTrue(any("Colliders open a backdoor" in p["text"] for p in pack["passages"]))
        self.assertEqual(json.loads((out / "summary.json").read_text("utf-8"))["dense"], "fake")
        off = self.root / "off"
        P.build_all(self.c, {"q": q}, off, 600)
        self.assertEqual(json.loads((off / "summary.json").read_text("utf-8"))["dense"], "off")
        self.assertFalse(any("Colliders open a backdoor" in p["text"]
                             for p in json.loads((off / "pack-01.json").read_text("utf-8"))["passages"]))

    def test_dense_default_is_off_in_cli(self):
        out = self.root / "cli"
        qf = self.root / "q.json"
        qf.write_text(json.dumps({"a": "collider backdoor"}), "utf-8")
        self.assertEqual(P.main(["build", "--corpus", str(self.c), "--queries", str(qf), "--out", str(out), "--pack-tokens", "800"]), 0)
        self.assertEqual(json.loads((out / "summary.json").read_text("utf-8"))["dense"], "off")

    def test_rerank_reorders_head_and_keeps_tail(self):
        class FakeCE:
            name = "fake-ce"
            def rerank(self, q, texts, batch_size=16):      # prefers passages that mention "backdoor"
                return [10.0 if "backdoor" in t else 0.0 for t in texts]
        passages = P.load_corpus(self.c)
        ce = P.CrossEncoderRerank(scorer=FakeCE())
        key = [p.pid for p in passages if "Colliders open a backdoor" in p.text][0]
        base = [p.pid for p in passages if p.pid != key] + [key]       # key passage is last
        out = P.rerank_order(base, passages, "q", ce, top=len(base))
        self.assertLess(out.index(key), len(base) // 2)                # RRF pulls it well forward
        self.assertEqual(sorted(out), sorted(base))
        out2 = P.rerank_order(base, passages, "q", ce, top=3)          # key is outside the reranked head
        self.assertEqual(out2[3:], base[3:])
        res = P.build_all(self.c, {"q": "colliders"}, self.root / "rr", 600, ce=ce)
        self.assertEqual(res["rerank"], "fake-ce")
        self.assertEqual(P.build_all(self.c, {"q": "colliders"}, self.root / "rr0", 600)["rerank"], "off")

    def test_chunk_words_and_per_doc(self):
        doc(self.c, "004.md", "Sentences", [" ".join(f"w{i} alpha beta gamma delta eps zeta eta theta iota." for i in range(40))])
        small = [p for p in P.load_corpus(self.c, 60) if p.doc == "004.md"]
        big = [p for p in P.load_corpus(self.c, 220) if p.doc == "004.md"]
        self.assertGreater(len(small), len(big))
        self.assertLessEqual(max(len(p.text.split()) for p in small), 90)     # hard cap is 1.5x the target
        res = P.build_all(self.c, {"q": "cc0 cc1 cc2"}, self.root / "pd", 100000, per_doc=2)
        packs = json.loads((self.root / "pd" / "pack-01.json").read_text("utf-8"))["passages"]
        self.assertTrue(all(sum(1 for q in packs if q["doc"] == d) <= 2 for d in {q["doc"] for q in packs}))
        self.assertEqual(res["per_doc"], 2)


if __name__ == "__main__":
    unittest.main()
