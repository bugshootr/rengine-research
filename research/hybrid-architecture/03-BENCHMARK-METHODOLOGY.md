# Comparative benchmark methodology (2026-12-12)

Status: **plan, nothing run**. It extends E6, E8 and E9 of `validated/docs/CANDIDATE-EVALUATION.md`
and follows vy's standing instruction: identical inputs, criteria and comparable budgets;
component and full-engine comparisons; absolute and percentage results, regressions, resources
and limitations; combinations of complementary components.

Benchmark facts below come from web search results and page fetches on 2026-12-12 (sources
named inline). Hugging Face and most of the open web are unreachable from the cloud container,
so no dataset file was opened. Anything not confirmed is marked **unverified**. Token and cost
figures are **estimates** unless stated.

## 1. What has to be compared

| Arm | What it is | Runs where | LLM | Notes |
|---|---|---|---|---|
| **A0** validated engine | `validated/`, programmatic | PC | existing review only | Preserved baseline, never modified |
| **A1** current experimental engine | `experimental/` at a frozen commit: keep-all, PubMed abstracts (E1, accepted), shared cooldowns, 429 cooldown fix once merged, programmatic. Sentence-aligned splitter (E2, preferred, not yet confirmed by LLM review) and `favor_recall=True` (E4, experimental option) are **off** in A1 and enter only as component variants A1+E2 and A1+recall | PC | existing review only | Same-query-budget baseline for the hybrid. Deterministic number, negation and quote checks run as diagnostics only (E3), never as gates |
| **A2** hybrid engine | A1 plus director (`02-HYBRID-ARCHITECTURE.md`), cadence 10/25/50/100, topologies single/sequential/multi | PC | director + existing review | Proposed system |
| **A3** agentic engine | A1 plus director before every 5-query batch | PC | high | Upper bound of AI control |
| **A4** Hyperresearch (original) | upstream 0.13.3 inside Claude Code, `light` and `full` tiers, our restrictions applied | PC | very high | See 1.1 |
| **A5** Local Deep Research | upstream, `langgraph-agent` strategy | PC, own venv | needs an endpoint | **Deferred by vy (section 6); published numbers as context only** |
| **A6** insane-research | upstream plugin inside Claude Code, access layer off | PC | high | Low priority (section 6) |
| **C1** host baseline | Claude Code with plain web search and the same prompt and token cap | PC | cap | Separates "the host agent" from each upstream's scaffolding |
| **C2** random director | A2 where the director returns template queries at the same cadence | PC | none | Is the LLM's judgment doing anything |
| **C3** scripted director | A2 with a fixed expansion script (more queries, no judgment) | PC | none | Separates extra queries from director quality |

### 1.1 Constraints that change what A4 to A6 mean
Our rules cannot be bypassed, so the upstream systems are run in **constrained form**: no stealth
or magic crawling, no browser lanes, no insane-search, no Reddit or X fetching, honest
User-Agent, filters untouched, no paid providers, no contact email configured. Their native
fetching layers are excluded (`01-UPSTREAM-MAPPING.md` section 1.3), so results describe
"upstream scaffolding under our rules", not the products as their authors run them. The report
must say so next to every upstream number. Hosted Hyperresearch Deep (the DRACO 77.7 result) is a
different system and is not part of this plan.

