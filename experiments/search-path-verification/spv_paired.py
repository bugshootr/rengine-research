"""Preregistered paired readout for the SPV A/B test (arm A = R0 ordinary, arm B = A + SPV).

Standard library only. Offline arithmetic on a post-verdict packet; it does not authenticate anything,
does not see rubrics, and never scores a report. Coverage percentages come from the frozen blind verdict,
typically via experiments/adaptive-investigation-pilot/score_r1.py (its 'adaptive' key is the B arm label).

Thresholds below are the PROPOSED preregistration in
research/hybrid-architecture/22-SEARCH-PATH-VERIFICATION.md and are not owner-approved until the freeze
worksheet is signed. Change them only before any outcome exists, never after.

Packet:
{"schema":1,"labels_revealed_after_freeze":true,
 "topics":[{"task_id","stratum":"premise_sensitive"|"premise_neutral","valid":bool,
            "a_pct","b_pct","a_critical","b_critical","a_cite_pct","b_cite_pct","a_wall_min","b_wall_min"}]}
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import random
from pathlib import Path
from statistics import mean, median

PREREG = {
    "min_pairs_for_decision": 12,
    "min_mean_delta_pp": 5.0,
    "ci_level": 0.90,                 # two-sided percentile bootstrap; lower bound must exceed 0
    "alpha_one_sided_permutation": 0.05,
    "max_cite_loss_pp": 2.0,
    "max_critical_total_increase": 0,
    "max_critical_per_topic_increase": 1,
    "neutral_stratum_min_mean_delta_pp": -2.0,
    "max_median_wall_ratio": 1.15,
    "max_single_wall_ratio": 2.0,
    "bootstrap_resamples": 10000,
    "bootstrap_seed": 20261216,
}

# One-sided 95% Student t critical values, df 1..30 (standard table), for the power approximation.
T95 = [6.314, 2.920, 2.353, 2.132, 2.015, 1.943, 1.895, 1.860, 1.833, 1.812, 1.796, 1.782, 1.771, 1.761,
       1.753, 1.746, 1.740, 1.734, 1.729, 1.725, 1.721, 1.717, 1.714, 1.711, 1.708, 1.706, 1.703, 1.701,
       1.699, 1.697]
Z_POWER_80 = 0.8416


class PairedError(ValueError):
    pass


def require(ok, msg):
    if not ok:
        raise PairedError(msg)


def exact_signflip_p(deltas: list[float]) -> float:
    """One-sided exact paired permutation (sign-flip) p for mean(delta) >= observed. n <= 20."""
    n = len(deltas)
    require(1 <= n <= 20, "exact sign-flip test supports 1..20 pairs")
    obs = sum(deltas)
    hits = 0
    total = 2 ** n
    for signs in itertools.product((1, -1), repeat=n):
        if sum(s * d for s, d in zip(signs, deltas)) >= obs - 1e-12:
            hits += 1
    return hits / total


def bootstrap_ci(deltas: list[float], level: float, resamples: int, seed: int) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(deltas)
    means = sorted(mean(rng.choices(deltas, k=n)) for _ in range(resamples))
    lo = means[int(((1 - level) / 2) * resamples)]
    hi = means[min(resamples - 1, int((1 - (1 - level) / 2) * resamples))]
    return lo, hi


def minimum_detectable_effect(n: int, sd_pp: float) -> float:
    """Approximate one-sided alpha .05, power .80 paired MDE in pp (t critical + normal power term).
    sd_pp is the SD of per-topic paired deltas and must come from R0 pairs or replicates, not a guess."""
    require(n >= 2 and sd_pp > 0, "need n >= 2 and sd > 0")
    t = T95[n - 2] if n - 2 < len(T95) else 1.645
    return (t + Z_POWER_80) * sd_pp / math.sqrt(n)


def evaluate(packet: dict, prereg: dict = PREREG) -> dict:
    require(packet.get("schema") == 1, "unsupported schema")
    require(packet.get("labels_revealed_after_freeze") is True, "blind freeze not attested")
    topics = packet.get("topics")
    require(isinstance(topics, list) and topics, "no topics")
    ids = [t["task_id"] for t in topics]
    require(len(ids) == len(set(ids)), "duplicate task ids")
    rows, excluded = [], []
    for t in topics:
        require(t.get("stratum") in ("premise_sensitive", "premise_neutral"), f"bad stratum for {t['task_id']}")
        if t.get("valid") is not True:
            excluded.append(t["task_id"])
            continue
        for k in ("a_pct", "b_pct", "a_cite_pct", "b_cite_pct", "a_wall_min", "b_wall_min"):
            require(isinstance(t.get(k), (int, float)) and t[k] >= 0, f"{t['task_id']}: bad {k}")
        for k in ("a_critical", "b_critical"):
            require(type(t.get(k)) is int and t[k] >= 0, f"{t['task_id']}: bad {k}")
        rows.append(t)
    require(rows, "no valid pairs")
    deltas = [r["b_pct"] - r["a_pct"] for r in rows]
    n = len(rows)
    per_stratum = {}
    for s in ("premise_sensitive", "premise_neutral"):
        d = [r["b_pct"] - r["a_pct"] for r in rows if r["stratum"] == s]
        per_stratum[s] = {"n": len(d), "mean_delta_pp": mean(d) if d else None, "deltas_pp": d}
    lo, hi = bootstrap_ci(deltas, prereg["ci_level"], prereg["bootstrap_resamples"], prereg["bootstrap_seed"])
    p = exact_signflip_p(deltas)
    crit_total = sum(r["b_critical"] - r["a_critical"] for r in rows)
    crit_worst = max(r["b_critical"] - r["a_critical"] for r in rows)
    cite_loss = mean(r["a_cite_pct"] - r["b_cite_pct"] for r in rows)
    ratios = [r["b_wall_min"] / r["a_wall_min"] if r["a_wall_min"] > 0 else math.inf for r in rows]
    neutral = per_stratum["premise_neutral"]["mean_delta_pp"]
    guard = {
        "critical_total_increase_ok": crit_total <= prereg["max_critical_total_increase"],
        "critical_per_topic_ok": crit_worst <= prereg["max_critical_per_topic_increase"],
        "citation_loss_ok": cite_loss <= prereg["max_cite_loss_pp"],
        "neutral_stratum_ok": neutral is None or neutral >= prereg["neutral_stratum_min_mean_delta_pp"],
        "median_wall_ratio_ok": median(ratios) <= prereg["max_median_wall_ratio"],
        "single_wall_ratio_ok": max(ratios) <= prereg["max_single_wall_ratio"],
    }
    effect_ok = mean(deltas) >= prereg["min_mean_delta_pp"]
    ci_ok = lo > 0
    perm_ok = p <= prereg["alpha_one_sided_permutation"]
    if n < prereg["min_pairs_for_decision"]:
        decision = "diagnostic_only"
        reason = f"{n} valid pairs < {prereg['min_pairs_for_decision']}: descriptive only, no adoption statement"
    elif not all(guard.values()):
        decision = "no_adoption"
        reason = "guardrail failed: " + ", ".join(k for k, v in guard.items() if not v)
    elif not effect_ok:
        decision = "no_adoption"
        reason = f"mean delta {mean(deltas):.2f}pp below {prereg['min_mean_delta_pp']}pp"
    elif ci_ok and perm_ok:
        decision = "confirmation_candidate"
        reason = "effect, CI, permutation test and guardrails pass; confirm on new held-out topics before any adoption"
    else:
        decision = "inconclusive"
        reason = "effect size met but CI lower bound or permutation test did not clear"
    return {
        "valid_pairs": n, "excluded_pairs": excluded, "decision": decision, "reason": reason,
        "mean_delta_pp": mean(deltas), "median_delta_pp": median(deltas), "min_delta_pp": min(deltas),
        "max_delta_pp": max(deltas), "wins": sum(d > 0 for d in deltas), "ties": sum(d == 0 for d in deltas),
        "losses": sum(d < 0 for d in deltas), "ci_pp": [lo, hi], "ci_level": prereg["ci_level"],
        "signflip_p_one_sided": p, "critical_total_delta": crit_total, "citation_loss_pp": cite_loss,
        "median_wall_ratio": median(ratios), "max_wall_ratio": max(ratios), "per_stratum": per_stratum,
        "guardrails": guard,
        "scope": "Arithmetic on supplied post-verdict values. Excluded/invalid pairs are listed, never silently dropped. "
                 "Not an official benchmark score and not an adoption decision.",
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("readout")
    r.add_argument("packet", type=Path)
    m = sub.add_parser("mde")
    m.add_argument("--n", type=int, required=True)
    m.add_argument("--sd", type=float, required=True, help="SD of paired per-topic deltas in pp, from R0 data")
    args = ap.parse_args(argv)
    if args.cmd == "readout":
        print(json.dumps(evaluate(json.loads(args.packet.read_text(encoding="utf-8"))), indent=2))
    else:
        print(json.dumps({"n": args.n, "sd_pp": args.sd, "mde_pp": minimum_detectable_effect(args.n, args.sd)}))


if __name__ == "__main__":
    main()
