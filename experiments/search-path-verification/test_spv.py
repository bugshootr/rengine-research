"""Synthetic tests for spv.py and spv_paired.py. No retrieval, no model. Run from this directory:
    python -m unittest -v
Fixtures are invented and carry no experimental meaning."""
import unittest

import spv
import spv_paired
from spv import Config, SpvError

CFG = Config()
CAP = 40  # check budget = min(3, floor(0.1*40)=4) = 3


def prem(pid="P1", rivals=("rival",), consequential=True, created=1, final=None, kind="identity"):
    return {"id": pid, "kind": kind, "statement": f"statement {pid}", "rivals": list(rivals),
            "consequential": consequential, "created_seq": created, "final_status": final}


def act(seq, deps=("P1",), q=False, obs=None, status="complete", err=None, pend=None, check=False, op="read"):
    row = {"seq": seq, "operation": op, "status": status, "error_class": err, "depends_on": list(deps),
           "qualifying_new": q, "observation": obs, "is_check": check}
    if pend is not None:
        row["pending_dependents"] = pend
    return row


def run(premise_rows, action_rows, check_rows=(), cap=CAP, cfg=CFG):
    premises = spv.validate_premises(premise_rows)
    actions = spv.validate_actions(action_rows, premises)
    checks = spv.validate_checks(list(check_rows), premises, actions, cfg, cap)
    return premises, actions, checks, spv.evaluate_triggers(premises, actions, checks, cfg, cap)


def fired(events):
    return [(e.after_seq, e.signal) for e in events if e.suppressed is None]


class TriggerTests(unittest.TestCase):
    def test_contradiction_fires(self):
        _, _, _, ev = run([prem()], [act(1, q=True), act(2, obs={"premise_id": "P1", "relation": "contradicts"}), act(3), act(4)])
        self.assertEqual(fired(ev), [(2, "S1_contradiction")])

    def test_scope_mismatch_and_narrows_are_s2(self):
        _, _, _, ev = run([prem()], [act(1, obs={"premise_id": "P1", "relation": "scope_mismatch"}), act(2), act(3)])
        self.assertEqual(fired(ev), [(1, "S2_scope")])

    def test_failures_are_neutral(self):
        rows = [act(i, status="failed", err="timeout") for i in range(1, 8)]
        _, _, _, ev = run([prem()], rows)
        self.assertEqual(ev, [])

    def test_failures_do_not_reset_or_advance_stagnation(self):
        rows = [act(1), act(2), act(3, status="failed", err="access_denied"), act(4), act(5)]
        _, _, _, ev = run([prem()], rows)
        self.assertEqual(fired(ev), [(4, "S3_stagnation")])  # third non-qualifying complete action is seq 4

    def test_stagnation_needs_rival(self):
        rows = [act(i) for i in range(1, 7)]
        _, _, _, ev = run([prem(rivals=())], rows)
        self.assertEqual(ev, [])
        _, _, _, ev = run([prem()], rows)
        self.assertEqual(fired(ev)[0], (3, "S3_stagnation"))

    def test_qualifying_observation_resets_stagnation(self):
        rows = [act(1), act(2), act(3, q=True), act(4), act(5), act(6, q=True), act(7)]
        _, _, _, ev = run([prem()], rows)
        self.assertEqual(ev, [])

    def test_low_consequence_suppressed_and_hindsight_flag(self):
        rows = [act(1), act(2), act(3, pend={"P1": 1})]
        _, _, _, ev = run([prem(consequential=False)], rows)
        self.assertEqual([(e.signal, e.suppressed, e.hindsight) for e in ev], [("S3_stagnation", "low_consequence", False)])
        rows = [act(1), act(2), act(3)]  # no declared pending, none later: hindsight count 0
        _, _, _, ev = run([prem(consequential=False)], rows)
        self.assertEqual([(e.suppressed, e.hindsight) for e in ev], [("low_consequence", True)])

    def test_budget_cap(self):
        premises = [prem(f"P{i}", created=1) for i in range(1, 5)]
        rows = [act(i, deps=(f"P{i}",), obs={"premise_id": f"P{i}", "relation": "contradicts"}) for i in range(1, 5)]
        rows += [act(5, deps=("P1",))]
        _, _, _, ev = run(premises, rows, cap=20)  # budget floor(0.1*20)=2
        self.assertEqual(len(fired(ev)), 2)
        self.assertEqual([e.suppressed for e in ev], [None, None, "budget", "budget"])

    def test_cooldown_blocks_repeat_stagnation(self):
        rows = [act(i) for i in range(1, 10)]
        _, _, _, ev = run([prem()], rows)
        self.assertEqual([(e.after_seq, e.suppressed) for e in ev], [(3, None), (6, "cooldown"), (9, None)])

    def test_confirmed_check_resolves_but_new_contradiction_reopens(self):
        check = {"premise_id": "P1", "seq": 4, "prediction_seq": 3, "prediction_if_true": "x", "prediction_if_false": "y",
                 "outcome": "confirmed", "stale_action_seqs": []}
        rows = [act(1), act(2), act(3), act(4, check=True)] + [act(i) for i in range(5, 9)]
        rows.append(act(9, obs={"premise_id": "P1", "relation": "contradicts"}))
        _, _, _, ev = run([prem()], rows, [check])
        self.assertEqual([(e.after_seq, e.signal, e.suppressed) for e in ev],
                         [(3, "S3_stagnation", None), (7, "S3_stagnation", "resolved"), (9, "S1_contradiction", None)])

    def test_check_action_itself_never_triggers(self):
        check = {"premise_id": "P1", "seq": 1, "prediction_seq": 0, "prediction_if_true": "x", "prediction_if_false": "y",
                 "outcome": "refuted", "stale_action_seqs": [2]}
        rows = [act(1, check=True, obs={"premise_id": "P1", "relation": "contradicts"}), act(2)]
        _, _, _, ev = run([prem()], rows, [check])
        self.assertEqual(ev, [])


