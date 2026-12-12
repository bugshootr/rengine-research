# Handoff: rengine research engine (2026-12-12)

Work was stopped on 2026-12-12 and the project passed on. This note is the starting point.
The full conversation is in `conversation/`.

## What is what

| In the repository | On the original PC | State |
|---|---|---|
| `validated/` | `C:\research-pipeline\research-pipeline` | Validated engine. Code unchanged by the experiments; only documents were added. |
| `experimental/` | `C:\research-pipeline\research-pipeline-keepall` | Keep-all, YouTube discovery fixes, shared cooldowns, PubMed abstracts, benchmarks. **Not validated.** 93 tests passed. |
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

## Results from parallel threads (PRs open, not yet merged into main)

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

## Not done

| Item | State |
|---|---|
| E7 decision | Waiting for the 600-query run on the PC (PR 3). |
| E2 confirmation | Needs marked supporting passages or one LLM review comparison. |
| E3 retry | Only with claims written without framing and in English, which costs LLM quota. |
| E4 follow-ups | Full-engine comparison, rs-trafilatura (no Windows wheel), independent labels. |
| E5 Marginalia | Needs a free key requested by email from contact@marginalia-search.com. |
| E6, E9 (Hyperresearch head to head) | Need model quota that has not been approved. |
| E0 independent labels | Waiting for the owner's `blind-labels.csv` (page in `review/`). |
| 8 fresh benchmark tasks | Frozen list awaiting the owner's confirmation. |
| 429 cooldown bug | Described above, unfixed. |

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
