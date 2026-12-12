# Score threshold experiment (2026-12-12, stored data, no Codex, engine unchanged)

Data: 3 stored runs (standing desks, heat pumps, creatine), 835 sources, all labelled
relevant / partial / irrelevant. Scripts: `corpus.py`, `labels.py`, `measure.py`, `unique.py`;
raw results in `results.json`.

## Variants, totals over 3 topics
Useful = relevant or partial; "distinct" counts near-identical titles once. Precision counts
partial as half. Wrong rejection = share of the discarded sources that was useful.
Pool: 540 distinct useful sources.

| Variant | Kept | Distinct useful | Coverage of pool | Precision | Wrong rejection | Domains | Reddit useful | YouTube useful | Review calls |
|---|---|---|---|---|---|---|---|---|---|
| Validated engine | 240 | 216 | 40% | 82% | 66% | 136 | 12 | 2 | 15 |
| + PubMed fix | 267 | 235 | 44% | 83% | 64% | 139 | 12 | 2 | 15 |
| Heuristic threshold, no LLM review scores | 361 | 308 | 57% | 76% | 61% | 163 | 30 | 3 | 19 |
| Keep all that passed screening | 627 | 515 | 95% | 72% | 22% | 190 | 124 | 20 | 25 |

Keep-all contents: 322 relevant, 260 partial, 45 irrelevant (93% useful).

## Review budget (top N per topic)
Distinct useful / useful Reddit / domains.

| Order | N=60 | N=100 | N=150 |
|---|---|---|---|
| heuristic | 166 / 1 / 107 | 267 / 11 / 153 | 384 / 56 / 171 |
| reranker | 165 / 13 / 110 | 265 / 31 / 154 | 390 / 74 / 177 |
| fusion | 168 / 4 / 115 | 272 / 22 / 154 | 384 / 61 / 176 |
| screen verdict, then fusion | 167 / 8 / 109 | 267 / 37 / 135 | 385 / 84 / 168 |
| same, balanced by origin | 164 / 36 / 85 | 268 / 65 / 123 | 379 / 87 / 150 |

- The number kept matters far more than the order: the four orders differ by 1-2% in useful count.
- Balancing by origin adds Reddit and YouTube at the same useful count, but fewer domains and
  fewer coverage cells.

## Coverage matrix (147 cells over 3 topics, heuristic assessments only)
Validated 34, fix 35, keep-all 38. Not comparable with coverage reported after LLM review.

## Extra LLM work for keep-all
Review calls 15 -> 25 over 3 topics (about 290 more sources), plus 77 recovered sources never
screened. Estimate from about 20k input tokens per call: +65-70k input tokens per topic, roughly
a third more per run. Growth of the synthesis step is not measured.

## Limits
- One labeller (the model), from title and first lines, not full text. The user's blind sample
  is the independent check and is still pending.
- Three topics. Extra sources were not reviewed by the LLM, so their effect on claims and on
  the report is unknown.
- YouTube appears only in the standing desks corpus; the other two have none.
- Hard rejections cost little: of 45 useful rejected sources, 22 are exact or near duplicates.
- A few browser-check pages in the stored data are still eligible.
