"""Token estimates for E2, E6 and E9 (no LLM call is made).

Calibration (measured): the three stored Codex runs (llm_usage_* in the run databases) give input_tokens = CALL_OVERHEAD * calls + TOK_PER_CHAR * prompt_chars with the Codex CLI isolated
(no tools, no web search). Output tokens per answer character come from the same runs.

    python token_estimate.py --db-dir DIR_WITH_GUNZIPPED_bench__*.db --llm-dir validated/bench/out_v4 \
        --corpus validated/experiments/2026-12-12-ranking/corpus.json

Everything after the calibration is arithmetic on stated assumptions; the assumptions are the
uncertain part and are listed in docs/TOKEN-ESTIMATES.md.
"""
import argparse, glob, json, math, re, sqlite3
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--db-dir", required=True)
ap.add_argument("--llm-dir", required=True)
ap.add_argument("--corpus", required=True)
a = ap.parse_args()

RUNS = {  # database file, usage meta key, llm folder
    "creatine": ("bench__v4_smoke.db", "llm_usage_1_codex", "run1_creatine_cognitive_performance"),
    "standing": ("bench__v4_hold.db", "llm_usage_1_codex", "hold/run1_standing_desk_health_effects"),
    "heatpump": ("bench__v4_hold.db", "llm_usage_2_codex", "hold/run2_heat_pump_cold_climate_perform"),
}


def folder_stats(folder):
    chars = ans = 0
    for f in glob.glob(f"{a.llm_dir}/{folder}/llm/*.md"):
        t = open(f, encoding="utf-8").read()
        if f.endswith(".answer.md"):
            ans += len(t)
        else:
            chars += len(t)
    return chars, ans


rows, y_in, y_out, ans_chars = [], [], [], []
for name, (db, key, folder) in RUNS.items():
    u = json.loads(sqlite3.connect(f"{a.db_dir}/{db}").execute("select value from meta where key=?", (key,)).fetchone()[0])
    chars, ans = folder_stats(folder)
    rows.append([u["calls"], chars]); y_in.append(u["input_tokens"]); y_out.append(u["output_tokens"]); ans_chars.append(ans)
    print(f"{name}: calls {u['calls']}, prompt chars {chars}, answer chars {ans}, input {u['input_tokens']}, "
          f"cached {u['cached_input_tokens']}, output {u['output_tokens']}, seconds {u['seconds']:.0f}")
A = np.array(rows, float)
(x, *_), = [np.linalg.lstsq(A, np.array(y_in, float), rcond=None)]
OVERHEAD, TPC = float(x[0]), float(x[1])
OUT_PER_ANS = float(np.sum(y_out) / np.sum(ans_chars))
SEC_PER_CALL = np.mean([json.loads(sqlite3.connect(f"{a.db_dir}/{d}").execute("select value from meta where key=?", (k,)).fetchone()[0])["seconds"]
                        / json.loads(sqlite3.connect(f"{a.db_dir}/{d}").execute("select value from meta where key=?", (k,)).fetchone()[0])["calls"]
                        for d, k, _ in RUNS.values()])
res = A @ x - np.array(y_in)
print(f"\nfit: input = {OVERHEAD:.0f} * calls + {TPC:.4f} * prompt_chars ({1/TPC:.2f} chars/token); "
      f"max residual {np.abs(res).max():.0f} tokens ({np.abs(res / np.array(y_in)).max():.2%})")
print(f"output tokens per answer char {OUT_PER_ANS:.3f}; seconds per call {SEC_PER_CALL:.0f}\n")


def cost(calls, prompt_chars, answer_chars):
    i = OVERHEAD * calls + TPC * prompt_chars
    o = OUT_PER_ANS * answer_chars
    return i, o, calls * SEC_PER_CALL / 60


def show(label, c):
    i, o, m = c
    print(f"{label:58s} input {i/1e3:8.0f}k  output {o/1e3:6.0f}k  total {(i+o)/1e3:8.0f}k  ~{m:4.0f} min")


# measured per-item sizes from the stored review batches
REVIEW_CHARS_LONG, REVIEW_CHARS_ALL, REVIEW_ANS = 2434, 2056, 1266
BATCH = 18
print("E2 downstream review comparison (current vs sentence-aligned excerpts, same sources, two arms)")
for n in (60, 150, 240):
    calls = 2 * math.ceil(n / BATCH)
    show(f"  {n} sources x 2 arms, {BATCH} per call", cost(calls, 2 * n * REVIEW_CHARS_LONG, 2 * n * REVIEW_ANS))

corpus = json.load(open(a.corpus, encoding="utf-8"))
reddit = {}
for d in corpus:
    if d["origin"] == "reddit":
        reddit.setdefault(d["run"], []).append(len(d["text"]) + 350)   # excerpt plus the item header
print("\nE6 codebook coding vs current review, Reddit sources of the three stored runs")
print("  reddit items per run:", {k: len(v) for k, v in reddit.items()}, " mean prompt chars/item", round(np.mean(sum(reddit.values(), []))))
INSTR, CODEBOOK_CHARS, SAMPLE = 2500, 5000, 30
for scale, tag in ((0.7, "low"), (1.0, "mid"), (1.5, "high")):
    r0 = r1 = (0, 0, 0)
    c0 = [0, 0, 0]; c1 = [0, 0, 0]
    for run, items in reddit.items():
        n = len(items); per = float(np.mean(items))
        calls0 = math.ceil(n / BATCH)
        i, o, m = cost(calls0, n * per + calls0 * INSTR, n * REVIEW_ANS * 0.6)  # snippets give shorter answers (assumed 0.6x)
        c0 = [c0[0] + i, c0[1] + o, c0[2] + m]
        i, o, m = cost(1, INSTR + min(n, SAMPLE) * per, 6000 * scale)                      # codebook induction
        j, p, q = cost(calls0, n * per + calls0 * (INSTR + CODEBOOK_CHARS), n * REVIEW_ANS * 0.6 * scale * 1.2)  # coding
        k, r, s = cost(1, INSTR + n * REVIEW_ANS * 0.6 * scale * 1.2, 8000 * scale)    # pattern synthesis
        c1 = [c1[0] + i + j + k, c1[1] + o + p + r, c1[2] + m + q + s]
    show(f"  R0 current review ({tag})", tuple(c0)); show(f"  R1 codebook, coding, patterns ({tag})", tuple(c1))

print("\nE9 Hyperresearch (host agent with tools; NOT measurable offline)")
print("  prior: tool-enabled Codex calls in this project used 400k to 643k input tokens per 15-20 source batch (see HANDOFF).")
for tier, sessions in (("light", (5, 5)), ("full", (43, 60))):
    for per, tag in ((150e3, "lean 150k"), (350e3, "mid 350k"), (550e3, "measured-high 550k")):
        lo, hi = sessions[0] * per, sessions[1] * per
        print(f"  {tier:5s} {sessions[0]}-{sessions[1]} sessions at {tag:20s}: input {lo/1e6:5.1f}M to {hi/1e6:5.1f}M, output ~{0.1*lo/1e6:4.1f}M to {0.25*hi/1e6:4.1f}M")
