# Token estimates for E2, E6 and E9 (2026-12-12)

Requested by vy before any LLM evaluation of these experiments. **No LLM call has been made.**
Basis: the only measured figure we have for review cost is about **31 k input and 9 k output
tokens per 40 sources** (from the existing review stage), that is 775 input and 225 output per
source. Everything else below is derived from it and marked as such. Hyperresearch has no
measurement at all.

An exact figure is not available from a cloud container: the page texts and prompts live on the
PC. The way to get an exact figure without spending tokens is a **dry run on the PC that builds
every prompt, writes it to disk and counts characters**, with tokens bounded as characters / 3.2
(upper) and characters / 4.2 (lower) for English prose. I propose to add that dry-run option to
each experiment script; it needs no approval beyond the experiment itself. The numbers below are
what I expect the dry run to return, with the range.

## E2: downstream validation of the sentence-aligned splitter

Design: the same 60 sources, review with excerpts from the current windows (arm W) and from the
sentence-aligned splitter (arm S). semchunk is excluded: it was already measured as no better.

| Item | Input | Output | Gross total |
|---|---|---|---|
| Arm W, 60 sources | 46.5 k | 13.5 k | 60 k |
| Arm S, 60 sources | 46.5 k, range 40 to 53 k (excerpt size differs by about plus or minus 15%) | 13.5 k | 60 k |
| **Total E2** | **about 93 k** | **27 k** | **about 120 k, range 100 to 140 k** |

If the Claude CLI adds a fixed overhead per call, add (number of calls) x overhead. With 40
sources per call that is 3 calls, so under 100 k extra even at 30 k per call, and this extra is
cache reads.

## E6: codebook-style coding versus current review, one Reddit corpus

Design: pass 1 is the current review. Pass 2 is the adapted codebook procedure (induce a codebook
from a sample, then code every source with passage attribution). Figures for pass 2 are **my
design assumptions, not measurements**: codebook induction 25 k in and 4 k out once; coding about
38 k in and 14 k out per 40 sources.

| Corpus size | Pass 1 (in / out) | Pass 2 (in / out) | Total gross |
|---|---|---|---|
| 40 sources | 31 k / 9 k | 63 k / 18 k | about 121 k |
| 80 sources | 62 k / 18 k | 101 k / 32 k | about 213 k |
| 120 sources | 93 k / 27 k | 139 k / 46 k | about 305 k |

Recommendation: 80 sources, about 215 k gross, range 170 to 270 k. The corpus size is not fixed
in the evaluation plan; vy picks it. A second coder pass for agreement would add pass 2 again.

## E9: Hyperresearch versus our engine, 2 shared tasks, light tier first

| Part | Per task | Two tasks | Basis |
|---|---|---|---|
| Our engine with review | 150 to 240 k input | 0.3 to 0.5 M | measured in earlier runs |
| Hyperresearch `light` (steps 1, 2, 10, 15, 16) | 0.3 to 1.5 M gross, mostly cache reads | 0.6 to 3.0 M | **guess** from a few agent sessions plus fetcher agents reading pages |
| Hyperresearch `full` (43 to 60 sessions) | 5 to 12 M gross | 10 to 25 M | **guess**, not published by the authors |

This cannot be made exact in advance, because the product has no token meter and its own spend
counter is self-reported. What can be bounded is the loss: run **one** `light` task as a probe
with a hard stop (kill the session at 600 k gross measured from the CLI transcript, or at 60
minutes) before any further spending. Hyperresearch's fetch layer must be configured under our
network and platform restrictions first (`01-UPSTREAM-MAPPING.md`); if that is not possible
without changing its code, E9 is dropped. E9 is **outside** the 1 M pilot cap and needs its own
approval.

## Summary

| Experiment | Expected gross tokens | Range | Needs |
|---|---|---|---|
| E2 downstream review | 120 k | 100 to 140 k | approval to run; dry run first |
| E6 codebook versus review (80 sources) | 215 k | 170 to 270 k | corpus choice; approval |
| E9 `light`, one-task probe | 0.3 to 1.5 M (probe cap 600 k) | unknown | separate approval, constrained fetch layer |
| Pilot (separate document) | 920 k planned | cap 1 M | `04-PILOT-PLAN.md` |

E2 and E6 together (about 335 k) fit inside the 1 M cap only if the pilot is reduced; they are
**not** part of the pilot budget unless vy says so.
