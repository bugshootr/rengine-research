# Controlled comparison plan (proposal)

## Arms
A. Current engine (frozen snapshot, mixed mode)
B. Engine with Reddit-first multi-pass (after it is built)
C. Hyperresearch on Codex, `light` and `full` tiers (needs your approval to install; isolated folder,
   stealth and Chrome escalation off)
D. Plain web search, equal source budget (already implemented)
Other systems join only if they run without paid APIs and pass a 2-task pilot.

## Tasks (8, none used before, fixed before any run)
- 2 Music Production, e.g. "Which free or low-cost resources best teach mixing and mastering to
  a beginner home producer, and what do learners criticise about them?"
- 2 consumer decisions, 2 health/science, 1 technical how-to, 1 contested question.
For each task, write the objective and a checklist of 8-12 questions the answer must cover
before running anything.

## Matching
Same objective text, same LLM and effort, same token cap, same wall-clock cap, same machine and
filters, runs on the same day. Also report an "at full capability" run separately.

## Measures
| Measure | How |
|---|---|
| Source precision | blind labels on a random sample of cited/selected sources |
| Recall (pooled) | relevant sources from all arms form the pool; each arm's share of it |
| Checklist coverage | questions answered with a cited source |
| Citation accuracy | 30 cited sentences per report: supported / partial / unsupported |
| Report quality | blind pairwise, both orders, by a model that did not write either |
| Cost | tokens, minutes, blocked fetches |

## Independence
Labels so far were mine (Claude), and I also built the engine. For this comparison: system names
removed, you grade at least 10% of items, and the judge model differs from the writer
(Claude judging Codex output needs one `claude auth login`).

## Statistics
Paired per-task differences with bootstrap 95% intervals. With 8 tasks only large differences
(about 15 points) will be detectable; say "no detectable difference" otherwise.

## Component experiments (same inputs for every option)
| Component | Options | Metric |
|---|---|---|
| Extraction | ours, crawl4ai, markitdown (files) on 200 frozen URLs | success rate, text completeness, time |
| Screening | LLM on all, reranker order + cutoff, ASReview simulation | recall at token budget |
| Compression | 700-char excerpt, 400-char, LLMLingua | agreement with full-text decision, tokens |
| Citation check | quote match, quote match + LLM support check, Hyperresearch cite-check | errors on 100 hand-labelled claim/quote pairs |

---

## Revision 2026-12-12: measure breadth, not only precision
The validation showed that a more precise version kept about 40% fewer useful sources. So:

**Primary measures for complete engines, always reported together**
1. Useful sources retained (absolute count: selected x labelled precision).
2. Pooled recall: share of all useful sources found by any arm.
3. Supported share of cited sentences.
4. Question items answered with at least one, and with three or more, sources.
Precision, wrong rejections, tokens, minutes and blocked fetches are secondary.

**Acceptance rule for any replacement or added component:** it improves one primary measure by a
margin larger than the labelling noise without lowering useful sources retained.

**Stages, cheapest first**
| Stage | Uses LLM | What it decides |
|---|---|---|
| 1. Replay on stored corpora | no | dedup, filters, selection rules |
| 2. Component tests on frozen inputs | little | extraction, screening order, compression, citation check |
| 3. Pilot, 2 tasks per complete engine | yes | whether an engine is worth a full comparison |
| 4. Full comparison, 8 fresh tasks incl. 2 Music Production | yes | keep, replace or borrow |

**Frozen fresh tasks (proposed; confirm before any run)**
1. Music Production: free or low-cost resources that best teach mixing and mastering to a beginner
   home producer, and what learners criticise about them.
2. Music Production: where to learn sound design on free synthesizers (courses, channels,
   communities), and for whom each fits.
3. Do blue-light-filtering glasses improve sleep or reduce eye strain?
4. How reliable are refurbished laptops compared with new ones?
5. Does a four-day work week change productivity and wellbeing?
6. What works to reduce condensation and mould in a rented flat?
7. Is intermittent cold exposure beneficial for healthy adults?
8. How should a small team back up a shared file server at low cost?

**Codex usage:** read the 5-hour and weekly percentages before and after every LLM run and log
them with token counts; report the median and range over at least 5 runs, with no other Codex
use during a measured run.

**Component candidates** are added after the GitHub discovery reports are reviewed.
