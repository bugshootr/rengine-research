# T1 three-arm A/B protocol: implicit-requirements pass with a length-matched control
2026-12-16. Status: PRE-REGISTRATION DRAFT. Nothing here has been run. No tokens were spent producing it. Execution needs vy's approval of the run budget and the PC (see section 9). Plugs into R0 as an optional intervention stage; it does not replace R0 and does not change any frozen R0/R1 material.

Origin: candidate T1 in [GAP-CLOSURE-RANKING.md](GAP-CLOSURE-RANKING.md). Mechanism code: `experimental/rengine/director/scoping.py`, tests `experimental/tests/test_scoping.py`.

## 1. Question and honest prior
Does asking the director, at scoping time, for the requirements an expert reader would expect but the prompt never states (plus explicit completion criteria per sub-direction) raise rubric-graded report quality at equal retrieval budget, writer and deadline?

Prior evidence is weak. The failure diagnosis is strong (ResearchRubrics: implicit reasoning plus synthesis about 45 to 50% of failures; its authors doubt prompt tuning alone fixes it). The intervention itself is supported only indirectly (EDR ablations on a different metric) and is weakened by DuMate's small writer-guidance increment. DRACO showed longer output did not help. A null or negative result is a plausible outcome and counts as informative.

## 2. Gate: do not run before R0 names a loss location
T1 targets implicit and synthesis failures. Run it only if R0 (or the 80-report experiment on the director branch) shows that missed expert-expected content, rather than acquisition or access, is a material share of lost rubric points. If R0 shows the loss is acquisition, use doc 20. If R0 shows omission despite a sufficient packet, doc 21 E-S1 comes first. The gate decision and its evidence are recorded in the run manifest (section 8).

## 3. Arms
All arms use the same director model, retrieval budget (query and provider ceilings), deadline, writer, and writer prompt. Only the scoping call differs.

| Arm | Scoping call | Objective passed to the engine | Worker brief |
|---|---|---|---|
| A | Baseline: sub-directions only (`INSTRUCTION_A`) | Unchanged | Label and description |
| B | Implicit-requirements pass (`INSTRUCTION_B`): 3 to 10 requirements, sub-directions with 1 to 4 completion criteria each | Objective plus rendered "Implicit requirements" block | Label, description, "Done when" criteria |
| C | Arm A instruction plus generic pad (`pad_for_arm_b`) | Objective plus generic pad, same est-token length as B's rendered block on the same topic (`yoked_pad`) | Label and description |

Why C exists: B adds tokens to the director prompt, the objective and the worker briefs. DRACO suggests length alone does not help, but this is not established for input-side guidance. C pays the same token cost with no topic-specific content, so B minus C estimates the effect of the requirement content and C minus A estimates the effect of added generic text.

Length matching rules, enforced in code and tests:
- Prompt side: `pad_for_arm_b` sizes arm C's scoping prompt within 3% of arm B's (est_tokens, 3.5 chars per token). The project estimator is a proxy; report real tokenizer counts too.
- Objective side: `yoked_pad(block_B)` is within 5% of arm B's rendered block. Arm B must run first on each topic. Because the yoke uses B's actual output, C is paired to B per topic.
- Worker briefs: completion criteria add tokens in B only. Record B's added brief tokens per topic and report them; this part is not matched, and it is the part that is part of the treatment, since the criteria are the intervention. If the C-versus-B comparison must also match it, add arm C2 (generic "stop when you have enough evidence" lines of equal length). Not in the base design; add only if vy wants the criteria effect separated from the requirements effect.

Fallback: if the arm B call fails or validates to fewer than 3 requirements, the run proceeds as arm A and is recorded `fallback_a`. Fallbacks are analysed as intention-to-treat (kept in arm B) and also per protocol (excluded); report both and the fallback rate.

No-leak rules: the scoping input is topic and objective only. No rubric text, evaluator criteria, gold lists or source text reach any producer step. The scoping prompt must not mention grading. The validator rejects unknown fields so the director cannot return anything that changes providers, ceilings, delays, robots or filters.

## 4. Topics and design
- Topics: fresh private development briefs, not the exposed ones (Bucharest weather, BLS, apportionment, SQLite). Source: new briefs authored by an isolated evaluator thread, rubric frozen before any producer runs (existing R0 pattern). Never reuse a topic across arms for training, and do not tune the T1 prompt on these topics.
- Mix: DRACO-style and ResearchRubrics-style briefs, at least a third needing comparison, time frame or counter-position content that the brief leaves implicit. Rationale: gives B room to matter and checks the mechanism rather than hiding it in easy tasks. Record a pre-run label per brief (mostly explicit, mixed, mostly implicit), assigned by the evaluator before arms run.
- Sample: proposed 12 topics for a first pass, 3 arms each, 36 producer runs. Each cell is generated once; repeat producer runs on 4 topics (all 3 arms, 2 extra seeds) to estimate run-to-run noise. Total 36 + 24 = 60 producer runs. This is a pilot-sized design, adequate to detect only a large effect (see section 6). Do not describe it as confirmatory.
- Order: topic order randomized with a recorded seed. Arm order within a topic is B, then C (yoked), then A, with the arm-to-label mapping hidden from graders.
- Deadline: same hard wall-clock cutoff for every run. Record actual wall time, queries issued, sources acquired, and director tokens per run.

## 5. Scoring
Primary metric (declared now): rubric-weighted score on the privately frozen per-topic rubric, graded by two independent graders blind to arm, exact final reports in randomized order, same grader model and prompt for all. Report the mean of the two graders and the grader disagreement rate.

