"""Measure the stored review batches (no LLM, no network, read-only).

Usage: python -I measure_review_batches.py <repo_root>

Reads validated/bench/out_v4/**/llm/review_NN.md (prompts) and review_NN.answer.md (answers)
and reports, per source: characters in each part of the prompt entry, and the characters of the
answer split into scores, note and claims. These are the inputs of the token model in
02-TOKEN-ESTIMATES.md. Nothing here calls a model.
"""
import json
import re
import statistics as st
import sys
from pathlib import Path

root = Path(sys.argv[1])
files = sorted((root / "validated/bench/out_v4").glob("**/llm/review_[0-9][0-9].md"))
files = [f for f in files if not f.name.endswith(".answer.md")]

ENTRY_START = re.compile(r"^\[(\d+)\] ", re.M)
rows, head_chars, calls = [], [], 0
ans_rows = []
for f in files:
    txt = f.read_text(encoding="utf-8")
    m = re.search(r"LOT \d+/\d+ \(cercetarea #\d+, sarcina review\)\n\n", txt)
    head, body = txt[:m.end()], txt[m.end():]
    head_chars.append(len(head))
    calls += 1
    for ent in body.split("\n\n---\n\n"):
        ent = re.sub(r"^-{3}\n\n", "", ent)
        mm = re.match(r"\[(\d+)\] (.*)\nURL: (.*)\nTip: (.*)\nPasajele cele mai relevante pentru obiectiv:\n",
                      ent, re.S)
        if not mm:
            continue
        sid, title, url, tip = mm.groups()
        excerpt = ent[mm.end():]
        rows.append(dict(file=str(f.relative_to(root)), id=int(sid), title=len(title), url=len(url),
                         tip=len(tip), excerpt=len(excerpt), whole=len(ent) + 7))
    a = f.with_name(f.name.replace(".md", ".answer.md"))
    if a.exists():
        at = a.read_text(encoding="utf-8")
        blocks = re.findall(r"```(?:json)?\s*(.*?)```", at, re.S) or [at]
        for b in blocks:
            try:
                items = json.loads(b)
            except ValueError:
                continue
            for it in items:
                claims = it.get("claims") or []
                cj = json.dumps(claims, ensure_ascii=False, indent=2)
                ans_rows.append(dict(whole=len(json.dumps(it, ensure_ascii=False, indent=2)),
                                     claims=len(cj), n_claims=len(claims),
                                     note=len(it.get("note", ""))))

def s(name, xs):
    xs = sorted(xs)
    print(f"{name:34s} n={len(xs):4d} mean={st.mean(xs):8.1f} median={st.median(xs):8.1f} "
          f"p10={xs[len(xs)//10]:7d} p90={xs[(len(xs)*9)//10]:7d} sum={sum(xs)}")

print(f"review batches: {calls}; sources: {len(rows)}; answer items: {len(ans_rows)}")
s("prompt header chars per call", head_chars)
for k in ("title", "url", "tip", "excerpt", "whole"):
    s(f"entry {k} chars", [r[k] for r in rows])
s("answer item chars (whole)", [r["whole"] for r in ans_rows])
s("answer claims chars", [r["claims"] for r in ans_rows])
s("answer note chars", [r["note"] for r in ans_rows])
s("claims per source", [r["n_claims"] for r in ans_rows])
meta = sum(r["url"] + r["tip"] + 5 + 6 for r in rows)  # URL:/Tip: labels included, approx
print("metadata (URL+Tip lines) chars removed by metadata-only masking:", meta,
      f"= {meta/ sum(r['whole'] for r in rows):.1%} of entry chars")
# title leak check: how many titles carry a platform or site suffix
pat = re.compile(r" [:|\-–—] ?(r/\w+|reddit|youtube|medium|wikipedia|[\w.]+\.(com|org|net|io|edu))\b", re.I)
print("titles with platform/site suffix pattern:",
      sum(1 for f in files for t in re.findall(r"^\[\d+\] (.*)$", f.read_text(encoding='utf-8'), re.M)
          if pat.search(t)))

# in-text leakage patterns inside the excerpts that metadata masking alone would not remove
leak = {
    "reddit handle/subreddit (u/, r/)": r"\b(u|r)/[A-Za-z0-9_]{2,}",
    "popularity counters (points, comments, upvotes, views, likes, subscribers, followers)":
        r"\b\d[\d,.]*\s?[kKmM]?\s+(points?|comments?|upvotes?|views?|likes?|subscribers?|followers?|shares?|claps?)\b",
    "'Posted by' / 'by <name>' bylines": r"\b(Posted by|Written by|Reviewed by|Medically reviewed by)\b",
    "affiliation phrases (University, Institute, Department of)": r"\b(University of|Department of|Institute of|School of Medicine)\b",
    "credential strings (MD, PhD, RD, Dr.)": r"\b(M\.?D\.?|Ph\.?D\.?|RDN?|Dr\.)(?=[\s,.)])",
    "sponsor/affiliate language": r"\b(sponsored|affiliate|commission|use code|discount code|partner link)\b",
}
alltxt = []
for f in files:
    t = f.read_text(encoding="utf-8")
    alltxt.append(t)
corpus = "\n".join(alltxt)
print("\nin-text leak patterns (count of matches / entries containing at least one):")
ents = [e for t in alltxt for e in t.split("\n\n---\n\n")]
for k, pat_s in leak.items():
    pr = re.compile(pat_s)
    print(f"  {k}: {len(pr.findall(corpus))} matches, {sum(1 for e in ents if pr.search(e))} entries")
