"""E4: extractorul nostru fata de alternative, pe WCXB (aceleasi pagini, aceeasi masura).

  run <nume> <split>   extrage toate paginile cu un extractor (un proces per extractor)
  score <split>        scor, inclusiv combinatiile calculate din rezultatele salvate

Metrica e cea din evaluate.py al WCXB (F1 pe cuvinte, fragmente obligatorii si interzise),
rescrisa aici. Praguri fixate inainte de rulare: +3 F1 pe forum si documentatie, fara pierdere
pe articole."""
import gzip
import json
import re
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import os
DATA = Path(os.environ.get("WCXB_DATA", ROOT / "experiments" / "oss" / "wcxb" / "data"))
OUT = Path(os.environ.get("WCXB_OUT", ROOT / "experiments" / "oss" / "wcxb" / "pred"))
MIN_WORDS = 120           # pragul motorului pentru "text scurt"


def truth(split):
    out = {}
    for f in sorted((DATA / split / "ground-truth").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        gt = d.get("ground_truth") or {}
        pt = (d.get("_internal") or {}).get("page_type", {})
        pt = pt.get("primary", "article") if isinstance(pt, dict) else pt or "article"
        out[f.stem] = {"text": gt.get("main_content") or "", "with": gt.get("with") or [],
                       "without": gt.get("without") or [], "url": d.get("url", ""),
                       "type": "collection" if pt == "category" else pt}
    return out


def html_of(split, fid):
    base = DATA / split / "html" / f"{fid}.html"
    raw = gzip.decompress(Path(f"{base}.gz").read_bytes()) if Path(f"{base}.gz").exists() else base.read_bytes()
    return raw.decode("utf-8", errors="replace")


def extractor(name):
    """(functie(html, url, tip) -> text)"""
    if name == "ours":                       # exact functia motorului; comentarii ca in motor
        from rengine.extract import extract_html
        return lambda h, u, t: extract_html(h, u, include_comments=t in ("article", "forum"))[0]
    if name in ("traf_recall", "traf_precision", "traf_comments"):
        import trafilatura
        extra = {"traf_recall": {"favor_recall": True}, "traf_precision": {"favor_precision": True},
                 "traf_comments": {}}[name]

        def run(h, u, t):
            r = trafilatura.bare_extraction(h, url=u, include_tables=True, with_metadata=True,
                                            include_comments=name == "traf_comments" or
                                            t in ("article", "forum"), **extra)
            if r is None:
                return ""
            r = r.as_dict() if hasattr(r, "as_dict") else r
            return "\n\n".join(x for x in (r.get("text"), r.get("comments")) if x)
        return run
    if name == "resiliparse":
        from resiliparse.extract.html2text import extract_plain_text
        return lambda h, u, t: extract_plain_text(h, main_content=True, alt_texts=False)
    if name == "readability":
        from lxml import html as lh
        from readability import Document

        def run(h, u, t):
            s = Document(h, url=u or None).summary(html_partial=True)
            return " ".join(lh.fromstring(s).itertext()) if s.strip() else ""
        return run
    raise SystemExit(f"extractor necunoscut: {name}")


def peak_mb():
    """Varf de memorie al procesului (Windows: psapi; Linux/Mac: resource)."""
    if sys.platform == "win32":
        import ctypes
        from ctypes import wintypes

        class _Mem(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + \
                [(n, ctypes.c_size_t) for n in ("peak", "ws", "a", "b", "c", "d", "e", "f")]
        k, p = ctypes.WinDLL("kernel32"), ctypes.WinDLL("psapi")
        k.GetCurrentProcess.restype = wintypes.HANDLE
        p.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(_Mem), wintypes.DWORD]
        m = _Mem(cb=ctypes.sizeof(_Mem))
        p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(m), m.cb)
        return m.peak / 2 ** 20
    import resource
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return r / 2 ** 20 if sys.platform == "darwin" else r / 1024


