# Upstream investigation and component mapping (2026-12-12)

Design and investigation only. Nothing here was installed or executed. All three upstream
repositories were cloned (shallow, read only) into a scratch folder and read statically.
Every statement about their behaviour comes from their code or prompts, with file names given.
Where something could not be checked, it is marked **unverified**.

| Upstream | Revision read | Licence (top-level LICENSE file) | Size read |
|---|---|---|---|
| Hyperresearch (`jordan-gibbs/hyperresearch`) | `ea74a73`, package 0.13.3 | MIT, (c) 2026 Jordan Gibbs | 16 step prompts (about 190 KB), 17 agent prompts inside `core/hooks.py`, about 40 core modules |
| Local Deep Research, LDR (`LearningCircuit/local-deep-research`) | `108de09` | MIT, (c) 2025 LearningCircuit | strategies, benchmark framework, engine registry, `pyproject.toml` |
| insane-research (`fivetaku/insane-research`) | `eba50fc` | MIT, (c) 2026 fivetaku, plus a `DISCLAIMER.md` that does not change the licence | `SKILL.md`, references, 8 scripts |

MIT allows copying and adapting code and prompts if the copyright notice and licence text travel
with the copied portion. Any file we adapt gets a header naming the source file, revision and
licence, and a `THIRD-PARTY-NOTICES.md` entry. Licences of upstream dependencies were **not**
checked beyond reading names in `pyproject.toml` (see "Dependency hazards").

## 1. How Hyperresearch actually works

### 1.1 Shape
It is not an engine. It is a CLI (`hyperresearch` / `hpr`, Typer, SQLite plus markdown "vault")
and a set of prompts that a host agent (Claude Code or Codex) follows. The host model is the
orchestrator and spawns subagents. Code enforces only a thin layer: note storage, claims
ingestion, ranking, independence clustering, cite-check triage, run manifest and a ship gate
(`core/runs.py::verify_run`). Almost all research judgment lives in prompts.

The pipeline has 16 steps (`src/hyperresearch/skills/hyperresearch-*.md`). Tiers: `light`
(steps 1, 2, 10, 15, 16), `full` (all), `dissertation` (opt-in, README says some budgets are
configured but not wired in, issue 103). Source targets for `full` (`core/profiles.py::_FULL`):
55 to 80 curated sources, 40 to 100 planned searches, 80 to 120 candidate URLs, 10 to 12
fetchers in wave 1, 3 to 5 in wave 2, 2 to 3 in wave 3, depth budget 40 sources over at most 6
loci. Fetchers chase 3 to 8 cited primary sources each.

### 1.2 Capabilities named in the request, as implemented

