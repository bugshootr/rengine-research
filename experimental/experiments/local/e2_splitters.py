"""E2: how the engine cuts documents into passages.

Variants (all 90 words, same excerpt selection code, same embedder, same character budget):
  current      90-word windows, step 70 (engine today)
  sentence     whole sentences packed to 90 words, last sentences (<=20 words) repeated
  semchunk     semchunk 4.1.1, no overlap
  semchunk_ov  semchunk 4.1.1 with 20 words of overlap

Component test: share of reference sentences that reach the excerpt, at 2500 characters and at 15%
less. Two references, both free and local, neither hand-labelled:
  G1  the 3 sentences per document a different model (the local cross-encoder) scores highest
  G2  quotes stored from earlier LLM reviews (biased toward `current`, which produced the excerpts
      that LLM saw, so it can only be read as a regression check)
Go rule fixed in advance: +5 points on G1 at equal budget, or 15% fewer tokens with no loss.

Full-engine test: the same splitter also replaces the passages used for reranking and coverage, and
the three stored runs are re-ranked.

Run with the isolated environment (semchunk):  python e2_splitters.py [component|engine]
"""
from __future__ import annotations

import collections
import json
import random
import re
import sys
import time

from common import EXP, MAIN, RESULTS, RUNS, peak_rss_mb, prepare, stored_db, title_key

import semchunk

from rengine import coverage, keepall, llm, rerank
from rengine.cli import rescore
from rengine.config import load_profile
from rengine.embed import cosine, get_embedder
from rengine.store import Store
from rengine.util import est_tokens

SIZE, OVERLAP, BUDGET = 90, 20, 2500
BUDGETS = (BUDGET, int(BUDGET * 0.85))
DOCS_PER_TOPIC, GOLD_PER_DOC, SEED = 50, 3, 13
SENT_END = re.compile(r"(?<=[.!?…])[\"'”’)\]]*\s+|\n+")
ORIGINAL = {"split": llm.split_passages, "coverage": coverage._passages, "rerank": rerank.passages_for}


def sentences(text):
    return [s.strip() for s in SENT_END.split(text or "") if s and s.strip()]


def sentence_spans(text):
    out, pos = [], 0
    for s in sentences(text):
        n = len(s.split())
        out.append((pos, pos + n))
        pos += n
    return out


