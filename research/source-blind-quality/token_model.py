"""Token model for the source-blind quality pass. No LLM, no network. Standard library only.

Usage: python -I token_model.py

Calibration (measured, TOKEN-ESTIMATES.md in PR 7, Codex CLI isolated, 29 calls, 3 topics):
  input_tokens  = A * calls + B * prompt_chars        A = 8,722   B = 0.2847
  output_tokens = C * answer_chars                    C = 0.265   (reasoning included)
  seconds       = 103 per call
Measured from the stored review batches (measure_review_batches.py, 340 sources, 18 calls):
  entry = 1,992 chars (title 79, URL 74, Tip line 52), review header 1,439 chars per call,
  answer 1,266 chars per source (TOKEN-ESTIMATES.md).
Assumed (NOT measured, scaled low/mid/high = 0.7/1.0/1.5 on answer additions):
  see ADD_* below. They are the main uncertainty and are re-fitted after a dry run.
"""
import math

A, B, C, SEC = 8722, 0.2847, 0.265, 103.0
K = 18                       # sources per call, as in E2-DOWNSTREAM-PLAN / TOKEN-ESTIMATES
ENTRY = 1992                 # chars per review entry (measured)
HEAD_R0 = 1439               # chars of the current review header (measured)
ANS_R0 = 1266                # answer chars per source in the current review (measured)
ENTRY_MASKED = ENTRY - (74 + 6) - (52 + 6) + 45   # drop URL and Tip lines, add a neutral status line
# assumed answer additions, chars per source
SCORES7 = 7 * 19             # seven integer scores, same line format as the existing five (measured format)
NOTE = 150                   # one-sentence note (existing note averages 152 chars, measured)
CLAIM_STATUS = 2.4 * 45      # status + basis per claim; 2.4 claims per source (measured), 45 chars assumed
FLAG = 230                   # one flagged finding with a quote (assumed)
FLAGS_SEPARATE = 1.5         # flagged findings per source in a stand-alone pass (assumed)
FLAGS_FOLDED = 0.5           # extra findings beyond the claims already listed (assumed)
DROPPED_EXPERT_INDEP = 2 * 22   # two score lines removed when credibility moves out of the LLM call
HEAD_QUALITY_BLOCK = 1800    # rubric definitions and status taxonomy added to a header (assumed)
HEAD_STANDALONE = 3200       # a complete stand-alone quality header incl. JSON schema (assumed)
# credibility micro call (option F): title + domain + type + author, 60 sources per call
MICRO_ENTRY, MICRO_HEAD, MICRO_ANS, MICRO_K = 260, 1200, 70, 60


def cost(n, calls, prompt_chars, answer_chars, scale=1.0):
    inp = A * calls + B * prompt_chars
    out = C * answer_chars * scale
    return inp, out, calls * SEC


def opt(name, n, scale):
    """Returns (input, output, seconds) for n sources."""
    k = K
    calls = math.ceil(n / k)
    if name == "R0":                       # current review
        return cost(n, calls, calls * HEAD_R0 + n * ENTRY, n * ANS_R0)
    if name == "S1":                       # separate blind quality call, masked entries, no claims extraction
        add = SCORES7 + NOTE + FLAGS_SEPARATE * FLAG
        return cost(n, calls, calls * HEAD_STANDALONE + n * ENTRY_MASKED, n * add, scale)
    if name == "S1a":                      # separate quality call that is source-aware (same prompt, unmasked)
        add = SCORES7 + NOTE + FLAGS_SEPARATE * FLAG
        return cost(n, calls, calls * HEAD_STANDALONE + n * ENTRY, n * add, scale)
    if name == "S2":                       # fold into the current review call, unmasked (source-aware)
        add = SCORES7 + NOTE + CLAIM_STATUS + FLAGS_FOLDED * FLAG
        return cost(n, calls, calls * (HEAD_R0 + HEAD_QUALITY_BLOCK) + n * ENTRY, n * ANS_R0 + n * add * scale)
    if name == "S3":                       # one masked call: relevance, depth, evidence, quality, claims; no expertise/independence
        add = SCORES7 + NOTE + CLAIM_STATUS + FLAGS_FOLDED * FLAG
        return cost(n, calls, calls * (HEAD_R0 + HEAD_QUALITY_BLOCK) + n * ENTRY_MASKED,
                    n * (ANS_R0 - DROPPED_EXPERT_INDEP) + n * add * scale)
    if name == "F":                        # credibility micro call on metadata only
        mc = math.ceil(n / MICRO_K)
        return cost(n, mc, mc * MICRO_HEAD + n * MICRO_ENTRY, n * MICRO_ANS)
    raise KeyError(name)


def tot(name, n, scale):
    i, o, s = opt(name, n, scale)
    return i, o, s


def combo(names, n, scale):
    i = o = s = 0.0
    for nm in names:
        a, b, c = opt(nm, n, scale)
        i += a; o += b; s += c
    return i, o, s


