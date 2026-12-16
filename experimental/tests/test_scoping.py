"""T1 scoping pass: prompt arms, parser, validator rules, length-matched control, fallback to
arm A, engine wiring with fakes. No network, no LLM."""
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
sys.path.insert(0, str(ROOT / "tests"))

from rengine.director import scoping as S  # noqa: E402
from rengine.director.directors import Response  # noqa: E402
from rengine.store import Store  # noqa: E402
from rengine.util import est_tokens  # noqa: E402

TOPIC = "Home solar batteries"
OBJ = "Is a home solar battery worth it, and how fast does it degrade?"


def req(n, kind="comparison"):
    return {"requirement": f"requirement number {n} about batteries", "kind": kind,
            "why_expected": "a reader expects it"}


def sub(label, crit=("two primary sources",)):
    return {"label": label, "description": f"{label} desc", "completion_criteria": list(crit)}


GOOD_B = {"implicit_requirements": [req(1), req(2, "time_frame"), req(3, "counter_position")],
          "subdirections": [sub("Degradation"), sub("Payback", ("a figure with date", "one critic"))]}
GOOD_A = {"subdirections": [{"label": "Degradation", "description": "d"},
                            {"label": "Payback", "description": "p"}]}


class TestPrompts(unittest.TestCase):
    def test_prompt_uses_only_topic_and_objective(self):
        for arm in S.ARMS:
            p = S.build_prompt(TOPIC, OBJ, arm)
            self.assertIn(TOPIC, p)
            self.assertIn(OBJ, p)
        self.assertNotIn("implicit", S.build_prompt(TOPIC, OBJ, "A").lower())
        self.assertIn("implicit", S.build_prompt(TOPIC, OBJ, "B").lower())
        self.assertNotIn("<one of KINDS>", S.build_prompt(TOPIC, OBJ, "B"))

    def test_unknown_arm(self):
        with self.assertRaises(S.ScopingError):
            S.build_prompt(TOPIC, OBJ, "Z")

    def test_arm_c_has_no_requirement_language(self):
        p = S.build_prompt(TOPIC, OBJ, "C", S.pad_for_arm_b(TOPIC, OBJ))
        for w in ("implicit", "counter-position", "completion", "expert reader"):
            self.assertNotIn(w, p.lower())


class TestLengthMatching(unittest.TestCase):
    def test_static_pad_matches_prompt_b_within_3pct(self):
        b = est_tokens(S.build_prompt(TOPIC, OBJ, "B"))
        c = est_tokens(S.build_prompt(TOPIC, OBJ, "C", S.pad_for_arm_b(TOPIC, OBJ)))
        self.assertLessEqual(abs(b - c), 0.03 * b)
        self.assertLessEqual(c, b)

    def test_make_pad_never_exceeds_and_is_deterministic(self):
        for n in (0, 5, 40, 200, 900):
            p = S.make_pad(n)
            self.assertLessEqual(est_tokens(p), n)
            self.assertEqual(p, S.make_pad(n))
        self.assertGreater(est_tokens(S.make_pad(900)), 880)

    def test_yoked_pad_matches_block(self):
        sc = S.parse_scoping(json.dumps(GOOD_B), "B")
        block = S.render_block(sc)
        pad = S.yoked_pad(block)
        self.assertLessEqual(abs(est_tokens(pad) - est_tokens(block)), 0.05 * est_tokens(block))
        self.assertNotIn("batter", pad.lower())


