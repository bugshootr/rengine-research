# Token estimates for E2, E6 and E9 (2026-12-12, nothing was run)

Reproduce: `experiments/token_estimate.py` (needs the gunzipped `data/bench__v4_*.db.gz` and `validated/bench/out_v4`).
The owner asked for exact estimates before any LLM evaluation. Exact means: every number below is
either measured or the product of a stated assumption. Nothing is an unlabelled guess.

## Calibration (measured, Codex CLI isolated: no tools, no web search)

Three stored runs, 29 Codex calls in all (`llm_usage_*` in the run databases):

| Run | Calls | Prompt chars | Answer chars | Input tokens | Cached input | Output tokens | Seconds |
|---|---|---|---|---|---|---|---|
| creatine | 12 | 479,171 | 217,531 | 240,829 | 81,792 | 56,902 | 1,240 |
| standing desks | 7 | 300,820 | 130,487 | 145,707 | 49,152 | 35,018 | 727 |
| heat pumps | 10 | 420,165 | 183,360 | 207,872 | 72,704 | 49,000 | 1,018 |

Least-squares fit: **input tokens = 8,722 x calls + 0.2847 x prompt characters** (3.51 characters
per token); largest residual 1,020 tokens (0.69%). **Output tokens = 0.265 x answer characters**
(reasoning tokens are included, since Codex reports them in output). **About 103 s per call.**
Cached input is about 7k tokens per call, which is the fixed overhead, so billable-style
"fresh" input is roughly input minus 7k per call. The fit has three data points and two parameters, so it is a
description of this CLI under this isolation, not a law. Re-fit after the pilot.

Measured sizes per source in the stored review batches (342 sources, 18 batches): 2,056 prompt
characters per source on average, 2,434 for sources over 450 words (the E2 population),
1,266 answer characters per source, 17 to 29 sources per call.

## E2 downstream validation: current vs sentence-aligned excerpts

Design in `E2-DOWNSTREAM-PLAN.md`. Same sources reviewed twice (one call set per arm), excerpt budget 2,500
characters in both arms, so prompt size is equal by construction.

| Sources | Calls | Input | Output | Total | Time |
|---|---|---|---|---|---|
| 60 | 8 | 153k | 40k | 193k | 14 min |
| 150 (the E2 G1 set; extension stage, see reconciliation) | 18 | 365k | 101k | 466k | 31 min |
| 240 (all eligible) | 28 | 577k | 161k | 738k | 48 min |

Assumes 18 sources per call, 2,434 prompt and 1,266 answer characters per source. Plus a verbatim-quote
check and the support labelling, which use no LLM. A 466k run is 47% of the pilot cap of 1M, so E2
must not run in the same window as the hybrid pilot unless the owner raises the cap.

## E6 codebook coding vs current review (Reddit corpus)

The three stored runs hold 131 Reddit sources (standing desks 41, heat pumps 57, creatine 33), mean
801 prompt characters each (they are search snippets, which is why they are small). Design assumed by
this estimate (the owner has not approved a design):
R0 = current review prompt. R1 = per topic: one codebook call over up to 30 sources, coding calls (18 per
call, with the codebook, about 5,000 characters, in every prompt), one pattern synthesis call.
Assumed, not measured: answers for snippet sources are 0.6 x the review answer length; coded answers are 1.2 x
a review answer; codebook output 6,000 characters; synthesis output 8,000 characters, each scaled
0.7 / 1.0 / 1.5 for low / mid / high.

| Arm | Calls | Input | Output | Total (low / mid / high) | Time |
|---|---|---|---|---|---|
| R0 current review | 9 | 115k | 26k | 141k | 15 min |
| R1 codebook | 15 | 228k to 256k | 30k to 64k | 258k / 281k / 320k | 26 min |

Both arms together: **about 400k to 460k tokens, 41 minutes.** Uncertainty is mostly the R1 answer size.
Plus a labelling step for "reasons and dissent captured", which needs the owner or a second model.

## E9 Hyperresearch head to head

Cannot be estimated offline to better than a factor of five, and this document does not claim to. What exists:
- Upstream facts (from the mapping in PR 5): `light` tier runs steps 1, 2, 10, 15, 16, about 5 model
  sessions; `full` runs 43 to 60 sessions with 10 to 12 fetchers in wave 1.
- One measured prior from this project: Codex calls with tools enabled used 400k to 643k input tokens for a
  15 to 20 source batch, against about 20k isolated. An agent that browses and re-reads context behaves like
  the tool-enabled case, not the isolated one.

