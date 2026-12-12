"""E7 analysis: per-block report and stopping-rule replay of the long run.

  python e7_report.py --rules PATH/TO/e7_replay.py [--check-shim DATA_DIR]

The rules are the ones in experiments/e7_e8/e7_replay.py (branch exp/e7-e8), imported unchanged.
That script fits its asymptote with scipy, which is not installed here, so `curve_fit` is replaced by
an exact solver for this two-parameter model (closed form for the plateau, search over the rate).
Safe to run while the search run is still going: it reads the database only.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import importlib.util
import json
import math
import random
import sqlite3
import sys
import types
from pathlib import Path

from common import EXP, RESULTS, RUNS, WORK, stored_db, title_key

import numpy as np

from rengine import coverage, keepall
from rengine.classify import classify
from rengine.config import load_profile
from rengine.embed import get_embedder
from rengine.plan import subdirection_query_text
from rengine.rerank import load as load_reranker


def curve_fit_shim(model, xs, ys, p0=None, bounds=None, maxfev=None):
    """Least squares for n_inf * (1 - exp(-lam * x)) with n_inf >= low[0], lam in [low[1], high[1]]."""
    (n_min, lam_min), (_, lam_max) = bounds

    def solve(lam):
        f = 1.0 - np.exp(-lam * xs)
        n_inf = max(float(n_min), float(ys @ f) / float(f @ f))
        return float(((ys - n_inf * f) ** 2).sum()), n_inf

    grid = np.exp(np.linspace(math.log(lam_min), math.log(lam_max), 4000))
    errs = [solve(x)[0] for x in grid]
    i = int(np.argmin(errs))
    lo, hi = grid[max(0, i - 1)], grid[min(len(grid) - 1, i + 1)]
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if solve(a)[0] < solve(b)[0]:
            hi = b
        else:
            lo = a
    lam = (lo + hi) / 2
    return (solve(lam)[1], lam), None


def load_rules(path):
    if importlib.util.find_spec("scipy") is None:
        scipy, opt = types.ModuleType("scipy"), types.ModuleType("scipy.optimize")
        opt.curve_fit, scipy.optimize = curve_fit_shim, opt
        sys.modules.update({"scipy": scipy, "scipy.optimize": opt})
    spec = importlib.util.spec_from_file_location("e7_replay", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ro(path):
    c = sqlite3.connect(f"file:{Path(path).as_posix()}?mode=ro", uri=True, timeout=30)
    c.row_factory = sqlite3.Row
    return c


def known_labels():
    """(topic, normalised URL) -> stored label."""
    lab = json.load(open(EXP / "labels.json", encoding="utf-8"))
    out = {}
    for name, stem, rid in RUNS:
        c = ro(stored_db(stem, rid))
        for r in c.execute("SELECT id, norm_url FROM sources"):
            v = lab.get(f"{name}:{r['id']}")
            if v:
                out[(name, r["norm_url"])] = v
        c.close()
    return out


def load_run():
    c = ro(WORK / "e7_long.db")
    frozen = json.loads((RESULTS / "e7_frozen.json").read_text(encoding="utf-8"))
    plan_text = (RESULTS / "e7_plan.json").read_text(encoding="utf-8")
    if hashlib.sha256(plan_text.encode()).hexdigest() != frozen["plan_sha256"]:
        raise SystemExit("the plan file does not match the frozen hash")
    runs = {r["id"]: dict(r) for r in c.execute("SELECT id, topic, objective FROM runs ORDER BY id")}
    names = dict(zip(runs, [n for n, _, _ in RUNS]))
    queries = [dict(r) for r in c.execute("SELECT * FROM queries ORDER BY priority")]
    attempts = [dict(r) for r in c.execute("SELECT * FROM attempts ORDER BY at")]
    info = {r["id"]: dict(r) for r in c.execute("SELECT id, norm_url, url, title, domain, source_type FROM sources")}
    by_q, snippet = collections.defaultdict(list), {}
    for r in c.execute("SELECT run_id, query_id, source_id, provider, snippet FROM raw_results ORDER BY id"):
        key = r["run_id"] * 10 ** 7 + r["source_id"]
        by_q[r["query_id"]].append((key, r["provider"]))
        if len(r["snippet"] or "") > len(snippet.get(key, "")):
            snippet[key] = r["snippet"]
    subs = collections.defaultdict(list)
    for r in c.execute("SELECT run_id, label FROM subdirections ORDER BY id"):
        subs[r["run_id"]].append(r["label"])
    c.close()
    return frozen, runs, names, queries, attempts, info, by_q, snippet, subs


def label_sources(frozen, runs, names, keys, info, snippet):
    """Stored label when the URL was labelled before, otherwise the frozen proxy (cached)."""
    known = known_labels()
    cache_path = WORK / "e7_proxy_scores.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    text = lambda k: f"{info[k % 10 ** 7]['title'] or ''}. {snippet.get(k, '')}"[:2000]
    hkey = lambda k: f"{k // 10 ** 7}:{hashlib.sha1(text(k).encode()).hexdigest()}"
    todo = [k for k in keys if (names[k // 10 ** 7], info[k % 10 ** 7]["norm_url"]) not in known and hkey(k) not in cache]
    if todo:
        enc = load_reranker(load_profile(None))
        if enc is None:
            raise SystemExit("reranker unavailable")
        for rid in runs:
            sub = [k for k in todo if k // 10 ** 7 == rid]
            if sub:
                for k, s in zip(sub, enc.rerank(runs[rid]["objective"], [text(k) for k in sub], batch_size=16)):
                    cache[hkey(k)] = float(s)
        cache_path.write_text(json.dumps(cache))
    lab, origin = {}, {}
    thr = frozen["proxy"]["threshold"]
    for k in keys:
        stored = known.get((names[k // 10 ** 7], info[k % 10 ** 7]["norm_url"]))
        if stored:
            lab[k], origin[k] = stored, "stored label"
        else:
            lab[k], origin[k] = ("partial" if cache[hkey(k)] >= thr else "irrelevant"), "proxy"
    return lab, origin


def stream(E, queries, by_q, titles, lab, rounds_of):
    """e7_replay rows for a query stream; `rounds_of` maps a query to its round number."""
    qs = [dict(q, iteration=rounds_of(q)) for q in queries]
    return qs, E.build_rows(qs, titles, by_q, lab)


def evaluate(E, rows):
    """All rules with their pre-registered settings on rows whose `iteration` is the round."""
    K = len(rows)
    totals = (sum(r["distinct_useful"] for r in rows), sum(r["strict"] for r in rows), sum(r["useful"] for r in rows))
    rounds = E.make_rounds(rows, "iteration")
    stats = E.round_stats(rounds)
    at = lambda i: None if i is None else stats[i - 1]["last_k"]
    out = {}
    for label, end in (("engine novelty, at round ends", True), ("engine novelty, every query", False)):
        k, _ = E.engine_novelty(rows, **E.PRE["engine_novelty"], at_iteration_end=end)
        out[label] = E.score_stop(rows, k, *totals)
    out["marginal yield 1%, k=2"] = E.score_stop(rows, at(E.r_marginal_yield(stats, **E.PRE["marginal_yield"])), *totals)
    out["budget yield 1/100"] = E.score_stop(
        rows, at(E.r_budget_yield(stats, E.PRE["budget_yield"]["min_yield_per_100"])), *totals)
    idx, trace = E.r_asymptote(stats, **E.PRE["asymptote"])
    out["asymptotic coverage 95%"] = {**E.score_stop(rows, at(idx), *totals), "fit_trace": trace}
    idx, diag = E.r_est_recall(rounds, None, **E.PRE["est_recall"])
    out["estimated recall 95%"] = {**E.score_stop(rows, at(idx), *totals),
                                   "last_recall_lower": diag[-1]["recall_lower"] if diag else None}
    for v in out.values():
        v["passes"] = bool(v["fires"] and v["queries_saved_pct"] >= 20 and v["distinct_useful_lost_pct"] <= 5)
    return out, stats


def shuffled(E, queries, by_q, titles, lab, rounds_of, n=1000, seed=7):
    rnd = random.Random(seed)
    groups = collections.defaultdict(list)
    for q in queries:
        groups[rounds_of(q)].append(q)
    acc = collections.defaultdict(list)
    for _ in range(n):
        order = []
        for g in sorted(groups):
            part = groups[g][:]
            rnd.shuffle(part)
            order += part
        _, rows = stream(E, order, by_q, titles, lab, rounds_of)
        res, _ = evaluate(E, rows)
        for name, v in res.items():
            acc[name].append(v)
    out = {}
    for name, v in acc.items():
        fired = [x for x in v if x["fires"]]
        lost = sorted(x["distinct_useful_lost_pct"] for x in fired)
        out[name] = {"fire_rate": round(len(fired) / n, 3),
                     "median_lost_pct_when_fires": lost[len(lost) // 2] if lost else None,
                     "pass_rate": round(sum(x["passes"] for x in v) / n, 3)}
    return out


def check_shim(E, data):
    """Reproduce the published asymptote traces of the short runs with the replacement solver."""
    published = json.loads((Path(E.__file__).parent / "results" / "e7.json").read_text()) if (
        Path(E.__file__).parent / "results" / "e7.json").exists() else None
    labels = json.load(open(EXP / "labels.json", encoding="utf-8"))
    out = {}
    for name, stem, rid in RUNS:
        qs, titles, by_q, lab = E.load_raw(Path(data), name, f"bench__{stem}.db", rid, labels)
        rows = E.build_rows(qs, titles, by_q, lab)
        idx, trace = E.r_asymptote(E.round_stats(E.make_rounds(rows, "block5")), **E.PRE["asymptote"])
        out[name] = {"fires_round": idx, "trace": trace}
        if published:
            out[name]["published_trace"] = published["runs"][name]["rules"]["asymptote[block5]"]["fit_coverage_trace"]
    print(json.dumps(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rules", required=True)
    ap.add_argument("--check-shim")
    ap.add_argument("--permutations", type=int, default=1000)
    a = ap.parse_args()
    E = load_rules(a.rules)
    if a.check_shim:
        return check_shim(E, a.check_shim)

    frozen, runs, names, queries, attempts, info, by_q, snippet, subs = load_run()
    done = [q for q in queries if q["status"] == "done"]
    keys = sorted({k for q in done for k, _ in by_q[q["id"]]})
    lab, origin = label_sources(frozen, runs, names, keys, info, snippet)
    titles = {k: info[k % 10 ** 7]["title"] for k in keys}

    providers = list(frozen["quota_per_block"])
    complete = [p for p in providers if all(q["status"] == "done" for q in queries if q["provider"] == p)]
    out = {"queries": {"planned": len(queries), **collections.Counter(q["status"] for q in queries)},
           "providers_complete": complete,
           "labels": dict(collections.Counter(origin.values())),
           "providers": {}, "blocks": [], "rules": {}}

    errors = collections.defaultdict(collections.Counter)
    for t in attempts:
        if t["error"]:
            errors[t["provider"]][t["error"][:60]] += 1
    for p in providers:
        sub = [q for q in queries if q["provider"] == p]
        tries = [t for t in attempts if t["provider"] == p]
        engines = collections.Counter()
        for t in tries:
            engines.update(json.loads(t["engines"] or "{}"))
        out["providers"][p] = {
            **collections.Counter(q["status"] for q in sub), "attempts": len(tries),
            "failed_attempts": sum(bool(t["error"]) for t in tries),
            "request_seconds": round(sum(t["seconds"] for t in tries)),
            "errors": dict(errors[p].most_common(4)),
            **({"results_by_engine": dict(engines.most_common())} if p.startswith("searxng") else {})}
    out["wall_clock_minutes"] = round((attempts[-1]["at"] - attempts[0]["at"]) / 60, 1)

    # per block, in plan order
    _, rows = stream(E, done, by_q, titles, lab, lambda q: q["iteration"])
    seen_keys = set()
    row_of = dict(zip([q["id"] for q in done], rows))
    emb = get_embedder("auto")
    min_ind = int(load_profile(None)["stop"]["cell_min_independent"])
    intents = load_profile(None)["plan"]["intents"]
    sub_vecs = {rid: emb.encode([subdirection_query_text(runs[rid]["topic"], s) for s in subs[rid]]) for rid in runs}
    cells = collections.defaultdict(set)
    covered = 0
    for block in range(1, frozen["blocks"] + 1):
        qs = [q for q in done if q["iteration"] == block]
        b = collections.Counter()
        by_provider = collections.Counter()
        for q in qs:
            r = row_of[q["id"]]
            results = [k for k, _ in by_q[q["id"]]]
            b["results"] += len(results)
            b["new_sources"] += r["screened"]
            b["repeat_results"] += len(results) - r["screened"]
            b["useful_new"] += r["useful"]
            b["distinct_useful_new"] += r["distinct_useful"]
            b["useful_new_by_stored_label"] += sum(origin[k] == "stored label" for k in r["useful_ids"])
            by_provider[q["provider"]] += r["distinct_useful"]
            for k in r["useful_ids"]:
                key = title_key(titles[k]) or str(k)
                b["same_work_other_url"] += (k // 10 ** 7, key) in seen_keys
                seen_keys.add((k // 10 ** 7, key))
                i = info[k % 10 ** 7]
                text = f"{i['title'] or ''}. {snippet.get(k, '')}"
                rid = k // 10 ** 7
                v = emb.encode([text])[0]
                sims = [float(np.dot(v, s)) for s in sub_vecs[rid]]
                sub = max(range(len(sims)), key=sims.__getitem__)
                for intent in coverage.detect_intents(text, i["source_type"]):
                    if intent in intents:
                        cells[(rid, sub, intent)].add(i["domain"])
        now = sum(len(v) >= min_ind for v in cells.values())
        planned = [q for q in queries if q["iteration"] == block]
        ids = {q["id"] for q in planned}
        out["blocks"].append({
            "block": block, "done": len(qs), "failed": sum(q["status"] == "failed" for q in planned),
            "pending": sum(q["status"] == "pending" for q in planned), **b,
            "yield_pct": round(100 * b["distinct_useful_new"] / b["new_sources"], 1) if b["new_sources"] else None,
            "coverage_cells_of_147": now, "coverage_gain": now - covered,
            "distinct_useful_by_provider": dict(by_provider),
            "failed_attempts": sum(bool(t["error"]) for t in attempts if t["query_id"] in ids),
            "request_seconds": round(sum(t["seconds"] for t in attempts if t["query_id"] in ids))})
        covered = now

    # stopping rules
    for panel, members in (("all finished queries", providers), ("providers complete in every block", complete)):
        sel = [q for q in done if q["provider"] in members]
        if not sel:
            continue
        result = {}
        rnd = lambda q: q["iteration"]
        res, stats = evaluate(E, stream(E, sel, by_q, titles, lab, rnd)[1])
        result["whole stream, 50-query blocks"] = {
            "queries": len(sel), "rounds": len(stats), "rules": res,
            "round_yield_pct": [round(100 * s["yield"], 1) for s in stats],
            "shuffled_within_block": shuffled(E, sel, by_q, titles, lab, rnd, a.permutations)}
        for rid, name in names.items():
            mine = [q for q in sel if q["run_id"] == rid]
            position = {q["id"]: i for i, q in enumerate(mine)}
            res, stats = evaluate(E, stream(E, mine, by_q, titles, lab, lambda q: position[q["id"]] // 50 + 1)[1])
            result[f"{name}, 50-query rounds"] = {"queries": len(mine), "rounds": len(stats), "rules": res,
                                                  "round_yield_pct": [round(100 * s["yield"], 1) for s in stats]}
        out["rules"][panel] = result

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "e7_report.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("queries", "providers_complete", "labels", "wall_clock_minutes")}))
    for b in out["blocks"]:
        print({k: v for k, v in b.items() if k != "distinct_useful_by_provider"})
    for panel, res in out["rules"].items():
        for scope, v in res.items():
            print("==", panel, "|", scope, "| queries", v["queries"], "| yield", v["round_yield_pct"])
            for n, r in v["rules"].items():
                print(f"   {n:32} fires={r['fires']!s:5} k={r['k_stop']} saved={r['queries_saved_pct']} "
                      f"lost={r['distinct_useful_lost']} ({r['distinct_useful_lost_pct']}%) passes={r['passes']}")


if __name__ == "__main__":
    main()
