# Selective search-path verification (SPV): design and preregistered A/B
2026-12-16 | Director (Claude) | Design plus offline prototype only. Nothing here is frozen, approved, run or implemented in the engine. Branch `exp/search-path-verification-design`, no changes to `main`, `validated/`, frozen protocols or PC-side code. No paid API, no extra LLM labelling, no live 500+ query run.
Prototype and tests: `experiments/search-path-verification/` (34 synthetic tests pass). Copy-ready arm text: `experiments/search-path-verification/PROMPTS.md`.

## 1. What the source actually supports
Checked against the primary paper (MiroThinker-H1, arXiv 2603.15726, Table 4) on 2026-12-16:
- Local verifier only, 295 BrowseComp tasks chosen because the baseline did badly: pass@1 32.1 to 58.5, mean steps including retries 1,185.2 to 210.8.
- The paper does not disclose when the local verifier runs, its prompt, its model, its compute, or a global-only/combined row on this subset. The step drop is called "a natural byproduct" and is not a time, token or cost measurement.
- Selection on baseline failure makes part of the gain regression to the mean. The same selection must not be used for our test (section 7).

Consequence: the paper gives a direction, not a recipe. Trigger, check and cost below are our own design and are hypotheses until R0 and the A/B say otherwise. Full-H1 long-report change was +0.5 on a vendor set (MATRIX.md), so no gain on DRACO/ResearchRubrics-type reports is implied.

## 2. Definition and how it differs from what we already have
A **premise** is a provisional claim that parametrizes later actions: which entity or product, which version or edition, which date range, which eligibility filter, which scope or unit. SPV asks "could the premise driving this branch be wrong?" and answers it with **one** bounded original-source check, only when a deterministic trigger fires. Existing gap-directed search asks "what evidence is missing?" and does not test the premise itself. SPV replaces an ordinary action; it never adds a call, a reviewer or a model.

## 3. Where it sits in the director loop
Two sites, one mechanism.
1. **R1 investigator (primary test site, doc 19).** The investigator keeps a premise ledger beside the existing path list; after each action the trigger rules are applied; a fired trigger makes the next action the check.
2. **Director control plane (doc 06, section 3 step 3).** After reviewing a result delta and before sending the next query batch, the Director evaluates triggers on the batch's premises (for example "the canonical entity is X", "scope is 2019 to 2024"). The check is one `read_sources` or one `search_batch` item that targets the original authority. SPV state lives in a side ledger. The strict Directive schema (unknown keys rejected) and the raw-store invariant (no delete, hide or demote) stay untouched, so there is no schema or validator change.

Trigger evaluation is deterministic software and costs zero LLM tokens. In chat-only runs the investigator applies the same rules by hand and `spv.compliance()` audits adherence afterwards.

## 4. Premises
| kind | example | typical dependents |
|---|---|---|
| identity | "the vendor named in the brief is company A, not B" | all queries naming A |
| version | "spec v2 is current" | reads of v2 text, comparisons to v2 |
| temporal | "the relevant window is 2019 to 2024" | date-filtered searches |
| eligibility | "only peer-reviewed sources qualify" | exclusions applied to results |
| scope | "applies to EU only" | region-limited searches |
| unit | "denominator is per sensor-hour" | arithmetic and comparisons |

Declare a premise only when at least two planned actions depend on it or a final-report claim rests on it. Cap 8 live premises. Each has optional rival premises (the alternatives that would change the plan). A premise with no rival can still fire on contradiction or scope mismatch, but not on stagnation.

## 5. Trigger (proposed defaults, to be frozen from R0 replay, never tuned on B outcomes)
Evaluated after each action, before the next. Fires on any signal, subject to gates.
- **S1 contradiction.** An original-source span read in this run contradicts the premise.
- **S2 scope.** An original-source span narrows it or shows a version, date, population or unit mismatch.
- **S3 stagnation with a rival.** 3 consecutive actions that depend on the premise gave no qualifying new observation, and a rival premise is recorded.
- **Neutral by rule.** Timeouts, access denials, robots, paywalls, rate limits, one low-yield read, a repeated source and model "uncertainty" are not signals and do not move the S3 counter.
- **Gates.** Premise must be flagged consequential or have at least 2 pending dependents; a premise already confirmed by a check is only reopened by new S1 or S2 evidence (S3 alone cannot); cooldown of 5 actions per premise; at most `min(3, floor(10% of the frozen total call cap))` checks per run.