| Tier | Sessions | Per session | Input | Output (10 to 25% of input, assumed) |
|---|---|---|---|---|
| light | 5 | 150k / 350k / 550k | 0.8M / 1.8M / 2.8M | 0.1M to 0.7M |
| full | 43 to 60 | 150k / 350k / 550k | 6.5M to 9.0M / 15M to 21M / 24M to 33M | 0.6M to 8.2M |

The 1M pilot cap does not cover E9; even `light` is likely above it. Proposal: a one-session probe with
a hard abort at 600k tokens or 60 minutes (aligned with the hybrid thread), run only after the pilot and with the owner's approval, to replace this
table with a measured per-session figure. `full` stays unapproved; the 25 to 30M S2 benchmark also stays
unapproved, as decided.

## Reconciliation with the hybrid thread's estimate (`hybrid/05-TOKEN-ESTIMATES.md`, PR 9)

The two documents differ on E2 (466k vs 120k) and E6 (400k to 460k vs 215k). The methods agree; the numbers differ in scope and in what is counted.

| | This document | Hybrid thread | Effect |
|---|---|---|---|
| Per-source basis | 2,434 prompt chars = 693 input tokens, 1,266 answer chars = 335 output tokens (stored review batches of sources over 450 words, 18 batches) | 775 input and 225 output per source (31k and 9k per 40 live sources) | Same order. Mine is richer in output because the E2 population is long documents |
| Fixed cost per call | 8,722 input tokens per call (measured; about 7k of it cached) | not counted ("add calls x overhead") | 8 calls add 70k at 60 sources |
| E2 scope | 150 documents x 2 arms, 18 calls | 60 documents x 2 arms, 3 calls | 2.5 x the documents |
| E6 scope | all 131 stored Reddit sources, per-topic codebooks, 15 calls | one corpus of 80 sources | 1.6 x the sources |

Like for like, the two agree. E2 at 60 sources: **123k without per-call overhead (hybrid: 120k)**, 193k with it (8 calls x 8.7k). E6 at 80 sources: **224k with overhead (hybrid: 213k)**, 119k without it on the Reddit snippet sizes. The 2x gap in E6 without overhead comes from the hybrid thread pricing a Reddit item at 775 input tokens while stored Reddit items are 801 characters (228 tokens); with the 9k per call overhead the two meet again.

Cache counting: "input tokens" here are what the Codex CLI reports, cached reads included. About 7k of each call's input is cached, so "fresh" input is gross minus 7k x calls. How subscription quota weighs cached tokens is unmeasured; the pilot measures it. Both figures are reported below.

### One figure per experiment (proposed; hybrid thread to confirm)

Definition: gross tokens as the CLI reports them (input including cached, plus output), at the stated scope, per-call overhead included.

| Experiment | Scope | Gross | Range | Of which cached input | Calls | Time |
|---|---|---|---|---|---|---|
| E2 downstream review | 60 documents x 2 arms | **193k** | 160k to 230k | about 56k | 8 | 14 min |
| E2 extension, only if the 60-document interval straddles the decision threshold | 150 documents x 2 arms | 466k | 400k to 540k | about 126k | 18 | 31 min |
| E6 codebook vs review | 80 Reddit sources, one corpus | **224k** | 170k to 270k | about 84k | 12 | 21 min |
| E9 `light` probe | one task, hard stop | cap **600k** | unmeasured | unknown | about 5 sessions | stop at 60 min |

The E9 probe cap follows the hybrid thread (600k, or 60 minutes), replacing the 500k I proposed earlier; both documents agree that E9 is outside the 1M pilot cap and needs its own approval. E2 at 60 documents is a smaller sample than the 150 of the offline test, so its interval will be wide (with 60 documents, about 180 G1 sentences); the extension stage exists for that reason. Pilot plus E2 (60) plus E6 (80) is about 920k + 193k + 224k, above the 1M cap, so they cannot run in the same budget window unless the owner raises the cap.

## What would make these exact

1. After the pilot: re-fit the calibration on director, screening, review and synthesis calls with the same CLI settings, and add Claude Code
   usage (its own overhead per call is unmeasured here).
2. A 20-item dry run of E2 (one call per arm, about 60k tokens) to confirm 18 per call and the answer length of sentence-aligned excerpts.
3. For E6, a one-topic codebook call to measure codebook length and coded-answer size.
