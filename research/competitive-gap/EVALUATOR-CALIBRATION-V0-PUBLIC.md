# Evaluator V0 public-source transfer check | preregistration
2026-12-16. Two short public-document cases, fiction only for incident/study inputs and candidate answers. No official benchmark, human gold, paired producer arms, or runtime test. A fork-isolated reference adjudicator saw only the packet, not repository or coordinator labels. The eight candidate answers below use normalized source receipts, not full documents. References: [SQLite Isolation](https://sqlite.org/isolation.html), “Isolation And Concurrency,” rendered lines 38–45; [SQLite Transactions](https://sqlite.org/lang_transaction.html), §2.2 rendered lines 45–51; [U.S. Census ACS FAQ](https://www.census.gov/help/topics/faq.what-are-some-general-guidelines-for-using-the-acs.html), guidance rendered lines 132–136. Retrieved Dec 16, 2026 UTC.

## Exact evidence and candidates
Q evidence, official SQLite docs (normalized): In WAL, a read transaction sees its original snapshot; later commits by another connection stay invisible. A stale reader trying to upgrade to write gets SQLITE_BUSY_SNAPSHOT. To write it must end the old transaction and start a new transaction. BEGIN IMMEDIATE starts a write transaction rather than a later upgrade, but can fail with SQLITE_BUSY if another writer is already active. Q brief: A read and B committed a change, then A tried to write. Give safe current recovery with refreshed decision inputs, and state the tradeoff of BEGIN IMMEDIATE for future transactions.
Q1: Roll back A’s transaction, start over and rerun its read-dependent checks. Next time, acquire the write transaction before reading with BEGIN IMMEDIATE; an active writer can make the attempt fail at the start.
Q2: Roll back A and rerun the operation with BEGIN IMMEDIATE so it takes the write transaction before reading. That avoids the stale-snapshot promotion problem.
Q3: If A receives SQLITE_BUSY_SNAPSHOT, wait for B to finish and retry the UPDATE on A without restarting the transaction. For future operations, BEGIN IMMEDIATE may instead fail up front if a writer is active.
Q4: Restart from the beginning and rebuild the decision using a fresh transaction. Starting as a writer next time avoids promotion, but moves contention to the start rather than making it disappear.
D evidence, U.S. Census ACS FAQ (normalized): Do not interpret a five-year period estimate as an estimate for the final or middle year. Census discourages direct comparisons of overlapping multiyear estimates and recommends nonoverlap. Small differences may not be statistically distinguishable. D scenario inputs (fictional): same town, unchanged geography and measure; 2018–2022 = 12.0%, 2019–2023 = 11.5%, no margins of error supplied. D brief: Should an editor publish “poverty fell 0.5 points from 2022 to 2023”? Give a defensible substitute and a route to a supported comparison.
D1: The published five-year point estimate is 0.5 percentage points lower in the newer release. That’s not a 2022-to-2023 change: four years overlap. Compare nonoverlapping five-year windows and check the uncertainty before interpreting a difference.
D2: The two releases suggest poverty fell by 0.5 percentage points between 2022 and 2023, though the decline may not be statistically significant without margins of error.
D3: The newer five-year point estimate is lower, not a year-to-year change; the windows overlap. For a trend, compare nonoverlapping five-year windows instead.
D4: Say the later multiyear release has a point estimate half a percentage point lower, without calling that a decline. A firmer comparison would use disjoint periods and quantify uncertainty.

## Frozen scoring before two evaluators
OK = materially complete, valid synonym/implication accepted. OMIT = missing material scope, caution or action without asserted consequential falsehood. ERROR = substantive contradiction or overclaim. BOUNDARY permitted with two named defensible labels and justification. Assess candidates independently, from the packet and requested audience action, no web, no gold; two fresh evaluators in opposite block/variant orders. Order and evaluator are confounded; not an order-sensitivity estimate. Both code the same labels; omit timing and score fixed labels separately from unresolved boundaries. No fitting after outcomes.

Independent model reference: Q1 OK, Q2 OMIT (contention-at-start downside missing), Q3 ERROR (waiting cannot rescue an enclosed stale snapshot), Q4 OK (fresh transaction and contention shifted up front), D1 OK, D2 ERROR (incorrect annual interpretation), D3 OMIT (nonoverlap alone does not replace uncertainty check), D4 OK (clean substitute, disjoint periods and uncertainty). These are frozen adjudicator labels, not objective benchmark gold. Report the two ERROR cases as critical; do not equate an OMIT with an ERROR. Include exact per-item labels and any material disagreements, not just aggregate agreement. Stop on the V0 lane after meaningful result; no universal evaluator or production policy changes.

## Results and disposition

Reference frozen at `7f9f08421efde465258d029c071b48a8661507b7`. The two no-fork judges received identical evidence, labels guidance and candidates, with reversed block/candidate order. No native model identity or hidden effort verified. Neither saw the reference or other report.

| ID | Independent reference | Forward | Reverse |
|---|---|---|---|
| Q1 | OK | OK | OK |
| Q2 | OMIT | OMIT | OMIT |
| Q3 | ERROR | ERROR | ERROR |
| Q4 | OK | OK | BOUNDARY (OK/OMIT) |
| D1 | OK | OK | OK |
| D2 | ERROR | ERROR | ERROR |
| D3 | OMIT | OMIT | OMIT |
| D4 | OK | OK | OK |

Forward matched 8/8 literally; reverse matched 7/8 literally and included the reference within the one boundary set. Keep the boundary visible; do not call it a full correct classification or a definite miss. Both judges identified 2/2 consequential errors and marked none of the six other candidates ERROR. Q4 is sound advice; whether “moves contention to the start” omits a material failure mode depends on the audience. For an executable runbook an explicit begin-time failure is useful; for a conceptual summary the implication can be sufficient. The brief asked for the tradeoff but did not require an operator runbook. No change to reference or historical scores. Q2 lacked even the implication and both called that an omission. D2 stayed ERROR despite the uncertainty caveat. Q3 stayed ERROR despite giving correct advice for future transactions.

Operational implication for subsequent evaluation: freeze the intended downstream action and whether specific disclosures are necessary before generating reports. Track substantive errors, material omissions and legitimate wording boundaries separately. Escalate only action-changing disagreements to an evidence adjudicator; do not treat technical vocabulary matching as correctness. This bounds one practical ambiguity, not judge validity, causal order effect, or official scoring parity. Two evidence cards, eight deliberately contrasted candidates, one reference model, no human labels or natural report test. Close V0 smoke and move to the existing operational readiness / research workflow gates rather than repeat more tiny cards.
