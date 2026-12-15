# Offline R1 scoring and receipt consistency checker
2026-12-15. Experimental preparation only. No live retrieval, model run, or actual PC validation. FREEZE.md and the protocol in 19 remain authoritative. Do not execute R1 until integration gates and owner-approved conditions are frozen.

## Run tests
From this directory:
```
python -m unittest -v
```
Observed locally: 12/12 synthetic tests passed (0.002 s). Both repository source blobs match exact locally tested files:
- score_r1.py: Git blob 8ef7ed2cdd215713fda4411b501e60a18817dad8; SHA256 d4cb135f21b24129f1ec6fdf7ae09811752ed919fbfb22a11400286816758b4e
- test_score_r1.py: Git blob 5fd2c921e258bcced7105579d74e441cd77cbf93; SHA256 3dc9aa7174b4c6d7f6f309a8f6ebf7f21ea2d5be7ce26145832cb864593f9e8c

## Post-verdict usage
Run only after the independent judge freezes the primary verdict and the owner reveals arm labels. Create a JSON packet based on the synthetic fixture in test_score_r1.py, replacing every value with actual frozen task settings, received logs and adjudicated verdicts. The fixture's numbers and fake model are NOT experiment defaults. No gold or private mapping goes to investigators.

```
python score_r1.py actual-post-freeze-packet.json
```
Schema 1 expects labels_revealed_after_freeze=true and tasks with unique task_id, corpus_version, index_version, model, effort, writer, caps, output_unit, criterion_ids, excluded, arms, verdicts. Caps are nonnegative integers for search, preview, read, metadata, retry, total, returned_bytes, output_size. Each arm is a run object (null if missing) repeating the six frozen identifiers, finished, stop_reason, output_size and ordered receipts. Each receipt has sequence, operation, status, retry boolean, returned_bytes (null if unknown), cumulative_calls and cumulative_bytes (null from the first unknown byte count). Retry is an annotation on a counted operation, not an additional operation. Record every returned byte including repeated and partial text; count failed calls. For excluded criteria supply a symmetric exclusion reason and both original verdict codes; do not fabricate codes for undecided cases. If adjudication is incomplete, leave verdicts null for the pair and retain the original audit separately.
 
After mapping, ordinary/adaptive verdicts must have exactly the frozen criterion IDs. Codes full=1, partial=0.5, absent/unsupported/contradicted=0; shared exclusions removed from denominator. Outputs include task-level coverage, verdict counts, score differences and cap/metadata issues, plus descriptive equal-topic-weight mean/median/range and win/tie/loss for scored pairs passing supplied-receipt checks. Incomplete or noncompliant pairs remain visible. Inspect their outcomes separately to avoid favorable selection. Do not represent compliant-subset mean as all planned pairs.

## Limits
Offline arithmetic and internal consistency only. The boolean freeze attestation, metadata, receipt completeness, reported bytes/output sizes and run completion are supplied by the coordinator, not independently authenticated. No wall/operator time enforcement, artifact hash authentication, cryptographic blind isolation, independent source-entailment or semantic unit check, citation precision, rare/all-essential evidence recall calculation, automatic adoption threshold, or live budget enforcement. These are separate protocol responsibilities; do not use this checker as a substitute for them. Malformed packets may raise an exception and must be fixed from actual records, never invented data. Numeric caps and adoption criteria still require owner approval. Do not extend this utility until actual PC receipts identify a necessary change.