| Capability | Where | What it really does | Strength | Weakness for us |
|---|---|---|---|---|
| Decomposition and adaptive planning | Step 1 (`1-decompose.md`), Step 2.1 | LLM extracts atomic items (sub-questions, entities, formats, time periods, scope), writes `prompt-decomposition.json` with `required_section_headings`, tier, register, `inference_depth`, then a coverage matrix that maps every noun phrase of the query to an atomic item and loops until no row has `Gap? = YES`. Step 2.1 generates searches from three lenses (breadth, citation-chain depth, adversarial) and a fourth period-pinned lens when the query names periods. | The phrase-by-phrase scope audit catches narrowing (for example "SaaS applications" narrowed to "POS SaaS"). Cheap: one LLM call. | Tuned for report-shaped questions (structure of the final report is the main output). Planning happens once, up front; adaptation happens later through gap waves, not through a periodic review. |
| Dynamic allocation (loci analysis) | Step 4, `4-loci-analysis.md` | Two parallel analysts propose loci. The orchestrator scores each on importance, uncertainty, disagreement, decision_impact (0 to 10 each, composite 0 to 40) and maps composite to a source budget (brackets 30+ = 15 sources, 20 to 29 = 10, 10 to 19 = 5, below 10 = 0 to 3 in the `full` gear). At least one `dialectical` locus is mandatory unless justified. Step 4 can raise `inference_depth` after seeing the corpus. | A simple, auditable allocation rule that spends effort where evidence forks. | The scores are LLM guesses; no calibration is published. Budgets are counted in sources, not tokens. |
| Evidence digests and context management | Step 9; fetcher claims JSON; note triage in `hyperresearch.md` | Fetchers write `claims-<note>.json` (claim, quoted_support, numbers, confidence, evidence_type, stance_target, stance, entities, scope_conditions). Step 9 filters to top 80 to 120 claims with verbatim quotes grouped by atomic item. Long sources (over 5,000 words) go to a source-analyst, capped at 6. Context is protected by one step skill loaded at a time, and by frontmatter-first reads. | Claims carry stance fields, which makes later contradiction pairing mechanical. | Quote verbatim-ness is checked later by lint (`quote-integrity`), not at extraction. |
| Contradiction detection and source independence | Step 3; `core/independence.py` | LLM pairs claims with the same `stance_target` and opposite stance, or same entities and different numbers, then clusters into "fights" with `decision_relevance`. `compute_independence` clusters sources by canonical URL, by near-duplicate body (shingle Jaccard at least 0.7) and by wire-service boilerplate in the first 1,500 characters; a cluster counts as one voice (members get 1/size). Consensus needs summed independence of at least 3.0. | Syndication does not inflate consensus. The independence code is small and deterministic. | Pairwise Jaccard over all notes is O(n squared); fine for 100 sources, not for our 1,000+ without our existing LSH/semantic prefilter. |
| Depth investigation and targeted gap filling | Steps 5, 8, 13 | One investigator per locus reads full text, writes an interim note ending in a mandatory `## Committed position` with confidence and what would change its mind. Step 8's corpus critic asks "what source, if found, would overturn the current direction?", merges its gaps with mandatory period-pinned gaps, and runs a small targeted fetch wave. Step 13 repeats for critic-identified gaps (`gap_fetch_cap` 5). | The "what would overturn this" question is the best single idea in the pipeline for a director: one call, high leverage. | Depth is fetch-bound: investigators fetch with their own budgets inside a host agent. |
| Corpus criticism | Step 8, agent `hyperresearch-corpus-critic` | See above. Gap types: overturning, strengthening, independent-verification; priorities critical or high. | As above. | |
| Four adversarial critics | Step 12; agents in `core/hooks.py` | dialectic (counter-evidence missed or straw-manned), depth (shallow spots interim notes could fill), width (corpus clusters the draft ignores), instruction (atomic items missed or reordered). Each writes a findings JSON (caps 12/12/10/15). | Distinct angles with a fixed output schema. | They critique a **report**. Our discovery objective has no report, so only width and dialectic angles transfer without change. |
| Citation verification and surgical corrections | Step 14, 14.5; `core/citecheck.py`; agents patcher and cite-checker | `citecheck extract` parses every (sentence, citation) pair, auto-passes a number-bearing sentence only if it equals a stored claim or quote in full (single-digit tokens count as labels), passes other sentences on a shared run of 6 consecutive words, flags dangling citations, samples 100% of number-bearing and 60% of other unresolved pairs for a skeptical cite-checker agent (verdicts supported, partially-supported, unsupported, wrong-source). A patcher restricted to Read+Edit applies findings as small hunks. | Mechanical tier first, LLM only on the remainder. The 2+ digit exact-match rule was added after a real false-pass bug (changelog, issue 150). | The tool lock is real only on Claude Code. On Codex it is an instruction (README, "What is different on Codex"). Mechanical triage is lexical, so it cannot catch paraphrases that flip meaning. |
| Persistent research state | `core/runs.py`, `core/db.py`, vault | `research/runs/<tag>/run.json` manifest (per-step status, spend counters, ceilings), append-only `events.jsonl`, `run resume` computes the next step, a Stop hook (`run stop-gate`) blocks session end mid-pipeline, `verify_run` is a CI-able gate. SQLite tables: notes, note_content, tags, links, embeddings, claims, escalations, sources, assets, api_cache. | Resume and a ship gate that fails loudly. | `estimated_usd` is **agent-reported**; the CHANGELOG states `--budget` is inert unless something calls `hpr run spend`. Only source and note counts are measured. There is no token metering in the product. |

### 1.3 Facts that matter for our rules (all from code)