Secondary, all pre-declared:
1. Score split by criterion type: explicit, implicit, synthesis, communication (the ResearchRubrics split). The mechanism predicts B gains concentrate in implicit and synthesis. A gain only in explicit criteria contradicts the mechanism and should be reported as such.
2. Critical-flag count (fabrication, unsupported recommendation), as a harm check.
3. Citation check: share of citations with a retained original span (T4 policy), as a harm check.
4. Report length (est tokens and words), and score per 1,000 words, to expose padding effects.
5. Cost: director tokens, total LLM tokens, wall time, sources acquired.
6. Requirement coverage audit, arm B only: share of the B requirements that the final report addresses, judged by one grader with the requirement list. Descriptive; it checks follow-through, not quality.

Grader isolation: graders see the report and the frozen rubric only. They never see the arm, the scoping output, or the objective block. Strip the "Implicit requirements" text if it leaks into the report header.

## 6. Decision rules (frozen before any run)
Effect sizes below are proposals, flagged as unapproved, in the same spirit as doc 21's unapproved thresholds. vy may change them before the freeze, not after.
- Unit: topic. Paired differences per topic: B minus C (primary contrast), B minus A, C minus A.
- Estimate: mean paired difference in rubric points (percent of maximum) with a bootstrap 95% interval over topics (10,000 resamples, fixed seed), plus the run-noise estimate from the repeated topics.
- Primary success: B minus C is at least +3 points, the interval excludes 0, no more than 1 of 12 topics worse than 5 points, and critical flags in B no higher than in C.
- Practical read of B minus A: report it, but a B-over-A gain with no B-over-C gain is attributed to added text, not to the requirement content, and does not support adopting T1.
- Harm: B citation share more than 2 points below C, or B critical flags higher than C by 2 or more across topics, blocks adoption regardless of score.
- Power statement: with 12 topics and typical judge noise of several points per report, this design resolves only effects of about 4 points or more. A smaller true effect will most likely show as inconclusive. Inconclusive means no adoption and no rejection; a second batch of fresh topics may then be requested.
- Adoption bar for the director default: primary success twice, on independent topic batches, then a check that the gain survives the full pipeline against the R0 baseline. One pilot never adopts T1.
- Report all arms, all topics, all fallbacks, including negative results. No topic is dropped after unblinding except for pre-declared infrastructure failure (producer crash, access failure identical across arms), decided by someone who has not seen scores.

## 7. Confounds and how they are handled
- Extra director call in B and C: cost reported; equalized only on tokens, not on call count. State it.
- Model nondeterminism: repeated topics estimate run noise; do not read single-run gaps below that noise.
- Requirements may shape sub-directions and queries, not just the writer. That is part of the treatment; separate it only if B wins, via a follow-up that gives the writer B's block but runs arm A retrieval (arm B-writer-only). Not in the base design.
- Judge preference for longer or more structured reports: handled by the length secondary metric and the C control. Not fully removable.
- Rubric authored by the same model family as the producer: record families for director, writer, evaluator, grader. Prefer a grader from a different family where authorized.
- Benchmark construct validity: private development rubrics are inspired by DRACO and ResearchRubrics constructs, not their data or scoring service. No official score and no leaderboard claim follow from this protocol.

## 8. Run manifest (one file per run, written by the harness)
`arm`, `topic_id`, `topic_label` (explicit/mixed/implicit), `seed`, `scoping.record()` (status, error, block_tokens, prompt_sha, n_implicit, n_subdirections, n_criteria, drops, usage), director and writer model ids, budgets, deadline, actual wall time, queries and sources counts, report hash, grader outputs, and the R0 gate evidence reference. The scoping record is already stored as a `scoping_pass` run event by `record_to_store`; it deliberately omits the raw model text, so the full response goes to blob storage through the existing director call path when the harness is wired.

## 9. What is needed to execute (none of this is approved)
1. A decision from vy to run it, after the R0 gate.
2. PC and Remote Control access, owned by the PC integration thread. This branch does not touch its files.
3. LLM adapter: `cli_llm(provider, max_calls)` in `experimental/rengine/director/scoping_llm.py` wraps the existing subscription CLI provider (no paid API, no tools) and enforces a call cap. It spends nothing until called. The engine itself still has no LLM director (`director.kind = llm` is phase 1).
4. A budget. Rough cost drivers, not an estimate: 60 producer runs at the R0 run budget, plus 60 scoping calls (small: the B prompt is about 400 est tokens in, under 2,000 out), plus 120 grader passes on full reports. Scoping is the cheap part; producer runs and grading dominate. Offline estimate (`python -m rengine.director.scoping_llm [producer_tokens_per_run]`, no model call, est-token proxy at 3.5 chars per token, CLI per-call overhead not included): per topic, scoping input A 76, B 389, C 388, assumed output A 400, B 1,500, C 400. Pilot of 60 runs: scoping about 63k tokens, grading about 1.26M tokens (120 grader passes at an assumed 6k-token report plus 3k-token rubric in, 1.5k out), so about 1.32M excluding producers. Producer runs are unknown and will dominate; the estimate takes them as a parameter. Assumptions are in the script output. Token estimates must be approved before launch, per the standing rule.
5. Evaluator isolation: rubrics frozen privately before any producer runs.

## 10. Wiring summary for the implementer
```
res = run_scoping(llm, topic, objective, arm, pad=pad_for_arm_b(topic, objective), yoke_block=B.block)
run_id = engine.start(topic, res.objective, project=..., subtopics=res.subtopics or None)
record_to_store(store, run_id, res)
# workers use res.briefs[label] when they are LLM-driven; the programmatic engine ignores them
```
In the current programmatic engine the objective drives relevance scoring and review, and the sub-directions drive the query matrix. Completion criteria have no consumer there yet: they take effect only when an LLM worker or director reads `briefs`. State this limit in any report that uses this code with the programmatic engine, because arm B then tests requirements-in-objective and sub-direction selection, not stopping behaviour.
