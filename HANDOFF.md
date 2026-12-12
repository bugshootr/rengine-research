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

## Not done

| Item | State |
|---|---|
| E4 extractors on WCXB | `experiments/e4_extract.py` written, **never completed a run**. Thresholds fixed in advance: +3 F1 on forum and documentation pages, no loss on articles. Compare ours, trafilatura recall/precision/comments, Resiliparse, readability-lxml, and fallback/longest combinations (the script computes them). Also run the alternatives on our 141 failed pages. |
| E2 text splitting | Not started. Current 90-word windows vs a sentence-aligned version of ours vs semchunk. Go if +5 points of supporting passages kept at equal budget, or 15% fewer tokens with no loss. |
| E3 claim checking | Model downloaded and hash checked, no test yet. Go if it catches 60%+ of unsupported claims with 10% or fewer false alarms. Romanian is not among its training languages. |
| E5 Marginalia | Needs a free key requested by email from contact@marginalia-search.com. |
| E7 stopping rules, E8 topic recall | Not started. |
| E6, E9 (Hyperresearch head to head) | Need model quota that has not been approved. |
| E0 independent labels | Waiting for the owner's `blind-labels.csv` (page in `review/`). |
| 8 fresh benchmark tasks | Frozen list awaiting the owner's confirmation. |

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
