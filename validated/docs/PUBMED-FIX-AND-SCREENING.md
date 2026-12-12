# PubMed fix replay and screening selectivity, 2026-12-12

No Codex or other LLM calls; no network. Scripts: `bench/replay_dedup.py`, `bench/funnel.py`,
`bench/lost_sample.py`. Labels below are mine, not blind, mostly from title and abstract.

## Versions
| Version | File |
|---|---|
| Validated (measured) | `research-pipeline-v2-gunoi-screening-2026.12.12-0eb9027638a4.zip` |
| Bug fix (not validated on fresh topics) | `research-pipeline-v2-fix-pagini-blocaj-netestat-pe-benchmark-2026.12.12-663f3ee510a8.zip` |

## Controlled replay (same stored documents, filter and LLM decisions)
The old logic reproduced the original duplicate rejections exactly on 3 of 5 databases and within
one source on the other 2.

| Run | Duplicate rejections old -> fixed | Selected old -> fixed | Cells covered |
|---|---|---|---|
| Standing desks | 51 -> 8 | 58 -> 71 | 24 -> 24 |
| Heat pumps | 8 -> 5 | 85 -> 89 | 29 -> 30 |
| Creatine | 33 -> 16 | 97 -> 107 | 30 -> 30 |

- 63 unique sources recovered: 50 relevant, 11 partial, 2 not.
- Only 24 of the 63 end up selected. The other 39 are dropped by the score threshold.
- "Fixed" here includes re-scoring block-page sources on their abstract. Changing only the
  duplicate logic recovers the same sources but selects none of them.
- Either half of the fix (block-page detection, 80-word minimum) recovers nearly all of them alone.
- Recovered sources never had an LLM review, so their selection is by heuristics only.

## Useful sources in absolute numbers (held-out topics)
Estimate = sources selected x labelled precision.
| | Old version | Validated | Validated + fix (derived) |
|---|---|---|---|
| Standing desks | ~94 (of 126) | ~52 (of 58) | ~64 (of 71) |
| Heat pumps | ~106 (of 159) | ~67 (of 85) | ~70 (of 89) |

The new version is more precise but keeps far fewer useful sources. My earlier summary
("beat the old one on every measure") missed this.

## Where sources are lost
| Run | Unique | Not fetched (budget) | Rejected: duplicate / LLM screen / other | Kept, not selected | Selected |
|---|---|---|---|---|---|
| Standing desks | 382 | 132 | 51 / 41 / 11 | 89 | 58 |
| Heat pumps | 352 | 101 | 9 / 36 / 4 | 117 | 85 |
| Creatine | 484 | 234 | 34 / 14 / 1 | 104 | 97 |

**The LLM screen is not the main problem.** On the labelled samples its "no" was wrong 0 of 12 times
(standing desks) and 1 of 27 (heat pumps).

**The score threshold is.** Sources the LLM kept are then dropped by the old heuristic score
(`retain_min_score = 40`, `relevance_gate = 50`), many of them never reviewed by the LLM, because
review only covers what the heuristic had already selected. Random samples of 15 per run from these:
| Run | Dropped though LLM kept | Relevant / partial / not | Estimated useful lost |
|---|---|---|---|
| Standing desks | 89 | 5 / 10 / 0 | ~59 |
| Heat pumps | 117 | 7 / 6 / 2 | ~78 |
| Creatine | 104 | 7 / 5 / 3 | ~66 |
(Useful = relevant + half of partial.) Many are Reddit threads and video transcripts.

**A second, smaller problem:** the junk content filter rejected real studies on standing desks
(all 3 sampled of its 11 rejections were wrong).

## Proposed change (not made; needs your approval)
Selection becomes a ranking, not a gate: keep every source the LLM did not reject, ordered by
score, and apply the threshold only to choose what goes into the synthesis. To be tested by replay
on stored data before any new run.