class TestParse(unittest.TestCase):
    def test_good_b(self):
        sc = S.parse_scoping("```json\n" + json.dumps(GOOD_B) + "\n```", "B")
        self.assertEqual(len(sc.implicit), 3)
        self.assertEqual(len(sc.subdirections), 2)
        self.assertEqual(sc.subdirections[1]["completion_criteria"],
                         ["a figure with date", "one critic"])

    def test_structure_errors_reject_everything(self):
        for bad in ('{"extra": 1}', '{"subdirections": [{"description": "x"}]}',
                    '{"implicit_requirements": [{"kind": "comparison"}]}',
                    '{"subdirections": "x"}', '[]', 'no json',
                    '{"subdirections": [{"label": "a", "completion_criteria": [1]}]}',
                    '{"implicit_requirements": [{"requirement": "r", "grade": 1}]}'):
            with self.assertRaises(S.ScopingError, msg=bad):
                S.parse_scoping(bad, "B")

    def test_arms_a_and_c_reject_arm_b_fields(self):
        for arm in ("A", "C"):
            with self.assertRaises(S.ScopingError):
                S.parse_scoping(json.dumps(GOOD_B), arm)
            S.parse_scoping(json.dumps(GOOD_A), arm)

    def test_item_drops(self):
        d = {"implicit_requirements": [req(1), req(1), {"requirement": "", "kind": "x"},
                                       {"requirement": "weird", "kind": "astrology"},
                                       {"requirement": "x" * 400}] + [req(i + 10) for i in range(12)],
             "subdirections": [sub("A"), sub("a"), sub("B", ["c1", "c1", "c2", "c3", "c4", "c5"])]}
        sc = S.parse_scoping(json.dumps(d), "B")
        codes = [x["code"] for x in sc.drops]
        for c in ("duplicate", "empty", "unknown_kind", "too_long", "over_cap",
                  "criteria_over_cap"):
            self.assertIn(c, codes)
        self.assertEqual(len(sc.implicit), S.MAX_IMPLICIT)
        self.assertEqual([s["label"] for s in sc.subdirections], ["A", "B"])
        self.assertEqual(sc.subdirections[1]["completion_criteria"], ["c1", "c2", "c3", "c4"])


class TestRender(unittest.TestCase):
    def test_block_and_brief(self):
        sc = S.parse_scoping(json.dumps(GOOD_B), "B")
        b = S.render_block(sc)
        self.assertTrue(b.startswith("Implicit requirements"))
        self.assertIn("[time_frame]", b)
        brief = S.worker_brief(sc.subdirections[1])
        self.assertIn("Done when:", brief)
        self.assertIn("- one critic", brief)
        self.assertNotIn("Done when", S.worker_brief({"label": "x", "description": "y"}))


class TestRun(unittest.TestCase):
    def test_arm_b_ok(self):
        r = S.run_scoping(S.static_llm(GOOD_B), TOPIC, OBJ, "B")
        self.assertEqual(r.status, "ok")
        self.assertTrue(r.objective.startswith(OBJ))
        self.assertIn("Implicit requirements", r.objective)
        self.assertEqual(r.subtopics, ["Degradation", "Payback"])
        self.assertIn("Done when", r.briefs["Payback"])
        self.assertEqual(r.block_tokens, est_tokens(r.block))
        self.assertEqual(r.record()["n_criteria"], 3)

    def test_arm_a_leaves_objective_untouched(self):
        r = S.run_scoping(S.static_llm(GOOD_A), TOPIC, OBJ, "A")
        self.assertEqual(r.status, "ok")
        self.assertEqual(r.objective, OBJ)
        self.assertEqual(r.block, "")
        self.assertNotIn("Done when", r.briefs["Payback"])

    def test_arm_c_yoked_to_b(self):
        b = S.run_scoping(S.static_llm(GOOD_B), TOPIC, OBJ, "B")
        c = S.run_scoping(S.static_llm(GOOD_A), TOPIC, OBJ, "C", yoke_block=b.block)
        self.assertEqual(c.status, "ok")
        self.assertLessEqual(abs(c.block_tokens - b.block_tokens), 0.05 * b.block_tokens)
        self.assertNotIn("Implicit requirements", c.objective)
        self.assertNotIn("Done when", c.briefs["Payback"])

    def test_failures_fall_back_to_a(self):
        def boom(prompt):
            raise RuntimeError("down")
        cases = [boom, S.static_llm("not json"),
                 S.static_llm({"implicit_requirements": [req(1)], "subdirections": [sub("x")]}),
                 S.static_llm({"implicit_requirements": [req(1), req(2), req(3)]}),
                 S.static_llm({"rubric": ["x"]})]
        for llm in cases:
            r = S.run_scoping(llm, TOPIC, OBJ, "B")
            self.assertEqual(r.status, "fallback_a")
            self.assertEqual(r.objective, OBJ)
            self.assertEqual(r.subtopics, [])
            self.assertTrue(r.error)

    def test_usage_is_passed_through(self):
        u = {"calls": 1, "input_tokens": 500, "output_tokens": 200}
        r = S.run_scoping(lambda p: Response(json.dumps(GOOD_B), usage=u), TOPIC, OBJ, "B")
        self.assertEqual(r.usage["input_tokens"], 500)

    def test_prompt_sha_differs_by_arm_and_is_stable(self):
        a = S.run_scoping(S.static_llm(GOOD_A), TOPIC, OBJ, "A").prompt_sha
        b = S.run_scoping(S.static_llm(GOOD_B), TOPIC, OBJ, "B").prompt_sha
        self.assertNotEqual(a, b)
        self.assertEqual(a, S.run_scoping(S.static_llm(GOOD_A), TOPIC, OBJ, "A").prompt_sha)

    def test_record_to_store(self):
        st = Store(Path(tempfile.mkdtemp()) / "r.db")
        rid = st.create_run(st.project("t"), TOPIC, OBJ, "{}")
        S.record_to_store(st, rid, S.run_scoping(S.static_llm(GOOD_B), TOPIC, OBJ, "B"))
        row = st.one("SELECT detail FROM events WHERE run_id=? AND kind='scoping_pass'", (rid,))
        self.assertEqual(json.loads(row["detail"])["arm"], "B")
        self.assertNotIn("requirement number", row["detail"])


