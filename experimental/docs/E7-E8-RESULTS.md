# E7 (stopping rules) and E8 (gold-list evaluation): results on committed data

Date: 2026-12-12. Branch `exp/e7-e8`. Nothing in `validated/` or `HANDOFF.md` was touched.
Code and raw results: `experiments/e7_e8/` (`e7_replay.py`, `e8_gold.py`, `results/e7.json`, `results/e8.json`).
Reproduce: gunzip `data/bench__v4_hold.db.gz` and `data/bench__v4_smoke.db.gz` into a folder, then
`python -I e7_replay.py --data DIR --labels ../../../validated/experiments/2026-12-12-ranking/labels.json --out results/e7.json`
(needs numpy and scipy) and `python -I e8_gold.py --ranking ../../../validated/experiments/2026-12-12-ranking --data DIR --out results/e8.json`.
Resources: both scripts run in under a minute each on one CPU core, no network, no LLM, 0 Codex tokens.

## Verdicts

| | Verdict | Why |
|---|---|---|
| E7 | **Not decidable with committed data. No go, no reject.** | Every stored run executed only 29 to 36 live queries in 2 iterations (budget `max_queries=40`, `max_iterations=2`). The plan needs a run of 500+ queries. At this length no SnowBallSLR rule is evaluable at engine-iteration granularity, and at 5-query granularity the results are noise. |
| E8 | **Harness built and baseline measured; the independent gold list is still missing.** | The stored corpus gives a pooled gold list (540 distinct useful resources), which is circular for recall of discovery. The list of 30 to 60 known resources the plan asks for does not exist in the repository. |

## E7: what was run

Rules, all replayed on the same stored query sequence with the same labels (835-source corpus, labels from `labels.json`):

- **Current engine rule**, ported 1:1 from `validated/rengine/engine.py` (`_novelty`, window 20, threshold 4%), evaluated after each iteration as the engine does and after every query as an upper bound on its sensitivity.
- **SnowBallSLR** at pinned revision 065bac5: MarginalYield (eps 1%, k 2), AsymptoticCoverage (tau 95%), EstimatedRecall (Chapman two-arm, lower 95% bound, stability guard; advisory in SnowBallSLR, treated as authoritative here) and Budget (min yield 1 per 100). Code read from `snowballslr/stopping/` and `estimate/capture_recapture.py`.
- Settings were fixed before any yield curve was looked at (`PRE` in the script). Go criterion from the plan: loses 5% or less of distinct useful sources found after the stop point. I added two conditions, marked as mine: the rule must fire before the run ends and save at least 20% of queries.
- "Screened" = distinct sources first seen in a round. "Included" = distinct useful (relevant or partial) sources by label. Two round definitions: engine iteration (2 rounds per run) and blocks of 5 queries (6 to 8 rounds).

### The data is too short

| Run | Live queries | Iterations | Sources seen | Unlabelled share of those | Distinct useful | Yield of last fifth of queries |
|---|---|---|---|---|---|---|
| standing desks | 36 | 2 | 382 | 21% | 192 | 9.4% |
| heat pumps | 29 | 2 | 352 | 26% | 184 | 30.4% |
| creatine | 31 | 2 | 484 | 44% | 164 | 4.3% |

Unlabelled sources (never extracted because of the fetch budget) count as screened and not included, so yields are understated, most for creatine. Wilson 95% intervals on 5-query block yields are wide (for example 0 of 16 gives 0% to 19%, 2 of 38 gives 1.5% to 17%).

### Results with pre-registered settings, in the executed order

| Rule | standing | heat pumps | creatine |
|---|---|---|---|
| Engine novelty, per iteration or per query | never fires | never fires | never fires |
| MarginalYield 1%, k 2, per iteration | not evaluable (needs 2 rounds, both above 1%) | same | same |
| MarginalYield 1%, k 2, 5-query blocks | never fires | never fires | never fires |
| EstimatedRecall (two arms: SearXNG vs all other providers) | estimable in 3 of 8 rounds, lower bound of recall 7%, never fires | estimable in 3 of 6 rounds, lower bound 10% to 11%, never fires | estimable in 4 of 7 rounds, lower bound 12% to 13%, never fires |
| AsymptoticCoverage, per iteration | not attempted (needs 4 points) | not attempted | not attempted |
| AsymptoticCoverage, 5-query blocks | fires at query 30: saves 16.7%, loses 1.0% | never fires | fires at query 25: saves 19.4%, loses 1.2% |
| Budget min yield 1/100, 5-query blocks | fires at query 36 (a 1-query last block, 0 of 10): saves 0% | never fires | fires at query 25 (0 of 16): saves 19.4%, loses 1.2% |

