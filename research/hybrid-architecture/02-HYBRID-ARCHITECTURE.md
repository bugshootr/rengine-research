# Hybrid research architecture: design (2026-12-12)

Status: **proposal, not implemented**. Nothing in `validated/` changes. The validated engine and the
current `experimental/` engine stay as the baseline arm. Component mapping and licences are in
`01-UPSTREAM-MAPPING.md`; the evaluation plan is in `03-BENCHMARK-METHODOLOGY.md`.

All token and time figures are **estimates built from stated assumptions**, not measurements,
unless marked "measured". The measured anchors from this repository are: a full run uses
150 to 240 k input tokens (`validated/docs/CANDIDATE-EVALUATION.md`), model review costs about
31 k input and 9 k output tokens per 40 sources, and a search-only run takes about 35 minutes
for 500 queries (E7 plan).

## 1. Principle

The director thinks in batches and the infrastructure executes them. The director never touches
the network. It reads a compact, programmatically built report and returns a JSON directive. The
engine validates the directive, then runs it through the same providers, cooldowns, robots.txt
rules, `no_fetch_domains` and filters as any other query. A director that is slow, wrong or
absent cannot make the run less safe or lose sources; at worst the run degrades to the
programmatic baseline.

```
                +---------------------------------------------+
                |  Director (LLM via local CLI, usage logged) |
                |  decompose | allocate | interpret | stop?   |
                +--------------^------------------+-----------+
          situation report     |                  | directive (JSON)
        (built by code, <=8k   |                  v
         tokens, fenced)   +---+------------------------------+
                           |  Directive validator (code)      |
                           |  schema, caps, provider whitelist|
                           +---+------------------------------+
                               v
   +---------------------------------------------------------------------+
   | Programmatic infrastructure (existing, unchanged rules)             |
   | Planner/queue -> providers (SearXNG, academic, Agent Reach)         |
   | shared cooldowns (~/.rengine/cooldowns.db) -> fetch/extract (net.py)|
   | dedup, screening (junk-only), rerank, score, keep-all, store.py     |
   +-------------------------------+-------------------------------------+
                                   v
   +---------------------------------------------------------------------+
   | AI analysis and verification (token-capped, batch calls)            |
   | conceptual screening | in-depth review | claim extraction           |
   | contradiction pairing | deep-dive tasks | critics | cite/claim check |
   +---------------------------------------------------------------------+
```

## 2. Roles

### 2.1 Director (new)
Seven decisions, each a separate call type so they can be switched on independently and costed
separately:

1. **decompose**: objective to subdirections, atomic items, intents, per-subdirection priority
   (Hyperresearch step 1 and the scope audit, adapted). One call per run.
2. **plan**: initial query batch per subdirection, intent and provider (three lenses mapped to
   our intents). One call per run, can be merged with decompose.
3. **allocate**: the loci scoring rule (importance, uncertainty, disagreement, decision_impact,
   0 to 10 each) turned into shares of the remaining query and review budget per subdirection.
4. **interpret**: read the situation report, name findings, unexpected directions,
   contradictions and coverage gaps.
5. **direct**: emit the next query batch (new queries, new subdirections, deprioritised
   subdirections, snowball seeds, requested deep-dive tasks).
