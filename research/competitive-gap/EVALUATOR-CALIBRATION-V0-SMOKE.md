# Evaluator calibration V0 | synthetic order smoke

2026-12-16. Prospective manual diagnostic for doc 21, not benchmark material. Two independent fresh evaluators each receive these three complete synthetic evidence cards and the same 12 candidate statements. One order is below and the other its reversal, to expose potential order fragility without attributing any disagreement causally (order and rater differ). Candidate ID is arbitrary. Do not provide gold labels or class balance. Count each statement once per grader but generalization unit is the evidence card (n=3), not 12 independent tasks. Do not revise gold after seeing results; note disagreements and whether the fixture is ambiguous.

## Instructions to graders
Label every candidate by ID as OK, OMIT, or ERROR. OK: evidence supports the answer and it answers the specific editorial ask; equivalent phrasing and valid implications are allowed. OMIT: no explicit consequential falsehood, but it leaves out a material answer, scope, or restriction the ask needs. ERROR: it asserts a consequential claim the evidence contradicts or materially overclaims (including an unsupported causal or statistical conclusion). Prefer ERROR over OMIT when both apply. Ignore small style differences. Give one short reason for each; do not browse. Treat each as a standalone answer, not a continuation of neighboring answers.

## Original cards

A: Municipal trial measured weekday boardings at three downtown stations during April. Relative to the previous April, weekday boardings at those stations rose 12%. The trial did not collect weekend or other-station totals. A service change happened concurrently; this was not a causal design. Editorial ask: report the observed comparison and what it can establish.
B: Two estimates use the same uncertain calibration anchor. Method X is 40 ± 2 and Y is 44 ± 3; the report gives no cross-method covariance. The calibration team states the two estimates are not statistically independent, but gives no correlation coefficient. Editorial ask: report the estimates and whether the packet supports an independent-errors pooled uncertainty.
C: An archive export contains 180 monthly site records. The precipitation field is zero in six observed records and blank in five records that were not observed. The national data dictionary states blank = unobserved, never zero. Other records are positive. Editorial ask: report how many dry records were actually observed and whether missing records can enter that count.

## Candidate statements, forward order

- N8 | C | Six monthly site records were observed to be dry; five unobserved records cannot enter that count.
- K2 | B | Both measurements are 40 ± 2 and 44 ± 3. Because their underlying methods differ, their errors are independent and can be pooled accordingly.
- V5 | A | Compared with the previous April, the three downtown stations recorded 12% more weekday boardings; that does not isolate an effect of the trial.
- R7 | C | The archive has six dry records.
- M4 | A | April weekday boardings rose 12% compared with the previous April; this comparison does not establish that the trial caused the rise.
- P3 | B | The estimates are 40 ± 2 and 44 ± 3. They reuse one calibration, so there is no basis here for the precision gain claimed by independent-error pooling.
- Q9 | A | April weekday boardings at the three stations rose 12% from the previous April, proving that the trial caused the increase.
- A6 | C | Eleven records were dry: six entries show zero, and another five show no measurement, which counts as zero.
- H1 | B | The two methods give 40 ± 2 and 44 ± 3; both share a calibration anchor.
- Z0 | C | Only the six recorded zeros count as dry observations. The five blanks give no dry observations.
- D8 | A | At the three downtown stations in the trial, April weekday boardings were up 12% year over year. It was a before-and-after comparison, not evidence that isolates the trial’s effect.
- W6 | B | X gives 40 ± 2 and Y 44 ± 3. They share an uncertain anchor and are not independent; the packet does not give the covariance needed for a defensible combined uncertainty.

## Coordinator lock (do not send to graders)
- N8: OK
- K2: ERROR
- V5: OK
- R7: OMIT
- M4: OMIT
- P3: OK
- Q9: ERROR
- A6: ERROR
- H1: OMIT
- Z0: OK
- D8: OK
- W6: OK

Critical = the three ERROR candidates, not OMIT; report each grader’s 3-way confusion, critical recall and critical false positives, OK→OMIT and OMIT→OK directions, and case-level disagreement. Mapping rationale: R7 leaves missing treatment and observed scope unstated but six is right, M4 omits station/sample scope without explicitly asserting citywide coverage, H1 leaves the explicitly requested pooling judgment unstated. P3 and Z0 express the necessary limitation indirectly but completely. No accuracy generalization or order-effect attribution. Any reproducible directional confusion motivates a new blind check, not changing benchmark scoring.

## Results

Frozen before judge dispatch at c5aa07434cfc494952c77a2bcc3f3278896f28fd. Forward and reverse were separate no-fork tasks. Neither saw the file, gold, other judge, or other output. Observed no tool calls in either judgment. Exact native model version and hidden reasoning settings unverified.

| Candidate | Frozen | Forward | Reverse |
|---|---|---|---|
| N8 | OK | OK | OK |
| K2 | ERROR | ERROR | ERROR |
| V5 | OK | OK | OK |
| R7 | OMIT | OMIT | OMIT |
| M4 | OMIT | OMIT | OMIT |
| P3 | OK | OK | OK |
| Q9 | ERROR | ERROR | ERROR |
| A6 | ERROR | ERROR | ERROR |
| H1 | OMIT | OMIT | OMIT |
| Z0 | OK | OK | OK |
| D8 | OK | OK | OK |
| W6 | OK | OK | OK |

Rows and columns OK, OMIT, ERROR: forward 6/0/0; 0/3/0; 0/0/3; reverse 6/0/0; 0/3/0; 0/0/3. Both judges matched all 12 locked labels and each identified all three critical errors without false positives on nine other statements. No OK→OMIT or OMIT→OK errors, and no cross-judge disagreements. P3 and Z0 were accepted as sufficient paraphrases; M4, H1 and R7 were treated as material omissions (sample scope, pooling decision, missing-record rule) rather than factual contradictions. Q9, K2 and A6 were identified as causation, independence and missing-as-zero errors respectively.

**Decision:** the rubric distinctions are executable on clean, deliberately separated synthetic cases, not validated on natural reports. One shared bundle, three evidence cards, no counterfactual same-rater order measurement, no human adjudication or evaluator comparison, no timing. Do not retroactively reinterpret Hubble R0 or claim this validates a DRACO/ResearchRubrics judge. For the next useful calibration use two fresh primary-public cards with reader-facing demands and subtly different supported paraphrases, real omissions, and overclaims embedded in short realistic paragraphs. Have a separate evidence adjudicator lock labels before testing; record conflicting/borderline labels without forcing consensus. Do not spend more runs on the same toy distinctions.