Soft inputs: `qualifying_new` and `observation.relation` are investigator annotations, so the trigger is only as honest as those labels. The audit compares them with the post-verdict adjudication; label inflation shows up as false triggers or missed wrong paths.

## 6. The check
1. Write `prediction_if_true` and `prediction_if_false` before acting (what the authority source would show under each).
2. Spend one ordinary action (search or bounded read) on the original authority for the attribute in question. A secondary summary or a snippet gives `inconclusive`.
3. Outcome: `confirmed`, `refuted`, `narrowed`, `inconclusive`.
   - refuted or narrowed: list the dependent planned or past actions that are now stale, revise the plan, mark affected report claims for re-verification.
   - confirmed: premise resolved at the current evidence.
   - inconclusive: premise stays provisional and any claim resting on it is written as scoped or unresolved. No second check without new evidence.
4. Same model, same context, same caps. No second reviewer, no resampling, no global answer verifier. H1's global verifier (default 16x compute) is explicitly out of scope.

## 7. Cost
All figures are planning bounds from the caps and stated assumptions in `spv.CostAssumptions`, not measurements.
| item | bound |
|---|---|
| extra calls vs frozen cap | 0 (check consumes an ordinary slot) |
| checks per run | 3 max, and at most 10% of the call cap |
| trigger evaluation | 0 tokens (deterministic) |
| per check, gross | about 5,000 input tokens (20 KB read at 4 B/token) plus about 500 output tokens |
| ledger bookkeeping | up to about 6,000 output tokens per run (8 premises, 250 tokens, amended twice) |
| net extra tokens | about 7,500 upper bound if the replaced action would have returned similar bytes (3 x 500 + ledger), gross about 22,500 |
| wall time | no extra if the check replaces an action; at most 3 x one action if it does not (latency not yet measured, placeholder 20 s) |
Real figures come from R0 receipts. The decision metric is quality at equal caps and deadline, so the overhead is reported, not optimized.

## 8. Preregistered A/B (proposed, not frozen)
**Arms.** A = current R0 configuration: strong ordinary adaptive investigator, same brief, model and visible effort, same frozen corpus or tools, same caps and deadline, same writer arrangement. B = A plus the SPV addendum (PROMPTS.md). Optional C = premise ledger only, no mandated checks, run only if B wins, to separate bookkeeping from trigger-driven checks.

**Rubric and isolation (corrected R0 protocol).**
- Independent evaluator freezes criteria, critical-error list and evidence rules privately before any producer starts. Producers receive only the public brief. Gold, rubric and trap design never enter GitHub, project files, the B addendum or any producer-readable path. If the same identity can see both sides, the run is a labelled dry run, not a scored one.
- The B addendum is task-independent text. The evaluator decides stratum membership from the brief and criteria; producers never see strata.
- Evaluator scores exact final reports, randomized and anonymized, before seeing journals, ledgers or arm labels. The primary verdict is frozen first.
- After the freeze, the same evaluator writes `final_status` for each declared premise (held, refuted, narrowed, unresolved) from its own gold. Only those labels leave the evaluator. The process audit is arm-unblinded and is never used as an outcome.
- Acquisition-gated scoring as in `R0-ACQUISITION-GATED-TIMED.md`: plan-only or unreceipted claims earn no acquisition credit. Primary coverage is computed with the existing `score_r1.py` (B arm uses its `adaptive` key as a label only).

**Tasks.** Fresh private development briefs, never official DRACO/ResearchRubrics items. Two strata chosen from the brief, not from any run: `premise_sensitive` (similar-named entities, several versions or editions, ambiguous date windows or eligibility) and `premise_neutral` (controls that measure harm and false triggers). Natural briefs are preferred over engineered traps; no task is selected or dropped because arm A did badly on it. Order and arm labels randomized and counterbalanced; fresh isolated chats per arm.

