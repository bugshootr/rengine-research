# Hybrid pilot: configuration and budget (2026-12-12)

Status: **proposal, awaiting vy's approval. No LLM call has been made and none will be made
before approval.** Phase 0 (no LLM) is implemented; see `02-HYBRID-ARCHITECTURE.md`, section 14.

Constraints from vy: hard cap of **1,000,000 total LLM tokens** for the whole pilot, counting
director calls, screening, review and synthesis; runs of 100 to 200 queries; single director at
checkpoint intervals of 25 and 50 queries against programmatic, scripted and random controls;
measure CLI overhead, cached tokens, reasoning tokens (where observable), wall-clock time and
subscription quota; the 25 to 30 million token S2 benchmark is not authorised.

## 1. What the pilot answers

1. How many tokens, seconds and quota does one director call really cost through our CLI
   provider (the unmeasured number every other estimate depends on)?
2. Does a single LLM director at 25 or 50 queries find more useful sources than the programmatic
   baseline **and** than the two controls that cost no tokens? The controls matter: if a scripted
   or random director gets the same gain, the gain comes from extra queries, not from the model.
3. Which of the configurations deserves a larger test, and which is dropped now.

It does not decide adoption. Two topics and one seed cannot support a significance claim, and
no gate of `03`, section 5.5, is applied to pilot results.

## 2. Arms

All arms: same topic, same profile, same provider set, same `max_queries = 150`, same commit,
`PYTHONHASHSEED=0`, shared academic cache, run back to back on the PC. Only the director differs.

| Arm | Director | Cadence | LLM tokens |
|---|---|---|---|
| **P** (A1) | none, `mode = "programmatic"` | none | 0 for discovery |
| **C3** | `expansion` (deterministic, breadth-first over unused template cells) | 25 | 0 |
| **C2** | `random`, seed 1 | 25 | 0 |
| **D25** | LLM, single topology | 25 | measured |
| **D50** | LLM, single topology | 50 | measured |

Controls and the LLM director add queries inside the same 150-query budget, so the arms are
comparable on searches. `checkpoint_at_iteration_end = false` in the pilot so that the cadence
is exactly 25 or 50 searches. `llm_token_budget` is set per run (below).

Prerequisites before any LLM arm runs: (a) the academic API 429 cooldown fix is in the commit
(otherwise provider behaviour confounds the arms); (b) the single-topology `LLMDirector` (phase
P1) is built and passes its tests against a fake CLI that makes no model call; (c) E7 and the
uncontaminated E8 discovery run are finished, so the PC and the provider quotas are free.

## 3. Topics and isolation

Two Music Production topics chosen by vy, preferably from the frozen E8 v1 set so that scoring
needs no new gold. The pilot session works from a clone without `research/benchmarks/e8/`, never
sees a gold resource and never reads scoring output. The main thread scores the exported pools
afterwards. A leak audit (gold URLs or titles appearing in any prompt, report or directive) runs
on the stored prompt blobs.

## 4. Token accounting

Cap definition (conservative): **gross tokens = uncached input + cache-creation input + cache-read
input + output (+ reasoning tokens when the CLI reports them)**. A CLI call carries a fixed
system prompt and tool schema that is mostly cache reads; counting them makes the cap safe and
makes the overhead visible. Each result also reports the four components separately and one
"billable-equivalent" figure with cache reads weighted 0.1 (assumption, plan dependent).

Enforcement: three guards. The per-run `director.llm_token_budget` stops director calls inside a
run; a pilot ledger (`pilot-ledger.jsonl`, one line per call) stops all LLM work at 950,000 gross;
and no stage starts unless its worst case fits in the remaining cap.

## 5. Budget (estimates; stage 0 replaces the planning figure with a measurement)

Planning figure per director call: 8 k report and prompt, 2 k output, about 30 k CLI overhead =
**40 k gross**. The overhead is a guess.

| Stage | Content | Calls | Gross tokens (est.) | Gate |
|---|---|---|---|---|
| S0 probe | 3 calls with one stored report, fixed prompt, no search | 3 | 120 k | Per-call gross must be at most 55 k; otherwise stop and ask |
| S1 topic 1 | D25: 150 / 25 = 6 checkpoints; D50: 3 | 9 | 360 k | per-run caps 250 k (D25), 130 k (D50) |
| S2 topic 2 | same | 9 | 360 k | runs only if S1 produced valid directives in at least 80% of calls |
| S3 review sample | existing LLM review (about 31 k in, 9 k out per 40 sources) on the top 40 of P and of the better D arm, topic 1 | 2 batches | 80 k | measures retention effect |
| Synthesis | none; discovery only | 0 | 0 | report mode is not part of the pilot |
| **Total planned** | | | **920 k** | |
| Reserve | | | 80 k | unspent reserve is not carried to other work |

Programmatic and control arms use no LLM tokens. If S0 shows lower overhead than assumed, the
savings are not spent without asking; I would propose a second seed of D25 on topic 1.

## 6. Measurements

Per run: queries executed, distinct canonical URLs, selection size; Recall@100, unrestricted
discovery recall, retention recall and the number of distinct useful sources against the frozen
gold list (scored by the main thread); novelty of the 25 queries after each checkpoint; share of
director-added queries that produced a new gold item; validator drop reasons and the share of
rejected directives; replay check (a stored run replays with no calls and an identical digest).

Per call: input, cache-creation, cache-read, output and reasoning tokens as reported by the CLI,
seconds, retries, exit status, and the wall-clock of the whole run against P.

Subscription quota: read the account usage meter before and after each stage and record the
change. If the CLI does not expose it, vy reads it from the account page at those points, or the
quota figure is reported as **not observed**. Nothing here assumes it can be measured.

## 7. Decision rules fixed in advance

- Stop and report if S0 per-call gross exceeds 55 k, if more than 20% of director calls fail or
  return invalid JSON after one repair attempt, or if the ledger reaches 950 k.
- A D arm goes forward to a larger test only if it beats both C3 and C2 on distinct useful
  sources and on unrestricted discovery recall on **both** topics, and its wall-clock is at most
  2 times P. Otherwise the pilot result is "no evidence that the LLM adds value beyond cheap
  controls" and the LLM arms are dropped.
- Cadence 25 versus 50 is reported per topic; no cadence is declared best from two topics.
- Local Deep Research is reconsidered only if a D arm clears the rule above.
- Every metric where an arm is worse than P gets a row in the regressions table.

## 8. What I need from vy

1. Approve this configuration and the 1 M cap definition (gross tokens), or change either.
2. Name the two topics, and say which model the CLI should use for the director (my default is
   the model the existing review calls use, at the lowest reasoning effort).
3. Tell me how quota should be observed (CLI output, or you read the usage page at stage
   boundaries).
4. Approve building the `LLMDirector` (P1) now, tested with a fake CLI only, so the pilot can
   start as soon as E7 and E8 finish.