Why the engine rule cannot fire here, on two independent counts: the largest group of non-explore queries has 8 queries, below the window of 20, and recent novelty is 90% to 98% against a 4% threshold. This matches the earlier note that no stopping rule has fired on any stored run.

### Order sensitivity (1,000 shuffles of query order within each iteration, 5-query blocks)

The order of queries inside an iteration is an arbitrary round-robin over providers, so a stop point that depends on it is fragile.

| Rule | Run | Fires | Median loss when it fires | Fires that lose over 5% | Runs that save 20%+ and lose 5% or less |
|---|---|---|---|---|---|
| AsymptoticCoverage | standing | 99.9% | 5.7% | 55% | 12% |
| | heat pumps | 72.3% | 4.9% | 50% | 0.1% |
| | creatine | 99.8% | 5.5% | 55% | 7% |
| MarginalYield 1% | standing / heat pumps / creatine | 2.9% / 0% / 5.2% | 0% (fires only on the last blocks) | 0% | 0% |
| Budget 1/100 | standing / heat pumps / creatine | 67% / 6% / 78% | 0% median, 10% to 24% of fires lose over 5% | | under 1% |
| EstimatedRecall | all | 0% | | | 0% |

Reading: the one rule that fires early does so on a 4 to 6 point curve fit, and under reordering it loses more than the 5% limit about half the time. The 1% yield rule is far below any yield observed (the lowest 5-query block with 10 or more sources screened was 4%), so it behaves as "never stop", as predicted earlier.

### Exploratory sweep of the yield threshold (not used to choose anything)

With 5-query blocks and k 2, thresholds of 5%, 10%, 20% and 30% fire on at most one run each, and only the 30% setting on standing desks saves anything real (query 25, saves 31%, loses 4.2%). With 3 runs and 6 to 8 rounds each this is a description, not evidence.

### Structural reasons the SnowBallSLR rules transfer poorly, independent of run length

- They assume iterations over a bounded citation graph. Our rounds are query batches on an open index where the reachable frame is not closed. SnowBallSLR's own documentation warns that capture-recapture estimates are optimistic or badly calibrated when this fails (its authors report 0% interval coverage for Chapman on their simulations).
- Capture-recapture needs two arms that capture the same items. Our two arms (SearXNG results vs all other providers) overlap very little: at the end of the runs 4 to 7 shared useful sources against 45 to 55 in the smaller arm. The estimator is refused until the overlap reaches 3 (first 3 to 5 rounds) and then estimates a population many times larger than what was found (lower bound of recall 7% to 13%). It would never stop a run, and that number is a statement about disjoint providers, not about how much is left to find.
- In the stored runs web search happens only in the first iteration (11 to 12 SearXNG queries); later queries are Reddit, GitHub, YouTube and academic APIs. A fall in yield partly reflects switching provider, not saturation. Of the useful sources first found in the second half of the queries, Reddit and academic APIs supplied nearly all (standing 8 Reddit, 4 video, 3 academic, 0 web; heat pumps 33 Reddit, 11 academic, 0 web).

### What E7 still needs (cannot be produced in the cloud container)