class ValidationTests(unittest.TestCase):
    def test_unknown_keys_rejected(self):
        with self.assertRaises(SpvError):
            spv.validate_premises([dict(prem(), extra=1)])
        with self.assertRaises(SpvError):
            spv.validate_actions([dict(act(1), extra=1)], spv.validate_premises([prem()]))

    def test_failed_action_needs_error_class_and_no_observation(self):
        premises = spv.validate_premises([prem()])
        with self.assertRaises(SpvError):
            spv.validate_actions([act(1, status="failed")], premises)
        with self.assertRaises(SpvError):
            spv.validate_actions([act(1, status="failed", err="timeout", obs={"premise_id": "P1", "relation": "supports"})], premises)

    def test_sequence_must_be_consecutive(self):
        with self.assertRaises(SpvError):
            spv.validate_actions([act(2)], spv.validate_premises([prem()]))

    def test_prediction_must_precede_check(self):
        bad = {"premise_id": "P1", "seq": 2, "prediction_seq": 2, "prediction_if_true": "x", "prediction_if_false": "y",
               "outcome": "confirmed", "stale_action_seqs": []}
        with self.assertRaises(SpvError):
            run([prem()], [act(1), act(2, check=True)], [bad])

    def test_missing_prediction_text_rejected(self):
        bad = {"premise_id": "P1", "seq": 2, "prediction_seq": 1, "prediction_if_true": " ", "prediction_if_false": "y",
               "outcome": "confirmed", "stale_action_seqs": []}
        with self.assertRaises(SpvError):
            run([prem()], [act(1), act(2, check=True)], [bad])

    def test_check_budget_enforced(self):
        checks = [{"premise_id": "P1", "seq": s, "prediction_seq": s - 1, "prediction_if_true": "x", "prediction_if_false": "y",
                   "outcome": "inconclusive", "stale_action_seqs": []} for s in (2, 4)]
        rows = [act(1), act(2, check=True), act(3), act(4, check=True)]
        with self.assertRaises(SpvError):
            run([prem()], rows, checks, cap=15)  # floor(0.1*15)=1
        run([prem()], rows, checks, cap=20)

    def test_is_check_flag_must_match_records(self):
        with self.assertRaises(SpvError):
            run([prem()], [act(1), act(2, check=True)], [])

    def test_refuted_check_stale_must_follow_check(self):
        bad = {"premise_id": "P1", "seq": 2, "prediction_seq": 1, "prediction_if_true": "x", "prediction_if_false": "y",
               "outcome": "refuted", "stale_action_seqs": [1]}
        with self.assertRaises(SpvError):
            run([prem()], [act(1), act(2, check=True)], [bad])


