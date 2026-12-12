"""E4 exploratory add-on: oracle page-type routing and relative (%) deltas. Uses predictions written by
e4_wcxb.py run. 'Oracle' = the WCXB page type is known, which the engine does not know; this is an upper
bound for a type-aware choice. Routes are chosen on dev only and then applied unchanged to test.

    python e4_routing.py --data DIR --out DIR
"""
import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e4_wcxb import combine, truth, word_f1  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--data", type=Path, required=True)
ap.add_argument("--out", type=Path, required=True)
a = ap.parse_args()


def load(split):
    gt = truth(a.data, split)
    p = {n: json.loads((a.out / f"{split}_{n}.json").read_text())["pred"] for n in ("ours", "resiliparse", "traf_recall")}
    return gt, p


def f1s(pred, gt):
    return {k: word_f1(pred[k], g["text"])[2] for k, g in gt.items()}


gtd, pd = load("dev")
cand = {"longest(ours,resiliparse)": combine(pd["ours"], pd["resiliparse"], "longest"),
        "resiliparse": pd["resiliparse"], "traf_recall": pd["traf_recall"]}
by = defaultdict(list)
for k, g in gtd.items():
    by[g["type"]].append(k)
base = f1s(pd["ours"], gtd)
route = {}                      # per type: best candidate on dev if it beats ours by >= 1 F1 point, else ours
for t, ks in by.items():
    best, bd = "ours", 0.01
    for n, pr in cand.items():
        f = f1s(pr, gtd)
        d = statistics.mean(f[k] - base[k] for k in ks)
        if d >= bd:
            best, bd = n, d
    route[t] = best
print("route chosen on dev:", route)


def routed(gt, p):
    alt = {"longest(ours,resiliparse)": combine(p["ours"], p["resiliparse"], "longest"),
           "resiliparse": p["resiliparse"], "traf_recall": p["traf_recall"], "ours": p["ours"]}
    return {k: alt[route[g["type"]]][k] for k, g in gt.items()}


for split in ("dev", "test"):
    gt, p = load(split)
    b = f1s(p["ours"], gt)
    r = f1s(routed(gt, p), gt)
    print(f"{split}: ours {statistics.mean(b.values()):.3f}  oracle-routed {statistics.mean(r.values()):.3f}")
    for t in sorted({g['type'] for g in gt.values()}):
        ks = [k for k, g in gt.items() if g["type"] == t]
        print(f"   {t:14s} ours {statistics.mean(b[k] for k in ks):.3f} routed {statistics.mean(r[k] for k in ks):.3f} ({route[t]})")
    # relative changes of the main variants
    for n in ("resiliparse", "traf_recall"):
        f = f1s(p[n], gt)
        print(f"   {n}: {100 * (statistics.mean(f.values()) / statistics.mean(b.values()) - 1):+.1f}% F1 vs ours")