def run(name, split):
    gt = truth(split)
    fn = extractor(name)
    pred, ms, errors = {}, [], 0
    wall, cpu = time.perf_counter(), time.process_time()
    for fid, g in gt.items():
        h = html_of(split, fid)
        t = time.perf_counter()
        try:
            pred[fid] = fn(h, g["url"], g["type"]) or ""
        except Exception:
            pred[fid], errors = "", errors + 1
        ms.append((time.perf_counter() - t) * 1000)
    res = {"pages": len(gt), "seconds": round(time.perf_counter() - wall, 1),
           "cpu_seconds": round(time.process_time() - cpu, 1), "median_ms": round(statistics.median(ms), 1),
           "p95_ms": round(sorted(ms)[int(len(ms) * .95)], 1), "peak_mb": round(peak_mb()), "errors": errors}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{split}_{name}.json").write_text(json.dumps({"stats": res, "pred": pred}), encoding="utf-8")
    print(name, split, res)


def tokens(s):
    return re.findall(r"\w+", (s or "").lower())


def page_scores(pred, g):
    p, r = Counter(tokens(pred)), Counter(tokens(g["text"]))
    if not r:
        f = prec = rec = float(not p)
    elif not p:
        f = prec = rec = 0.0
    else:
        o = sum((p & r).values())
        prec, rec = o / sum(p.values()), o / sum(r.values())
        f = 2 * prec * rec / (prec + rec) if o else 0.0
    low = (pred or "").lower()
    share = lambda xs: sum(x.lower() in low for x in xs) / len(xs) if xs else None
    return {"f1": f, "p": prec, "r": rec, "with": share(g["with"]), "without": share(g["without"])}


def combine(a, b, rule):
    out = {}
    for k in a:
        x, y = a[k], b[k]
        if rule == "fallback":
            out[k] = y if len(x.split()) < MIN_WORDS and len(y.split()) > len(x.split()) else x
        else:                                               # "longest"
            out[k] = y if len(y.split()) > len(x.split()) else x
    return out


def score(split):
    gt = truth(split)
    runs = {f.stem[len(split) + 1:]: json.loads(f.read_text(encoding="utf-8"))
            for f in sorted(OUT.glob(f"{split}_*.json"))}
    preds = {n: d["pred"] for n, d in runs.items()}
    for other in ("traf_recall", "resiliparse", "readability"):
        if other in preds:
            preds[f"ours>{other}"] = combine(preds["ours"], preds[other], "fallback")
            preds[f"max(ours,{other})"] = combine(preds["ours"], preds[other], "longest")
    types = sorted({g["type"] for g in gt.values()}, key=lambda t: -sum(g["type"] == t for g in gt.values()))
    base = {k: page_scores(preds["ours"][k], g) for k, g in gt.items()}
    print(f"{split}: {len(gt)} pagini | " + ", ".join(f"{t} {sum(g['type'] == t for g in gt.values())}" for t in types))
    print("varianta | F1 | precizie | recall | obligatorii | interzise | mai bine/mai rau (pagini, >0.05 F1) | " +
          " | ".join(types))
    for name, pr in preds.items():
        sc = {k: page_scores(pr[k], g) for k, g in gt.items()}
        mean = lambda key, ks=None: statistics.mean(v for v in (sc[k][key] for k in (ks or sc)) if v is not None)
        by = defaultdict(list)
        for k, g in gt.items():
            by[g["type"]].append(k)
        up = sum(sc[k]["f1"] - base[k]["f1"] > .05 for k in gt)
        down = sum(base[k]["f1"] - sc[k]["f1"] > .05 for k in gt)
        print(f"{name} | {mean('f1'):.3f} | {mean('p'):.3f} | {mean('r'):.3f} | {mean('with'):.1%} | "
              f"{mean('without'):.1%} | {up}/{down} | " + " | ".join(f"{mean('f1', by[t]):.3f}" for t in types))
    for name, d in runs.items():
        print("resurse", name, d["stats"])


if __name__ == "__main__":
    run(sys.argv[2], sys.argv[3]) if sys.argv[1] == "run" else score(sys.argv[2])
