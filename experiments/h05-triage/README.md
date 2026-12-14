# H05: triage and stopping benchmark
2026-12-14 | Experimental, not merged into main.

Source: H03 numbered pack commit 80e450882ba885d071d1d6a70b4763c0609afc8b; historical checkpoint exp/h03-worker:experiments/h03-parallel-processing/published-run/sequential-progress/checkpoint-partial-118.json (2,593 of 8,398 IDs processed; 5,805 pending). No H03 checkpoint changed.

## Consolidated prior results
- Packing benchmark: 1,487 records, 79,107 body words; 50 records/6k words: 30 batches; 100/6k: 16; 200/6k: 14; 200/12k: 8; 400/12k: 7.
- Same-conversation score comparison: 30 vs 60 on 60 records, 57/60 exact; 100 vs 200 on 200 short comments, 195/200 exact, 52 vs 54 selected at >=3. Not independent; consistency is not accuracy.
- Shared context: 729 comments, 50,993 bare words vs 105,678 repeated context vs 53,719 shared context at max 200 records/12k words. Context sources capped at 80 words. On a separate 1,512-comment cohort, grouping threads yielded 91,828 words vs 205,058 repeated. Whole-thread packing across two cohorts (2,982 comments): 80-word context 167,618 words/18 batches; 160-word 174,664/18; full available context 192,711/19; zero split threads. Word counts omit prompt and output overhead.
- Cascade pilot (200 short comments): direct full context 16,775 words; first pass bare + score-2 contextual review 13,933; adding 19 flagged low-score comments 15,295. Estimated 8.8% remaining textual saving, not measured inference savings.
- Threshold pilot: 80 purposively sourced comments, 36/80 >=3; 56 pending after checkpoint reconciliation, 24/56 >=3, 33/56 >=2. See scores.csv. Historical speeds (different runs): 98 triage/min, 36.43–43.28 extraction/min; conditional savings at 24/56 selected approximately 13–20%, excluding audit overhead.
- Historical audit: 2,472 formulations in 15 extraction JSONs; 24/80 completed, 16/24 previously cited. Recall of cited IDs: >=1 16/16, >=2 14/16, >=3 11/16, >=4 3/16. Historical citations are not gold labels for distinct novelty. Lost at >=3: R0403, R0627, R0827, R0360, R1730. Contextual audit of 32 pending low-score comments found candidate findings R3512 [16683–16686], R3913 [18126] with root [17719–17724], R5704 [24763–24764] with root [24730–24734]. No independently verified novelty.
- Encoding 80 scores: JSON 2,001 UTF-8 bytes; ID+score 639; grouped IDs 409; positional digits 80. Grouped IDs permit coverage and duplicate checks; byte counts are not token counts.
- Random pending pilot: n=30, 13/30 >=3; see random-audit.csv. Sorted pending IDs, Fisher–Yates using unsigned 32-bit LCG multiplier 1664525, increment 1013904223, seed 20261214. Full target text and available context prefixes, one reviewer. R2773 changed from 2 to 1. No inference independence, no validated novelty.
- Stopping: fixed-sample hypergeometric bounds for N=5805, zero positives at n=50/100/200/300/600: 336/169/84/56/27 remaining positives at one-sided 95% confidence. Simulation (25,000 trials, seed 20261214; hypothetical N=3317, R=500, 95% recall, perfect labels): at K=50 residual positives, unsafe stop rates for 50 or 100 consecutive negatives, fixed n=400, and four prespecified Bonferroni looks were 100%, 99.86%, 0.22%, 0.04%. Statistical methods frequently fail to certify stopping. Record recall is not distinct-claim recall.

## Decision
Prioritize extraction with scores, keep all records available, prefer whole-thread context and compact explicit ID groups. Do not irreversibly discard records or certify coverage from consecutive negative results. Further validation must use exact B/B+ inventory, independent labels, comparable elapsed time and token measurements. No subscription consumption measured. Results reported here are a consolidated summary, not a reconstruction of every earlier raw intermediate output.

Method references: https://doi.org/10.1186/s13643-020-01521-4 ; https://doi.org/10.1186/s13643-024-02699-7 .
