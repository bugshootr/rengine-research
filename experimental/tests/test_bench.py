"""R0 harness: loaders, prompt construction, parsing, scoring formulas, budget guard, resume,
producer isolation, dry-run default. No network, no LLM (fake judge)."""
from __future__ import annotations

import os
import tempfile as _tmp
os.environ.setdefault("RENGINE_STATE_DIR", _tmp.mkdtemp())

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rengine.bench import cli, estimate, judge as J, loaders as L, runner as R, scoring as S  # noqa
from rengine.bench.types import Criterion, ProducerTask, Task  # noqa: E402


def draco_row(i, domain="Law"):
    rub = {"id": f"r{i}", "sections": [
        {"id": "factual-accuracy", "criteria": [
            {"id": "a1", "weight": 20, "requirement": "States X"},
            {"id": "a2", "weight": -100, "requirement": "Claims Y"}]},
        {"id": "presentation-quality", "criteria": [
            {"id": "p1", "weight": 10, "requirement": "Has a summary"}]}]}
    return {"id": f"d{i}", "domain": domain, "problem": f"Question {i}?", "answer": json.dumps(rub)}


def rr_row(i, domain="Tech"):
    return {"sample_id": f"s{i}", "prompt": f"Prompt {i}", "domain": domain,
            "conceptual_breadth": "Simple", "logical_nesting": "Deep", "exploration": "Low",
            "rubrics": [{"criterion": "Mentions A", "weight": 5, "axis": "Explicit Criteria"},
                        {"criterion": "Mentions B", "weight": 3, "axis": "Implicit Criteria"},
                        {"criterion": "Invents C", "weight": -2, "axis": "Explicit Criteria"}]}


def write(path, rows):
    Path(path).write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")


class FakeJudge:
    name = "fake"

    def __init__(self, met=()):
        self.met, self.calls = set(met), 0

    def complete(self, system, user):
        self.calls += 1
        if "criteria_evaluations" in system:
            n = len([l for l in user.splitlines() if l[:1].isdigit()])
            ev = [{"criterion_idx": i, "explanation": "e",
                   "criterion_status": "MET" if i in self.met else "UNMET"} for i in range(n)]
            return json.dumps({"criteria_evaluations": ev}), {"input_tokens": 10, "output_tokens": 5}
        if "criterion_status" not in system:
            crit = user.split("**Title**: ")[1].split("\n")[0]
            ok = crit in self.met
            return json.dumps({"verdict": "Satisfied" if ok else "Not Satisfied",
                               "score": 1.0 if ok else 0.0, "confidence": 0.9,
                               "reasoning": "r"}), {"input_tokens": 10, "output_tokens": 5}
        crit = user.split("<criterion>\n")[1].split("\n</criterion>")[0]
        return ("```json\n" + json.dumps({"explanation": "e", "criterion_status":
                "MET" if crit in self.met else "UNMET"}) + "\n```"), {"input_tokens": 10,
                                                                       "output_tokens": 5}


