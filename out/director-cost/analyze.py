"""Director cost breakdown and offline query-plan counterfactuals for one saved full run. No model calls.
usage: analyze.py RUN_DIR GOLD_JSON OUT_DIR   (needs rengine on PYTHONPATH for urlnorm / scoping / SKILL.md)"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from rengine.director.sac.urlnorm import norm_url
from rengine.director.sac import loop as L
from rengine.director.sac.session import skill_text
from rengine.director import scoping as SC

RUN, GOLD, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
TOTAL = 507084; TURNS = 20; OBS_CAP = 6000; KEEP = 6
rows = [json.loads(l) for l in (RUN / "sac.jsonl").open(encoding="utf-8")]
col = json.load(open(RUN / "collection.json", encoding="utf-8"))
# ---- program structure: calls between program_start and program_end
progs, cur = [], None
for r in rows:
    if r["type"] == "program_start": cur = {"n": r["n"], "code": r["code"], "calls": []}; progs.append(cur)
    elif r["type"] == "call" and cur is not None: cur["calls"].append(r)
google_rows = list(csv.DictReader(open(RUN / "google.csv", encoding="utf-8-sig")))
def doi_url(d): return "https://doi.org/" + d.lower() if d else None
# URL -> list of (program index, call idx, provider, query)
found = defaultdict(list)
def add(url, pi, ci, prov, q):
    if url: found[norm_url(url)].append((pi, ci, prov, q))
gq = {}                                               # google query -> (program, call idx)
per_prog = []
for pi, p in enumerate(progs, 1):
    st = Counter(); qs = []; prov = Counter(); urls_before = len(found)
    for ci, c in enumerate(p["calls"]):
        a, res = c["args"], c["result"]
        st[c["name"]] += 1
        if c["name"] == "search":
            qs.append((a.get("provider"), a.get("query"))); prov[a.get("provider")] += 1
            for it in (res.get("results") or []): add(it.get("url"), pi, ci, a.get("provider"), a.get("query"))
        elif c["name"] == "collect":
            qs.append(("google", a.get("query"))); prov["google"] += 1; gq.setdefault(a.get("query"), (pi, ci))
        elif c["name"] == "fetch":
            add(a.get("url"), pi, ci, "fetch", None)
    per_prog.append({"program": pi, "code_chars": len(p["code"]), "calls": dict(st), "queries": len(qs), "providers": dict(prov),
                     "first_query": qs[0] if qs else None, "queries_list": qs})
for r in google_rows:                                   # async Google rows, attributed to the program that queued the query
    for o in json.loads(r["origins"]):
        pi, ci = gq.get(o.get("query"), (None, None))
        if pi: add(r["url"], pi, ci, "google", o.get("query"))
        if r.get("pdf_url"): add(r["pdf_url"], pi or 0, ci or 0, "google", o.get("query"))
sq = {}
for pi, p in enumerate(progs, 1):
    for c in p["calls"]:
        if c["name"] == "scholar_request":
            for q in c["args"].get("queries", []): sq.setdefault(q, pi)
scholar_unmapped = 0
for it in json.load(open(RUN / "workspace" / "scholar.json", encoding="utf-8")):
    pi = sq.get(it.get("query"))
    if pi is None: scholar_unmapped += 1; add(it.get("url"), 0, 0, "scholar_pre", it.get("query"))   # exported before the run: not found by this director
    else: add(it.get("url"), pi, 0, "scholar", it.get("query"))
# ---- token model
def tok(chars, cpt=3.7): return chars / cpt
task_text = Path(sys.argv[4]).read_text(encoding="utf-8") if len(sys.argv) > 4 else ""
head_chars = len(L.SYSTEM) + len(skill_text()) + len("\n\n## Task\n") + len(task_text) + 485 * 3.7   # + scoping block (485 tokens)
scoping_prompt = SC.build_prompt(task_text, task_text, "B"); sc_tok = tok(len(scoping_prompt))
overhead = max(0.0, 5266 - sc_tok)                                                          # claude -p fixed cost, from the scoping call
def simulate(f, detail=False, KEEP=KEEP, turns=TURNS):
    hist, out, tot_in, tot_out, rec = [], 0, 0, 0, []
    for t in range(1, turns + 1):
        body = hist if len(hist) <= KEEP * 2 else [h if h <= 700 else 500 for h in hist[:-KEEP * 2]] + hist[-KEEP * 2:]
        hist_chars = sum(body)
        inp = overhead + tok(head_chars) + tok(hist_chars) + 60
        reply_chars = per_prog[t - 1]["code_chars"] + 120 if t <= len(per_prog) else 400
        outp = tok(reply_chars, 3.3) * 1.2                                                  # + planning text
        rec.append({"turn": t, "head": tok(head_chars), "overhead": overhead, "history": tok(hist_chars), "output": outp, "input": inp})
        tot_in += inp; tot_out += outp
        hist.append(reply_chars); hist.append(f * OBS_CAP + 40)
    return (tot_in + tot_out, rec) if detail else tot_in + tot_out
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if simulate(mid) < TOTAL: lo = mid
    else: hi = mid
f = (lo + hi) / 2; cap_total = simulate(1.0)
tot, rec = simulate(f, True)
cum = 0
for r in rec: cum += r["input"] + r["output"]; r["cum"] = cum
gap = TOTAL - tot
comp = {"unexplained_gap (reported minus model; likely hidden reasoning/planning output, longer prompts, token-ratio error)": gap, "cli_overhead": sum(r["overhead"] for r in rec), "fixed_head_resent": sum(r["head"] for r in rec) + 60 * TURNS,
        "history_resent(replies+observations)": sum(r["history"] for r in rec), "output(plan+code)": sum(r["output"] for r in rec)}
summary = {"total_reported": TOTAL, "model_total": round(tot), "solved_observation_chars_per_program": round(f * OBS_CAP), "model_total_if_all_obs_at_6000": round(cap_total),
           "scoping_prompt_tokens_est": round(sc_tok), "cli_overhead_est_tokens": round(overhead), "head_tokens_est": round(tok(head_chars)),
           "components": {k: {"tokens": round(v), "share_of_reported": round(v / TOTAL, 3)} for k, v in comp.items()}, "scholar_rows_without_director_request": scholar_unmapped}
whatif = {}
base = simulate(1.0)
for lab, kw in (("baseline model (obs at 6000-char cap, 6 turn pairs in full)", dict(f=1.0)),
                ("observations capped at 1500 chars", dict(f=0.25)),
                ("observations 1500 chars + only 2 turn pairs kept in full", dict(f=0.25, KEEP=2)),
                ("observations 1500 chars + 2 pairs + 12 turns instead of 20", dict(f=0.25, KEEP=2, turns=12))):
    v = simulate(**kw); whatif[lab] = {"modeled_tokens": round(v), "vs_baseline": round(v / base - 1, 3)}
summary["what_if_modeled_only"] = whatif
# ---- yield
idx = {}; mode = {}
for line in (RUN / "corpus" / "index.md").read_text("utf-8").splitlines():
    m = re.match(r"- (\d+\.md) \((full|abstract|snippet only)\) .*? \| (\S+)$", line)
    if m: idx[m.group(1)] = norm_url(m.group(3)); mode[m.group(1)] = m.group(2)
files = [d for d in idx if (RUN / "corpus" / d).exists()]
cum_by_prog = {0: 0} | {i + 1: rec[i]["cum"] for i in range(min(len(rec), len(per_prog)))}
def first_prog(d):
    h = found.get(idx[d]); return min(x[0] for x in h) if h else None
fp = {d: first_prog(d) for d in files}
unmatched = [d for d in files if fp[d] is None]
def share_by(frac):
    lim = frac * TOTAL; ok = [d for d in files if fp[d] is not None and cum_by_prog[fp[d]] <= lim]; return len(ok)
yield_tbl = {f"{int(fr*100)}%": share_by(fr) for fr in (0.25, 0.5, 0.75, 1.0)}
gold = json.load(open(GOLD, encoding="utf-8")); gdocs = sorted({g["doc"] for g in gold})
gold_rows = []
for g in sorted({(g["criterion"], g["doc"]) for g in gold}):
    d = g[1]; h = sorted(found.get(idx[d], [])) if d in idx else []
    gold_rows.append({"criterion": g[0], "doc": d, "mode": mode.get(d), "first_program": h[0][0] if h else None,
                      "first_provider": h[0][2] if h else None, "first_query": (h[0][3] or "")[:90] if h else None,
                      "cum_tokens_at_find": round(cum_by_prog[h[0][0]]) if h else None, "n_finders": len(h)})
# ---- counterfactuals (discovery of corpus docs by logged queries; final corpus = 188 files)
def covered(keep_fn):
    ok = set(d for d in files if any(keep_fn(x) for x in found.get(idx[d], [])))
    return ok
first_q = {}
for pp in per_prog:
    if pp["first_query"]: first_q[pp["program"]] = pp["first_query"]
STOP = set("a an and the of in on for to with or by from is are as at".split())
def key(q): return frozenset(w for w in re.findall(r"[a-z0-9]+", (q or "").lower()) if w not in STOP)
seen_keys, dropped_dup = [], set()
for pp in per_prog:
    for prov_q in pp["queries_list"]:
        k = key(prov_q[1])
        if any(len(k & s) / max(1, len(k | s)) >= 0.8 for s in seen_keys): dropped_dup.add((pp["program"], prov_q))
        else: seen_keys.append(k)
cf = {}
n = len(files)
for lab, lim in (("stop at 100k", 100000), ("stop at 200k", 200000), ("stop at 300k", 300000), ("full 507k", 10**9)):
    ok = covered(lambda x, lim=lim: cum_by_prog.get(x[0], 10**9) <= lim)
    cf[lab] = {"docs": len(ok), "gold_docs": len(ok & set(gdocs))}
ok = covered(lambda x: first_q.get(x[0]) and x[3] == first_q[x[0]][1] and x[2] == first_q[x[0]][0] or x[2] == "fetch")
cf["only first query of each program"] = {"docs": len(ok), "gold_docs": len(ok & set(gdocs))}
ok = covered(lambda x: (x[0], (x[2], x[3])) not in dropped_dup)
cf["drop near-duplicate queries (Jaccard>=0.8 on terms)"] = {"docs": len(ok), "gold_docs": len(ok & set(gdocs)), "queries_dropped": len(dropped_dup)}
byp = {}
for p in ("openalex", "searxng", "google", "crossref", "semanticscholar", "arxiv", "scholar", "scholar_pre", "fetch"):
    anyp = {d for d in files if any(x[2] == p for x in found.get(idx[d], []))}
    only = {d for d in anyp if all(x[2] == p for x in found[idx[d]])}
    byp[p] = {"docs_found": len(anyp), "unique_only_this_provider": len(only), "gold_docs": len(anyp & set(gdocs))}
by_turn = {}
for t in range(1, len(per_prog) + 1):
    ok = [d for d in files if fp[d] is not None and fp[d] <= t]
    by_turn[t] = {"cum_tokens_model": round(cum_by_prog[t]), "docs_found": len(ok), "gold_docs_found": len(set(ok) & set(gdocs))}
res = {"docs_found_by_turn": by_turn, "summary": summary, "per_turn_model": rec, "per_program": [{k: v for k, v in pp.items() if k != "queries_list"} | {"cum_tokens_model": round(cum_by_prog.get(pp["program"], 0)), "new_unique_urls_first_seen": sum(1 for u, h in found.items() if min(x[0] for x in h) == pp["program"])} for pp in per_prog],
       "corpus_files": len(files), "files_by_mode": dict(Counter(mode[d] for d in files)), "unmatched_to_director_programs": len(unmatched),
       "unmatched_modes": dict(Counter(mode[d] for d in unmatched)), "yield_docs_found_by_token_share": yield_tbl, "gold_docs": gold_rows,
       "counterfactuals": cf, "by_provider": byp, "gold_doc_count": len(gdocs), "unique_urls_total": len(found)}
OUT.mkdir(parents=True, exist_ok=True); json.dump(res, open(OUT / "analysis.json", "w"), indent=1, default=str)
print(json.dumps({k: res[k] for k in ("summary", "corpus_files", "files_by_mode", "unmatched_to_director_programs", "unmatched_modes", "yield_docs_found_by_token_share", "counterfactuals", "docs_found_by_turn", "by_provider", "unique_urls_total")}, indent=1))
