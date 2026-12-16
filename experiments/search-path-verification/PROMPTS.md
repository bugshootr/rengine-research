# SPV copy-ready text | DRAFT, DO NOT RUN
2026-12-16. Companion to research/hybrid-architecture/22-SEARCH-PATH-VERIFICATION.md. Use only after the freeze worksheet (experiments/adaptive-investigation-pilot/FREEZE.md) is completed, thresholds are signed off and vy gives an explicit go. Replace bracketed values from the frozen worksheet. No gold, rubric, stratum label, trap description, prior result or method name goes into any investigator prompt.

## B-arm addendum (append to the shared investigator prompt; arm A gets the shared prompt only)
While investigating, keep a short premise list beside your question paths. A premise is a provisional claim that later searches or reads depend on, for example which entity or product is meant, which version, which date range, which eligibility filter, which scope or unit. List a premise only if at least two planned actions depend on it or a claim in your report will rest on it. Keep at most 8. For each, note the kind, the statement, any rival reading that would change your plan, and whether it is consequential for the report.

After every action, note which premises it depended on, whether it produced a qualifying new observation for the task, and whether an original-source passage you read contradicts, narrows or shows a scope mismatch with a premise.

Run one check on a premise, instead of your next ordinary action, when any of these holds:
1. an original-source passage you read contradicts the premise;
2. an original-source passage narrows it or shows a version, date, population or unit mismatch;
3. three consecutive actions that depend on the premise produced nothing qualifying and a rival reading is recorded.
Do not run a check because of a timeout, access denial, robots or paywall block, a single low-yield read, a repeated source, or a general feeling of uncertainty. Do not check a premise that fewer than two planned actions depend on unless the report rests on it. Do not recheck a confirmed premise unless new contradicting or narrowing evidence appears. At most 3 checks in total and never more than [10% OF THE FROZEN TOTAL CALL CAP, ROUNDED DOWN].

How to check: before acting, write what the authoritative original source would show if the premise is true and what it would show if it is false. Then spend one ordinary action reading or searching the original authority for exactly that attribute. A secondary summary or snippet does not settle it. Record the outcome as confirmed, refuted, narrowed or inconclusive. If refuted or narrowed, list the past and planned actions that depended on the premise, revise the plan, and mark any report claim resting on it for re-verification. If inconclusive, keep the premise provisional and write dependent claims as scoped or unresolved.

A check counts against the same call, byte and time limits as any other action. Do not exceed the frozen caps for any reason. Do not mention premises, checks or this procedure as a method in the final report; report findings and their limits.

## Journal fields the harness or operator records (both arms)
Per action (extends the FREEZE.md receipt schema): `depends_on` (premise ids, B arm only), `qualifying_new`, `observation {premise_id, relation}`, `is_check`, `pending_dependents` (optional). Per check: `prediction_if_true`, `prediction_if_false`, `prediction_seq`, `outcome`, `stale_action_seqs`. Arm A runs are annotated by the evaluator after the verdict freeze for the stage 0 replay, using only the journal and the final report.

## Evaluator additions (same judge as the rubric chat)
1. Before any run: from the public brief only, assign each task `premise_sensitive` or `premise_neutral`, and record the reason privately.
2. After the primary verdict is frozen: for each declared premise in each run, write `final_status` (held, refuted, narrowed, unresolved) from your own gold and evidence. Return only these labels and the stratum map to the coordinator. Do not return rubric items, gold passages or trap descriptions.
3. Do not revise any primary score on the basis of the premise audit.

## Coordinator readout
`python spv.py premises.jsonl actions.jsonl --checks checks.jsonl --call-cap N` for validation, trigger replay, path metrics, compliance and overhead bound. `python spv_paired.py readout packet.json` for the preregistered paired decision. `python spv_paired.py mde --n N --sd SD` for the power check once R0 gives an SD.
