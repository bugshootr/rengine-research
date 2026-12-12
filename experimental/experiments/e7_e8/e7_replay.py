"""E7: stopping rules replayed over the stored search sequence of a run.

Rules compared (all evaluated on the same sequence, same labels):
  engine_novelty   current engine rule, ported 1:1 from validated/rengine/engine.py
                   (_novelty + saturated test), evaluated where the engine evaluates it
                   (after each iteration) and, as an upper bound on its sensitivity,
                   after every live query.
  marginal_yield   SnowBallSLR MarginalYield (snowballslr/stopping/yield_rule.py @065bac5):
                   fire when yield < eps for k consecutive rounds.
  asymptote        SnowBallSLR AsymptoticCoverage (asymptote.py): exponential fit to the
                   cumulative useful curve, fire at tau of the fitted asymptote.
  est_recall       SnowBallSLR EstimatedRecall (recall_rule.py + capture_recapture.py):
                   Chapman two-arm estimate, lower 95% bound, stability guard. Advisory in
                   SnowBallSLR; evaluated here as if authoritative.
  budget_yield     SnowBallSLR Budget(min_yield_per_100).

A "round" is the unit the rule sees. Two round definitions are replayed:
  iteration  the engine's own iterations (queries.iteration)
  block5     blocks of 5 consecutive live queries (the only finer unit the data allows)

"Screened" = distinct sources first seen in the round. "Included" = screened sources whose
stored label is relevant or partial (strict variant: relevant only). Sources without a
label (never extracted because of the fetch budget) count as screened and not included;
this is stated in the output as `unlabelled_share`.

Usage:
  python e7_replay.py --data DIR --labels labels.json --out results/e7.json
where DIR holds bench__v4_hold.db and bench__v4_smoke.db (gunzip of data/bench__*.db.gz).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

RUNS = (("standing", "bench__v4_hold.db", 1), ("heatpump", "bench__v4_hold.db", 2),
        ("creatine", "bench__v4_smoke.db", 1))

# ---------------------------------------------------------------- pre-registered settings
# Fixed before any yield curve was inspected (see experimental/docs/E7-E8-RESULTS.md).
PRE = {
    "engine_novelty": {"window": 20, "threshold": 0.04},      # profiles/default.toml
    "marginal_yield": {"eps": 0.01, "k": 2},                  # SnowBallSLR config.yaml
    "asymptote": {"tau": 0.95, "min_points": 4},              # SnowBallSLR defaults
    "est_recall": {"tau": 0.95, "min_stable_iterations": 2, "max_drift": 0.05},
    "budget_yield": {"min_yield_per_100": 1.0},               # same 1% scale as marginal_yield
}
# Exploratory sweep, reported separately and never used to pick a setting.
SWEEP_EPS = (0.01, 0.05, 0.10, 0.20, 0.30)


def title_key(title: str) -> str:
    t = re.sub(r"\s*[-|:]\s*[^-|:]{0,25}$", "", title or "")
    return re.sub(r"\W+", "", t.lower())[:50]


def query_group(provider: str, text: str) -> str:
    """Copy of validated/rengine/plan.py:query_group with the default source table."""
    if provider == "agentreach:reddit" or "site:reddit.com" in (text or ""):
        return "reddit"
    if provider == "agentreach:youtube":
        return "video"
    if provider == "agentreach:github":
        return "code"
    if provider in ("openalex", "arxiv", "semanticscholar", "crossref"):
        return "academic"
    return "web"


def load_raw(data: Path, name: str, db: str, rid: int, labels: dict):
    c = sqlite3.connect(str(data / db))
    c.row_factory = sqlite3.Row
    qs = [dict(r) for r in c.execute(
        "SELECT id, provider, text, purpose, iteration, n_results, n_new, executed FROM queries "
        "WHERE run_id=? AND status='done' AND cached=0 ORDER BY executed, id", (rid,))]
    titles = dict(c.execute("SELECT id, title FROM sources"))
    by_q = defaultdict(list)
    for r in c.execute("SELECT query_id, source_id, provider FROM raw_results WHERE run_id=?", (rid,)):
        by_q[r["query_id"]].append((r["source_id"], r["provider"]))
    lab = {int(k.split(":")[1]): v for k, v in labels.items() if k.startswith(name + ":")}
    return qs, titles, by_q, lab


def build_rows(qs, titles, by_q, lab, order=None):
    """Per-query rows for a given query order (default: executed order). First-seen is order dependent."""
    qs = [qs[i] for i in order] if order is not None else qs
    seen, seen_keys = set(), set()
    rows = []
    for k, q in enumerate(qs, 1):
        ids = list(dict.fromkeys(s for s, _ in by_q[q["id"]]))
        new = [s for s in ids if s not in seen]
        seen.update(new)
        labs = [lab.get(s) for s in new]
        useful = [s for s, l in zip(new, labs) if l in ("relevant", "partial")]
        strict = [s for s, l in zip(new, labs) if l == "relevant"]
        dist = 0
        for s in useful:
            key = title_key(titles.get(s, "")) or f"id{s}"
            if key not in seen_keys:
                seen_keys.add(key)
                dist += 1
        rows.append({"k": k, "iteration": q["iteration"], "provider": q["provider"],
                     "group": query_group(q["provider"], q["text"]), "purpose": q["purpose"],
                     "n_results": q["n_results"] or 0, "n_new": q["n_new"] or 0,
                     "sources": ids, "screened": len(new), "unlabelled": sum(l is None for l in labs),
                     "useful": len(useful), "strict": len(strict), "distinct_useful": dist,
                     "useful_ids": useful, "useful_hits": [x for x in ids if lab.get(x) in ("relevant", "partial")], "executed": q["executed"]})
    return rows


# ---------------------------------------------------------------- rounds and curves
def make_rounds(rows, mode: str):
    if mode == "iteration":
        by = defaultdict(list)
        for r in rows:
            by[r["iteration"]].append(r)
        return [by[i] for i in sorted(by)]
    return [rows[i:i + 5] for i in range(0, len(rows), 5)]


def round_stats(rounds, field="distinct_useful"):
    out, cs, ci = [], 0, 0
    for i, rd in enumerate(rounds, 1):
        scr = sum(r["screened"] for r in rd)
        inc = sum(r[field] for r in rd)
        cs += scr
        ci += inc
        out.append({"n": i, "queries": len(rd), "screened": scr, "included": inc,
                    "cum_screened": cs, "cum_included": ci,
                    "yield": inc / scr if scr else 0.0, "last_k": rd[-1]["k"]})
    return out


# ---------------------------------------------------------------- rules
def r_marginal_yield(stats, eps, k):
    """First round index (1-based) at which yield<eps held for k consecutive rounds."""
    for i in range(k, len(stats) + 1):
        if all(s["yield"] < eps for s in stats[i - k:i]):
            return i
    return None


def r_budget_yield(stats, per100):
    for i, s in enumerate(stats, 1):
        if s["yield"] * 100 < per100:
            return i
    return None


def r_asymptote(stats, tau, min_points):
    import numpy as np
    from scipy.optimize import curve_fit
    model = lambda i, n_inf, lam: n_inf * (1.0 - np.exp(-lam * i))
    detail = []
    for i in range(min_points, len(stats) + 1):
        xs = np.array([s["n"] for s in stats[:i]], dtype=float)
        ys = np.array([s["cum_included"] for s in stats[:i]], dtype=float)
        n_obs = float(ys[-1])
        if n_obs <= 0:
            detail.append(None)
            continue
        try:
            popt, _ = curve_fit(model, xs, ys, p0=[2 * n_obs, 0.5], bounds=([n_obs, 1e-4], [np.inf, 10.0]),
                                maxfev=20000)
        except Exception:
            detail.append(None)
            continue
        cov = n_obs / float(popt[0])
        detail.append(round(cov, 3))
        if cov >= tau:
            return i, detail
    return None, detail


def chapman(n1, n2, m, observed, z=1.96):
    """Port of snowballslr/estimate/capture_recapture.py:chapman (estimable flag, n_hat, recall lower)."""
    if m < 3 or n1 <= 0 or n2 <= 0:
        return None
    n_hat = ((n1 + 1) * (n2 + 1)) / (m + 1) - 1
    if n_hat <= observed:
        return None
    var = ((n1 + 1) * (n2 + 1) * (n1 - m) * (n2 - m)) / (((m + 1) ** 2) * (m + 2))
    se = math.sqrt(max(var, 0.0))
    lo = max(float(observed), n_hat - z * se)
    hi = max(lo, n_hat + z * se)
    return {"n_hat": n_hat, "recall_lower": min(1.0, observed / hi) if hi > 0 else 0.0}


def r_est_recall(rounds, rows_label, tau, min_stable_iterations, max_drift):
    """Two arms: searxng web results vs every other provider. A source is 'useful' as above.
    Returns (round index or None, per-round diagnostics)."""
    arm_a, arm_b, diag, trail = set(), set(), [], []
    for i, rd in enumerate(rounds, 1):
        for r in rd:
            for s in r["useful_hits"]:
                if r["provider"] == "searxng":
                    arm_a.add(s)
                else:
                    arm_b.add(s)
        observed = len(arm_a | arm_b)
        est = chapman(len(arm_a), len(arm_b), len(arm_a & arm_b), observed)
        diag.append({"round": i, "n1": len(arm_a), "n2": len(arm_b), "m": len(arm_a & arm_b),
                     "observed": observed, "estimable": est is not None,
                     "recall_lower": round(est["recall_lower"], 3) if est else None})
        if est:
            trail.append(est["n_hat"])
        need = min_stable_iterations + 1
        stable = False
        if len(trail) >= need:
            w = trail[-need:]
            stable = max(abs(w[j + 1] - w[j]) / w[j] for j in range(len(w) - 1)) <= max_drift
        if est and est["recall_lower"] >= tau and stable:
            return i, diag
    return None, diag


def engine_novelty(rows, window, threshold, at_iteration_end: bool):
    """Port of Engine._novelty + saturated test. Returns k (live query count) at which it fires."""
    def evaluate(upto):
        seen = [r for r in rows[:upto] if r["purpose"] != "explore"]
        by = defaultdict(list)
        for r in reversed(seen):
            if len(by[r["group"]]) < window:
                by[r["group"]].append(r)
        if not by:
            return 1.0, 0
        best, n_max = 0.0, 0
        for g, rs in by.items():
            res = sum(r["n_results"] for r in rs)
            nov = (sum(r["n_new"] for r in rs) / res) if res else 1.0
            best = max(best, nov)
            n_max = max(n_max, len(rs))
        return best, n_max

    points = []
    if at_iteration_end:
        it_last = {}
        for i, r in enumerate(rows, 1):
            it_last[r["iteration"]] = i
        points = sorted(it_last.values())
    else:
        points = range(1, len(rows) + 1)
    trace = []
    for p in points:
        nov, nq = evaluate(p)
        trace.append({"k": p, "novelty": round(nov, 3), "max_group_queries": nq})
        if nq >= window and nov < threshold:
            return p, trace
    return None, trace


# ---------------------------------------------------------------- scoring a stop point
def score_stop(rows, k_stop, total_distinct, total_strict, total_useful):
    K = len(rows)
    if k_stop is None:
        return {"fires": False, "k_stop": None, "queries_saved_pct": 0.0, "distinct_useful_lost": 0,
                "distinct_useful_lost_pct": 0.0, "relevant_lost": 0, "relevant_lost_pct": 0.0,
                "useful_lost": 0, "reddit_youtube_lost": 0}
    after = rows[k_stop:]
    dl = sum(r["distinct_useful"] for r in after)
    sl = sum(r["strict"] for r in after)
    ul = sum(r["useful"] for r in after)
    return {"fires": True, "k_stop": k_stop, "queries_saved_pct": round(100 * (K - k_stop) / K, 1),
            "distinct_useful_lost": dl, "distinct_useful_lost_pct": round(100 * dl / total_distinct, 1) if total_distinct else 0.0,
            "relevant_lost": sl, "relevant_lost_pct": round(100 * sl / total_strict, 1) if total_strict else 0.0,
            "useful_lost": ul, "useful_lost_pct": round(100 * ul / total_useful, 1) if total_useful else 0.0}



def block5_stops(rows):
    """k_stop per rule for block5 rounds, pre-registered settings."""
    rounds = make_rounds(rows, "block5")
    stats = round_stats(rounds)
    sk = lambda idx: None if idx is None else stats[idx - 1]["last_k"]
    out = {"marginal_yield": sk(r_marginal_yield(stats, **PRE["marginal_yield"])),
           "budget_yield": sk(r_budget_yield(stats, PRE["budget_yield"]["min_yield_per_100"])),
           "asymptote": sk(r_asymptote(stats, **PRE["asymptote"])[0]),
           "est_recall": sk(r_est_recall(rounds, None, **PRE["est_recall"])[0])}
    return out


def permutation_test(qs, titles, by_q, lab, n=1000, seed=7):
    """Query order inside an iteration is arbitrary (round-robin over providers). Shuffle it within each
    iteration, keep iterations in order, and replay the block5 rules. Shows how much a stop point depends on
    that arbitrary order."""
    import random
    import warnings
    warnings.filterwarnings("ignore")
    rnd = random.Random(seed)
    its = defaultdict(list)
    for i, q in enumerate(qs):
        its[q["iteration"]].append(i)
    res = defaultdict(list)
    for _ in range(n):
        order = []
        for it in sorted(its):
            idx = its[it][:]
            rnd.shuffle(idx)
            order += idx
        rows = build_rows(qs, titles, by_q, lab, order)
        td = sum(r["distinct_useful"] for r in rows)
        K = len(rows)
        for rule, k in block5_stops(rows).items():
            lost = 0.0 if k is None else 100 * sum(r["distinct_useful"] for r in rows[k:]) / td
            res[rule].append((k, 100 * (K - (k or K)) / K, lost))
    out = {}
    for rule, v in res.items():
        fired = [x for x in v if x[0] is not None]
        out[rule] = {"n": n, "fire_rate": round(len(fired) / n, 3),
                     "median_saved_pct_when_fires": round(sorted(x[1] for x in fired)[len(fired) // 2], 1) if fired else None,
                     "median_lost_pct_when_fires": round(sorted(x[2] for x in fired)[len(fired) // 2], 1) if fired else None,
                     "share_of_fires_losing_over_5pct": round(sum(x[2] > 5 for x in fired) / len(fired), 3) if fired else None,
                     "share_of_all_runs_that_save_ge_20pct_and_lose_le_5pct": round(sum(x[1] >= 20 and x[2] <= 5 for x in v) / n, 3)}
    return out


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(max(0.0, c - h), 3), round(min(1.0, c + h), 3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--run", action="append", help="NAME:DBFILE:RUN_ID, repeatable; default = the three stored runs")
    a = ap.parse_args()
    runs = [(x.split(":")[0], x.split(":")[1], int(x.split(":")[2])) for x in a.run] if a.run else RUNS
    labels = json.load(open(a.labels, encoding="utf-8"))
    data = Path(a.data)
    result = {"pre_registered": PRE, "runs": {}}
    for name, db, rid in runs:
        qs, titles, by_q, lab = load_raw(data, name, db, rid, labels)
        rows = build_rows(qs, titles, by_q, lab)
        K = len(rows)
        total_distinct = sum(r["distinct_useful"] for r in rows)
        total_strict = sum(r["strict"] for r in rows)
        total_useful = sum(r["useful"] for r in rows)
        scr = sum(r["screened"] for r in rows)
        info = {"live_queries": K, "iterations": len({r["iteration"] for r in rows}),
                "screened": scr, "unlabelled_share": round(sum(r["unlabelled"] for r in rows) / scr, 3) if scr else None,
                "useful": total_useful, "distinct_useful": total_distinct, "relevant": total_strict,
                "wall_clock": [rows[0]["executed"], rows[-1]["executed"]]}
        curves = {"per_query_cum_distinct_useful": [sum(x["distinct_useful"] for x in rows[:i]) for i in range(1, K + 1)],
                  "per_query_new_sources": [r["screened"] for r in rows],
                  "per_query_group": [r["group"] for r in rows],
                  "per_query_provider": [r["provider"] for r in rows]}
        res = {"info": info, "curves": curves, "rules": {}}
        # engine rule
        for label, at_end in (("engine_novelty@iteration_end", True), ("engine_novelty@every_query", False)):
            k, trace = engine_novelty(rows, **PRE["engine_novelty"], at_iteration_end=at_end)
            res["rules"][label] = {**score_stop(rows, k, total_distinct, total_strict, total_useful), "trace": trace[-3:]}
        for mode in ("iteration", "block5"):
            rounds = make_rounds(rows, mode)
            stats = round_stats(rounds)
            res.setdefault("round_stats", {})[mode] = [{k: (round(v, 3) if isinstance(v, float) else v)
                                                        for k, v in s.items()} for s in stats]
            def stop_k(idx):
                return None if idx is None else stats[idx - 1]["last_k"]
            p = PRE["marginal_yield"]
            res["rules"][f"marginal_yield[{mode}]"] = score_stop(rows, stop_k(r_marginal_yield(stats, **p)), total_distinct, total_strict, total_useful)
            res["rules"][f"budget_yield[{mode}]"] = score_stop(rows, stop_k(r_budget_yield(stats, PRE["budget_yield"]["min_yield_per_100"])), total_distinct, total_strict, total_useful)
            idx, cov = r_asymptote(stats, **PRE["asymptote"])
            res["rules"][f"asymptote[{mode}]"] = {**score_stop(rows, stop_k(idx), total_distinct, total_strict, total_useful),
                                                  "fit_coverage_trace": cov, "fits_attempted": len(cov)}
            idx, diag = r_est_recall(rounds, None, **PRE["est_recall"])
            res["rules"][f"est_recall[{mode}]"] = {**score_stop(rows, stop_k(idx), total_distinct, total_strict, total_useful),
                                                   "estimable_rounds": sum(d["estimable"] for d in diag),
                                                   "diag": diag}
            # exploratory sweep, marginal yield only
            sweep = {}
            for eps in SWEEP_EPS:
                sweep[str(eps)] = score_stop(rows, stop_k(r_marginal_yield(stats, eps, PRE["marginal_yield"]["k"])), total_distinct, total_strict, total_useful)
            res.setdefault("sweep_marginal_yield", {})[mode] = sweep
        # truncation frontier: loss if the run had simply stopped after k live queries
        res["frontier"] = [{"k": k, "queries_saved_pct": round(100 * (K - k) / K, 1),
                            "distinct_useful_lost_pct": round(100 * sum(r["distinct_useful"] for r in rows[k:]) / total_distinct, 1)}
                           for k in range(0, K + 1, 5)]
        # last-fifth yield (comparable with the earlier measurement "never below 21%")
        fifth = max(1, K // 5)
        tail = rows[-fifth:]
        ts = sum(r["screened"] for r in tail)
        res["tail_fifth_yield"] = round(sum(r["distinct_useful"] for r in tail) / ts, 3) if ts else None
        # origin of the late finds
        res["late_finds_by_group"] = {g: sum(r["distinct_useful"] for r in rows[K // 2:] if r["group"] == g)
                                      for g in sorted({r["group"] for r in rows})}
        res["block5_yield_wilson95"] = [wilson(x["included"], x["screened"]) for x in round_stats(make_rounds(rows, "block5"))]
        res["permutation_within_iteration"] = permutation_test(qs, titles, by_q, lab)
        result["runs"][name] = res
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    json.dump(result, open(a.out, "w", encoding="utf-8"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
