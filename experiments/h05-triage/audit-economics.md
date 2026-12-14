# H05: audit economics and ranking utility
2026-12-14. New calculation executed in Code Mode; audit-economics.js reproduces the 216-row exact scenario grid. No independent semantic model or elapsed inference measurement.

## Audit economics
Assumptions: N=5805, selected=round(N*24/56)=2488, rejected pool M=3317; triage=98 records/min; extraction=36.43 or 43.28/min; equal record costs. These are historical rates and scenario assumptions, not a measured controlled pipeline. Assume R=500, 1000 or 1500 true positives already extracted, K=0,10,25,50,100,200 true residual positives and perfect binary labels in random sampling. Fixed n=100,200,400,600,800,1000; 95% recall target, one-sided alpha=.05. The hypergeometric test follows Callaghan & Müller-Hansen (2020), https://doi.org/10.1186/s13643-020-01521-4 . No repeated-look alpha adjustment needed within each independent scenario. The grid is a sensitivity analysis, not a license to choose a stopping point after seeing audit outcomes.

If certification succeeds, normalized saving relative to exhaustive extraction = (M-n)/N - v_extract/v_triage. If certification fails, exhaust the remaining pool: total time = exhaustive extraction plus triage overhead. Expected saving = P(certification)*(M-n)/N - v_extract/v_triage. Maximum affordable audit size even with certain certification: 1,159 at slow extraction or 753 at fast extraction. At R=1000, fast extraction and n=400:
- K=10: certification 89.04%; expected saving +0.58%.
- K=25: certification 40.45%; expected saving -23.84%.
- K=50: certification 4.88%; expected saving -41.71%.
At n=600, K=10: expected saving +2.47%; K=25: -10.99%. Maximum unconditional unsafe certification across scenario grid: 3.13%. These are exact hypothetical probabilities, not observed corpus outcomes; independent, accurate labels are required. No semantic novelty ground truth or reliable estimates of R and K.

## Ranking diagnostic
On 24 previously completed IDs, 16 cited by an incomplete historical extraction inventory; 8 uncited are not necessarily negatives. AUC against citation proxy = 0.79688. Random ordering expected recall = fraction of records inspected. Score ordering uses descending score and uniform tie ordering.
- 4/24 inspected: expected cited-ID recall 18.75%, random 16.67%.
- 6/24 inspected: expected cited-ID recall 31.25%, random 25.00%.
- 12/24 inspected: expected cited-ID recall 68.75%, random 50.00%.
- 18/24 inspected: expected cited-ID recall 87.50%, random 75.00%.
- 21/24 inspected: expected cited-ID recall 100.00%, random 87.50%.
- 24/24 inspected: expected cited-ID recall 100.00%, random 100.00%.
This is retrospective, very small and not independent; does not establish claim-level novelty or coverage. It can only diagnose priority ordering against historical evidence.
## Proposed decision
If comprehensive inventory is required, avoid a separate paid semantic triage unless it has measurable ordering benefits or enables proven safe stopping with positive net savings. Preserve whole-thread context and use direct extraction with incremental deduplication as the comparator. Next controlled test should compare extraction output formats and deduplication costs on the same thread set, keeping exact evidence IDs and all distinct exceptions.