- **Fetching.** Default provider is Crawl4AI (headless Chromium, `simulate_user=True`), optional
  `web_magic` (off by default) and patchright stealth adapter. `safe_http.py` sends
  `User-Agent: hyperresearch/0.1`. A search of the source for "robots" finds a mention only in a
  comment in `scholar/providers/repec.py`; **no robots.txt check exists in the fetch path**.
  LinkedIn, Twitter, Facebook, Instagram and TikTok are listed to open a visible browser
  window (`crawl4ai_provider.py`, researcher agent prompt). A Claude-in-Chrome "escalation lane"
  drains blocked fetches in the user's real browser. Each of these conflicts with our rules
  (honest UA, robots.txt, no anti-bot bypass, no Reddit/X/Facebook fetching, filters never
  bypassed). The whole fetch layer is excluded.
- **Search.** Fetcher agents use the host's own `WebSearch` tool, and the scholar client for
  OpenAlex, Crossref, CORE, DOAB, ClinicalTrials.gov, SEC EDGAR, FRED, RePEc. The host's
  WebSearch does not pass through our provider cooldowns or SearXNG.
- **Contact address.** Scholar calls add a `mailto:` to the User-Agent only if
  `HYPERRESEARCH_CONTACT_EMAIL` is set; Unpaywall is skipped without a configured address.
  Default behaviour sends no personal address. Our rule (never send the owner's address) means
  both stay unset.
- **Untrusted content.** `core/untrusted.py` wraps fetched bodies in `<untrusted-source>` fences,
  neutralises forged fence tags and escapes the URL attribute; agent prompts carry a
  treat-as-data policy block. Worth taking, because our director will read web text.
- **Models.** Defaults: Sonnet for fetchers, loci analysts, investigators, corpus critic,
  cite-checker; Opus for draft orchestrators, synthesizer, critics, patcher, polish
  (README roster table). Overridable per profile.
- **Agents per `full` run**, counted from profile numbers: 19 to 28 fetcher sessions (waves 1 to 3,
  corpus-critic fetch, gap fetch), up to 6 source analysts, 2 loci analysts, up to 6
  investigators, 1 corpus critic, 3 draft orchestrators, 1 synthesizer, 4 critics, 1 patcher,
  1 to 2 cite-checkers, a second patcher pass, polish, readability: roughly **43 to 60 model
  sessions** plus the orchestrator's own growing context.
- **Published performance.** README: hosted "Hyperresearch Deep" scores 77.7 on DRACO (10
  tasks), ahead of Claude Research (Opus) 73.0 and others. This is the **hosted** product, not
  this repository, on 10 of 100 tasks, self-reported. The README sample reports are also hosted
  runs. A `bench/` harness is mentioned in the CHANGELOG but is **not in the repository**; only
  `codex_bench/harness.py` is. No token or time measurements are published (the changelog
  removed dollar estimates on purpose). Treat every quality number as unverified until
  reproduced.

### 1.4 Dependency hazards
`pyproject.toml` lists Crawl4AI, pymupdf, httpx, numpy, typer, rich, pydantic, jinja2, pyyaml,
platformdirs. PyMuPDF is, to my knowledge, AGPL-3.0 or commercial (**unverified here, check
before any install**), which matters only if we redistribute; our engine already uses pypdf.
Crawl4AI brings Playwright and a browser download (size not measured). No Node, Docker or GPU is
available on the PC (HANDOFF). The package supports Python 3.11 to 3.14; the PC runs 3.13.

## 2. Component mapping for the hybrid

Legend: **Reuse** = copy with notice, minimal change. **Adapt** = take the design or prompt and
rewrite for our schema, language and rules. **Ours** = keep our implementation. **Exclude** =
conflicts with our rules or adds cost without benefit.

| # | Hyperresearch component | Decision | Our counterpart / landing place | Notes |
|---|---|---|---|---|
| 1 | Step 1 decomposition prompt and coverage-matrix self-audit | **Adapt** | `Planner` / `subdirections`; director "decompose" call | Output mapped to our `subdirections` plus intents (`plan.py`); keep the phrase-by-phrase scope audit; drop report headings and tier. |
| 2 | Three-lens search plan (breadth, depth, adversarial) | **Adapt** | Our intents: overview/recommendations/experiences = breadth; evidence/professional = depth; criticism/comparisons = adversarial | Director emits queries per (subdirection, intent, provider). Lens D (period-pinned filings) is off for Music Production. |
| 3 | Fetcher agents, Crawl4AI, browser lanes, stealth, platform windows | **Exclude** | Our `net.py` (honest UA, robots.txt, per-domain interval, `no_fetch_domains`), Agent Reach, SearXNG | Rule conflicts listed in 1.3. |
| 4 | Utility scoring (6 dims 0 to 3: authority, novelty, stance diversity, coverage, redundancy, freshness) | **Adapt features only** | `score.py` keeps its 100-point rubric | Add stance diversity and coverage-need as director-visible features for review-budget ordering. Does not replace scoring (no new weight tuning, HANDOFF rule). |
| 5 | Claims schema with stance fields | **Adapt** | our `claims` table | Add `stance_target`, `stance`, `entities`, `scope_conditions`, `evidence_type` columns by migration in experimental only. Our `kind` and verified quote stay. |
| 6 | Independence audit (url, body, wire signature, 1/size) | **Adapt** | `screen.py` (near-dup Jaccard 0.80, containment, semantic dup) | Reuse the idea of "cluster counts as one voice" in coverage cells (`cell_min_independent`). Wire signature list is English-news specific; low value for music education, keep optional. |
| 7 | Contradiction graph (step 3) | **Adapt** | `Planner.contradiction_queries`, `relations` | Ours only generates queries. Add a director/LLM pass that pairs verified claims by `stance_target`. |
| 8 | Loci scoring and budget brackets | **Adapt, reuse formula** | Director allocation of per-subdirection query and review budget | Reuse importance + uncertainty + disagreement + decision_impact with budgets expressed in queries and review slots, not sources. Calibrate against E7/E8 yield data. |
| 9 | Depth investigators | **Adapt** | Director "deep-dive task": LLM reads selected stored documents (passages chosen by our reranker and sentence-aligned windows, E2) and returns a committed position with confidence | No fetching by the LLM. Token-capped. |
| 10 | Cross-locus reconcile, source tensions (steps 6 and 7) | **Adapt, later** | Report mode only | Needed for DRACO-style tasks, not for discovery. |
| 11 | Corpus critic (step 8) | **Adapt, first priority** | Director "stop review" call at each checkpoint and before any stop | One call that outputs gaps as query batches. |
| 12 | Evidence digest (step 9) | **Ours** | Programmatic digest built from quote-verified `claims`, coverage, novelty, provider yields | No LLM needed to build it. |
| 13 | Triple draft, synthesizer (steps 10, 11) | **Exclude for now** | Optional report module | Required only by DRACO/report tasks and for end-to-end QA answers. Out of scope for the first implementation. |
| 14 | Four critics | **Adapt** | Report mode; in discovery mode the width and dialectic angles become director audit prompts | Keep the JSON findings schema and caps. |
| 15 | Patcher with tool lock and per-hunk caps | **Adapt the principle** | Report mode: code-level hunk applier (exact-match replace, per-hunk size cap, no regeneration) | We own the code, so the lock can be enforced, unlike on Codex. |
| 16 | Cite-check (extract, mechanical triage, LLM on remainder) | **Adapt design, rewrite code** | `audit.py`, `llm.py` quote check | Our check already verifies quotes verbatim (406 of 407 and similar). Add sentence-to-claim binding. E3 rejected mDeBERTa as a hard gate (71% flagged; vy's decision of 2026-12-12), so the LLM tier is the checker. Our deterministic number, negation and quote checks stay as diagnostic signals that route pairs to the LLM tier, not as pass/fail gates. Keep the 2+ digit exact-match rule. |
| 17 | Enrichment: citation counts, retraction check (`core/enrich.py`, `sources score`) | **Adapt, optional** | `sources/academic.py` (OpenAlex already used) | Retraction flag is cheap and useful for the academic part. Not needed for Music Production. |
| 18 | Scholar providers: CORE, DOAB, ClinicalTrials, EDGAR, FRED, RePEc | **Adapt, optional** | `sources/academic.py` | DOAB (open-access books) is plausible for textbooks. CORE needs a free key (owner decision). EDGAR/FRED/trials are off-topic. No new dependency (httpx only). |
| 19 | OA full-text resolver (Unpaywall, Europe PMC, CORE) | **Exclude by default** | | Unpaywall needs a contact email; we never send the owner's. Europe PMC is biomedical and keyless; revisit only for academic topics. |
| 20 | Run manifest, events, resume, stop gate, `verify_run` | **Ours, plus ideas** | `runs`, `events`, `engine.resume` | Take: per-step ledger, ceilings counted from the DB not self-report, a stop gate that refuses to finish while required director steps are pending. |
| 21 | Untrusted-content fencing (`core/untrusted.py`, 2.8 KB) | **Reuse** | Wrapper for every web text shown to the director | Highest-value small piece. Add our own injection tests. |
| 22 | Profiles, gears, levers (register, domain_notes, inference_depth) | **Adapt concept** | TOML profile `[director]` section (see 02) | `register` is not needed for discovery; `domain_notes` is useful as a short per-topic hint to the director. |
| 23 | Vault (markdown notes + FTS5) and `graph rank` PageRank | **Ours** | `store.py` | We already keep all documents, hashes and relations. |
| 24 | MCP server, web serve, export, watch, Codex stop hook, plugin marketplaces | **Exclude** | | No role. |

## 3. Local Deep Research (LDR)

What it is: a Python/Flask-replacement (FastAPI) web application with encrypted per-user
SQLite (SQLCipher), many search-engine adapters (SearXNG, arXiv, PubMed, OpenAlex, Semantic
Scholar, Wikipedia, GitHub, Stack Exchange, Zenodo, Wayback, Brave, Tavily, Serper and others,
about 40 modules in `web_search_engines/engines/`), LangChain/LangGraph for LLM calls, and
several strategies (`strategies/`): `source-based`, `focused-iteration`, `topic-organization`,
`news`, and `langgraph-agent`, which is now the default (`search.search_strategy =
langgraph-agent`). The LangGraph strategy (4,257 lines) runs a lead agent that calls search
and fetch tools and spawns parallel subagents for subtopics (defaults: `max_iterations` 50,
`max_sub_iterations` 8, `max_subagent_workers` 4, per-agent fetch budgets, 2 hour subagent
timeout, a cooldown wait budget of 3,600 s per engine). It tracks engine availability and
cooldowns (`web_search_engines/engine_availability.py`), the closest equivalent to our shared
provider cooldowns.

Benchmark framework: `benchmarks/` supports SimpleQA, BrowseComp and xbench-DeepSearch
loaders, graders (default judge `anthropic/claude-3.7-sonnet` via OpenRouter, i.e. a **paid
API** unless reconfigured), resource monitor and speed profiler. Dataset URLs: SimpleQA and
BrowseComp CSVs from `openaipublic.blob.core.windows.net`, xbench from Hugging Face. Published
results (README, not reproduced here): about 95% on SimpleQA (n=500) and 77% on
xbench-DeepSearch (n=100) with Qwen3.6-27B on a single RTX 3090. Detailed result files moved to
a separate repository and a Hugging Face dataset, neither of which could be read from this
container.

Reuse assessment:
- **Black box arm: feasible but blocked on the LLM.** It needs an LLM endpoint (Ollama,
  OpenAI-compatible, or Anthropic API). The PC has no GPU, no Ollama and no Docker; a CPU-only
  local model at a size that can tool-call reliably would be very slow, and a paid API is
  excluded. The only free route is a local OpenAI-compatible shim in front of the Claude or
  Codex CLI. That adds per-call CLI overhead to an agent that makes dozens of calls per
  question, and puts automated use of a subscription behind a shim. **Decision needed from vy**
  before an LDR arm can be planned (see 03, section 6).
- **Dependencies are heavy:** langchain family, playwright and patchright, crawl4ai,
  sentence-transformers, faiss-cpu, unstructured, SQLCipher, FastAPI. Not acceptable inside our
  engine. As a separate arm in its own virtual environment it is an isolation question, not a
  rule violation, provided its browser tools are disabled.
- **Ideas worth taking, no code:** per-subagent fetch budgets; engine availability and cooldown
  middleware that tells the agent an engine is cooling down instead of failing; benchmark
  dataset loaders as a reference for BrowseComp decryption (canary-keyed XOR) and grader
  templates. Anthropic's finding that agents can locate and decrypt BrowseComp answers
  themselves is a direct reason to run our own isolation controls (03, section 4).

## 4. insane-research

What it is: a Claude Code (and Codex) plugin, mostly a 448-line `SKILL.md` plus references and
8 scripts. Seven phases: scoping questions, retrieval planning (3 to 5 subtopics), iterative
querying with 3 to 5 parallel agents (web, academic, cross-reference), triangulation with an
A to E source grade, synthesis, QA, packaging. Persistent state in `state.json`. No published
benchmark of any kind (searched README, CHANGELOG and SKILL.md for DRACO, BrowseComp, SimpleQA
and accuracy; no results).

Parts with real mechanism:
- `validate_ledger.py` (714 lines): a deterministic gate. The model writes a claim ledger; the
  script computes each claim's status (verified, unresolved, refuted) from source ids, a
  mandatory counter-search for high-risk claims (numbers, dates, legal, causal), conflicts and
  primary-source flags. Only the script writes `verified_claims.json`, and synthesis is told to
  use only that file. On failure it deletes the old verified file.
- `verify_citations.py`: lexical check that a citation's line range contains the sentence's
  numbers and at least half of its other key terms, with a grade ceiling from the supported
  ratio.
- `eval_report.py`: four deterministic metrics (citation resolution, orphan sources, leak of
  unverified claims, verified coverage).

Rule conflicts: its access layer delegates blocked pages to a sibling plugin ("insane-search")
that rotates TLS fingerprints (`curl_cffi ... impersonate="chrome124"`), fetches Reddit RSS
with a Safari fingerprint, and escalates to Playwright. That is anti-bot circumvention and direct
Reddit fetching, both forbidden for us. Its setup script also writes marker files to the home
directory, can star repositories and edit the plugin marketplace's auto-update flag, each only
after an explicit answer, and the first run executes it silently (HANDOFF also notes this).
Search uses Claude Code's built-in WebSearch (capped at 200 per session according to its own
`tool_strategy.md`; the cap is its claim, **unverified**).

Reuse assessment:
- **Adapt the gate idea.** The "data-flow lock" (synthesis can only read a file that a
  deterministic script produced, and the script deletes it on failure) is a cleaner enforcement
  pattern than Hyperresearch's instructions. We can implement the same for director claims and
  report mode.
- **As a benchmark arm:** runs only inside Claude Code with its access layer **off**, using
  built-in WebSearch and WebFetch. It then measures Claude Code's search stack, not a research
  engine of its own. Include it only as a low-priority arm after a pilot shows it is
  distinguishable from "Claude Code with a plain prompt" (add that control).

## 5. What is reusable, in one line each

- **Reuse directly:** `untrusted.py` fencing; the loci scoring formula; the cite-check triage
  rule for numbers; the findings-JSON schemas of the critics.
- **Adapt:** decomposition and scope audit, three-lens planning, claims stance fields,
  contradiction pairing, corpus critic, independence-as-one-voice, deep-dive task, critic
  prompts (report mode), hunk-capped patching, claim ledger gate.
- **Ours stays:** discovery, providers, cooldowns, extraction, screening, dedup, reranking,
  store, scoring, keep-all selection, resume.
- **Excluded:** fetching and browser layers of all three upstreams, platform and stealth modes,
  insane-search, LDR's web application and dependencies, hosted features.

## 6. Limits of this investigation
Static reading only. No upstream code was run, so behaviour under real load, failure modes and
actual token use are unmeasured. The hosted Hyperresearch product may differ from the open
source repository. LDR benchmark artefacts live outside the repository and were not reachable.
Hugging Face and the open web beyond the allowed hosts are unreachable from this container; web
search results (not page fetches of the datasets) supplied the benchmark facts in document 03,
and each is labelled with its source there.
