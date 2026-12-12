# Handoff: rengine research engine (2026-12-12)

Work was stopped on 2026-12-12 and the project passed on. This note is the starting point.
The full conversation is in `conversation/`.

## Current state (consolidated 2026-12-12, all work paused by the owner at 15:04 UTC)

All open pull requests (1 to 9) and the work-in-progress branch `docs/e10-iqa` were merged into main on
2026-12-12 at the owner's request, so everything done is visible in this repository. `validated/` is
byte-identical to what it was before the merges. Committed bytecode was removed and `.gitignore` added. No
secret, `.env`, database or API key is in the merged diff (scanned for key patterns and the owner's address).
Raw results, scripts and negative findings from every branch are kept. The evaluator-only gold list for E8 v2 is
not in the repository.

Tests in the cloud container on the merged tree: 178 passed, 3 failed, 1 skipped. The three failures are
environmental and were not caused by the merges: `test_model2vec_conceptual` (model not in the repository),
`test_e2e::test_04_screening_decisions` (fails identically on the old main in the container, which blocks the
test sites) and `test_director::test_programmatic_mode_reproduces_pre_director_baseline` (fails already at the
tip of the hybrid branch, before the 429 and API-efficiency merges; differs only in the lowest-ranked entries
by 0.04 of reranker score, consistent with the embedding model being absent here, **not verified**). Re-run all
three on the PC before relying on the director baseline test.

### State of every experiment

| Item | State | Where |
|---|---|---|
| E0 independent labels | Not done. Needs the owner's labels (`review/blind-review.html`, 65 items). | `review/` |
| E1 PubMed abstracts | Accepted for the experimental build. On/off replay: retained 627 to 622, distinct useful 515 to 514, coverage unchanged. | `experimental/docs/PUBMED-REPLAY-RECONCILIATION.md`, `LOCAL-RESULTS.md` |
| E2 splitting | Own sentence-aligned splitter preferred (+8.4 points, CI +4.0 to +13.1; semchunk not distinguishable from it). LLM review comparison not run. Stage 1 needs about 193k tokens (60 documents, 2 arms). | `E2-DOWNSTREAM-PLAN.md`, `TOKEN-ESTIMATES.md` |
| E3 claim checks | mDeBERTa rejected as a gate (flags 71%). Deterministic checks kept as diagnostics. | `LOCAL-RESULTS.md` |
| E4 extraction | Resiliparse, readability-lxml and max-combination rejected. `favor_recall=True` experimental; full-engine protocol written, not run. | `E4-EXTRACTION-RESULTS.md`, `FAVOR-RECALL-PROTOCOL.md` |
| E5 Marginalia | Waiting for a free API key (needs the owner). | |
| E6 community coding | Held. About 224k tokens at 80 Reddit sources. | `TOKEN-ESTIMATES.md` |
| E7 stopping rules | **Paused at 410 of 600 queries on the PC** (OpenAlex daily limit, Reddit blocked until Chrome restart). Configuration frozen. Not decidable on committed data (29 to 36 queries per run). Resume without changing the configuration, then fold results in. | `E7-E8-RESULTS.md`, PC `C:\research-pipeline` |
| E8 discovery benchmark | Reference set v1 frozen on main (36 resources, 6 probes, 3 tasks). Harness and scoring merged. The live clean run (400 queries, 6 iterations, in a session that never saw the gold list) has not started; it starts after E7. v2 (seven more tasks) is a hash commitment only. | `research/benchmarks/e8/`, `e8-v2/`, `experiments/e8_discovery/` |
| E9 Hyperresearch head to head | Held. `light` probe capped at 600k tokens or 60 minutes. A local trial install was proposed to the owner and awaits approval. | `research/hybrid-architecture/` |
| E10 information quality assessment | Work in progress, paused; not a deliverable. Audit notes, source-blind token model and offline heuristic probes only; no model was run or downloaded. Early findings: datatrove quality filters reject 70% of the documents the review rated high-evidence (59 of 65 academic ones), so they are out as a quality signal; ETHOS's "ML fallacy detector" is an untrained layer plus keyword rules; folding a source-blind pass into the existing review call costs about 10% more tokens against about 88% for a separate pass. | `research/e10-iqa/WIP-AUDIT-NOTES.md`, `research/source-blind-quality/` |
| 429 cooldown and API efficiency | Fixed on experimental with regression tests (shared cooldown, Retry-After, cache, per_page 100, arXiv canonicalisation, redundancy gate, credit budget). Defaults keep baseline behaviour; `api_efficient` profile turns it on. Needs a live comparison on the PC (`bench/api_compare.py`); coverage must not drop. | `experimental/docs/API-EFFICIENCY.md` |
| Hybrid director | Design and Phase 0 (no LLM) merged. Pilot (1M token hard cap) not started; its configuration awaits the owner's approval. | `research/hybrid-architecture/`, `experimental/rengine/director/` |

### Open questions for the owner

1. Approve the pilot configuration (`04-PILOT-PLAN.md`, 920k planned of the 1M cap). E2 stage 1 (193k) and E6 (224k) do not fit in the same 1M window: raise the cap or run them separately.
2. Approve LLM quota for E2 stage 1, E6 and the E9 probe, or leave them held. Approve or decline the local Hyperresearch install.
3. Label `review/blind-review.html` (E0) and ratify the E8 reference sets.
4. Marginalia key (E5) and whether to register an NCBI contact address.
5. Resume E7 (needs a Chrome restart for Reddit and a new OpenAlex day), then E8.
6. Decide whether the E10 work continues.

## What is what

| In the repository | On the original PC | State |
|---|---|---|
| `validated/` | `C:\research-pipeline\research-pipeline` | Validated engine. Code unchanged by the experiments; only documents were added. |
| `experimental/` | `C:\research-pipeline\research-pipeline-keepall` | Keep-all, YouTube discovery fixes, shared cooldowns, PubMed abstracts, benchmarks. **Not validated.** See the test note under Current state. |
| `builds/` | `dist/` folders and Desktop | Labelled zip builds, oldest ones included. |
| `data/` | `bench/` and `experiments/2026-12-12-ranking/work/` | Stored runs, gzipped. Contain the text of fetched web pages: keep private. |
| `searxng-setup/` | `C:\research-pipeline\searxng-src` | Local search engine start script, settings (secret removed), Windows patch. |
| `review/` | | Blind labelling page (65 items). |
| `tools/` | `C:\research-pipeline\github-tools` | Scripts that build this repository. |
| `research/github-discovery/` | | The GitHub discovery reports and 203-record ledger, moved here from Music-Production by another session. |

Goal of the engine: comprehensive research (as many different valuable sources as a budget allows),
free and local, not precision bought by throwing sources away.

## Rules that still apply

- Never disable TLS verification. All traffic goes through the local filter proxy 127.0.0.1:5180;
  never bypass it. Never disable or bypass Cold Turkey or any system filter.
- No CAPTCHA or anti-bot bypass. Honest User-Agent, respect robots.txt.
- Reddit only through authorised imports, `site:reddit.com` snippets and Agent Reach public search.
  No direct fetching of Reddit, X or Facebook.
- No paid APIs without the owner's approval. Never send the owner's email address anywhere.
- Do not use the reranker to eliminate sources until its recall is validated.
- Leave the benchmark unchanged; holdout topics stay out of calibration; no more tuning of
  heuristic weights.
- Keep experiments separate from the validated version; archive, do not delete; label and hash builds.
- Fresh-topic runs and expensive LLM evaluations are on hold.

Latest instruction on evaluating alternatives (verbatim):

> For every proposed alternative, benchmark it directly against our existing implementation before
> deciding whether to adopt or reject it. Use identical input data, evaluation criteria and
> comparable resource budgets. Include both individual component comparisons and complete research
> engine comparisons. Report absolute results, percentage improvements, regressions, resource
> consumption and limitations. Do not conclude that an alternative is unnecessary merely because we
> already implement similar functionality. Determine which implementation performs better. Where
> possible, also test combinations of complementary components.

So the "Reject" rows in `validated/docs/CANDIDATE-EVALUATION.md` that rest on published numbers or
on reading code (readability-lxml, Resiliparse for failed pages, and others) still need a head-to-head
test.

## Done

### YouTube discovery and shared cooldowns
See `experimental/docs/YOUTUBE-DISCOVERY.md`. The one-hour YouTube pause is Agent Reach's own fixed
rule, not something YouTube asked for. Pauses are shared by all runs through `~/.rengine/cooldowns.db`.

### PubMed abstracts (E1)
`experimental/rengine/pubmed.py`, tests in `tests/test_pubmed.py`. Official NCBI efetch, batches of
up to 200 PMIDs, shared cooldown key `ncbi`, cache in `~/.rengine/articles.db`, documents marked
`partial` / `doar_rezumat` / `pubmed-efetch` and labelled as abstract-only in LLM exports and reports.

Measured with `experiments/e1_pipeline.py` (same three stored runs, only the PubMed documents differ,
no LLM, 3 API requests, 3.2 s):

| | Before (cookie page, search snippet) | With abstracts |
|---|---|---|
| PubMed sources with 80+ words, of 77 | 33 | 76 |
| Median words per source | 69 | 239 |
| Words in total | 6,840 | 20,368 |
| Sources retained | 627 | 622 |
| Distinct useful sources retained | 515 | 514 |
| Weighted precision, all retained | 72.1% | 71.9% |
| Weighted precision, first 60 | 84.2% | 84.7% |
| Weighted precision, first 150 | 76.8% | 76.3% |
| Coverage cells filled, of 147 | 84 | 84 |

The five fewer sources were removed as duplicates once their abstracts could be compared with other
copies. Net: much more readable text, no better ranking. Relevance labels are the assistant's own,
not independent. The baseline fetch time was not measured again.

Open points: `ncbi_email` is empty (NCBI asks for a registered contact; only the owner can decide).
NCBI's guideline page showed a CAPTCHA, so the usage rules were taken from web search summaries of it.

## Results from parallel threads (merged into main 2026-12-12)

Rules held in all three: `validated/` untouched, no LLM calls, labels still the earlier model-made
ones (not independent). Branch names in brackets.

### PR 2, E4 extractors on WCXB (`exp/e4-extraction`): no-go
Held-out 511 pages, F1: ours 0.865, trafilatura recall mode 0.871, Resiliparse 0.802 (-7.3%),
readability-lxml 0.768, max(ours, Resiliparse) 0.865. Resiliparse loses 10.6 points on articles
(95% CI -14.0 to -7.5), doubles forbidden text (8.2% to 13.7%), is about 15x faster, and recovers 0 to 1
of the engine's 141 failed pages. No alternative meets the preset +3 F1 on forum and documentation.
Not covered: full-engine comparison, rs-trafilatura. Details: `experimental/docs/E4-EXTRACTION-RESULTS.md`.

### PR 1, E7 and E8 on committed data (`exp/e7-e8`)
- E7 not decidable: stored runs have only 29 to 36 live queries in 2 iterations, so the engine rule and
  SnowBallSLR yield and recall rules never fire. The asymptote rule fires on 2 of 3 runs but loses more than
  5% in about half of 1,000 query reorderings. Needs a 500+ query run (see PR 3).
- E8: WideSearch-style metrics on the 835-source pooled corpus (retention, not discovery recall): baseline F1
  0.57, PubMed fix 0.60, heuristic threshold 0.71, keep-all 0.94 (strict precision 0.66 to 0.50). Baseline recall
  4% on Reddit, 10% on YouTube. The independent gold list is the frozen reference set on main
  (`research/benchmarks/e8/`); the harness for the discovery benchmark is in the PR. Details:
  `experimental/docs/E7-E8-RESULTS.md`.

### PR 3, PC experiments (`exp/local-e2-e3`)
- **PubMed abstracts on vs off, full offline pipeline:** 80+ word PubMed sources 34 to 76 of 77; retained
  627 to 622; distinct useful 515 to 514; coverage 84 to 84; precision first 60 83.9% to 84.2%. The five
  sources that left are PubMed records of works whose full text was already retained, so no work was lost.
  Answers the "five missing sources" question. Net: more readable text, no better ranking.
- **E2 splitting:** sentence-aligned +8.4 points of top-reranked sentences kept (CI +4.0 to +13.1), semchunk +10.9
  (+6.2 to +15.6); semchunk vs our own sentence splitter +2.5 (CI -1.6 to +6.2), not distinguishable. Ranking and
  coverage unchanged. Provisional: adopt sentence alignment (no new dependency); confirm with an LLM review
  comparison before touching `validated/`.
- **E3 mDeBERTa:** rejected as a claim gate in this form (flags 71% of stored claims, limit 10%). Free number and
  negation checks flag 9.5% and catch altered numbers and negations (by construction) but 46.7% of wrong quotes.
- **Bug found, not fixed:** academic-source HTTP 429 reported as `http_429` without kind or `Retry-After`;
  `ratelimit.classify("http_429")` returns "temporary", so no cooldown starts and the engine retries until five
  failures.
- **E7 long run (600 queries) still running at 360, results will be added to that branch.**
Details: `experimental/docs/LOCAL-RESULTS.md`.

## Owner decisions, 2026-12-12 14:38

| Item | Decision |
|---|---|
| E1 PubMed abstracts | Accepted for the next experimental build. Replays reconciled in `experimental/docs/PUBMED-REPLAY-RECONCILIATION.md`. |
| E2 splitting | Own sentence-aligned splitter preferred over semchunk (no new dependency). Promotion to validated only after downstream evidence retention and an LLM review comparison confirm the benefit. |
| E3 claim checking | mDeBERTa rejected as a hard gate. Keep the deterministic number, negation and quotation checks as diagnostic signals only. |
| E4 extraction | Resiliparse and readability-lxml rejected as replacements; max-extractor combination not integrated. `favor_recall=True` stays an experimental option pending full-engine evaluation. |
| E7 | Complete the running 600-query experiment without changing its configuration. |
| E8 | Continue with the frozen independent reference set and discovery benchmark. Discovery recall and retention recall are reported separately and never combined. |
| 429 bug | Fix on a separate experimental branch (own thread): respect Retry-After, shared provider cooldowns and network restrictions, add regression tests. |
| Rejected components | No further effort to rescue them without a concrete new hypothesis. |
| `validated/` | Unchanged. |

## Owner decisions, 2026-12-12 14:44 (after reviewing PR 5)

| Item | Decision |
|---|---|
| Hybrid Phase 0 | Approved: schema, directive validator, situation report, scripted director, random director, replay, regression tests. Programmatic mode must reproduce the existing baseline under identical inputs. Owned by the hybrid thread. |
| Pilot budget | Hard cap of 1 million total LLM tokens across the pilot, including director, screening, review and synthesis. Start with 100 to 200 query runs. Single director at checkpoint intervals of 25 and 50 queries against programmatic, scripted and random controls. Measure CLI overhead, cached tokens, reasoning tokens where observable, wall-clock time and subscription quota use. The estimated 25 to 30 million token S2 benchmark is NOT authorised; narrow configurations from pilot results. The pilot configuration and budget are presented before any LLM execution starts. |
| Local Deep Research | CLI shim deferred until the pilot shows agentic orchestration has measurable benefit. Published results are context only, never directly comparable. |
| Report mode | In scope as a separate operating mode (report generation, end-to-end question answering). Discovery-only research stays available without mandatory report generation. Comprehensive source discovery and evidence collection remain the primary priority. |
| Adoption thresholds (PR 5 section 5.5, modified) | Baseline for adoption is A1 (experimental keep-all); A0 (validated) stays as the historical baseline. Hybrid becomes the default only if Recall@100 improves by at least 5 percentage points with a confidence interval that excludes zero, useful retained does not fall by more than a tolerance that must be defined explicitly (the proposed 2% is to be defined: as an absolute 2 points of distinct useful sources retained against A1, paired per task), budgets are comparable in queries, reviews and tokens, and wall-clock stays under 2 times A1. Also report unrestricted discovery recall and the absolute number of distinct useful sources. Any default that materially sacrifices comprehensive useful-source discovery to improve top-K ranking is rejected. Better but costlier configurations may ship as optional high-effort modes. Report quality-versus-budget curves, not one aggregate. |
| Remaining experiments, priority order | E7, uncontaminated E8, academic API cooldown fix, E2 downstream validation, `favor_recall` comparison. |
| Token estimates | Exact estimates required for E2, E6 and E9 before their LLM runs: see `experimental/docs/TOKEN-ESTIMATES.md`. |
| Gold tasks | Music Production gold tasks with independent reference sets and strict answer isolation; gold is never exposed to a research agent: see `research/benchmarks/e8-v2/PREREGISTRATION.md`. |
| Upstream access layers | Do not execute any that conflict with the network and platform restrictions above. |

## Plans and protocols prepared for the decisions above (nothing run)

| Document | What it is |
|---|---|
| `experimental/docs/TOKEN-ESTIMATES.md`, `experiments/token_estimate.py` | Calibration from 29 measured Codex calls, then E2 (stage 1, 60 documents and 2 arms: 193k gross tokens; extension to 150 documents, 466k, only if the CI straddles the decision threshold), E6 (80 Reddit sources: 224k) and E9 (unmeasurable offline; `light` probe capped at 600k tokens or 60 minutes; `full` 6.5M to 33M). The hybrid thread's 120k and 215k figures match these like for like (payload only, 60 and 80 sources); the gaps were scope and per-call overhead. |
| `experimental/docs/E2-DOWNSTREAM-PLAN.md` | Review comparison, current vs sentence-aligned excerpts, with the primary endpoint and decision rule fixed in advance. |
| `experimental/docs/FAVOR-RECALL-PROTOCOL.md` | Full-engine test for the PC thread, to run after E8. No tokens. |
| `research/benchmarks/e8-v2/` | Prompts for seven more Music Production tasks and a hash commitment to the evaluator-only gold list (70 resources, 3 community probes). The gold itself is not in the repository. |

## Remaining experiments: what each needs

Legend: owner = needs the owner's approval or action, LLM = model quota, labels = independent labels,
download = new downloads. "none" means it can run on the PC with no further approval.

| Experiment | Owner | LLM | Labels | Download | Notes |
|---|---|---|---|---|---|
| E7 600-query run (PC, running) | none | none | New sources need labels to score the stopping rules (model labels, blind sample as check) | none | Configuration frozen; do not change. |
| E8 discovery benchmark, 6 runs | Ratify the frozen reference set (owner approved running it 2026-12-12) | none (`deep` calls no model) | Independent labels on the pooled sample of unmatched retained sources, for precision | none | Runs after E7 so they do not share provider quotas. OpenAlex keyless limit means one topic pair per UTC day unless the owner gets a free key. |
| E0 independent labels | Label `review/blind-review.html` (65 items), send `blind-labels.csv` | none | The owner's labels | none | Prerequisite for adopting anything that rests on model labels. |
| E2 confirmation | Approve the quota | One review comparison, same sources with current vs sentence-aligned excerpts | Marked supporting passages, or labels on the review output | none | Needed before any change reaches `validated/`. |
| E4 `favor_recall` full-engine test | none | none | Reuse existing labels (model-made) | none | Needs fresh page fetches on the PC, since stored runs keep text, not HTML. |
| E3 follow-up | Decide whether to pay for claims written without framing and in English | New claim generation | Hand-labelled 150 claim-quote pairs (not yet made) | none | Only with a new hypothesis; mDeBERTa as a gate stays rejected. |
| E5 Marginalia | Request a free API key by email (contact@marginalia-search.com); results are CC BY-NC-SA 4.0, code AGPL-3.0 | none | Labels on new URLs | none | Deferred until the key exists. |
| E6 codebook community coding | Approve the quota | About 31k input and 9k output tokens per 40 sources, two passes | Owner or blind check | none | Held. |
| E9 Hyperresearch head to head | Approve quota and the install | Several times our 150-240k input tokens per run (unmeasured) | Independent labels | crawl4ai plus a headless browser (size not measured) | Held until E0 and E3 are settled, so both systems are judged with the same checks. |
| Hybrid agentic architecture and full-engine comparisons | Design review before any build | Depends on design | Independent labels | none yet | Separate thread. |
| 429 cooldown fix | none | none | none | none | Separate thread; regression tests only. |
| 8 fresh benchmark tasks | Confirm the frozen list | Needed when run | Independent labels | none | Fresh-topic runs and expensive evaluations were on hold. |
| NCBI `ncbi_email` | Decide whether to register a contact address (NCBI asks for one) | none | none | none | Left empty; never send the owner's email without approval. |
| Local Deep Research, rs-trafilatura | none | none | none | LDR needs a GPU; rs-trafilatura has no Windows wheel and needs Rust | Not runnable on this PC. |

Downloads the owner approved: about 100 MB for extraction and text-splitting tests, and the 322 MB
claim model, after licence checks. No other model or dataset was approved.

## Setting up

The scripts expect two sibling folders with the original names:

1. Copy `validated/` to `<root>\research-pipeline` and `experimental/` to `<root>\research-pipeline-keepall`.
2. Unpack `data/bench__*.db.gz` into `research-pipeline\bench\` and `data/ranking__*.db.gz` into
   `research-pipeline\experiments\2026-12-12-ranking\work\` (drop the prefix).
3. Python 3.13. In `research-pipeline`: `python -m venv .venv`, then install
   `requirements-lock.txt` (in `experimental/docs/`). Both versions use this environment.
4. Tests, from either folder: `..\research-pipeline\.venv\Scripts\python.exe -m unittest discover -s tests`
   with `PYTHONIOENCODING=utf-8`.
5. Embedding models download into `.models/` on first use. The reranker models (about 1.2 GB:
   `BAAI/bge-reranker-base`, `Xenova/ms-marco-MiniLM-L-12-v2`) sit in `<root>\rerank-models`.
6. Check the validated code against `experimental/docs/validated-source.sha256`
   (`sha256sum -c`, run inside `research-pipeline`).

### Search engine (SearXNG)
Clone `https://github.com/searxng/searxng.git` at `810901eb5506e1f62c0c57bf44c846e9361a78d0` into
`<root>\searxng-src` (Windows refuses four `*:socket` template files; they are not needed), apply
`searxng-setup/valkeydb-windows.patch`, install its requirements in `searxng-src\.venv`, copy the two
setup files there, set your own `secret_key`, and build `system-ca.pem` from the Windows certificate
store (it must include the local filter's root; it is not in the repository). Run `./start-local.sh`;
it listens on http://127.0.0.1:8888. It was stopped on 2026-12-12.

### Experiment environment (E2 to E4)
A second virtual environment at `experimental/experiments/oss/env`, with a `.pth` file pointing at the
engine environment's `site-packages`, plus: semchunk 4.1.1 (MIT), Resiliparse 2.1.0 and FastWARC 2.1.0
(Apache-2.0), readability-lxml 0.9 (Apache-2.0), chardet 5.2.0, cssselect 1.3.0, brotli 1.2.1,
dill 0.4.1, lxml_html_clean 0.4.7.

- WCXB `Murrough-Foley/web-content-extraction-benchmark` at `c039d5ee9f5a` (CC-BY-4.0), `dev/` and
  `test/` into `experiments/oss/wcxb/data/`. 1,497 development and 511 held-out pages.
- `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` at `8adb042d524ecd5c26d3e3ba0e3fbcf7e2d0864c` (MIT):
  `onnx/model_quantized.onnx` (sha256 `27c39e884c14b03cf46cfc5485971b6db70ff330220d93dfe729c63fde43af0e`),
  `tokenizer.json`, `config.json`, into `experiments/oss/models/mdeberta-xnli/`.

### Network on this PC
Git does not pick up the proxy by itself: `git -c http.proxy=http://127.0.0.1:5180 push`
(Windows certificate store, verification on).
