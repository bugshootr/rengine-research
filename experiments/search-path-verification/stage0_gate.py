"""Stage 0 go/no-go for SPV on existing arm A (R0) runs. Offline, stdlib only.

Each run directory holds premises.jsonl and actions.jsonl (annotated by the evaluator after the verdict
freeze, final_status filled). Gate (proposed, provisional): at least MIN_RUNS annotated runs, and in at least
GATE_RUNS of them avoidable wrong-path actions are >= GATE_FRACTION of that run's total actions.
Usage: python stage0_gate.py --call-cap N RUN_DIR [RUN_DIR ...]
"""
import argparse
import json
from pathlib import Path

import spv

MIN_RUNS, GATE_RUNS, GATE_FRACTION = 4, 2, 0.10


def run_metrics(run_dir: Path, cap: int, cfg=spv.Config()):
    premises = spv.validate_premises(spv.load_jsonl(run_dir / "premises.jsonl"))
    actions = spv.validate_actions(spv.load_jsonl(run_dir / "actions.jsonl"), premises)
    events = spv.evaluate_triggers(premises, actions, [], cfg, cap)
    m = spv.path_metrics(premises, actions, [], events)
    m["run"] = run_dir.name
    m["total_actions"] = len(actions)
    m["avoidable_fraction"] = m["wrong_path_actions_avoidable"] / len(actions) if actions else 0.0
    return m


def gate(metrics: list) -> dict:
    hits = [m["run"] for m in metrics if m["avoidable_fraction"] >= GATE_FRACTION]
    if len(metrics) < MIN_RUNS:
        decision = "not_enough_runs"
    else:
        decision = "go_stage1" if len(hits) >= GATE_RUNS else "shelve"
    return {"decision": decision, "runs": len(metrics), "runs_over_threshold": hits,
            "per_run": [{k: m[k] for k in ("run", "total_actions", "wrong_path_actions_total",
                                           "wrong_path_actions_avoidable", "avoidable_fraction", "missed",
                                           "false_triggers")} for m in metrics],
            "scope": "Replay of annotated arm A journals; hindsight consequence gate; not an outcome measure."}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--call-cap", type=int, required=True)
    ap.add_argument("runs", nargs="+", type=Path)
    a = ap.parse_args()
    print(json.dumps(gate([run_metrics(r, a.call_cap) for r in a.runs]), indent=2))
