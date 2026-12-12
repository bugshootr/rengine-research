"""Teste pentru modul experimental 'keep all screened'. Fara retea, fara LLM."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ["RENGINE_STATE_DIR"] = _tmp.mkdtemp()   # testele nu ating pauzele reale

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine import config as C  # noqa: E402
from rengine import keepall, llm  # noqa: E402
from rengine.embed import EmbeddingIndex, LexicalEmbedder  # noqa: E402
from rengine.select import select  # noqa: E402
from rengine.store import Store  # noqa: E402

TEXT = "creatine supplementation and cognition study number %d reports memory results " * 20


def make(n=30, screened=True, budget=10, order="fusion"):
    cfg = C.load_profile("default")
    cfg["select"] = {"mode": "keep_screened", "order": order, "review_budget": budget}
    st = Store(Path(tempfile.mkdtemp()) / "t.db")
    st.x("INSERT INTO runs(id, topic, objective, config, status, iteration) VALUES"
         "(1,'creatine','does creatine help cognition',?,'done',1)", (json.dumps(cfg),))
    for i in range(1, n + 1):
        host = "reddit.com" if i > n - 6 else f"site{i}.org"
        url = f"https://{host}/p{i}"
        st.x("INSERT INTO sources(id, norm_url, url, domain, title, source_type) VALUES(?,?,?,?,?,?)",
             (i, url, url, host, f"Title {i}", "forum" if host == "reddit.com" else "article"))
        st.x("INSERT INTO documents(source_id, status, text, words) VALUES(?,'complete',?,200)",
             (i, TEXT.replace("%d", str(i))))
        st.x("INSERT INTO run_sources(run_id, source_id, rerank) VALUES(1,?,?)", (i, float(-i)))
        # totaluri mici: sub pragul 40 al versiunii validate
        st.x("INSERT INTO assessments(run_id, source_id, method, source_type, total, criteria) "
             "VALUES(1,?,'combined','article',?,?)", (i, 30.0 - i / 10,
              json.dumps({"weights": {"unique": 10}, "criteria": {"unique": 0.5}})))
        if screened:
            st.screen(1, i, "llm", "reject" if i == 1 else "keep",
                      "llm_no: x" if i == 1 else "llm_yes: x", 1.0)
    st.commit()
    return cfg, st


def run_select(cfg, st):
    return select(cfg, st, 1, EmbeddingIndex(st, LexicalEmbedder()), {})


def review(st, ids):
    out = llm.import_review(st, 1, json.dumps(
        [{"id": i, "relevance": 5, "claims": []} for i in ids]))
    assert not out["errors"], out["errors"]


def exported_ids(cfg, st, **kw):
    enc = EmbeddingIndex(st, LexicalEmbedder()).encode
    paths = llm.export_review(st, cfg, 1, Path(tempfile.mkdtemp()), encode=enc, **kw)
    import re
    return [int(x) for p in paths for x in re.findall(r"^\[(\d+)\] ", p.read_text("utf-8"), re.M)]


class TestKeepAll(unittest.TestCase):
    def test_keeps_every_screened_source_regardless_of_score(self):
        cfg, st = make()
        self.assertEqual(run_select(cfg, st)["selected"], 29)       # doar llm_no iese

    def test_threshold_mode_still_available(self):
        cfg, st = make()
        cfg["select"]["mode"] = "threshold"
        self.assertEqual(run_select(cfg, st)["selected"], 0)

    def test_budget_and_resume_without_repeats(self):
        cfg, st = make(budget=10)
        run_select(cfg, st)
        first = exported_ids(cfg, st)
        self.assertEqual(len(first), 10)
        review(st, first)
        second = exported_ids(cfg, st)
        self.assertEqual(len(second), 10)
        self.assertFalse(set(first) & set(second))
        review(st, second)
        third = exported_ids(cfg, st)
        self.assertEqual(len(third), 9)
        review(st, third)
        self.assertEqual(exported_ids(cfg, st), [])

    def test_unlimited_budget(self):
        cfg, st = make(budget=0)
        run_select(cfg, st)
        self.assertEqual(len(exported_ids(cfg, st)), 29)
        self.assertEqual(keepall.parse_budget("all"), 0)
        with self.assertRaises(ValueError):
            keepall.parse_budget("-3")

    def test_review_does_not_change_the_order_or_drop_sources(self):
        cfg, st = make()
        run_select(cfg, st)
        order = [r["source_id"] for r in st.q("SELECT source_id FROM selection ORDER BY rank")]
        review(st, order[:5])
        run_select(cfg, st)
        self.assertEqual(order, [r["source_id"] for r in
                                 st.q("SELECT source_id FROM selection ORDER BY rank")])

    def test_states(self):
        cfg, st = make(budget=5)
        run_select(cfg, st)
        review(st, exported_ids(cfg, st))
        self.assertEqual(keepall.state_counts(st, 1),
                         {"reviewed": 5, "pending_review": 24, "pending_screen": 0,
                          "rejected": 1, "not_fetched": 0})
        v = llm.validation_status(st, cfg, 1)
        self.assertEqual(v["state"], "partial")
        self.assertEqual(v["selected_considered"], 29)

    def test_unscreened_sources_are_retained_but_wait_for_screening(self):
        cfg, st = make()
        st.x("DELETE FROM screening WHERE source_id IN (7, 8)")
        run_select(cfg, st)
        self.assertEqual(keepall.state_counts(st, 1)["pending_screen"], 2)
        self.assertFalse({7, 8} & set(keepall.pending_ids(st, 1)))
        enc = EmbeddingIndex(st, LexicalEmbedder()).encode
        paths = llm.export_screen(st, cfg, 1, Path(tempfile.mkdtemp()), encode=enc)
        text = "".join(p.read_text("utf-8") for p in paths)
        self.assertIn("[7] ", text)
        self.assertIn("[8] ", text)
        self.assertNotIn("[9] ", text)                          # verdictele nu se repeta

    def test_balanced_order_only_reorders(self):
        cfg, st = make(order="fusion")
        run_select(cfg, st)
        fused = [r["source_id"] for r in st.q("SELECT source_id FROM selection ORDER BY rank")]
        cfg["select"]["order"] = "balanced"
        run_select(cfg, st)
        bal = [r["source_id"] for r in st.q("SELECT source_id FROM selection ORDER BY rank")]
        self.assertEqual(sorted(fused), sorted(bal))            # nimic exclus, nicio cota
        reddit = set(range(25, 31))
        self.assertGreater(len(reddit & set(bal[:10])), len(reddit & set(fused[:10])))


class FakeProvider:
    """Raspunde la review cu cate o afirmatie cu citat real si la sinteza cu o concluzie."""
    seen: list[int] = []

    def __init__(self, via, cfg, model=None, timeout=None):
        self.exe, self.model = "fake", ""
        self.usage = {"calls": 0, "input_tokens": 0, "cached_input_tokens": 0,
                      "output_tokens": 0, "seconds": 0.0}

    def complete(self, prompt):
        import re
        self.usage["calls"] += 1
        self.usage["input_tokens"] += len(prompt) // 4
        ids = [int(x) for x in re.findall(r"^\[(\d+)\] ", prompt, re.M)]
        if ids:
            FakeProvider.seen += ids
            return json.dumps([{"id": i, "relevance": 8, "claims": [
                {"kind": "evidence", "text": f"claim {i}", "quote": "creatine supplementation and cognition study number"}]}
                for i in ids])
        claim = re.findall(r"^\[C(\d+)\] \(", prompt, re.M)[0]
        return json.dumps({"conclusions": [{"text": "c", "supports": ["C" + claim]}]})


class TestRounds(unittest.TestCase):
    def test_two_rounds_review_new_sources_only_and_replace_conclusions(self):
        from unittest import mock
        from rengine import cli, llm_cli
        cfg, st = make(budget=10)
        cfg["rerank"] = {"enabled": False}
        st.x("UPDATE runs SET config=? WHERE id=1", (json.dumps(cfg),))
        run_select(cfg, st)
        st.commit()
        db, out = str(st.path), tempfile.mkdtemp()
        st.db.close()
        FakeProvider.seen = []
        argv = ["--db", db, "--out", out, "--embeddings", "lexical", "llm-run", "1", "--via", "codex"]
        with mock.patch.object(llm_cli, "CLIProvider", FakeProvider):
            for extra in (["--task", "review"], ["--task", "synthesis"],
                          ["--task", "review", "--review-budget", "all"], ["--task", "synthesis"]):
                cli.main(argv + extra)
        st = Store(db)
        self.assertEqual(len(FakeProvider.seen), 29)
        self.assertEqual(len(set(FakeProvider.seen)), 29)             # nimic evaluat de doua ori
        self.assertEqual(st.one("SELECT COUNT(*) n FROM conclusions")["n"], 1)
        self.assertEqual(keepall.state_counts(st, 1)["pending_review"], 0)
        rounds = [json.loads(r["detail"]) for r in st.q("SELECT detail FROM events WHERE "
                                                        "kind='llm_round' ORDER BY id")]
        self.assertEqual([r.get("sources_reviewed") for r in rounds], [10, None, 19, None])
        st.db.close()


if __name__ == "__main__":
    unittest.main()