def win_current(text, size=SIZE):
    step = size - 20
    words = text.split()
    if len(words) <= size:
        return [(0, len(words))] if words else []
    return [(i, min(i + size, len(words))) for i in range(0, len(words) - size // 3, step)]


def win_sentence(text, size=SIZE):
    units = []
    for a, b in sentence_spans(text):
        units += [(i, min(i + size, b)) for i in range(a, b, size)]
    out, cur = [], []
    for u in units:
        if cur and u[1] - cur[0][0] > size:
            out.append((cur[0][0], cur[-1][1]))
            tail = []
            for v in reversed(cur):
                if cur[-1][1] - v[0] > OVERLAP or u[1] - v[0] > size:
                    break
                tail.insert(0, v)
            cur = tail
        cur.append(u)
    if cur:
        out.append((cur[0][0], cur[-1][1]))
    return out


_CHUNKERS = {}


def win_semchunk(text, size=SIZE, overlap=None):
    if size not in _CHUNKERS:
        _CHUNKERS[size] = semchunk.chunkerify(lambda s: len(s.split()), size)
    _, offsets = _CHUNKERS[size](text, offsets=True, overlap=overlap)
    starts = [m.start() for m in re.finditer(r"\S+", text)]
    import bisect
    return [(bisect.bisect_left(starts, a), bisect.bisect_left(starts, b)) for a, b in offsets]


def win_shifted(text, size=SIZE):
    """Control, not a candidate: `current` with every window moved 35 words."""
    n = len(text.split())
    if n <= size:
        return [(0, n)] if n else []
    return [(0, 35)] + [(i, min(i + size, n)) for i in range(35, n - size // 3, size - 20)]


SPLITTERS = {
    "current": win_current,
    "control_shifted": win_shifted,
    "sentence": win_sentence,
    "semchunk": win_semchunk,
    "semchunk_ov": lambda t, size=SIZE: win_semchunk(t, size, overlap=OVERLAP),
}


def excerpt(text, windows, sims, chars):
    """llm.relevant_excerpt with the passage list passed in. For `current` it is byte-identical."""
    words = text.split()
    if len(text) <= chars:
        return text, []
    scored = sorted(((s, i) for i, s in enumerate(sims)), reverse=True)
    lead = " ".join(words[:40])
    budget = chars - len(lead) - 20
    chosen, used = [], 0
    for _, i in scored:
        a, b = windows[i]
        p = " ".join(words[a:b])
        if used + len(p) > budget:
            continue
        if any(min(b, windows[j][1]) - max(a, windows[j][0]) > min(b - a, windows[j][1] - windows[j][0]) / 2
               for j in chosen):
            continue
        chosen.append(i)
        used += len(p) + 7
    chosen.sort(key=lambda i: windows[i])
    parts = [] if chosen and windows[chosen[0]][0] == 0 else [lead + " [...]"]
    for k, i in enumerate(chosen):
        if k and windows[i][0] > windows[chosen[k - 1]][1]:
            parts.append("[...]")
        parts.append(" ".join(words[windows[i][0]:windows[i][1]]))
    tail = "\n[...]" if chosen and windows[chosen[-1]][1] < len(words) else ""
    return "\n".join(parts) + tail, [windows[i] for i in chosen]


def norm(s):
    return llm._norm(re.sub(r"[\"'“”„]", "", s))


def paired_ci(a, b, n=2000):
    """95% bootstrap interval, resampling documents, of the difference in pooled share (b - a), points."""
    rnd = random.Random(SEED)
    diffs = []
    for _ in range(n):
        idx = [rnd.randrange(len(a)) for _ in a]
        total = sum(a[i][1] for i in idx)
        diffs.append(100 * (sum(b[i][0] for i in idx) - sum(a[i][0] for i in idx)) / total)
    diffs.sort()
    return [round(diffs[int(.025 * n)], 1), round(diffs[int(.975 * n)], 1)]


def component():
    emb = get_embedder("auto")
    reranker = rerank.load(load_profile(None))
    if reranker is None:
        raise SystemExit("reranker unavailable")
    quotes = collections.defaultdict(set)
    docs, objectives, subs_of = {}, {}, {}
    for name, stem, rid in RUNS:
        st = Store(stored_db(stem, rid))
        objectives[name] = st.run(rid)["objective"]
        subs_of[name] = [s["label"] for s in st.subdirections(rid)]
        rows = st.q("SELECT d.source_id, d.text FROM selection sel JOIN documents d ON d.source_id=sel.source_id "
                    "WHERE sel.run_id=? AND d.method!='snippet' ORDER BY d.source_id", (rid,))
        for r in rows:
            if len(r["text"] or "") > BUDGET:
                docs[(name, r["source_id"])] = r["text"]
        b = Store(MAIN / "bench" / f"{stem}.db")
        for c in b.q("SELECT source_id, quote FROM claims WHERE run_id=? AND quote_verified=1", (rid,)):
            quotes[(name, c["source_id"])].add(c["quote"])
        st.db.close()
        b.db.close()

    rnd = random.Random(SEED)
    g1 = {}
    for name, _, _ in RUNS:
        keys = sorted(k for k in docs if k[0] == name)
        for k in rnd.sample(keys, min(DOCS_PER_TOPIC, len(keys))):
            cand = list(dict.fromkeys(s for s in sentences(docs[k])[:600] if 8 <= len(s.split()) <= 60))
            if len(cand) < GOLD_PER_DOC:
                continue
            scores = list(reranker.rerank(objectives[name], cand, batch_size=32))
            top = sorted(range(len(cand)), key=lambda i: -scores[i])[:GOLD_PER_DOC]
            g1[k] = [cand[i] for i in top]
    g2 = {k: [q for q in v if norm(q) in norm(docs[k])] for k, v in quotes.items() if k in docs}
    g2 = {k: v for k, v in g2.items() if v}
    keys = sorted(set(g1) | set(g2))
    qvecs = {n: emb.encode([objectives[n]] + subs_of[n]) for n in objectives}

    out = {"documents": {"eligible": len(docs), "g1": len(g1), "g2": len(g2)},
           "gold_sentences": {"g1": sum(map(len, g1.values())), "g2": sum(map(len, g2.values()))},
           "variants": {}}
    raw = {}
    for vname, fn in SPLITTERS.items():
        acc = {b: collections.Counter() for b in BUDGETS}
        per = {b: {"g1": [], "g2": []} for b in BUDGETS}
        split_s, chunks, mismatch = 0.0, 0, 0
        for k in keys:
            text = docs[k]
            words = text.split()
            t = time.perf_counter()
            windows = fn(text)
            split_s += time.perf_counter() - t
            chunks += len(windows)
            vecs = emb.encode([" ".join(words[a:b]) for a, b in windows])
            sims = [max(cosine(v, q) for q in qvecs[k[0]]) for v in vecs]
            spans = sentence_spans(text)
            starts, ends = {a for a, _ in spans}, {b for _, b in spans}
            for budget in BUDGETS:
                ex, chosen = excerpt(text, windows, sims, budget)
                if vname == "current":
                    ref = llm.relevant_excerpt(text, "", qvecs[k[0]], emb.encode, budget)
                    mismatch += ref != ex
                c = acc[budget]
                c["tokens"] += est_tokens(ex)
                c["passages"] += len(chosen)
                c["cut_start"] += sum(a not in starts for a, _ in chosen)
                c["cut_end"] += sum(b not in ends for _, b in chosen)
                ne = norm(ex)
                if k in g1:
                    seen = set(range(min(40, len(words)))) if chosen else set(range(len(words)))
                    for a, b in chosen:
                        seen.update(range(a, b))
                    flat, offs = "", []
                    for w in words:
                        offs.append(len(flat))
                        flat += norm(w) + " "
                    import bisect
                    for g_s in g1[k]:
                        at = flat.find(norm(g_s))
                        if at < 0:
                            continue
                        a = max(0, bisect.bisect_right(offs, at) - 1)
                        c["g1u_total"] += 1
                        c["g1u_kept"] += all(i in seen for i in range(a, min(a + len(g_s.split()), len(words))))
                for g, gold in (("g1", g1), ("g2", g2)):
                    if k in gold:
                        per[budget][g].append((sum(norm(s) in ne for s in gold[k]), len(gold[k])))
        raw[vname] = per
        out["variants"][vname] = {
            "split_seconds": round(split_s, 2), "passages_total": chunks,
            "engine_mismatches": mismatch if vname == "current" else None,
            "budgets": {str(b): {
                **{f"{g}_kept_pct": round(100 * sum(x for x, _ in per[b][g]) / sum(y for _, y in per[b][g]), 1)
                   for g in ("g1", "g2")},
                "g1_all_words_present_pct": round(100 * acc[b]["g1u_kept"] / max(1, acc[b]["g1u_total"]), 1),
                "tokens": acc[b]["tokens"],
                "passages_starting_mid_sentence_pct": round(100 * acc[b]["cut_start"] / acc[b]["passages"], 1),
                "passages_ending_mid_sentence_pct": round(100 * acc[b]["cut_end"] / acc[b]["passages"], 1),
            } for b in BUDGETS}}
        print(vname, json.dumps(out["variants"][vname]["budgets"]), flush=True)

    base = out["variants"]["current"]["budgets"][str(BUDGET)]
    for vname, v in out["variants"].items():
        if vname == "current":
            continue
        same, less = v["budgets"][str(BUDGET)], v["budgets"][str(BUDGETS[1])]
        v["vs_current"] = {
            "g1_points": round(same["g1_kept_pct"] - base["g1_kept_pct"], 1),
            "g1_ci95": paired_ci(raw["current"][BUDGET]["g1"], raw[vname][BUDGET]["g1"]),
            "g2_points": round(same["g2_kept_pct"] - base["g2_kept_pct"], 1),
            "g2_ci95": paired_ci(raw["current"][BUDGET]["g2"], raw[vname][BUDGET]["g2"]),
            "smaller_budget_g1_points": round(less["g1_kept_pct"] - base["g1_kept_pct"], 1),
            "smaller_budget_g2_points": round(less["g2_kept_pct"] - base["g2_kept_pct"], 1),
            "smaller_budget_tokens_saved_pct": round(100 * (1 - less["tokens"] / base["tokens"]), 1),
        }
        v["vs_current"]["g1_all_words_points"] = round(
            same["g1_all_words_present_pct"] - base["g1_all_words_present_pct"], 1)
        v["go"] = bool(v["vs_current"]["g1_points"] >= 5 or (
            v["vs_current"]["smaller_budget_tokens_saved_pct"] >= 15
            and v["vs_current"]["smaller_budget_g1_points"] >= 0))
    # does the packaged splitter beat the simple sentence-aligned one of our own?
    sent = out["variants"]["sentence"]["budgets"]
    out["semchunk_vs_sentence"] = {
        "g1_points": round(out["variants"]["semchunk"]["budgets"][str(BUDGET)]["g1_kept_pct"]
                           - sent[str(BUDGET)]["g1_kept_pct"], 1),
        "g1_ci95": paired_ci(raw["sentence"][BUDGET]["g1"], raw["semchunk"][BUDGET]["g1"]),
        "g2_points": round(out["variants"]["semchunk"]["budgets"][str(BUDGET)]["g2_kept_pct"]
                           - sent[str(BUDGET)]["g2_kept_pct"], 1),
        "g2_ci95": paired_ci(raw["sentence"][BUDGET]["g2"], raw["semchunk"][BUDGET]["g2"])}
    print(json.dumps(out["semchunk_vs_sentence"]))
    out["peak_rss_mb"] = round(peak_rss_mb())
    (RESULTS / "e2_component.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({n: (v.get("vs_current"), v.get("go")) for n, v in out["variants"].items()}, indent=1))


def patch(vname):
    fn = SPLITTERS[vname]

    def split(text, size=90, step=70):
        w = (text or "").split()
        return [(a, " ".join(w[a:b])) for a, b in fn(text or "", size)]

    def cov(text, size=90, step=70, max_words=3000):
        t = text or ""
        matches = list(re.finditer(r"\S+", t))
        if len(matches) > max_words:
            t = t[:matches[max_words - 1].end()]
        w = t.split()
        return [" ".join(w[a:b]) for a, b in fn(t, size)]

    def rr(text, title, query_vec, encode, k=5, size=150):
        w = (text or "").split()
        lead = f"{title or ''}. {' '.join(w[:size])}".strip()
        rest = (text or "")
        m = list(re.finditer(r"\S+", rest))
        rest = rest[m[size].start():m[min(len(m), 6000) - 1].end()] if len(m) > size else ""
        rw = rest.split()
        chunks = [" ".join(rw[a:b]) for a, b in fn(rest, size)] if rest else []
        if chunks:
            vecs = encode(chunks)
            chunks = [c for _, c in sorted(zip((cosine(v, query_vec) for v in vecs), chunks),
                                           key=lambda x: -x[0])[:k]]
        return [lead] + chunks

    if vname == "current":
        llm.split_passages, coverage._passages, rerank.passages_for = (
            ORIGINAL["split"], ORIGINAL["coverage"], ORIGINAL["rerank"])
    else:
        llm.split_passages, coverage._passages, rerank.passages_for = split, cov, rr


def engine():
    labels = json.load(open(EXP / "labels.json", encoding="utf-8"))
    emb = get_embedder("auto")
    out = {}
    for vname in SPLITTERS:
        if vname.startswith("control"):
            continue
        patch(vname)
        total, cells, t0, pairs = collections.defaultdict(collections.Counter), 0, time.time(), 0
        for name, stem, rid in RUNS:
            st = Store(prepare(name, stem, rid, f"e2_{vname}"))
            cfg = json.loads(st.run(rid)["config"])
            cfg["select"] = dict(load_profile(None)["select"])
            st.x("UPDATE runs SET config=? WHERE id=?", (json.dumps(cfg), rid))
            scored = st.q("SELECT d.source_id, d.text, s.title, NULL AS rerank FROM run_sources rs "
                          "JOIN documents d ON d.source_id=rs.source_id JOIN sources s ON s.id=rs.source_id "
                          "WHERE rs.run_id=? AND rs.rerank IS NOT NULL", (rid,))
            stats = rerank.rerank_run(st, cfg, rid, emb.encode, scored, log=lambda *_: None)
            pairs += stats["pairs"]
            res = rescore(st, cfg, rid, emb)
            cells += int(res["coverage"].split("/")[0])
            title = {r["id"]: title_key(r["title"], r["url"]) for r in st.q("SELECT id, title, url FROM sources")}
            ids = [r["source_id"] for r in st.q("SELECT source_id FROM selection WHERE run_id=? ORDER BY rank", (rid,))]
            for k in (60, 100, 150):
                lab = [(i, labels.get(f"{name}:{i}")) for i in ids[:k]]
                c = total[k]
                c["labelled"] += sum(bool(v) for _, v in lab)
                c["weighted"] += sum({"relevant": 1, "partial": .5}.get(v, 0) for _, v in lab)
                c["distinct"] += len({title[i] for i, v in lab if v and v != "irrelevant"})
            st.db.close()
        out[vname] = {"coverage_cells_of_147": cells, "rerank_pairs": pairs, "seconds": round(time.time() - t0),
                      "top": {str(k): {"distinct_useful": c["distinct"],
                                       "weighted_precision_pct": round(100 * c["weighted"] / c["labelled"], 1)}
                              for k, c in total.items()}}
        print(vname, json.dumps(out[vname]), flush=True)
    (RESULTS / "e2_engine.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    RESULTS.mkdir(exist_ok=True)
    for mode in sys.argv[1:] or ["component", "engine"]:
        {"component": component, "engine": engine}[mode]()
