"""E4 (portable, Linux/Windows): extractors compared on WCXB with the benchmark's own metric.

  run <extractor> <split> [--data DIR] [--out DIR]   one extractor, one split, one process, one thread
  score <split> [--data DIR] [--out DIR] [--json F]  scores, paired bootstrap CIs, combinations

Differences from e4_extract.py (which was written for the Windows PC and never completed a run):
  * no Windows-only calls (peak memory from resource.getrusage)
  * the metric functions are copies of WCXB evaluate.py (tokenize, word_f1, snippet_check); an empty
    'with'/'without' list counts as 1.0, exactly as there
  * paired bootstrap confidence intervals against the current engine ("ours") per page type
  * the engine is imported from validated/ read-only (sys.path), never modified

Decision rule fixed before the first run (HANDOFF.md thresholds, with "no loss" made numeric):
  GO for a candidate X only if, on WCXB dev, mean F1(X) - mean F1(ours) is
    >= +0.03 on forum AND >= +0.03 on documentation, AND
    >= -0.005 on article.
  The held-out test split is run once afterwards to confirm; it is not used to choose anything.
"""
import argparse
import gzip
import json
import random
import re
import resource
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DEFAULT_DATA = Path("/home/user/murrough-foley/web-content-extraction-benchmark")
DEFAULT_OUT = Path(__file__).resolve().parent / "e4_results"
MIN_WORDS = 120                      # the engine's "short text" threshold
ENGINE_SRC = REPO / "validated"      # read-only import of the current engine


# ---- metric: copies of WCXB evaluate.py -------------------------------------------------------
def tokenize(text):
    return re.findall(r"\w+", text.lower()) if text else []


def word_f1(pred, ref):
    p, r = tokenize(pred), tokenize(ref)
    if not r:
        return (1.0, 1.0, 1.0) if not p else (0.0, 0.0, 0.0)
    if not p:
        return (0.0, 0.0, 0.0)
    o = sum((Counter(p) & Counter(r)).values())
    prec, rec = o / len(p), o / len(r)
    return prec, rec, (2 * prec * rec / (prec + rec) if prec + rec else 0.0)


def snippet_check(text, snippets):
    if not snippets:
        return 1.0
    low = text.lower()
    return sum(s.lower() in low for s in snippets) / len(snippets)


def page_type(d):
    pt = (d.get("_internal") or {}).get("page_type", {})
    pt = pt.get("primary", "article") if isinstance(pt, dict) else (pt or "article")
    return "collection" if pt == "category" else pt