class T(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        write(self.d / "draco.jsonl", [draco_row(i, "Law" if i % 2 else "Medicine") for i in range(6)])
        write(self.d / "rr.jsonl", [rr_row(i) for i in range(3)])
        self.draco = L.load_draco(self.d / "draco.jsonl")
        self.rr = L.load_researchrubrics(self.d / "rr.jsonl")

    # loaders
    def test_load_draco_axes_and_weights(self):
        t = self.draco[0]
        self.assertEqual([c.cid for c in t.criteria], ["a1", "a2", "p1"])
        self.assertEqual(t.criteria[1].weight, -100)
        self.assertEqual(t.criteria[0].axis, "factual-accuracy")

    def test_load_rr(self):
        t = self.rr[0]
        self.assertEqual(len(t.criteria), 3)
        self.assertEqual(t.criteria[2].axis, "Explicit Criteria")
        self.assertEqual(t.meta["logical_nesting"], "Deep")

    def test_bad_rows_rejected(self):
        write(self.d / "bad.jsonl", [{"id": "x", "problem": "q", "answer": json.dumps({"sections": []})}])
        with self.assertRaises(L.DatasetError):
            L.load_draco(self.d / "bad.jsonl")

    def test_verify_counts_warns(self):
        self.assertTrue(L.verify_counts("draco", self.draco))

    def test_select_is_deterministic_and_domain_balanced(self):
        a = [t.task_id for t in L.select(self.draco, 4, seed=1)]
        b = [t.task_id for t in L.select(self.draco, 4, seed=1)]
        self.assertEqual(a, b)
        doms = [t.domain for t in L.select(self.draco, 4, seed=1)]
        self.assertEqual(sorted(set(doms)), ["Law", "Medicine"])
        self.assertEqual(doms.count("Law"), 2)

    # producer isolation
    def test_producer_view_has_no_rubric(self):
        v = self.draco[0].producer_view()
        self.assertIsInstance(v, ProducerTask)
        self.assertFalse(hasattr(v, "criteria"))
        self.assertNotIn("States X", repr(v))

    # prompts
    def test_percriterion_prompt_matches_published_template(self):
        (cid, system, user), *_ = J.build_prompts("percriterion", self.draco[0], "REPORT")
        self.assertEqual(cid, "a1")
        self.assertIn("against a single criterion", system)
        self.assertTrue(user.startswith("<criterion_type>\npositive\n</criterion_type>"))
        self.assertIn("<query>Question 0?</query>", user)
        self.assertIn("<response>\nREPORT\n</response>", user)
        neg = J.build_prompts("percriterion", self.draco[0], "R")[1][2]
        self.assertIn("negative", neg.split("</criterion_type>")[0])

    def test_rr_prompt_has_no_query_and_uses_repo_templates(self):
        (cid, system, user), *_ = J.build_prompts("rr-repo", self.rr[0], "REPORT")
        self.assertIn("binary satisfaction scale", system)
        self.assertIn("**Title**: Mentions A", user)
        self.assertIn("**Category**: Explicit Criteria", user)
        self.assertNotIn("Prompt 0", user)

    def test_protocol_benchmark_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            J.build_prompts("rr-repo", self.draco[0], "R")
        with self.assertRaises(ValueError):
            J.build_prompts("percriterion", self.rr[0], "R")

    def test_oversize_report_rejected(self):
        with self.assertRaises(ValueError):
            J.build_prompts("percriterion", self.draco[0], "x" * 600_000)

    # parsing
    def test_parsers(self):
        self.assertTrue(J.parse_percriterion("c", '{"explanation":"a","criterion_status":"MET"}').met)
        self.assertFalse(J.parse_percriterion("c", 'x {"explanation":"a","criterion_status":"UNMET"} y').met)
        with self.assertRaises(ValueError):
            J.parse_percriterion("c", '{"explanation":"a","criterion_status":"MAYBE"}')
        self.assertTrue(J.parse_rr("c", '{"verdict":"Satisfied","score":1.0,"reasoning":"r"}').met)

    def test_oneshot_missing_index_counts_unmet(self):
        t = self.draco[0]
        v = J.parse_oneshot(t, json.dumps({"criteria_evaluations": [
            {"criterion_idx": 0, "explanation": "", "criterion_status": "MET"}]}))
        self.assertEqual([x.met for x in v], [True, False, False])
        self.assertTrue(v[1].error)

    # scoring
    def grade(self, task, met, protocol="percriterion"):
        return J.GradeResult(task.task_id, protocol, 0,
                             [J.Verdict(c.cid, c.cid in met, 1.0 if c.cid in met else 0.0)
                              for c in task.criteria])

    def test_draco_formula(self):
        t = self.draco[0]                       # positives 20+10=30, negative -100
        self.assertAlmostEqual(S.draco_score(t, self.grade(t, {"a1", "p1"}))["normalized"], 100.0)
        s = S.draco_score(t, self.grade(t, {"a1", "a2", "p1"}))   # 30-100 clipped to 0
        self.assertEqual(s["normalized"], 0.0)
        s = S.draco_score(t, self.grade(t, {"a1"}))
        self.assertAlmostEqual(s["normalized"], 100 * 20 / 30)
        self.assertAlmostEqual(s["pass_rate"], 100 * 2 / 3)    # a1 met, a2 unmet(good), p1 missed
        self.assertAlmostEqual(s["axis"]["presentation-quality"], 0.0)
        self.assertAlmostEqual(s["axis"]["factual-accuracy"], 100.0)

    def test_rr_formula_unclipped_like_release(self):
        t = self.rr[0]                          # positives 5+3 = 8
        g = self.grade(t, {t.criteria[0].cid}, "rr-repo")
        self.assertAlmostEqual(S.rr_compliance(t, g)["compliance"], 5 / 8)
        g = self.grade(t, {t.criteria[2].cid}, "rr-repo")
        self.assertAlmostEqual(S.rr_compliance(t, g)["compliance"], -2 / 8)

    # grading loop
    def test_grade_resume_and_budget(self):
        t, cache = self.draco[0], self.d / "cache"
        fj = FakeJudge({"States X"})
        b = J.CallBudget(100, 10**9)
        g = J.grade_task(t, "REPORT", "percriterion", fj, 0, b, cache)
        self.assertEqual(fj.calls, 3)
        self.assertEqual([v.met for v in g.verdicts], [True, False, False])
        fj2 = FakeJudge()
        g2 = J.grade_task(t, "REPORT", "percriterion", fj2, 0, J.CallBudget(100, 10**9), cache)
        self.assertEqual(fj2.calls, 0)                       # fully served from cache
        self.assertEqual(g2.usage["cached"], 3)
        with self.assertRaises(J.BudgetExceeded):
            J.grade_task(t, "REPORT", "percriterion", FakeJudge(), 1, J.CallBudget(2, 10**9), cache)

    def test_grade_rr_and_oneshot(self):
        g = J.grade_task(self.rr[0], "REPORT", "rr-repo", FakeJudge({"Mentions A"}), 0,
                         J.CallBudget(10, 10**9), self.d / "c2")
        self.assertAlmostEqual(S.rr_compliance(self.rr[0], g)["compliance"], 5 / 8)
        g = J.grade_task(self.draco[0], "REPORT", "oneshot", FakeJudge({0, 2}), 0,
                         J.CallBudget(10, 10**9), self.d / "c3")
        self.assertEqual([v.met for v in g.verdicts], [True, False, True])

    def test_unparseable_output_marked_error(self):
        class Bad:
            name = "bad"
            def complete(self, s, u):
                return "not json", {}
        g = J.grade_task(self.draco[0], "R", "percriterion", Bad(), 0, J.CallBudget(50, 10**9), self.d / "c4")
        self.assertTrue(all(v.error for v in g.verdicts))

    def test_summarize_repeats(self):
        t = self.draco[0]
        gs = [self.grade(t, {"a1", "p1"}), self.grade(t, {"a1"})]
        gs[1].repeat = 1
        s = S.summarize([t], gs)
        self.assertAlmostEqual(s["overall"], (100 + 100 * 20 / 30) / 2)
        self.assertEqual(len(s["overall_by_repeat"]), 2)
        self.assertIsNotNone(s["overall_sd_over_repeats"])

    # runner
    def test_runner_command_producer_sees_prompt_only_and_resumes(self):
        out = self.d / "out"
        cmd = f'{sys.executable} -c "import sys;p=open(sys.argv[1]).read();open(sys.argv[2],\'w\').write(\'# R \'+p)" {{prompt_file}} {{out_file}}'
        recs = R.run_tasks(self.draco[:2], R.CommandProducer("echo", cmd), out, "A", 30, log=lambda *_: None)
        self.assertEqual([r.status for r in recs], ["ok", "ok"])
        body = R.report_path(out, "draco", "d0", "A").read_text()
        self.assertEqual(body, "# R Question 0?")
        self.assertNotIn("States X", body)
        again = R.run_tasks(self.draco[:2], R.CommandProducer("echo", cmd), out, "A", 30, log=lambda *_: None)
        self.assertEqual(again, [])
        self.assertEqual(len((out / "manifest.jsonl").read_text().splitlines()), 2)

    def test_no_kill_lets_the_command_finish_and_records_overrun(self):
        out = Path(tempfile.mkdtemp())
        cmd = f'{sys.executable} -c "import time,sys; time.sleep(2); open(sys.argv[1],\'w\').write(\'# r\')" {{out_file}}'
        r = R.run_tasks(self.draco[:1], R.CommandProducer("slow", cmd, kill=False), out, "A", 1, log=lambda *_: None)
        self.assertEqual(r[0].status, "ok")
        self.assertGreaterEqual(r[0].overrun_s, 0.9)

    def test_runner_records_failure_and_timeout(self):
        out = self.d / "out2"
        r = R.run_tasks(self.draco[:1], R.CommandProducer("bad", "exit 3"), out, "A", 5, log=lambda *_: None)
        self.assertEqual(r[0].status, "error")
        r = R.run_tasks(self.draco[1:2], R.CallableProducer("slow", lambda t, d: (_ for _ in ()).throw(TimeoutError("x"))),
                        out, "A", 5, log=lambda *_: None)
        self.assertEqual(r[0].status, "timeout")

    # cli safety
    def test_grade_is_dry_run_without_confirm(self):
        out = self.d / "o3"
        R.report_path(out, "draco", "d0", "A").parent.mkdir(parents=True)
        R.report_path(out, "draco", "d0", "A").write_text("report")
        buf = io.StringIO()
        with redirect_stdout(buf):
            cli.main(["grade", "--benchmark", "draco", "--data", str(self.d / "draco.jsonl"),
                      "--ids", "d0", "--out", str(out), "--arm", "A", "--protocol", "percriterion",
                      "--repeats", "5", "--max-calls", "10", "--max-est-tokens", "1000"])
        self.assertIn("DRY RUN", buf.getvalue())
        self.assertIn("15 judge calls", buf.getvalue())
        self.assertFalse((out / "grades").exists())

    # estimate
    def test_estimate_monotone_and_modes(self):
        a = estimate.Assumptions()
        r6, r12 = estimate.table(6, a), estimate.table(12, a)
        for x, y in zip(r6, r12):
            self.assertGreater(y["total"], x["total"])
        tot = {r["mode"]: r["total"] for r in r6}
        self.assertGreater(tot["faithful"], tot["lite"])
        self.assertGreater(tot["lite"], tot["oneshot3"])


if __name__ == "__main__":
    unittest.main()