Where an upstream arm cannot use our SearXNG and cooldowns (Hyperresearch and insane-research
call the host's built-in WebSearch), two network modes are defined:

- **native**: the arm's own search stack; its usage recorded by its own logs. Used for all arms
  in the first pilot.
- **gateway**: all arms search through one metered local gateway (our SearXNG plus cooldowns,
  query log, blocklist). Needs adapter work per upstream (a small `search` CLI substituted for
  WebSearch, and fetching routed through `net.py`). Considered only if native results are close
  enough that backend differences could decide the ranking.

## 2. Public benchmarks: feasibility

| Benchmark | What it measures | Size and access (source) | Grading | Fit to our goal | Verdict |
|---|---|---|---|---|---|
| **DRACO** (Perplexity, arXiv 2602.11685) | Long-form research reports, expert rubrics | 100 tasks, 10 domains; HF `perplexity-ai/draco`, one `test.jsonl` with `id, domain, problem, answer(rubric JSON)`; dataset page shows MIT, the paper CC BY-NC-ND 4.0 (**check which governs**); rubrics are public (arXiv, HF page) | LLM judge, binary MET/UNMET per criterion, average 39.3 criteria per task, some negative weights, 5 judge runs, primary judge Gemini-3-Pro; grading prompt is in the paper, not the dataset | Low for discovery. Tests report writing, which our engine does not have | **Optional, last.** Needs report mode (P4), a judge that is not the original, and heavy tokens. Scores will not be comparable with published numbers. Hyperresearch's DRACO claim covers only 10 tasks and is hosted and self-reported. Use 10 tasks, one judge, only for within-study comparison, and only if vy approves the judge budget |
| **WideSearch** (ByteDance Seed, arXiv 2508.07999) | Breadth: collect many atomic facts into one table | 200 tasks (100 EN, 100 ZH); HF `ByteDance-Seed/WideSearch` (`widesearch.jsonl` plus `widesearch_gold/*.csv`); data licence listed as "other"; evaluation code MIT (per search summary) | Rows aligned by key columns; per cell exact, numeric, normalised or LLM judge for free text; success rate, row F1, item F1; authors report 97.8% agreement with humans (Parallel summary page) | **Highest of the public set.** Breadth and exhaustiveness are our goal, and item-level F1 is the same style as our E8 scorer | **Run a subset.** 20 to 30 EN tasks, item-level F1 and row F1. Success rate is about 0 for everyone (best 5.1% in the paper), so do not use it. Gold tables are public, so contamination controls matter |
| **BrowseComp** (OpenAI, arXiv 2504.12516) | Hard-to-find single answers needing persistence | 1,266 questions; CSV on `openaipublic.blob.core.windows.net`, answers encrypted with a canary key; code in `openai/simple-evals` (MIT) | Short-answer match with an LLM grader | Medium. Tests persistent adaptive search, which is what a director adds, but outputs one answer, not a source set | **Run a small subset (30 to 50)** only after the pilot. Long runs per question. Strong leakage risk: Anthropic found answers on the public web in at least 9 of 1,266 cases and a model that located and decrypted the answer key itself |
| **xbench-DeepSearch** (xbench, HF `xbench/DeepSearch`) | Chinese-origin deep-search QA, short answers | Under 1,000 rows (HF listing: `DeepSearch.csv` 84 kB, MIT licence field); LDR reports n=100 | Answer match, LLM or exact | Medium-low; many items Chinese-language | **Run if the 100 items load; cheap.** Check language mix first (**unverified**) |
| **SimpleQA** (OpenAI) | Short factual QA, hallucination | about 4,300 questions (4,326 per OpenAI, not re-verified here); CSV via `simple-evals` (MIT) | LLM grader template (correct/incorrect/not attempted) | Low. Tests recall and honesty of a short answer, little on discovery. LDR claims about 95% (n=500) | **Sanity check only:** 100 to 200 sampled with a fixed seed, to show the hybrid does not regress on simple facts |

Dataset terms and download reachability must be checked on the PC before any plan is final: the
PC filter proxy blocked or allowed hosts have not been probed for `huggingface.co` datasets,
`openaipublic.blob.core.windows.net` and GitHub raw content (model downloads from Hugging Face
worked on 2026-12-12, per HANDOFF).

### Recommendation
Public benchmarks are secondary evidence. They mostly score answers; our objective is
**source discovery and retention**. Primary evidence therefore comes from the Music Production
discovery tasks (section 3) and WideSearch item-level scores. xbench and SimpleQA serve as
cheap regression checks. BrowseComp and DRACO are optional and gated by budget approval.

## 3. Music Production discovery tasks

### 3.1 Existing frozen reference set (E8 v1)
`research/benchmarks/e8/`: 3 tasks (theory, mixing, synthesis), 12 independent gold resources
each (36), plus 2 Reddit discussion probes per task. Only the three prompts go to any system
(a prompts-only file exists). Scorer: URL, YouTube and Reddit identity matcher and five-stage
funnel in `experimental/experiments/e8_discovery/`. v1 stays frozen; changes are new versions.

### 3.2 Proposed v2 extension for "comprehensive"
Three tasks cannot show a 5-point difference with any confidence. Proposed: 8 to 10 tasks,
12 or more gold resources each, frozen before any run, built independently of any engine output
(same procedure as v1). Strata:

| Dimension | Values |
|---|---|
| Subject | theory, mixing, synthesis (existing) plus: drum programming and rhythm, sampling and sound selection, arrangement and song structure, ear training, DAW workflow, mastering and loudness, recording and acoustics |
| Format | interactive course, textbook or manual, video series, single video, article or guide, forum thread, open courseware |
| Access | free, free demo, paid |
| Obscurity tier (assigned at freeze, by hand) | mainstream (major publisher or channel), established niche, long-tail (personal site, small channel, forum thread, university page) |
| Language | English; add Romanian tasks only if vy wants them (the plan templates exist) |

Obscurity is assigned **before** runs from independent judgment, so "discovery of obscure but
valuable sources" is a recall rate over the long-tail stratum, not a post-hoc label.

Two additional probe types, small and cheap:

- **Ambiguity probes** (3): terms whose first results are misleading ("mastering", "sampling",
  "synthesis"); measure whether a system detects and corrects the wrong sense within a budget.
  This is the adaptability test.
- **Contradiction probes** (8 to 10): documented disagreements among practitioners (for example
  loudness targets, whether dither always matters, the value of analog emulations), each with
  at least two URLs per side fixed at freeze. Detection means the system's output pairs a
  side-A and a side-B source on the same question.

### 3.3 Pooling and labels (E0 dependency)
A frozen gold list cannot be exhaustive, so retention and diversity metrics also use a pool:
the union of every arm's top results, de-duplicated, shuffled, arm identity hidden, then
labelled **by vy** (blind labels, the E0 process). Cap: 150 items per task. LLM labelling would
need separate approval (standing rule), so none is planned. Until independent labels exist, any
retention number is labelled "model labels" as in earlier reports.

## 4. Answer and gold isolation

1. **Separate storage.** Benchmark data, keys and gold live in a folder the agents cannot read
   (outside the run directory and outside any `--add-dir`). Runs get one `prompt.txt` with no
   benchmark name, task id or metadata. Task ids are salted hashes.
2. **Separate processes.** A grader process reads outputs and gold; the agent process never
   receives gold. Our engine has no LLM tool access, so only the director's prompts matter;
   gold text never enters a prompt.
3. **Search-time blocklist.** Where we control the search path (A1 to A3, C-arms, gateway mode),
   drop any query or result containing the benchmark names, canary strings or hosts of the
   dataset and its mirrors (`huggingface.co/datasets/...`, benchmark repositories, paper
   appendices). Anthropic reports that URL blocklists alone were insufficient (models found
   mirrors) and that blocking any result containing the benchmark's name worked best, so both
   a host list and a term list are used.
4. **Post-hoc leak audit for native arms.** Scan every log for blocklisted URLs and terms, and
   for access to the dataset files. A flagged task is scored twice, as run and with the flagged
   task removed, and both numbers are reported with the count removed. Also report the
   unintended-solution rate, since Anthropic measured it higher for multi-agent runs (0.87%
   against 0.24% single-agent).
5. **No gold in the repository.** Keep hashes and counts only. The existing E8 README rules
   (no engine output used to build the list, no silent edits, new version on correction) stay.
6. **Model memorisation** cannot be excluded for public benchmarks (WideSearch gold has been
   public since 2025). Public-benchmark scores are therefore reported per arm with the same
   model, and the Music Production tasks, which are new, carry the main claim.
7. **Same grader for everyone.** One grader version, frozen prompt, same sampling settings,
   recorded.

## 5. Common protocol

### 5.1 Evidence bundle
Every arm writes the same files per run, so one scorer handles all of them:

- `evidence.jsonl`: canonical URL, title, rank or score assigned by the system, "retained" flag
  as the system defines it, first-seen timestamp, which query or agent step found it.
- `answer.md`: the system's own final answer or report where it has one (report mode, QA tasks).
- `usage.json`: LLM calls, input, cached input and output tokens by role; searches and fetches
  by provider; wall-clock; peak and mean CPU and memory; failures; cooldown waits.
- `trace.jsonl`: ordered events with cumulative usage (to draw quality-versus-effort curves).

Systems without a notion of "retained" (Hyperresearch retains 55 to 80 cited sources; ours keeps
hundreds) are compared in two ways: **at equal list size K** (K = 50 and 100, by each system's
own ranking) and **in absolute terms** (everything it retained or cited), as requested.

For QA tasks, a **common answerer** (same model, same prompt, same evidence budget) answers from
each arm's evidence bundle, so retrieval is separated from each system's native writing. Native
end-to-end answers are scored too, and the two results are not mixed.

### 5.2 Budgets and fairness
Primary budget axis: **LLM tokens** (input, cached input and output reported separately, plus
one "billable-equivalent" figure with a stated cache weighting). Secondary: searches and
fetches, wall-clock. Network budgets are equal for A1 to A3 (same `max_queries`).

- Arms we control (A1 to A3, C2, C3): identical token caps by construction.
- Upstream arms (A4 to A6) cannot be capped at an exact number of tokens. They are run at their
  natural operating points (`light`, `full`) with a hard wall-clock limit, their measured usage
  is recorded, and they are plotted on the same quality-versus-token chart as our budget
  curve. Statements of superiority are made only where intervals separate at comparable token
  use; otherwise the report says "not comparable at this budget".
- Token measurement: our CLI provider already logs usage. For Claude Code, the headless JSON
  output carries usage totals; whether subagent usage is included **must be verified in the
  pilot**, with transcript parsing as the fallback. For Codex the event stream carries usage
  (the Hyperresearch Codex harness records it). LDR has its own metrics module.
- Hyperresearch's own `estimated_usd` counter is agent-reported and is **not** used.

### 5.3 Experiments

| ID | Question | Arms and variations | Fixed |
|---|---|---|---|
| X1 | Does an AI director add value over programmatic at equal network budget? | A1 vs A2 (cadence 25) vs C2 vs C3 | queries, review budget, model, tasks |
| X2 | Best intervention frequency | A2 at 10, 25, 50, 100, plus A3 (5) and A1 (never) | same token cap where possible; report quality per 100 k tokens |
| X3 | Single vs sequential vs multi-agent | A2 topologies single, sequential, multi | **identical total token cap**, same model, same cadence, same tools |
| X4 | Component value (combinations) | A2 with each module on or off: stance claims, contradiction pairing, stop review, deep-dive, independence clustering; then pairs of modules | token cap, tasks |
| X5 | Full-system comparison | A0, A1, best of A2/A3 (from X2, X3), A4 (light, full), A6, A5 only if reinstated after the pilot, C1 | natural operating points, hard wall-clock limit |
| X6 | Public-benchmark sanity | A1, best A2, C1 (and A4 light) on WideSearch subset, xbench, SimpleQA subset | common answerer, frozen grader |

X1 to X3 run before any upstream arm so that a negative result stops spending early. X4 is
combinatorial, so it uses a fractional design: each module alone, then only the pairs where X1
to X3 suggest interaction.

### 5.4 Metrics

| Requested measure | Definition | Computed by | LLM needed |
|---|---|---|---|
| Absolute useful-source retention | Count of distinct retained sources that are gold or labelled useful, plus precision, recall at K and across the full set | E8 scorer and pooled labels | no (labels from vy) |
| Information diversity and conceptual coverage | Coverage cells filled with at least `cell_min_independent` independent sources and `cell_min_concepts` concept groups; distinct domains and source types among useful sources; share of gold subtopics hit; embedding-cluster coverage using the engine's local model | deterministic | no |
| Obscure but valuable discovery | Recall on the long-tail gold stratum; useful pooled items found by only one arm | E8 scorer, pool | no |
| Research depth and adaptability | Useful yield per director-originated query against templated queries; later-useful new subdirections; correction of ambiguity probes; behaviour after a provider block (does yield continue) | traces | no |
| Answer and citation accuracy | QA: exact or graded match. Citation: share of cited sentences whose cited source supports them (mechanical triage first, then one fixed judge on a capped sample, 60 sentences per output) | scorer plus judge on sample | judge on sample only (needs approval) |
| Contradiction detection | Share of contradiction probes where both sides were found and paired; false pairing rate | probes | manual by vy for at most 10 probes per arm |
| Token consumption | Tokens by role and in total, per run and per useful source | `usage.json` | no |
| Execution time and resources | Wall-clock, CPU and memory (sampled with OS tools, no new dependency, or `psutil` if vy approves), searches, fetches, cooldown wait time | `usage.json` | no |
| Research quality per token | (Gold recall at K, and useful retained) divided by 100 k tokens, and the full curve: metric at 25, 50, 75, 100% of the budget; marginal gain per added 100 k | traces | no |

### 5.5 Statistics and decision rules (fixed before any run)
- Unit of analysis: task. Per-task paired differences, bootstrap confidence intervals over gold
  items within task, and across tasks with the task count stated. With under 8 tasks, no pooled
  significance claim is made; per-task tables and intervals only.
- Repeats: at least 2 seeds per LLM arm, 3 where budget allows, to estimate run-to-run spread
  of agent behaviour; programmatic arms are re-run once to confirm determinism or measure
  network noise.
- **Adoption thresholds (accepted by vy on 2026-12-12 with the modifications below).**
  - Baselines: **A1 (experimental keep-all) is the direct baseline**. A0 (validated) is kept as
    the historical baseline and reported in every table, but adoption is decided against A1.
  - Budgets: the compared configurations must have comparable query budgets, comparable review
    budgets and comparable total LLM token budgets (same `max_queries`, same number of sources
    sent to review, director tokens counted against the token budget). A result obtained with a
    larger budget is reported as such and never counts toward default adoption.
  - Primary gate: Recall@100 against the frozen gold set improves by **at least 5 percentage
    points** over A1, and the 95% bootstrap confidence interval of the paired difference
    **excludes zero** (lower bound above 0). The point estimate is required to be at least 5
    points. With fewer than 8 tasks, the tables and intervals are reported per task and the
    gate is read as "at least 5 points on a majority of tasks, with no task below -2 points",
    since no pooled significance claim is allowed at that size (see above).
  - Discovery metrics measured alongside, each with its own interval: **unrestricted discovery
    recall** (share of gold items present anywhere in the keep-all pool, before any top-K cut),
    **retention recall** (share present in the selected set), and the **absolute number of
    distinct useful sources** (distinct canonical URLs judged useful, counted over the whole
    pool, not a rate).
  - **Useful-source retention tolerance (defined):** let U(A1) and U(X) be the number of distinct
    useful sources in the keep-all pool of A1 and of the candidate X on the same task and budget.
    The tolerance is 2%: X fails if U(X) < 0.98 x U(A1) on the pooled counts, or if unrestricted
    discovery recall falls by more than 2 percentage points. "Useful" means the item is in the
    frozen gold list or is labelled useful in the blind pooled labels (E0); the same definition
    is applied to every arm. No arm is allowed to trade this away.
  - **No top-K trade:** a configuration that improves Recall@100 or any other top-K measure but
    breaks the tolerance above, or that reaches the gain by dropping, demoting or never
    searching for useful sources that A1 finds, is **rejected as a default**, whatever its
    top-K result. The hybrid may only add searches and re-order priorities, never remove
    sources (keep-all invariant, `02`, section 2.1).
  - Wall-clock: median wall-clock at most **2 times** A1 at the same query budget for default
    adoption.
  - **Optional high-effort modes:** a configuration that is substantially better but misses the
    token or wall-clock limit may be offered as an opt-in mode, labelled with its measured cost.
    It is not the default.
  - Reporting: **quality-versus-budget curves**, not a single aggregate: Recall@100, unrestricted
    discovery recall, distinct useful sources and retention at 25, 50, 75 and 100% of the query
    budget and of the token budget, per arm, with intervals. Verdicts are read from the curves
    and the gates above together.
- Report regressions explicitly: every metric where an arm is worse than A1 gets a row.
- Negative results are written up with the same detail as positive ones.

## 6. Feasibility problems that need a decision

1. **Local Deep Research (A5): deferred (vy, 2026-12-12).** No CLI shim is built now. It is
   reconsidered only if the pilot (`04-PILOT-PLAN.md`) shows that agentic orchestration gives a
   measurable benefit. LDR's published results (self-reported, other hardware, other models,
   other question sets) may appear in reports as **context only**, in a separate table
   labelled "not directly comparable". They are never mixed into our comparison tables or
   charts.