class ComplianceTests(unittest.TestCase):
    def _check(self, seq, outcome="inconclusive"):
        return {"premise_id": "P1", "seq": seq, "prediction_seq": seq - 1, "prediction_if_true": "x",
                "prediction_if_false": "y", "outcome": outcome, "stale_action_seqs": []}

    def test_obligation_met_within_window(self):
        rows = [act(1), act(2), act(3), act(4, check=True)]
        pr, ac, ch, ev = run([prem()], rows, [self._check(4)])
        self.assertTrue(spv.compliance(ev, ch)["compliant"])

    def test_obligation_unmet_and_unprompted_check(self):
        rows = [act(1), act(2), act(3), act(4), act(5), act(6, check=True)]
        pr, ac, ch, ev = run([prem()], rows, [self._check(6)])
        c = spv.compliance(ev, ch)
        self.assertFalse(c["compliant"])
        self.assertEqual(len(c["obligations_unmet"]), 1)
        self.assertEqual(c["unprompted_checks"], [6])


class MetricsTests(unittest.TestCase):
    def test_wrong_path_missed_false_trigger_precision(self):
        premises = [prem("P1", final="refuted"), prem("P2", final="held", rivals=("r",)), prem("P3", final="narrowed", rivals=())]
        rows = [act(1, deps=("P1",)), act(2, deps=("P1",)), act(3, deps=("P1",)), act(4, deps=("P1",)), act(5, deps=("P1",)),
                act(6, deps=("P2",), obs={"premise_id": "P2", "relation": "contradicts"}),
                act(7, deps=("P3",)), act(8, deps=("P3",)), act(9, deps=("P3",)), act(10, deps=("P3",))]
        pr, ac, ch, ev = run(premises, rows)
        m = spv.path_metrics(pr, ac, ch, ev)
        self.assertEqual(m["wrong_path_actions_total"], 9)       # 5 on P1, 4 on P3
        self.assertEqual(m["wrong_path_actions_avoidable"], 2)   # P1 fired after seq 3 -> seq 4,5
        self.assertEqual(m["missed"], ["P3"])                    # no rival recorded, never fired
        self.assertEqual(m["false_triggers"], ["P2"])
        self.assertAlmostEqual(m["trigger_precision"], 0.5)

    def test_overhead_never_raises_cap(self):
        o = spv.estimate_overhead(CFG, 100)
        self.assertEqual(o["extra_calls"], 0)
        self.assertEqual(o["max_checks"], 3)
        self.assertEqual(o["trigger_evaluation_tokens"], 0)
        self.assertLess(o["net_extra_tokens_upper"], o["gross_tokens_upper"])
        self.assertEqual(spv.estimate_overhead(CFG, 10)["max_checks"], 1)


def topic(i, a, b, stratum="premise_sensitive", ac=0, bc=0, acite=90, bcite=90, aw=30, bw=31, valid=True):
    return {"task_id": f"T{i}", "stratum": stratum, "valid": valid, "a_pct": a, "b_pct": b, "a_critical": ac,
            "b_critical": bc, "a_cite_pct": acite, "b_cite_pct": bcite, "a_wall_min": aw, "b_wall_min": bw}


def packet(topics):
    return {"schema": 1, "labels_revealed_after_freeze": True, "topics": topics}


