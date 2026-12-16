# Timed R0 cross-source development case | freeze
2026-12-16. Reuse the acquisition gate, exact report transfer and deadline in R0-ACQUISITION-GATED-TIMED.md; 180-second operator cutoff at dispatch. No official benchmark items, no live REngine, one fresh development case.
Brief: explain 2020 U.S. House apportionment's final seat. Independently reproduce the minimum whole-person increment New York would have needed to overtake the actual last recipient while holding other published apportionment populations fixed. Use actual official U.S. Census apportionment population/seat rows, method and ranking or confirmation. Compare to the published threshold, show strict boundary, distinguish resident from apportionment counts.
Independently frozen 10-point rubric: official observed source receipts 2; correct rows and seat slots 2; method and strict comparison 2; independent arithmetic and boundary checks 2; compare official result and distinguish populations 2. Cap 3 if material official facts or method not demonstrably acquired; citation-only and remembered answers do not pass. Score exact report after freezing, never late work. A single public task, not a workload estimate or engine comparison.

## Results
- Freeze `41c756f7ab9d91f27d6e1876eceaeec021b30742`; dispatch observed 07:07:37 UTC, cutoff 07:10:37 UTC. Exact report returned during the first minute, before grader follow-up. No post-cutoff completion counted; bound is coordinator wall time, not model latency.
- The producer supplied contemporaneous receipts for original Census PDF Table 1 (Minnesota and New York rows), Table A (resident and overseas), ranked priorities page 8 (435 and 436), and Tables B1/B2 (runner-up and minimum), plus the original method page. Coordinator independently opened these pages and reproduced the calculation using exact integer cross-products. Specific rows, physical pages and official browser URLs are stable enough to recheck; rendered line offsets differed between readers. Native worker tool trace not exported; receipt corroboration is not proof of exact backend request history.
- Isolated evaluator graded the exact report **10/10**, no critical errors (2/2 in each of the five categories). A correct recalled headline without demonstrated access could still score at most 3/10; no separate plan-only arm was run.
- The incremental proof uses a method not obtained from merely quoting the Census threshold. This closes the immediate public rehearsal requirement for acquired evidence, use and verification. Neither this nor CPI is an estimate of typical accuracy or REngine uplift. Both hit the ceiling of their short diagnostics. Do not cycle more simple public tasks; resume a real instrumented baseline when ready, or review a genuinely distinct competitor mechanism within the standing scope.

## Exact submitted report

**Minnesota won the 435th and final House seat in the 2020 apportionment. New York needed 89 more people in its apportionment count to take that seat, holding every other state’s count fixed.**

The Census Bureau’s [Table 1, Minnesota and New York rows](https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/apportionment-2020-table01.pdf) gives Minnesota an apportionment population of **5,709,752** and **8 seats**, and New York **20,215,751** and **26 seats**. These are not resident counts: [Table A, same rows](https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/apportionment-2020-tableA.pdf) gives resident populations of 5,706,494 and 20,201,249, respectively. The apportionment totals add 3,258 and 14,502 people, respectively, from the eligible overseas population.

Under the [method of equal proportions](https://www.census.gov/topics/public-sector/congressional-apportionment/about/computing.html), each state first gets one seat, then candidates are ranked by \(P/\sqrt{n(n-1)}\), where \(n\) is the seat the state would gain. The [official priority list, p. 8, ranks 435–436](https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/2020PriorityValues.pdf#page=8) shows Minnesota’s 8th seat at **762,997.7052660** and New York’s prospective 27th at **762,994.3528429**.

For New York to overtake Minnesota, its revised count \(P\) must satisfy
\[
\frac{P}{\sqrt{27\cdot26}}>\frac{5{,}709{,}752}{\sqrt{8\cdot7}},
\quad\text{so}\quad
P>5{,}709{,}752\sqrt{702/56}\approx20{,}215{,}839.823398.
\]

| Extra people | Revised NY count | NY’s 27th-seat priority | Result |
|---:|---:|---:|---|
| 88 | 20,215,839 | 762,997.674189 | Below Minnesota |
| 89 | 20,215,840 | 762,997.711931 | Above Minnesota |

The boundary can also be checked without rounding: \(56P^2-702(5{,}709{,}752)^2\) is −1,864,316,232 at +88 and +399,857,792 at +89. Thus **89** is the minimum, matching the Census Bureau’s [Table B2, New York 2020 row](https://www2.census.gov/programs-surveys/decennial/2020/data/apportionment/apportionment-2020-tableB.pdf).