**Stages.**
- **Stage 0 (no extra spend, needs R0 journals).** Evaluator annotates premises and `final_status` on at least 4 existing R0 arm-A runs; `spv.py` replays the trigger on them. Go only if, in at least 2 of those runs, avoidable wrong-path actions are at least 10% of total calls. Otherwise SPV is shelved: ordinary adaptive search already handles it. Defaults (k, min pending, cooldown) are frozen from this replay.
- **Stage 1 (diagnostic, 6 pairs: 3 sensitive, 3 neutral).** Descriptive only. Continue only if trigger precision (fired premises later refuted or narrowed) is at least 0.5, median false triggers per run at most 1, no guardrail failure, and at least one pair where a check changed the dependent action sequence.
- **Stage 2 (12 new pairs: 6 sensitive, 6 neutral, new topics, not pooled with stage 1).** Decision per below.
- **Confirmation** on new held-out topics before any adoption talk.

**Outcomes.**
- Primary: paired per-topic supported criterion coverage (equal topic weight), blind verdict.
- Guardrails: no net increase in critical errors and at most +1 on any topic; citation precision loss at most 2 pp; neutral-stratum mean delta at least -2 pp; median wall-clock ratio B/A at most 1.15 and no pair above 2.0; identical caps and exposure (deviations flagged, not hidden).
- Secondary process (post-freeze, arm-unblinded): checks per run, trigger precision, false triggers, missed wrong paths, avoidable wrong-path actions A vs B, time to correction, protocol compliance, tokens and minutes by arm.
- Report topic-level deltas, all failures, all excluded pairs and denominators.

**Decision rule** (`spv_paired.py`, thresholds in `PREREG`): with fewer than 12 valid pairs, descriptive only. With 12 or more: `confirmation_candidate` requires mean delta of at least +5 pp, one-sided exact sign-flip p at most 0.05, bootstrap 90% CI lower bound above 0, and every guardrail. Mean delta met but CI or p not cleared is `inconclusive`. Anything else is `no_adoption`. No arm-level adoption from a single stage.

**Power, stated plainly.** With 12 pairs and a per-topic SD of paired deltas of 8 pp, the approximate minimum detectable effect is about 6.1 pp (about 7.6 pp at SD 10; `spv_paired.py mde`). The +5 pp target is therefore at the edge of detectability at n=12. The SD has to come from R0 pairs or repeated runs; until then these numbers are placeholders. If R0 shows SD above about 10 pp, stage 2 needs 16 or more pairs or the claim must stay at "diagnostic".

## 9. Known limits
- Annotations are model-authored. Hand-applied rules in chat-only runs depend on compliance; `compliance()` reports unmet obligations and unprompted checks but cannot see unwritten reasoning.
- B adds a ledger, which also changes attention. Arm C is the only way to separate that, and it costs a third arm.
- Premise-sensitive briefs can be over-engineered toward the mechanism; the neutral stratum and natural-brief preference are the guard.
- Single model family per run; GPT-versus-Claude interaction is not tested here.
- Stage 0 depends on R0 journals that do not exist yet. Nothing in this document is evidence about REngine performance.

## 10. Provisional defaults and approvals
vy replied "continue" on 2026-12-16 without answering the open questions, so the following are **provisional defaults**, not approvals. Nothing is frozen or run until vy approves the run config.
1. Thresholds, stage gates and stage 2 size (12 pairs, 6 sensitive and 6 neutral) as written in section 8.
2. Arm C (ledger only) is a follow-up, run only if B wins stage 2.
3. Gold custody as for E8: a separate clean session that never sees researcher logs or ledgers holds the gold and writes the post-verdict labels (`final_status`, strata). Researcher sessions never see the rubric or gold.
Stage 0 tooling: `experiments/search-path-verification/stage0_gate.py` applies the gate (at least 4 annotated R0 arm A runs, at least 2 with avoidable wrong-path actions of 10% or more of total actions) to run directories holding `premises.jsonl` and `actions.jsonl` in the format of `spv.py`. It cannot run until R0 journals exist.
