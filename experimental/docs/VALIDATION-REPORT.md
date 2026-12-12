# Validation report, 2026-12-12

Validated code: `research-pipeline-v2-gunoi-screening-2026.12.12-0eb9027638a4.zip` (Desktop).
"Before" = previous Windows version, old filters, no LLM. "After" = junk-only filters + reranker
ordering + Codex screening, review and synthesis. Raw scores: `bench/out_v4/eval*/benchmark.md`.

## Held-out topics (never used for calibration)

| Measure (95% interval) | Standing desks before | after | Heat pumps before | after |
|---|---|---|---|---|
| Precision of selected sources | 75% (57-87) | 90% (78-96) | 67% (49-81) | 78% (64-88) |
| Wrong rejections | 48% (27-59) | 34% (20-46) | 7% (2-20) | 5% (1-15) |
| Coverage evidence that holds up | 58% (39-77) | 72% (53-84) | 30% (15-52) | 59% (42-75) |
| Coverage cells filled, of 49 | 11 | 24 | 17 | 29 |
| Selected sources | 126 | 58 | 159 | 85 |
| Conclusions supported by their quotes | - | 7 of 7 | - | 6 full, 2 partial |

Precision averaged over both topics: 71% -> 84%. The difference is about +13 points with a
rough 95% interval of -1 to +27, so two topics do not prove it.

## Citation accuracy
| Check | Result |
|---|---|
| Quotes found verbatim in their source | 823 of 823 (all three runs) |
| Random claims actually supported by their quote | 40 of 40 (95% interval 91-100%) |
| Conclusions supported by their quotes | 13 of 15 full, 2 partial |

The 2 partial ones: a heat-pump conclusion adds "single-stage" that its quote does not say, and
one states a manufacturer's own test result without saying it is the manufacturer's claim.

## Cost and time
| Run | LLM calls | Tokens in (cached) | Tokens out | LLM time |
|---|---|---|---|---|
| Creatine | 12 | 241k (82k) | 57k | 21 min |
| Standing desks | 7 | 146k (49k) | 35k | 12 min |
| Heat pumps | 10 | 208k (73k) | 49k | 17 min |

Search and reading takes about 6 more minutes per topic. One run used roughly 7% of the Codex
Plus 5-hour window (one reading, rounded by Codex, so approximate).

## Bug found while labelling (fixed after validation, not re-measured)
PubMed served "Cookies must be enabled" pages that were stored as article text. Other PubMed
studies, identical for the same reason, were then rejected as duplicates of them: 43 of 45
semantic-duplicate rejections on standing desks, 18 of 20 on creatine, 3 of 3 on heat pumps.
This accounts for most of the 34% wrong rejections on standing desks.
Fix: such pages count as a failed fetch (the search snippet is kept), and texts under 80 words
cannot mark another source as a duplicate. 57 tests pass. The numbers above are without the fix.
The block itself is not bypassed.

## Limits of this evaluation
- I labelled the samples and I also built the engine; labels were not blind. Please grade some.
- Before and after used different search results (run hours apart), and both the filters and the
  LLM changed, so the table does not say which of the two helped.
- Wrong rejections stand in for recall. True recall was not measured: nobody knows every relevant
  source.
- The Claude option was not tested (not logged in).
- An earlier held-out review had web search enabled; its numbers are discarded.
- All runs stopped at their query limit.