class PairedTests(unittest.TestCase):
    def test_signflip_exact(self):
        self.assertAlmostEqual(spv_paired.exact_signflip_p([1, 2, 3]), 1 / 8)
        self.assertAlmostEqual(spv_paired.exact_signflip_p([1, -1]), 3 / 4)

    def test_mde_matches_hand_value(self):
        self.assertAlmostEqual(spv_paired.minimum_detectable_effect(12, 8.0), (1.796 + 0.8416) * 8 / 12 ** 0.5, places=6)

    def test_diagnostic_only_below_min_pairs(self):
        out = spv_paired.evaluate(packet([topic(i, 50, 60) for i in range(6)]))
        self.assertEqual(out["decision"], "diagnostic_only")

    def test_candidate_when_everything_clears(self):
        ts = [topic(i, 50, 50 + 6 + (i % 3)) for i in range(12)]
        out = spv_paired.evaluate(packet(ts))
        self.assertEqual(out["decision"], "confirmation_candidate")
        self.assertLess(out["signflip_p_one_sided"], 0.05)

    def test_critical_error_increase_blocks(self):
        ts = [topic(i, 50, 60) for i in range(12)]
        ts[0] = topic(0, 50, 60, ac=0, bc=1)
        self.assertEqual(spv_paired.evaluate(packet(ts))["decision"], "no_adoption")

    def test_small_effect_is_no_adoption(self):
        ts = [topic(i, 50, 52) for i in range(12)]
        self.assertEqual(spv_paired.evaluate(packet(ts))["decision"], "no_adoption")

    def test_noisy_effect_is_inconclusive(self):
        deltas = [30, -10, 25, -12, 20, -8, 18, 0, 22, -5, 15, 0]
        ts = [topic(i, 50, 50 + d) for i, d in enumerate(deltas)]
        out = spv_paired.evaluate(packet(ts))
        self.assertGreaterEqual(out["mean_delta_pp"], 5.0)
        self.assertEqual(out["decision"], "inconclusive")

    def test_neutral_stratum_harm_blocks(self):
        ts = [topic(i, 50, 62) for i in range(8)] + [topic(100 + i, 50, 44, stratum="premise_neutral") for i in range(4)]
        out = spv_paired.evaluate(packet(ts))
        self.assertFalse(out["guardrails"]["neutral_stratum_ok"])
        self.assertEqual(out["decision"], "no_adoption")

    def test_wall_clock_guardrail(self):
        ts = [topic(i, 50, 62, aw=30, bw=40) for i in range(12)]
        self.assertFalse(spv_paired.evaluate(packet(ts))["guardrails"]["median_wall_ratio_ok"])

    def test_invalid_pairs_listed_not_dropped(self):
        ts = [topic(i, 50, 62) for i in range(12)] + [topic(99, 50, 20, valid=False)]
        out = spv_paired.evaluate(packet(ts))
        self.assertEqual(out["excluded_pairs"], ["T99"])
        self.assertEqual(out["valid_pairs"], 12)

    def test_unattested_freeze_rejected(self):
        p = packet([topic(0, 50, 60)])
        p["labels_revealed_after_freeze"] = False
        with self.assertRaises(spv_paired.PairedError):
            spv_paired.evaluate(p)


if __name__ == "__main__":
    unittest.main()


class Stage0Tests(unittest.TestCase):
    def _metrics(self, avoidable, total=20):
        return {"run": "r", "avoidable_fraction": avoidable / total}

    def test_gate_decisions(self):
        import stage0_gate as g
        mk = lambda fr: [{"run": f"r{i}", "avoidable_fraction": f, "total_actions": 20, "wrong_path_actions_total": 0,
                          "wrong_path_actions_avoidable": 0, "missed": [], "false_triggers": []} for i, f in enumerate(fr)]
        self.assertEqual(g.gate(mk([.2, .2, 0]))["decision"], "not_enough_runs")
        self.assertEqual(g.gate(mk([.2, .1, 0, 0]))["decision"], "go_stage1")
        self.assertEqual(g.gate(mk([.2, .05, 0, 0]))["decision"], "shelve")

    def test_run_metrics_from_files(self):
        import json, tempfile, pathlib, stage0_gate as g
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "premises.jsonl").write_text(json.dumps(prem(final="refuted")) + "\n")
        (d / "actions.jsonl").write_text("\n".join(json.dumps(act(i)) for i in range(1, 11)) + "\n")
        m = g.run_metrics(d, 40)
        self.assertEqual(m["total_actions"], 10)
        self.assertEqual(m["wrong_path_actions_avoidable"], 7)  # first S3 fires after seq 3