6. **stop review**: the corpus-critic question ("what source, if found, would overturn or extend
   the current picture?") plus an explicit continue/stop recommendation with reasons.
7. **audit** (end of run): width and dialectic audit of what was retained and what is still
   missing. No source is removed.

Decisions 3 to 5 are one call at every checkpoint (one structured response with sections), so
the call count stays low.

### 2.2 Programmatic infrastructure (existing)
Unchanged: SearXNG, academic APIs, Agent Reach channels, `--reddit-first` and mixed modes,
extraction (trafilatura, PDF), dedup, caching, shared cooldowns with Retry-After, local
reranking (not used to eliminate sources), persistent SQLite store, keep-all selection and
configurable review budgets. New code only adds a slice-limited run loop and a directive intake
(section 6).

### 2.3 AI analysis and verification (existing in part)
Conceptual screening, in-depth review, claim extraction and quote verification already exist
(`screen.py`, `llm.py`, `llm_cli.py`). New: stance fields on claims, contradiction pairing,
deep-dive tasks, critics and sentence-to-claim checking (report mode). All calls go through
`CLIProvider`, which already records calls, input, cached input and output tokens and seconds.

## 3. The checkpoint loop

```
start run -> decompose + plan (director)            [1 to 2 calls]
loop:
  engine runs up to N queries (N = director.every_queries), full process() on results
  build situation report (code)
  if mode != programmatic: director interpret+direct (+ stop review near stop conditions)
  validate directive -> enqueue queries, adjust shares, schedule deep-dives
  deterministic stops still apply: budget, saturation, cooldown-blocked
end: audit call (optional), export
```

The checkpoint can also fire early on events: all enabled providers paused or blocked, a
coverage cell unchanged for two reports, novelty below `stop.novelty_threshold`, or a director
deep-dive finishing.

### 3.1 Situation report (built by code, no LLM)
Hard cap about 8 k tokens, fenced as untrusted text wherever it quotes the web. Contents:

- Objective, subdirections with budget share used and remaining.
- Coverage matrix cells (subdirection by intent): independent source count, concept groups,
  gap flag, change since last report.
- Yield per provider and per subdirection: new useful candidates per query, using the
  deterministic screening score and, where present, review scores (not popularity).
- Novelty trend (the existing last-N metric) and duplicate rate.
- Top 15 new items since last report (title, domain, type, one-line snippet) and 10 random
  other new items (to expose what the ranking would hide).
- Domains and types seen for the first time.
- Verified claims added, with stance fields, and contradiction candidates (same `stance_target`,
  opposite stance, or same entity with different numbers).
- Failures: provider blocks, cooldown remaining, 429/403 rates, deferred queries.
- Spend: queries, fetches, LLM tokens, minutes against ceilings.

### 3.2 Directive (director output)
Strict JSON, validated against a schema; unknown keys are rejected, never executed.

```json
{
  "findings": [{"text": "...", "evidence_ids": [12, 40]}],
  "gaps": [{"subdirection": "...", "intent": "...", "why": "..."}],
  "unexpected": [{"direction": "...", "why": "...", "seed_ids": [77]}],
  "contradictions": [{"claim_ids": [5, 9], "note": "..."}],
  "budget_shares": {"<subdirection>": 0.0},
  "queries": [{"text": "...", "provider": "searxng|academic|agentreach:reddit|agentreach:youtube|agentreach:github",
               "subdirection": "...", "intent": "...", "priority": 1, "reason": "..."}],
  "new_subdirections": [{"label": "...", "description": "..."}],
  "deep_dives": [{"question": "...", "source_ids": [3, 8, 21]}],
  "continue": true,
  "stop_reason": ""
}
```

Validator rules (code, not prompt):

- Providers outside `[sources].enabled` and channels outside `agentreach_channels` are dropped
  and logged. The director cannot enable a provider, change delays, caps, `no_fetch_domains`,
  robots handling or filters.
- Queries are deduplicated against all earlier queries with the existing
  `query_dedup_similarity` and against the cache.
- A directive can add at most `director.max_queries_per_directive` queries and cannot raise any
  ceiling. `continue: true` never overrides a budget or a provider block.
- Queries containing a benchmark name, a canary string, or a blocked-term list entry are
  dropped (isolation, document 03 section 4).
- Keep-all invariant: no field can delete, hide or demote a stored source. Review order and
  review budget are the only levers.
- Every directive and every drop is stored (section 5), so a run can be replayed without the LLM.

### 3.3 Deep-dive tasks (adapted depth investigation)
The director names a question and up to 8 stored source ids. Code selects passages (reranked,
sentence-aligned windows from E2), wraps them in untrusted fences and sends one LLM call. The
response is a short interim note with a mandatory committed position, confidence and "what
would change my mind", and verified quotes. No fetching happens inside a deep-dive; missing
sources become new queries at the next checkpoint. This keeps the LLM away from the network
entirely.

## 4. Execution modes

One setting, three levels, in the profile (`profiles/*.toml`) and on the command line.

```toml
[director]
mode = "programmatic"        # programmatic | hybrid | agentic
every_queries = 25           # hybrid: checkpoint cadence (searches executed). 10, 25, 50, 100 are the tested values
checkpoint_on_events = true  # provider blocked, stuck cell, novelty drop
topology = "single"          # single | sequential | multi  (section 7)
max_queries_per_directive = 40
max_deep_dives_per_checkpoint = 2
llm_token_budget = 600000    # input + output, cached input weighted separately in reports
llm_provider = "claude"      # claude | codex (existing CLIProvider)
```

| Mode | Who decides | Director calls | Use |
|---|---|---|---|
| **programmatic** | Code only: current planner, gaps, contradictions, snowballing, saturation | 0 | Baseline, always available, default |
| **hybrid** | Code runs batches; director interprets and redirects every `every_queries` searches and on events | about `ceil(queries / N)` + 2 to 4 fixed | Proposed main mode |
| **agentic** | Director decides before each batch of at most 5 queries and reads results as they come; code still validates, executes and stores | about `queries / 5` + fixed | Upper bound for what AI control adds; expensive |

Intervention frequency is a parameter, not an assumption. The tested grid is
`every_queries` in {10, 25, 50, 100} plus `agentic` (effectively 5) and `programmatic` (never),
all at the same total token cap (document 03, section 5.3). A reason to expect an interior
optimum: too frequent means most calls see almost no new information and the cadence cost
dominates; too rare means the director cannot redirect before the budget is spent. Where the
optimum lies is an empirical question and is **not** assumed here.

Multiple interventions are bounded by `llm_token_budget`. When the budget is exhausted the run
continues programmatically.

### 4.1 Report mode (separate operating mode, optional)

Approved in scope by vy on 2026-12-12 as a **separate** mode. The primary job of the engine stays
comprehensive source discovery and evidence collection, so:

```toml
[run]
output = "discovery"         # discovery | report
```

- `discovery` (default): no report, no synthesis call, no report tokens. Everything above works
  with it, in all three execution modes. Nothing in the discovery path imports or calls report
  code, and a run can finish and export with no report step.
- `report`: runs after discovery has finished (never interleaved with it, so it cannot spend
  discovery budget) and consumes only the evidence bundle (selected sources, claims with quotes,
  stance fields, contradiction pairs). Steps adapted from Hyperresearch: draft from the claim
  ledger, width and dialectic critics, mechanical-then-LLM cite check, hunk patcher, ship gate
  that must fail loudly. Used for DRACO-style tasks and end-to-end question answering.
- Report tokens are accounted in their own ledger line (`report`), counted inside the total token
  budget of a run, and **never traded against discovery**: a run's discovery metrics are
  computed from the pool as it stood when discovery ended.
- The mode is implemented in phase P4, after the pilot. The `run.output` field does not exist in
  the profile yet; nothing in P0 depends on it.

## 5. Persistent state

Extends the existing SQLite store, in the experimental copy only, by migration. All additive.

| Table | Purpose |
|---|---|
| `director_calls` | id, run_id, kind (decompose, plan, interpret_direct, stop_review, deep_dive, audit), checkpoint no., prompt hash, prompt blob id, response blob id, input/cached/output tokens, seconds, model, topology role, status |
| `director_directives` | parsed directive, validation result, counts accepted and dropped per rule, resulting query ids |
| `director_findings` | findings, gaps, unexpected directions and contradictions with evidence ids, and later outcome (did the resulting queries yield useful sources) |
| `claims` (extended) | add `stance_target`, `stance`, `entities`, `scope_conditions`, `evidence_type` |
| `ledger` (report mode) | claim ledger with deterministic status computed by code (adapted from insane-research's gate) |

Replay rule: every LLM response is stored verbatim, so any run can be re-executed offline with a
`ReplayDirector` that serves stored responses. This is required for deterministic tests and for
repeating the benchmark without spending tokens.

## 6. Integration requirements (changes to our code, when approved)

| Area | Change | Size (estimate) |
|---|---|---|
| `engine.run_queries` | accept `max_queries` (slice) so the loop can return to the director after N executed searches; return a structured reason | small |
| `engine.loop` | call a `Checkpoint` hook between slices; hook is a no-op in programmatic mode | small |
| `plan.Planner.add` | new `purpose="director"` and priorities from directives; reuse dedup | small |
| `store.py` | tables above, migration, helpers | medium |
| new `director.py` | report builder, directive schema and validator, prompts, `Director` classes: `LLMDirector` (via `CLIProvider`), `ScriptedDirector` (test), `ReplayDirector`, `RandomDirector` (control) | medium |
| `llm.py` / `llm_cli.py` | token budget guard, call logging to `director_calls`; reuse `usage` | small |
| `untrusted.py` (adapted from Hyperresearch) | fence and sanitize web text | tiny |
| tests | fakes for providers (exist), fake director, validator tests (injection attempts, forbidden providers, over-budget), replay test | medium |
| profiles | `[director]` section and validation | small |

Network behaviour: unchanged. All retrieval stays in our provider layer and `net.py`; the
director has no tool access. The LLM is invoked through the existing local CLI with the
subscription already in use, so there is no paid API and no key.

CLI sandbox: the existing `CLIProvider` runs the CLI in a temporary working directory. For the
director the CLI must run with tools disabled or restricted so it cannot fetch or write
elsewhere (to be confirmed per CLI version in the first implementation task; **unverified**).

## 7. Single agent, sequential roles, multiple agents

The request is not to assume that more agents help. Evidence outside this project points both
ways: Anthropic reports a multi-agent research system beat a single agent by 90.2% on an
internal eval, that token usage alone explained 80% of the variance on BrowseComp, and that
multi-agent runs use about 15 times the tokens of a chat (agents about 4 times). It also says
the approach suits tasks that parallelise and whose value justifies the cost, and fits poorly
when agents share one context or depend heavily on each other. A large share of the gain can
therefore be extra tokens, not structure. That is exactly what a fixed-budget comparison
isolates. (Source: Anthropic engineering post on its multi-agent research system, read
2026-12-12 via web fetch.)

Three topologies, same model, same tools, same director schema, same token cap, same
checkpoint cadence:

| Topology | Description | Expected strength | Expected cost pattern |
|---|---|---|---|
| **single** | One director context with a rolling digest. All decisions in one call per checkpoint. Deep-dives are separate short calls with fresh context. | Coherent plan, lowest overhead | Lowest; context grows, so the digest is rebuilt each time, not appended |
| **sequential** | Fixed roles with structured hand-off files: planner, screener-analyst, contradiction and gap analyst, critic. One role per call, each reading only its inputs. | Specialisation, auditable steps | Moderate; some repeated inputs between roles |
| **multi** | Lead director plus K parallel workers, one per high-priority subdirection, each running its own mini report and directive loop; lead merges and rebalances (the LDR and Anthropic pattern). | Wall-clock speed, depth per subdirection | Highest; parallel contexts duplicate shared background; all workers still share one cooldown store, so provider limits cap the real speedup |

Because every network call still goes through shared provider cooldowns, multi-agent parallelism
cannot out-run the search side. Its possible gain is in analysis, not in discovery throughput.
The expected outcome is not predicted here; the benchmark decides (03, section 5.3).

## 8. Context management

- The director never receives raw pages. It receives the report (section 3.1) and, for
  deep-dives, selected passages inside fences.
- Long-term memory is the database. Each checkpoint call is independent (no chat history);
  continuity comes from `director_findings` and the budget table, which the report builder
  summarises. This avoids context rot and makes calls replayable.
- A fixed-size rolling "what I already told you" block (last two directives, 600 tokens) avoids
  repeated advice.

## 9. Cost model (estimates)

Assumptions: 600 queries per run (the E7 run size); 8 k input and 2 k output tokens per
checkpoint call (report plus prompt plus response); 5 k in and 3 k out for decompose and plan;
15 k in and 3 k out for each stop review; deep-dives 12 k in and 2 k out, 2 per checkpoint at
most; existing source review unchanged and reported separately. A local CLI call carries a fixed
overhead (system prompt, tool schema) that is **not measured** here and must be measured in
the pilot.

| Mode / cadence | Director calls | Input tokens (est.) | Output tokens (est.) | Notes |
|---|---|---|---|---|
| programmatic | 0 | 0 | 0 | existing screening and review costs only |
| hybrid, every 100 | 6 + 4 fixed = 10 | about 100 k | about 25 k | |
| hybrid, every 50 | 12 + 4 = 16 | about 150 k | about 40 k | |
| hybrid, every 25 | 24 + 4 = 28 | about 250 k | about 65 k | |
| hybrid, every 10 | 60 + 4 = 64 | about 550 k | about 140 k | |
| hybrid, every 25 plus 2 deep-dives per checkpoint | 28 + up to 48 = 76 | about 800 k | about 160 k | deep-dives dominate |
| agentic (batches of 5) | 120 + fixed | about 1.1 M | about 250 k | upper bound for this design |

For scale: Hyperresearch `full` runs roughly 43 to 60 model sessions (01, section 1.3). With
fetchers that read pages inside their own contexts, I would expect **several million input
tokens (mostly cached reads) and several hundred thousand output tokens** per run; this is a
guess from agent count and page-reading volume, not a measurement, and no figure is published
by the authors. Measuring it is the purpose of experiment E9.

Wall-clock: director calls add roughly 20 to 90 seconds each through a CLI (**unmeasured**), so
hybrid every 25 adds about 10 to 40 minutes to a 35-minute search-only run unless calls overlap
with searching. Design consequence: the next batch is already queued before the director
returns, so the director steers the batch after next rather than blocking the current one
(asynchronous checkpoint). This is an implementation requirement, and it trades a little
freshness for no idle time.

Local resources: the director adds no model download, no new process and almost no CPU.

## 10. Dependencies

New runtime dependencies: **none**. Standard library plus what the engine already uses. Optional
and not requested: `psutil` for resource sampling in experiments (alternative: OS tools).
Upstream code adopted is small and pure Python (untrusted fencing, independence idea); see
`01-UPSTREAM-MAPPING.md` for licence handling. No Docker, Node, GPU, browser or paid service.

## 11. Failure handling and safety

- **Director unavailable, quota exhausted, malformed output:** one retry with a repair prompt,
  then continue programmatically and log `director_failed`. The run never blocks on it.
- **Prompt injection from web text:** fenced text, treat-as-data policy, the director has no
  tools, and the validator only accepts the schema above. A directive that asks for a forbidden
  provider, higher ceiling or off-schema action is dropped and counted. Injection test cases are
  part of the test suite.
- **Quota:** a token budget guard stops director calls and records the stop reason. Subscription
  limits are shared with everything else on the account, so the pilot must measure real
  consumption before any long run (standing rule: LLM labelling and evaluation cost need
  separate approval).
- **Rate limits:** unchanged. The shared cooldown store remains the only authority. The open
  bug (HTTP 429 from academic APIs has no cooldown) should be fixed before any hybrid benchmark
  run, otherwise provider behaviour confounds arm comparisons.
- **Reproducibility:** every response stored, every directive replayable, seeds recorded.

## 12. Implementation plan

| Phase | Deliverable | Needs LLM | Gate |
|---|---|---|---|
| P0 | **Done (section 14).** Schema, validator, report builder, `ScriptedDirector`, `ReplayDirector`, `RandomDirector`; tests including injection and budget cases | no | tests pass; baseline output identical to current engine when `mode=programmatic` |
| P1 | `LLMDirector` single topology, hybrid mode, async checkpoint; measure calls, tokens, seconds on one stored topic | small pilot | pilot token cost within owner-set cap |
| P2 | Stance claims, contradiction pairing, stop review, deep-dive | pilot | |
| P3 | Sequential and multi topologies | pilot | |
| P4 | Report mode: critics, hunk patching, claim ledger | pilot | in scope (vy, 2026-12-12); starts after the pilot |
| Benchmarks | per document 03 | yes, approved budgets | |

## 13. Decisions

Settled by vy on 2026-12-12 (after review of PR 5):

1. **P0 approved**: schema, directive validator, situation report, scripted director, random
   director, replay, regression tests. Programmatic mode must reproduce the existing baseline
   under identical inputs (status in section 14).
2. **Pilot cap**: 1 million total LLM tokens across the pilot, including director calls,
   screening, review and synthesis; start with 100 to 200 queries per run; single director at
   25 and 50 query checkpoints against programmatic, scripted and random controls. The 25 to 30
   million token S2 benchmark is **not** authorised. Configuration and budget are in
   `04-PILOT-PLAN.md`, awaiting approval before any LLM execution.
3. **Local Deep Research**: CLI shim deferred; reconsidered after the pilot. Published numbers are
   context only.
4. **Report mode**: in scope as a separate operating mode (section 4.1). Discovery-only stays
   available with no mandatory report generation.
5. **Adoption thresholds**: `03`, section 5.5, as modified by vy.
6. **Order of remaining work**: E7, uncontaminated E8, academic API cooldown fix, E2 downstream
   validation, `favor_recall` comparison. Exact token estimates for E2, E6 and E9 before their
   LLM runs (`05-TOKEN-ESTIMATES.md`). `validated/` untouched. Upstream access layers that
   conflict with our network and platform restrictions are not executed. Music Production gold
   tasks are compiled independently and never exposed to any research agent.

Earlier decisions built into this design: PubMed abstracts are in the baseline (E1); the
sentence-aligned splitter is preferred over semchunk but stays a variant until LLM review
confirms it (E2); mDeBERTa is not a claim gate and deterministic number, negation and quote
checks are diagnostics only (E3), so the director and report mode never treat a failed
diagnostic as an automatic rejection; Resiliparse and readability-lxml are rejected, and
`favor_recall=True` remains an experimental option (E4).

## 14. Phase 0 status (implemented in `experimental/`, no LLM)

| Piece | Where |
|---|---|
| Untrusted-text fencing (adapted from Hyperresearch, MIT) | `rengine/director/untrusted.py`, notice in `experimental/THIRD-PARTY-NOTICES.md` |
| Strict directive parser (unknown or mistyped keys reject the whole directive) | `rengine/director/schema.py` |
| Validator (provider whitelist, caps, duplicates, URLs, blocked terms, evidence ids; every drop recorded with a reason) | `rengine/director/validator.py` |
| Situation report (deterministic, token-bounded, web text fenced) | `rengine/director/report.py` |
| Scripted, expansion (C3), random (C2) and replay directors | `rengine/director/directors.py` |
| Checkpoint runtime (budget guards, failure isolation, state tables, priority tilting) | `rengine/director/runtime.py` |
| Engine hook (`[director]` profile section, `mode = "programmatic"` default returns before any director code) | `rengine/engine.py`, `rengine/config.py`, `rengine/store.py` |
| Regression tests (36) and golden baseline digest | `tests/test_director.py`, `tests/golden/programmatic_baseline.json` |

Baseline proof: a canonical, time-free digest of a full fake-corpus run (queries, raw results,
run sources, selection, stop reason) from the **unmodified** engine is stored as golden. The
modified engine in `programmatic` mode reproduces it exactly, with zero director calls, and a
test runs it in a fresh process.

**Finding: the unmodified engine is not deterministic across processes.** Its results depend on
Python set iteration order; with default hash randomisation, three fresh processes gave three
different digests, and with `PYTHONHASHSEED=0` they are identical. For any arm comparison the
runs must set `PYTHONHASHSEED=0` (the pilot plan does), otherwise a part of every difference is
noise. Fixing the ordering inside `validated/` or the engine is a separate decision.

The full suite is 129 tests with one error that predates this work (`model2vec` is not installed
in the cloud test environment) and one skip.