1. A long search-only run on the PC with SearXNG: 500+ live queries, at least 15 iterations or 100-query rounds, all providers, same three topics. The scripts accept any run database: `e7_replay.py --run NAME:DB:RUN_ID`.
2. Labels for the sources that run discovers. The existing labels cover only the 835 sources of the short runs. The same labelling procedure (model labels, blind sample as the independent check) has to be applied to the new sources, which needs the stored page text on the PC.
3. Round definitions fixed in advance for that run (the script's `iteration` and `block5` are placeholders; use rounds of 50 queries).

## E8: what was run

This section is pooled-corpus retention on topics outside the independent reference set. It is not discovery recall. Independent recall is measured separately: see `experiments/e8_discovery/PROTOCOL.md`.

WideSearch (ByteDance-Seed/WideSearch at 9825ba7) scores a returned table against a gold table by matching unique keys, then reports precision, recall and F1 by row and by item, plus a table-level success flag. For a list with one key column row-level and item-level scores coincide, so one set is reported. Matching here is deterministic (normalised title key, near-duplicate titles count once). WideSearch's LLM judge is not used. Its URL, exact, number and date matchers were not needed.

### Part A: pooled gold, 3 topics, 835 labelled sources

Gold = 540 distinct resources labelled relevant or partial (strict gold: 284 labelled relevant). Each variant from `results.json` is a system returning its retained set. Counts are summed over the three topics.

| System | Returned | Precision | Recall | F1 | Strict recall | Strict precision | Strict F1 |
|---|---|---|---|---|---|---|---|
| Validated engine (baseline) | 220 | 0.98 | 0.40 | 0.57 | 0.51 | 0.66 | 0.58 |
| + PubMed fix | 241 | 0.97 | 0.43 | 0.60 | 0.57 | 0.67 | 0.61 |
| Threshold, heuristics only | 330 | 0.93 | 0.57 | 0.71 | 0.66 | 0.57 | 0.61 |
| Keep all screened | 557 | 0.93 | 0.95 | 0.94 | 0.97 | 0.50 | 0.66 |
| Top 100 by heuristic | 278 | 0.96 | 0.49 | 0.65 | 0.56 | 0.57 | 0.57 |
| Top 100 by reranker | 267 | 0.99 | 0.49 | 0.66 | 0.59 | 0.63 | 0.61 |
| Top 100 by fusion | 275 | 0.99 | 0.50 | 0.67 | 0.58 | 0.60 | 0.59 |
| Top 100 by screen+fusion | 272 | 0.98 | 0.49 | 0.66 | 0.59 | 0.62 | 0.61 |

Changes against baseline (F1, useful gold): PubMed fix +0.03 (+5% relative), heuristic threshold +0.14 (+25%), keep-all +0.37 (+65%), top-100 variants +0.08 to +0.10. Success rate (retained set equals gold exactly) is 0 for every system, as in WideSearch where it is near 0 for most systems. No variant regresses on F1. On the strict gold, precision falls as retention rises (0.66 to 0.50 for keep-all), which is the cost the earlier report described. These figures agree with the earlier FINDINGS table; the new part is the per-slice view below.

Recall of useful gold by origin and by format (validated baseline, keep-all, top 100 by fusion). Precision is above 0.89 everywhere except code (GitHub, 4 gold items).

| Slice | Gold items | Baseline | Keep-all | Top 100 fusion |
|---|---|---|---|---|
| Reddit / forum | 115 | 4% | 97% | 17% |
| YouTube / video | 20 | 10% | 95% | 30% |
| Academic | 183 | 44% | 96% | 52% |
| Web | 218 | 57% | 94% | 70% |
| news | 28 | 46% | 93% | 57% |
| articles | 168 | 57% | 94% | 70% |
| docs / reports | 20 | 80% | 90% | 80% |
| GitHub / code | 4 | 75% | 100% | 0% |

The baseline's recall failure is concentrated in community and video sources (4% and 10%), then academic. Academic precision for keep-all drops to 0.89, the lowest of the large slices.

### Part B: independent probe (anecdotal)

Landmark documents taken from the results of three web searches run for this experiment (an independent search engine, not our engine), checked by identifier against every stored source, labelled or not. Item count is tiny, the list was not curated for relevance beyond topical queries, and variants of one document are counted once.

| Topic | Found by the stored discovery run | Notes |
|---|---|---|
| standing desks | 0 of 1 | The Cochrane review CD010912 (Shrestha et al., workplace interventions for reducing sitting) was never retrieved in any URL form |
| heat pumps | 2 of 5 | Both hits are heatpumpdata.energy.gov catalogue pages for NREL studies, not the NREL report PDFs |
| creatine | 5 of 6 | |

This is the only check in this experiment that does not depend on what our engine surfaced. It points the same way as Part A (the baseline misses material) but cannot support a percentage.

### What E8 still needs

1. The gold list of 30 to 60 known resources from the plan. It does not exist in the repository and must come from the owner or from a domain list the owner trusts. Format for `e8_gold.py` Part B: one entry per resource with its identifiers (URL fragments, DOI, PMID).
2. Independent labels (E0). Without them every number above rests on one labeller, the model, as the earlier findings state.
3. For Music Production resources specifically: a discovery run on the PC with the resource list frozen before the run.

## Limitations

- One labeller (the model), from titles and first lines; the owner's blind labels are not available here.
- The 835 sources are what three 30-query runs surfaced. Pooled-gold recall says what the variants lose relative to what was found, not what the open web contains.
- The three runs were produced by the validated search code of 2026-12-12; E7 results say nothing about runs of different length or topics.
- No LLM, network or resource-heavy step was needed; all time and CPU figures are under a minute per script.