2. **Claude Code and Codex quota.** A4 and A6 run inside the same subscriptions used for
   everything else. A Hyperresearch `full` run is roughly 43 to 60 model sessions; my estimate
   is several million input tokens per run. Recommendation: A4 `light` on all tasks, A4 `full`
   on two tasks, after a one-task cost probe. vy sets the cap.
3. **Rule-constrained upstreams.** Hyperresearch's fetchers and search have to be redirected or
   restricted (section 1.1). The first implementation task for A4 is a configuration that
   disables stealth, magic, the browser lane and platform windows, sets an honest User-Agent,
   leaves the contact address unset, and routes fetching through the PC filter proxy. If the
   upstream cannot be constrained that way without code changes, the arm is dropped, not
   patched around the rules.
4. **Reddit and X.** Our engine reaches Reddit only through snippets, authorised imports and
   Agent Reach public search. Upstream agents would use general web search. Reddit-related
   gold items therefore favour our arms. Report Reddit and YouTube stratum scores separately.
5. **The 429 cooldown bug** (HTTP 429 from academic APIs has no cooldown) is being fixed on a
   separate experimental branch (vy's decision of 2026-12-12). A1 to A3 start only from a commit
   that contains the fix and its regression tests, otherwise provider behaviour adds noise to
   every comparison.
6. **Judge and labelling cost.** Citation accuracy and DRACO need a judge; contradiction and
   pooled-retention need vy's time. No LLM labelling happens without separate approval.

## 7. Cost estimate (director tokens only, estimates)

Per-run director tokens from `02-HYBRID-ARCHITECTURE.md` section 9, 600 queries: about 0.1 M
(every 100), 0.15 M (every 50), 0.3 M (every 25), 0.7 M (every 10), 1.4 M (agentic), input plus
output. Existing screening and review cost is the same in every arm, about 40 k tokens per 40
sources reviewed, and is excluded.

| Stage | Runs | Director tokens (est.) | Gate |
|---|---|---|---|
| S0 harness dry run | fake arms, 0 LLM | 0 | scorer and isolation tests pass; A1 reproduces its own earlier output |
| S1 pilot | 2 tasks, A1 and A2 (25), 1 seed; one A4 `light` run on one task | about 1 M (ours) plus A4 `light` (unknown, measured here) | owner cap; measure CLI overhead and Claude Code usage reporting |
| S2 X1 to X3 core | 4 tasks, A1, A2 at 25 and 100, A3, C2, C3, 3 topologies at cadence 25, 2 seeds | about 25 to 30 M | go only if S1 shows measurable effect |
| S2b X2 full grid | add cadence 10 and 50 | about +10 M | only if S2 shows an effect |
| S3 upstream comparison | A4 `light` on 4 tasks, A4 `full` on 2, A6 on 2, C1 on 4 | A4 `full` alone probably 10 to 25 M (guess) | after S2, cap set by vy |
| S4 public sanity | WideSearch 20 to 30, xbench 100, SimpleQA 100 to 200, 2 arms plus C1 | answerer calls about 1 to 3 M, judge extra | approval of judge budget |
| S5 optional | BrowseComp 30 to 50, DRACO 10 (report mode needed) | 10 M or more | separate approval |

The full factorial (8 tasks, every arm, 2 seeds) would exceed any plausible subscription
allowance, so the stages above use sequential narrowing: results of each stage decide whether
the next is run. The first two stages cost little and answer whether the idea is worth
continuing.

## 8. Reporting
One results document per stage under `research/hybrid-architecture/results/`, each with: arms
and exact configuration hashes, absolute values and percentage changes against A1 with
intervals, a regressions table, token and time use per arm, the quality-versus-token chart, the
leak audit, limitations, and the decisions that follow from the pre-registered thresholds. Raw
`evidence.jsonl`, `usage.json` and `trace.jsonl` are stored (gzipped; page texts stay private).

## 9. Limits of this plan
Benchmark descriptions rely on search summaries and a few page fetches; datasets were not
opened. The expected cost figures for upstream systems are guesses until measured. Gold lists
are small and written by a small group. Public benchmarks reward answers more than discovery.
Constrained upstream arms are weaker representatives of their products than the authors'
own configurations. The conclusions that survive all of this will be the ones that hold under
equal budgets on the Music Production tasks.