def truth(data, split):
    out = {}
    for f in sorted((data / split / "ground-truth").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        gt = d.get("ground_truth") or {}
        if not isinstance(gt, dict):
            continue
        out[f.stem] = {"text": gt.get("main_content") or "", "with": gt.get("with") or [],
                       "without": gt.get("without") or [], "url": d.get("url", ""), "type": page_type(d)}
    return out


def html_of(data, split, fid):
    raw = gzip.decompress((data / split / "html" / f"{fid}.html.gz").read_bytes())
    return raw.decode("utf-8", errors="replace")


# ---- extractors -------------------------------------------------------------------------------
def extractor(name):
    if name == "ours":     # the engine's own function, as the engine calls it
        sys.path.insert(0, str(ENGINE_SRC))
        from rengine.extract import extract_html
        return lambda h, u, t: extract_html(h, u, include_comments=t in ("article", "forum"))[0]
    if name.startswith("traf_"):
        import trafilatura
        extra = {"traf_recall": {"favor_recall": True}, "traf_precision": {"favor_precision": True},
                 "traf_comments": {}, "traf_nofallback": {"no_fallback": True}}[name]

        def run(h, u, t):
            r = trafilatura.bare_extraction(h, url=u, include_tables=True, with_metadata=True,
                                            include_comments=name == "traf_comments" or t in ("article", "forum"),
                                            **extra)
            if r is None:
                return ""
            r = r.as_dict() if hasattr(r, "as_dict") else r
            return "\n\n".join(x for x in (r.get("text"), r.get("comments")) if x)
        return run
    if name in ("resiliparse", "resiliparse_alt", "resiliparse_page"):
        from resiliparse.extract.html2text import extract_plain_text
        kw = {"resiliparse": dict(main_content=True, alt_texts=False),
              "resiliparse_alt": dict(main_content=True, alt_texts=True),      # library default for alt text
              "resiliparse_page": dict(main_content=False, alt_texts=False)}[name]   # floor: whole page
        return lambda h, u, t: extract_plain_text(h, **kw)
    if name == "readability":
        from lxml import html as lh
        from readability import Document

        def run(h, u, t):
            s = Document(h, url=u or None).summary(html_partial=True)
            return " ".join(lh.fromstring(s).itertext()) if s.strip() else ""
        return run
    if name == "noop_import":     # memory baseline: interpreter + imports only
        import trafilatura, readability  # noqa
        from resiliparse.extract.html2text import extract_plain_text  # noqa
        return lambda h, u, t: ""
    raise SystemExit(f"unknown extractor {name}")


def peak_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024      # Linux: KiB


def run(name, split, data, out):
    gt = truth(data, split)
    fn = extractor(name)
    base_mb = peak_mb()
    pred, ms, errors, empty = {}, [], 0, 0
    wall, cpu = time.perf_counter(), time.process_time()
    for fid, g in gt.items():
        h = html_of(data, split, fid)
        t = time.perf_counter()
        try:
            pred[fid] = fn(h, g["url"], g["type"]) or ""
        except Exception as e:
            pred[fid], errors = "", errors + 1
            print("error", fid, repr(e)[:120], file=sys.stderr)
        ms.append((time.perf_counter() - t) * 1000)
        empty += not pred[fid].strip()
    ms_sorted = sorted(ms)
    stats = {"pages": len(gt), "wall_s": round(time.perf_counter() - wall, 1),
             "cpu_s": round(time.process_time() - cpu, 1), "median_ms": round(statistics.median(ms), 1),
             "p95_ms": round(ms_sorted[int(len(ms) * .95)], 1), "max_ms": round(ms_sorted[-1], 1),
             "peak_rss_mb": round(peak_mb()), "rss_after_import_mb": round(base_mb),
             "errors": errors, "empty_outputs": empty}
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{split}_{name}.json").write_text(json.dumps({"stats": stats, "pred": pred}), encoding="utf-8")
    print(name, split, stats)


# ---- scoring ----------------------------------------------------------------------------------
def combine(a, b, rule):
    out = {}
    for k in a:
        x, y = a[k], b[k]
        if rule == "fallback":      # engine text if long enough, otherwise the alternative if longer
            out[k] = y if len(x.split()) < MIN_WORDS and len(y.split()) > len(x.split()) else x
        else:                       # longest of the two
            out[k] = y if len(y.split()) > len(x.split()) else x
    return out


def boot_ci(diffs, n=10000, seed=1):
    rnd = random.Random(seed)
    m = len(diffs)
    means = sorted(sum(diffs[rnd.randrange(m)] for _ in range(m)) / m for _ in range(n))
    return means[int(n * .025)], means[int(n * .975)]


def score(split, data, out, json_out=None):
    gt = truth(data, split)
    runs = {f.stem[len(split) + 1:]: json.loads(f.read_text(encoding="utf-8"))
            for f in sorted(out.glob(f"{split}_*.json"))}
    runs.pop("noop_import", None)
    preds = {n: d["pred"] for n, d in runs.items()}
    for other in ("resiliparse", "traf_recall", "readability"):
        if other in preds and "ours" in preds:
            preds[f"ours>{other} (fallback<{MIN_WORDS}w)"] = combine(preds["ours"], preds[other], "fallback")
            preds[f"longest(ours,{other})"] = combine(preds["ours"], preds[other], "longest")
    by = defaultdict(list)
    for k, g in gt.items():
        by[g["type"]].append(k)
    types = sorted(by, key=lambda t: -len(by[t]))
    sc = {}
    for name, pr in preds.items():
        sc[name] = {k: dict(zip(("p", "r", "f1"), word_f1(pr[k], g["text"])),
                            with_=snippet_check(pr[k], g["with"]), without=snippet_check(pr[k], g["without"]))
                    for k, g in gt.items()}
    mean = lambda name, key, ks: statistics.mean(sc[name][k][key] for k in ks)
    allk = list(gt)
    report = {"split": split, "n": len(gt), "types": {t: len(by[t]) for t in types}, "variants": {}}
    print(f"\n## {split}: {len(gt)} pages | " + ", ".join(f"{t} {len(by[t])}" for t in types))
    print("\n| variant | F1 | precision | recall | with | without (lower is better) | better/worse pages (>0.05 F1) | " +
          " | ".join(types) + " |")
    print("|" + "---|" * (7 + len(types)))
    for name in preds:
        up = sum(sc[name][k]["f1"] - sc["ours"][k]["f1"] > .05 for k in allk)
        down = sum(sc["ours"][k]["f1"] - sc[name][k]["f1"] > .05 for k in allk)
        row = {"f1": mean(name, "f1", allk), "p": mean(name, "p", allk), "r": mean(name, "r", allk),
               "with": mean(name, "with_", allk), "without": mean(name, "without", allk),
               "better": up, "worse": down, "by_type": {t: mean(name, "f1", by[t]) for t in types}}
        report["variants"][name] = row
        print(f"| {name} | {row['f1']:.3f} | {row['p']:.3f} | {row['r']:.3f} | {row['with']:.1%} | "
              f"{row['without']:.1%} | {up}/{down} | " + " | ".join(f"{row['by_type'][t]:.3f}" for t in types) + " |")
    print("\nPaired difference to ours in F1 points (95% bootstrap CI), per page type:")
    print("\n| variant | all | " + " | ".join(types) + " |")
    print("|" + "---|" * (2 + len(types)))
    for name in preds:
        if name == "ours":
            continue
        cells, rep = [], {}
        for label, ks in [("all", allk)] + [(t, by[t]) for t in types]:
            d = [sc[name][k]["f1"] - sc["ours"][k]["f1"] for k in ks]
            lo, hi = boot_ci(d)
            m = statistics.mean(d)
            rep[label] = (m, lo, hi)
            cells.append(f"{m * 100:+.1f} [{lo * 100:+.1f}, {hi * 100:+.1f}]")
        report["variants"][name]["delta"] = rep
        print(f"| {name} | " + " | ".join(cells) + " |")
    print("\nResources (one process, one thread, per extractor):")
    for name, d in runs.items():
        print("-", name, d["stats"])
    report["resources"] = {n: d["stats"] for n, d in runs.items()}
    if json_out:
        Path(json_out).write_text(json.dumps(report, indent=1), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "score"])
    ap.add_argument("args", nargs="+")
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    if a.cmd == "run":
        run(a.args[0], a.args[1], a.data, a.out)
    else:
        score(a.args[0], a.data, a.out, a.json)