class TestEngineWiring(unittest.TestCase):
    def test_result_feeds_engine_start(self):
        import test_e2e as E2E
        from fakes import build_corpus
        cfg = E2E.make_cfg(**{"budget.max_queries": 20, "budget.max_iterations": 1,
                              "targets.raw_results": 30})
        store = Store(Path(tempfile.mkdtemp()) / "w.db")
        eng, _ = E2E.make_engine(store, cfg, build_corpus())
        r = S.run_scoping(S.static_llm(GOOD_B), E2E.TOPIC, E2E.OBJECTIVE, "B")
        rid = eng.start(E2E.TOPIC, r.objective, project="t", subtopics=r.subtopics)
        S.record_to_store(store, rid, r)
        run = store.run(rid)
        self.assertIn("Implicit requirements", run["objective"])
        labels = [x["label"] for x in store.subdirections(rid)]
        self.assertIn("Degradation", labels)
        self.assertIn("Payback", labels)


class _FakeProvider:
    def __init__(self, text):
        self.text = text
        self.usage = {"calls": 0, "input_tokens": 0, "cached_input_tokens": 0,
                      "output_tokens": 0, "seconds": 0.0}

    def complete(self, prompt):
        self.usage["calls"] += 1
        self.usage["input_tokens"] += 100
        self.usage["output_tokens"] += 50
        return self.text


class TestAdapter(unittest.TestCase):
    def test_usage_is_per_call_delta_and_cap_falls_back(self):
        from rengine.director import scoping_llm as L
        prov = _FakeProvider(json.dumps(GOOD_B))
        llm = L.cli_llm(prov, max_calls=2)
        r1 = S.run_scoping(llm, TOPIC, OBJ, "B")
        r2 = S.run_scoping(llm, TOPIC, OBJ, "B")
        self.assertEqual(r2.usage["input_tokens"], 100)
        self.assertEqual(r1.status, "ok")
        r3 = S.run_scoping(llm, TOPIC, OBJ, "B")
        self.assertEqual(r3.status, "fallback_a")
        self.assertIn("cap", r3.error)
        self.assertEqual(prov.usage["calls"], 2)

    def test_estimate_makes_no_call_and_scales(self):
        from rengine.director import scoping_llm as L
        e = L.estimate_pilot(TOPIC, OBJ)
        self.assertEqual(e["runs"], 60)
        self.assertEqual(e["grading_calls"], 120)
        self.assertNotIn("total", e)
        e2 = L.estimate_pilot(TOPIC, OBJ, producer_tokens=100000)
        self.assertEqual(e2["total"], e2["excluding_producers"] + 60 * 100000)
        pt = L.estimate_scoping(TOPIC, OBJ)
        self.assertLessEqual(abs(pt["input"]["B"] - pt["input"]["C"]), 0.03 * pt["input"]["B"])


if __name__ == "__main__":
    unittest.main()
