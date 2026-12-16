"""Selective search-path verification (SPV): offline ledger validation, trigger replay, path metrics, cost bound.

Standard library only. No retrieval, no model calls, no network. Nothing here runs an investigation.
It operates on journals that a person or a future frozen run has already produced (see
research/hybrid-architecture/22-SEARCH-PATH-VERIFICATION.md for the design and preregistration).

Inputs are JSONL files, one object per line. Unknown keys are rejected so a typo cannot silently
disable a rule.

premises.jsonl   {"id","kind","statement","rivals":[str],"consequential":bool,"created_seq":int,
                  "final_status": null|"held"|"refuted"|"narrowed"|"unresolved"}
                 final_status is written only by the post-verdict process audit, never during a run.
actions.jsonl    {"seq","operation","status","error_class","depends_on":[premise id],
                  "qualifying_new":bool,"observation":null|{"premise_id","relation"},
                  "pending_dependents":{premise id:int}, "is_check":bool}
checks.jsonl     {"premise_id","seq","prediction_seq","prediction_if_true","prediction_if_false",
                  "outcome","stale_action_seqs":[int]}

`seq` matches the receipt sequence of the frozen journal schema in
experiments/adaptive-investigation-pilot/FREEZE.md. A check is an ordinary action (it consumes one
slot of the frozen call caps), so SPV never raises a cap.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass, field
from pathlib import Path

KINDS = ("identity", "version", "temporal", "eligibility", "scope", "unit")
OPERATIONS = ("search", "preview", "read", "metadata")
STATUSES = ("complete", "partial", "failed")
# Failures that say nothing about the premise. They are neutral: they neither count toward
# stagnation nor reset it, and they never fire a trigger on their own.
NON_EVIDENCE_ERRORS = ("timeout", "access_denied", "robots", "paywall", "rate_limit", "other")
RELATIONS = ("supports", "contradicts", "narrows", "scope_mismatch", "none")
OUTCOMES = ("confirmed", "refuted", "narrowed", "inconclusive")
FINAL_STATUSES = ("held", "refuted", "narrowed", "unresolved")

PREMISE_KEYS = {"id", "kind", "statement", "rivals", "consequential", "created_seq", "final_status"}
ACTION_KEYS = {"seq", "operation", "status", "error_class", "depends_on", "qualifying_new",
               "observation", "pending_dependents", "is_check"}
OBS_KEYS = {"premise_id", "relation"}
CHECK_KEYS = {"premise_id", "seq", "prediction_seq", "prediction_if_true", "prediction_if_false",
              "outcome", "stale_action_seqs"}


class SpvError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise SpvError(message)


@dataclass(frozen=True)
class Config:
    stagnation_k: int = 3          # consecutive dependent actions without a qualifying new observation
    min_pending_dependents: int = 2  # consequence gate (unless premise is flagged consequential)
    max_checks: int = 3            # hard cap on checks per run
    max_check_fraction: float = 0.10  # and at most this share of the frozen total call cap
    cooldown_actions: int = 5      # no second trigger on the same premise sooner than this

    def check_budget(self, total_call_cap: int) -> int:
        return min(self.max_checks, math.floor(self.max_check_fraction * total_call_cap))


# ---------------------------------------------------------------- loading and validation

def _int(v):
    return type(v) is int and v >= 0


def load_jsonl(path: Path) -> list:
    rows = []
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SpvError(f"{path}:{n}: invalid JSON: {e.msg}") from None
    return rows


def validate_premises(rows: list) -> dict:
    ids = set()
    out = {}
    for r in rows:
        require(isinstance(r, dict) and set(r) <= PREMISE_KEYS, f"premise has unknown keys: {sorted(set(r) - PREMISE_KEYS)}")
        for k in ("id", "kind", "statement", "created_seq"):
            require(k in r, f"premise missing {k}")
        require(isinstance(r["id"], str) and r["id"], "premise id must be a non-empty string")
        require(r["id"] not in ids, f"duplicate premise id {r['id']}")
        ids.add(r["id"])
        require(r["kind"] in KINDS, f"unknown premise kind {r['kind']!r}")
        require(isinstance(r["statement"], str) and r["statement"].strip(), "premise statement empty")
        require(_int(r["created_seq"]), "created_seq must be a nonnegative integer")
        rivals = r.get("rivals", [])
        require(isinstance(rivals, list) and all(isinstance(x, str) and x.strip() for x in rivals), "rivals must be non-empty strings")
        require(type(r.get("consequential", False)) is bool, "consequential must be boolean")
        fs = r.get("final_status")
        require(fs is None or fs in FINAL_STATUSES, f"unknown final_status {fs!r}")
        out[r["id"]] = {"id": r["id"], "kind": r["kind"], "statement": r["statement"], "rivals": rivals,
                        "consequential": r.get("consequential", False), "created_seq": r["created_seq"],
                        "final_status": fs}
    return out


def validate_actions(rows: list, premises: dict) -> list:
    out = []
    for i, r in enumerate(rows, 1):
        require(isinstance(r, dict) and set(r) <= ACTION_KEYS, f"action row {i} has unknown keys")
        require(r.get("seq") == i, f"action sequence must be consecutive from 1 (row {i})")
        require(r.get("operation") in OPERATIONS, f"unknown operation at seq {i}")
        require(r.get("status") in STATUSES, f"unknown status at seq {i}")
        err = r.get("error_class")
        if r["status"] == "failed":
            require(err in NON_EVIDENCE_ERRORS, f"failed action {i} needs a known error_class")
        else:
            require(err is None, f"error_class only allowed on failed action {i}")
        dep = r.get("depends_on", [])
        require(isinstance(dep, list) and set(dep) <= set(premises), f"unknown premise reference at seq {i}")
        require(type(r.get("qualifying_new", False)) is bool, f"qualifying_new must be boolean at seq {i}")
        obs = r.get("observation")
        if obs is not None:
            require(isinstance(obs, dict) and set(obs) == OBS_KEYS, f"bad observation at seq {i}")
            require(obs["premise_id"] in premises and obs["relation"] in RELATIONS, f"bad observation values at seq {i}")
            require(r["status"] != "failed", f"a failed action cannot carry an observation (seq {i})")
        pend = r.get("pending_dependents")
        if pend is not None:
            require(isinstance(pend, dict) and set(pend) <= set(premises) and all(_int(v) for v in pend.values()),
                    f"bad pending_dependents at seq {i}")
        require(type(r.get("is_check", False)) is bool, f"is_check must be boolean at seq {i}")
        out.append({"seq": i, "operation": r["operation"], "status": r["status"], "error_class": err,
                    "depends_on": list(dep), "qualifying_new": r.get("qualifying_new", False),
                    "observation": obs, "pending_dependents": pend, "is_check": r.get("is_check", False)})
    return out


def validate_checks(rows: list, premises: dict, actions: list, cfg: Config, total_call_cap: int) -> list:
    """Hard rules for the B arm. Returns a list of normalized checks; raises SpvError on a violation."""
    require(len(rows) <= cfg.check_budget(total_call_cap),
            f"{len(rows)} checks exceed the budget {cfg.check_budget(total_call_cap)} (cap {total_call_cap})")
    by_seq = {a["seq"]: a for a in actions}
    out = []
    seen_seq = set()
    for i, r in enumerate(rows, 1):
        require(isinstance(r, dict) and set(r) == CHECK_KEYS, f"check {i}: keys must be exactly {sorted(CHECK_KEYS)}")
        require(r["premise_id"] in premises, f"check {i}: unknown premise")
        require(r["seq"] in by_seq and by_seq[r["seq"]]["is_check"], f"check {i}: seq must point at an action with is_check=true")
        require(r["seq"] not in seen_seq, f"check {i}: duplicate check action")
        seen_seq.add(r["seq"])
        require(by_seq[r["seq"]]["status"] != "failed" or r["outcome"] == "inconclusive",
                f"check {i}: a failed action can only yield an inconclusive outcome")
        for k in ("prediction_if_true", "prediction_if_false"):
            require(isinstance(r[k], str) and r[k].strip(), f"check {i}: {k} must be written before the check")
        require(_int(r["prediction_seq"]) and r["prediction_seq"] < r["seq"], f"check {i}: prediction must precede the check action")
        require(r["outcome"] in OUTCOMES, f"check {i}: unknown outcome")
        stale = r["stale_action_seqs"]
        require(isinstance(stale, list) and all(_int(s) and s > r["seq"] for s in stale), f"check {i}: stale actions must come after the check")
        if r["outcome"] in ("refuted", "narrowed"):
            require(isinstance(stale, list), f"check {i}: refuted/narrowed must list stale dependents (possibly empty)")
        out.append(dict(r))
    marked = sum(a["is_check"] for a in actions)
    require(marked == len(rows), f"{marked} actions flagged is_check but {len(rows)} check records")
    return out


# ---------------------------------------------------------------- trigger evaluation

@dataclass
class Event:
    after_seq: int
    premise_id: str
    signal: str                 # S1_contradiction | S2_scope | S3_stagnation
    hindsight: bool             # consequence gate used later actions of the log (retrospective audit only)
    suppressed: str | None = None   # None = fires; else resolved | low_consequence | budget | cooldown

    def as_dict(self):
        return {"after_seq": self.after_seq, "premise_id": self.premise_id, "signal": self.signal,
                "hindsight": self.hindsight, "suppressed": self.suppressed}


@dataclass
class _State:
    stagnation: int = 0
    last_fire: int | None = None
    resolved_at: int | None = None   # seq of a check that confirmed the premise at current evidence


def evaluate_triggers(premises: dict, actions: list, checks: list, cfg: Config, total_call_cap: int) -> list:
    """Deterministic replay. For arm A logs (no checks) this answers 'where would SPV have fired'.
    For arm B logs it reports the same signals; actual checks are taken from `checks`.

    Rules, in order, evaluated after each action and before the next one:
      signals    S1 an original span contradicts the premise; S2 an original span narrows it or shows a
                 scope mismatch; S3 k consecutive actions that depend on the premise produced no qualifying
                 new observation while a rival premise is recorded.
      neutral    a failed action (timeout, denial, robots, paywall, rate limit) is never a signal and does
                 not move the S3 counter.
      gates      resolved: a check already confirmed the premise and no S1/S2 evidence arrived after it
                 (S3 alone cannot reopen); low_consequence: premise is not flagged consequential and fewer
                 than min_pending_dependents dependents remain; cooldown; budget.
    """
    budget = cfg.check_budget(total_call_cap)
    state = {pid: _State() for pid in premises}
    check_by_premise: dict[str, list] = {}
    for c in checks:
        check_by_premise.setdefault(c["premise_id"], []).append(c)
    fired = 0
    events: list[Event] = []
    for a in actions:
        i = a["seq"]
        for c in checks:
            if c["seq"] == i and c["outcome"] == "confirmed":
                state[c["premise_id"]].resolved_at = i
                state[c["premise_id"]].stagnation = 0
        neutral = a["status"] == "failed"
        # S3 counters
        if not neutral:
            for pid in a["depends_on"]:
                if premises[pid]["created_seq"] <= i and not a["is_check"]:
                    st = state[pid]
                    st.stagnation = 0 if a["qualifying_new"] else st.stagnation + 1
        candidates: list[tuple[str, str]] = []
        obs = a["observation"]
        if obs and not neutral and not a["is_check"] and premises[obs["premise_id"]]["created_seq"] <= i:
            if obs["relation"] == "contradicts":
                candidates.append((obs["premise_id"], "S1_contradiction"))
            elif obs["relation"] in ("narrows", "scope_mismatch"):
                candidates.append((obs["premise_id"], "S2_scope"))
        if not neutral:
            for pid in a["depends_on"]:
                if premises[pid]["rivals"] and state[pid].stagnation >= cfg.stagnation_k and not a["is_check"]:
                    if not any(p == pid for p, _ in candidates):
                        candidates.append((pid, "S3_stagnation"))
        for pid, signal in candidates:
            st = state[pid]
            pend = a["pending_dependents"].get(pid) if a["pending_dependents"] else None
            hindsight = pend is None
            if hindsight:
                pend = sum(1 for b in actions if b["seq"] > i and pid in b["depends_on"])
            ev = Event(i, pid, signal, hindsight)
            if signal == "S3_stagnation":
                st.stagnation = 0   # one logged event per k stagnant actions, fired or suppressed
            new_evidence = signal in ("S1_contradiction", "S2_scope")
            if st.resolved_at is not None and not (new_evidence and i > st.resolved_at):
                ev.suppressed = "resolved"
            elif not premises[pid]["consequential"] and pend < cfg.min_pending_dependents:
                ev.suppressed = "low_consequence"
            elif st.last_fire is not None and i - st.last_fire < cfg.cooldown_actions and not new_evidence:
                ev.suppressed = "cooldown"
            elif fired >= budget:
                ev.suppressed = "budget"
            else:
                fired += 1
                st.last_fire = i
                if st.resolved_at is not None:
                    st.resolved_at = None   # new contradicting evidence reopens a confirmed premise
            events.append(ev)
    return events


# ---------------------------------------------------------------- post-verdict path metrics

def path_metrics(premises: dict, actions: list, checks: list, events: list) -> dict:
    """Process audit only. Uses final_status written after the blind verdict froze. Never an outcome score.

    wrong_path_actions: actions that depend on a premise later judged refuted or narrowed.
    avoidable: those that came after the first fired signal (what a check at that point could have stopped).
    """
    fired = [e for e in events if e.suppressed is None]
    first_fire: dict[str, int] = {}
    for e in fired:
        first_fire.setdefault(e.premise_id, e.after_seq)
    judged = {pid: p["final_status"] for pid, p in premises.items() if p["final_status"] is not None}
    wrong = {pid for pid, s in judged.items() if s in ("refuted", "narrowed")}
    held = {pid for pid, s in judged.items() if s == "held"}
    wrong_actions = {pid: [a["seq"] for a in actions if pid in a["depends_on"] and not a["is_check"]] for pid in wrong}
    avoidable = {pid: [s for s in seqs if pid in first_fire and s > first_fire[pid]] for pid, seqs in wrong_actions.items()}
    fired_premises = set(first_fire)
    judged_fired = fired_premises & set(judged)
    outcomes = {o: sum(c["outcome"] == o for c in checks) for o in OUTCOMES}
    return {
        "premises": len(premises), "judged": len(judged), "refuted_or_narrowed": len(wrong),
        "events_fired": len(fired), "events_suppressed": len(events) - len(fired),
        "wrong_path_actions_total": sum(len(v) for v in wrong_actions.values()),
        "wrong_path_actions_avoidable": sum(len(v) for v in avoidable.values()),
        "missed": sorted(wrong - fired_premises),                       # wrong premise, no signal ever fired
        "false_triggers": sorted(fired_premises & held),                # fired on a premise that held
        "trigger_precision": (len(fired_premises & wrong) / len(judged_fired)) if judged_fired else None,
        "hindsight_events": sum(e.hindsight for e in fired),
        "check_outcomes": outcomes,
        "scope": "Process audit on adjudicated premises; arm-unblinded; not an outcome measure.",
    }


def compliance(events: list, checks: list, window: int = 2) -> dict:
    """Arm B protocol adherence when the investigator applies the rules by hand (chat-only runs).
    A fired event creates an obligation: a check on the same premise within `window` actions after it.
    A check with no fired event in the preceding window is off-protocol (unprompted). Reported, not scored."""
    fired = [e for e in events if e.suppressed is None]
    unmet = [e.as_dict() for e in fired
             if not any(c["premise_id"] == e.premise_id and e.after_seq < c["seq"] <= e.after_seq + window for c in checks)]
    unprompted = [c["seq"] for c in checks
                  if not any(e.premise_id == c["premise_id"] and e.after_seq < c["seq"] <= e.after_seq + window for e in fired)]
    return {"fired": len(fired), "obligations_unmet": unmet, "unprompted_checks": unprompted,
            "compliant": not unmet and not unprompted}


# ---------------------------------------------------------------- cost bound

@dataclass(frozen=True)
class CostAssumptions:
    """Every number here is a planning assumption, not a measurement. Replace with R0 receipts."""
    bytes_per_token: float = 4.0         # rough English text figure; verify per model
    check_read_bytes: int = 20_000       # one bounded original read, same unit as the frozen read cap
    check_reasoning_tokens: int = 500    # prediction_if_true/false + outcome note, model output
    ledger_tokens_per_premise: int = 250  # one ledger row, written once and amended at most twice
    amendments_per_premise: int = 2
    max_premises: int = 8
    seconds_per_action: float = 20.0     # placeholder until R0 latency receipts exist


def estimate_overhead(cfg: Config, total_call_cap: int, a: CostAssumptions = CostAssumptions()) -> dict:
    n = cfg.check_budget(total_call_cap)
    check_in = a.check_read_bytes / a.bytes_per_token
    gross_check = n * (check_in + a.check_reasoning_tokens)
    ledger = a.max_premises * a.ledger_tokens_per_premise * (1 + a.amendments_per_premise)
    # A check replaces an ordinary action, so the returned bytes are not additional if the replaced
    # action would have returned a similar amount. Report both bounds.
    net_upper = n * a.check_reasoning_tokens + ledger
    return {
        "max_checks": n, "extra_calls": 0, "extra_actions_vs_cap": 0,
        "gross_tokens_upper": round(gross_check + ledger),
        "net_extra_tokens_upper": round(net_upper),
        "extra_wall_seconds_upper_if_not_replacing": round(n * a.seconds_per_action),
        "trigger_evaluation_tokens": 0,
        "note": "Planning bounds from design caps and stated assumptions; replace with measured R0 receipts.",
    }


# ---------------------------------------------------------------- CLI

def _cfg(args) -> Config:
    return Config(stagnation_k=args.k, min_pending_dependents=args.min_pending, max_checks=args.max_checks,
                  max_check_fraction=args.fraction, cooldown_actions=args.cooldown)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("premises", type=Path)
    p.add_argument("actions", type=Path)
    p.add_argument("--checks", type=Path, help="checks.jsonl (arm B). Omit for an arm A replay.")
    p.add_argument("--call-cap", type=int, required=True, help="frozen total call cap for the task")
    p.add_argument("--k", type=int, default=Config.stagnation_k)
    p.add_argument("--min-pending", type=int, default=Config.min_pending_dependents)
    p.add_argument("--max-checks", type=int, default=Config.max_checks)
    p.add_argument("--fraction", type=float, default=Config.max_check_fraction)
    p.add_argument("--cooldown", type=int, default=Config.cooldown_actions)
    args = p.parse_args(argv)
    cfg = _cfg(args)
    premises = validate_premises(load_jsonl(args.premises))
    actions = validate_actions(load_jsonl(args.actions), premises)
    checks = validate_checks(load_jsonl(args.checks), premises, actions, cfg, args.call_cap) if args.checks else []
    events = evaluate_triggers(premises, actions, checks, cfg, args.call_cap)
    print(json.dumps({"events": [e.as_dict() for e in events],
                      "metrics": path_metrics(premises, actions, checks, events),
                      "compliance": compliance(events, checks) if checks else None,
                      "overhead_bound": estimate_overhead(cfg, args.call_cap)}, indent=2))


if __name__ == "__main__":
    main()