COMBOS = [
    ("R0 current review", ["R0"]),
    ("R0 + S1 (separate blind pass)", ["R0", "S1"]),
    ("R0 + S1a (separate aware pass)", ["R0", "S1a"]),
    ("S2 fold-in, source-aware", ["S2"]),
    ("S3 fold-in, masked", ["S3"]),
    ("S3 + F (masked call + metadata credibility)", ["S3", "F"]),
]


def table(n):
    print(f"\n### {n} sources (calls of {K}); tokens = input + output; mid answer assumption")
    print("| Option | Calls | Input | Output | Total | vs R0 | Minutes |")
    print("|---|---|---|---|---|---|---|")
    base = combo(["R0"], n, 1.0)
    base_t = base[0] + base[1]
    for label, names in COMBOS:
        i, o, s = combo(names, n, 1.0)
        calls = sum(math.ceil(n / (MICRO_K if nm == "F" else K)) for nm in names)
        lo = combo(names, n, 0.7); hi = combo(names, n, 1.5)
        t = i + o
        rng = f"{(lo[0]+lo[1])/1000:.0f}k to {(hi[0]+hi[1])/1000:.0f}k"
        print(f"| {label} | {calls} | {i/1000:.0f}k | {o/1000:.0f}k | **{t/1000:.0f}k** ({rng}) | "
              f"{(t/base_t-1)*100:+.0f}% | {s/60:.0f} |")


# ---------------------------------------------------------------- benchmark budget (03-BENCHMARK-PROTOCOL.md)
# Benchmark entries are chosen long (excerpt near the 2,500 char cap), unlike the stored mean.
ENTRY_B = 2400


def bench_cost(name, n, scale=1.0):
    """Like opt() but for benchmark entries (ENTRY_B chars) and K = 18."""
    global ENTRY, ENTRY_MASKED
    e0, m0 = ENTRY, ENTRY_MASKED
    ENTRY, ENTRY_MASKED = ENTRY_B, ENTRY_B - (ENTRY - ENTRY_MASKED)
    try:
        return opt(name, n, scale)
    finally:
        ENTRY, ENTRY_MASKED = e0, m0


# entries per arm per test set. Tiers differ only in how many base documents and stored sources are used.
TIERS = {
    # name: (T1 base docs, renderings per base, T2 base docs (2 swapped renderings, aware arms), T2b entries x3 renderings,
    #        T3 stored sources, T4 entries, retest entries)
    "dry run":  dict(t1_base=6,  t1_r=5, t2=0,  t2b=0,  t3=0,   t4=0,  retest=0),
    "lean":     dict(t1_base=24, t1_r=5, t2=24, t2b=30, t3=60,  t4=0,  retest=20),
    "standard": dict(t1_base=40, t1_r=7, t2=40, t2b=60, t3=150, t4=60, retest=30),
}


def arm_entries(tier):
    t = TIERS[tier]
    t1 = t["t1_base"] * t["t1_r"]
    t2 = t["t2"] * 2
    t2b = t["t2b"] * 3
    return {
        # R0: stored answers cover T3 for free, so T3 is not counted
        "R0": t1 + t2 + t["t4"] + t["retest"],
        "S1a": t1 + t2 + t["t3"] + t["t4"],
        "S1": t1 + t2b + t["t3"] + t["t4"] + t["retest"],
        "S3": t1 + t["t3"] + t["t4"],
        "S2": (t1 + t["t3"]) if tier == "standard" else 0,
    }


def bench_table():
    print("\n### Benchmark budget by tier (tokens; low = 0.7x and high = 1.5x on assumed answer additions)")
    print("| Tier | R0 | S1a | S1 | S3 | S2 | Total (low to high) | Calls | Hours of CLI time |")
    print("|---|---|---|---|---|---|---|---|---|")
    for tier in TIERS:
        ents = arm_entries(tier)
        tot_mid = tot_lo = tot_hi = calls = 0.0
        cells = []
        sec = 0.0
        for nm in ("R0", "S1a", "S1", "S3", "S2"):
            n = ents[nm]
            if not n:
                cells.append("0"); continue
            m = bench_cost(nm, n, 1.0); lo = bench_cost(nm, n, 0.7); hi = bench_cost(nm, n, 1.5)
            tot_mid += m[0] + m[1]; tot_lo += lo[0] + lo[1]; tot_hi += hi[0] + hi[1]
            calls += math.ceil(n / K); sec += m[2]
            cells.append(f"{n} ent, {(m[0]+m[1])/1000:.0f}k")
        print(f"| {tier} | " + " | ".join(cells) + f" | **{tot_mid/1000:.0f}k** ({tot_lo/1000:.0f}k to {tot_hi/1000:.0f}k) | "
              f"{int(calls)} | {sec/3600:.1f} |")


if __name__ == "__main__":
    bench_table()
    print(f"masked entry = {ENTRY_MASKED} chars (unmasked {ENTRY})")
    for nsrc in (100, 150, 340):
        table(nsrc)
    # per-source marginal view
    print("\n### Per source, incl. amortised call overhead, mid assumption")
    for label, names in COMBOS:
        i, o, _ = combo(names, 1800, 1.0)
        print(f"  {label:48s} input {i/1800:6.0f}  output {o/1800:5.0f}  total {(i+o)/1800:6.0f}")
