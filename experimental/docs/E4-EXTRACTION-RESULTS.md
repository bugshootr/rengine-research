# E4: Resiliparse vs the current extractor on WCXB (2026-12-12)

Question: does Resiliparse, or a combination with it, extract page text better than the extractor the
engine uses today (trafilatura 2.4.0 as called in `rengine/extract.py: extract_html`)?

Verdict: **No-go for replacing the current extractor and no-go for the max(ours, Resiliparse)
combination.** Resiliparse is 12 to 15 times faster and uses less memory, but loses 5 to 11 F1 points on
articles and doubles the share of forbidden (boilerplate) text. It does not recover the engine's failed
pages. The only measurable gains from any alternative are below 1 F1 point overall.

## Setup

| | |
|---|---|
| Data | WCXB `c039d5ee9f5a` (CC-BY-4.0), 1,497 dev and 511 held-out test pages, same files for every extractor |
| Metric | WCXB `evaluate.py`: word-level F1 (`\w+`, lowercase, multiset overlap), required-snippet share (`with`), forbidden-snippet share (`without`, lower is better). Functions copied unchanged into `e4_wcxb.py` |
| Extractors | **ours** = `rengine.extract.extract_html` imported read-only from `validated/` (comments on for article and forum). trafilatura 2.4.0 variants: `favor_recall`, `favor_precision`, always-comments, `no_fallback`. Resiliparse 2.1.0 `extract_plain_text(main_content=True)`. readability-lxml 0.9. |
| Input | The decoded HTML string (UTF-8, errors replaced) is the same for every extractor |
| Budget | One process, one thread, one extractor at a time, one page at a time. Linux x86_64 VM, 4 vCPU Xeon 2.1 GHz, Python 3.13 |
| Rule fixed before the first run | GO only if dev F1 beats ours by at least +3 points on forum **and** on documentation, **and** article F1 does not fall by more than 0.5 point. The test split confirms and is not used to choose |
| Statistics | Paired bootstrap, 10,000 resamples, 95% interval, on per-page F1 differences |

Reproduce: `experimental/experiments/e4_wcxb.py run <extractor> <split>`, then `score <split>`.
Raw scores: `experimental/experiments/e4_results/` (`dev.md`, `test.md`, JSON, `routing.txt`,
`failed_pages.md`). Predictions are not committed (they contain page text).

## Results, held-out test (511 pages)

F1 by page type (absolute) and relative change against ours in brackets.

| Variant | All | Article (257) | Service (59) | Forum (51) | Docs (42) | Listing (40) | Collection (34) | Product (28) |
|---|---|---|---|---|---|---|---|---|
| ours | 0.865 | 0.941 | 0.812 | 0.800 | 0.937 | 0.755 | 0.637 | 0.724 |
| trafilatura recall mode | 0.871 (+0.6%) | 0.944 | 0.818 | 0.821 | 0.937 | 0.763 | 0.634 | 0.739 |
| Resiliparse | 0.802 (-7.3%) | 0.835 (-11.3%) | 0.844 (+3.9%) | 0.791 (-1.1%) | 0.908 (-3.1%) | 0.654 (-13.4%) | 0.589 (-7.5%) | 0.746 (+3.0%) |
| readability-lxml | 0.768 (-11.2%) | 0.928 | 0.629 | 0.617 | 0.871 | 0.440 | 0.496 | 0.519 |
| trafilatura precision mode | 0.801 (-7.4%) | 0.924 | 0.732 | 0.609 | 0.919 | 0.577 | 0.498 | 0.679 |
| trafilatura without fallback | 0.825 (-4.6%) | 0.920 | 0.755 | 0.619 | 0.937 | 0.719 | 0.641 | 0.685 |
| longest(ours, Resiliparse) | 0.865 (0.0%) | 0.924 | 0.841 | 0.789 | 0.942 | 0.804 | 0.666 | 0.733 |
| ours, Resiliparse if ours < 120 words | 0.868 (+0.3%) | 0.941 | 0.815 | 0.801 | 0.937 | 0.787 | 0.640 | 0.724 |
| longest(ours, trafilatura recall) | 0.871 (+0.7%) | 0.943 | 0.822 | 0.821 | 0.937 | 0.762 | 0.634 | 0.753 |

Paired F1 difference to ours in points, with 95% interval (test):

| Variant | All | Article | Forum | Docs |
|---|---|---|---|---|
| Resiliparse | -6.3 [-8.7, -4.0] | -10.6 [-14.0, -7.5] | -0.8 [-5.5, +4.3] | -2.9 [-6.5, -0.0] |
| trafilatura recall mode | +0.5 [-0.0, +1.2] | +0.3 [-0.0, +0.6] | +2.2 [-1.4, +6.4] | -0.0 [-0.0, +0.0] |
| longest(ours, Resiliparse) | +0.0 [-0.9, +1.0] | -1.7 [-2.5, -1.0] | -1.0 [-5.5, +3.9] | +0.5 [-0.1, +1.2] |
| ours, Resiliparse fallback | +0.3 [-0.1, +0.8] | +0.0 [+0.0, +0.0] | +0.1 [-1.1, +1.5] | +0.0 [+0.0, +0.0] |

Snippet shares on test, ours / Resiliparse / longest(ours, Resiliparse): required text kept
81.6% / 77.4% / 86.1%; forbidden text present 8.2% / 13.7% / 14.1% (lower is better).

## Results, dev (1,497 pages), the split the decision rule uses

| Variant | All | Article (793) | Service (165) | Product (119) | Collection (117) | Forum (113) | Listing (99) | Docs (91) |
|---|---|---|---|---|---|---|---|---|
| ours | 0.823 | 0.934 | 0.769 | 0.635 | 0.577 | 0.710 | 0.584 | 0.919 |
| trafilatura recall mode | 0.826 (+0.4%) | 0.937 | 0.771 | 0.645 | 0.573 | 0.715 | 0.593 | 0.919 |
| Resiliparse | 0.787 (-4.4%) | 0.882 (-5.6%) | 0.793 (+3.1%) | 0.597 (-6.0%) | 0.546 (-5.4%) | 0.719 (+1.3%) | 0.506 (-13.4%) | 0.894 (-2.7%) |
| readability-lxml | 0.703 (-14.6%) | 0.892 | 0.554 | 0.443 | 0.386 | 0.456 | 0.313 | 0.811 |
| longest(ours, Resiliparse) | 0.827 (+0.5%) | 0.925 | 0.817 | 0.595 | 0.615 | 0.741 | 0.598 | 0.926 |
| ours, Resiliparse fallback | 0.826 (+0.4%) | 0.937 | 0.771 | 0.625 | 0.595 | 0.722 | 0.586 | 0.919 |

Decision rule on dev (forum and documentation need +3.0 points, article must not fall below -0.5):

| Candidate | Forum | Docs | Article | Result |
|---|---|---|---|---|
| Resiliparse | +0.9 | -2.5 | -5.3 | fails |
| longest(ours, Resiliparse) | +3.1 [-0.1, +6.5] | +0.7 | -1.0 | fails (docs, article) |
| trafilatura recall mode | +0.5 | +0.1 | +0.2 | fails (forum, docs) |
| ours, Resiliparse fallback | +1.2 | +0.0 | +0.2 | fails (forum, docs) |
| readability-lxml | -25.5 | -10.8 | -4.2 | fails |

Where Resiliparse does help (dev, significant intervals): longest(ours, Resiliparse) gains +4.8 on service
pages [+2.8, +6.9] and +3.9 on collections [+1.1, +6.9]. It loses -4.0 on products [-6.7, -1.4] and -1.0 on
articles [-1.5, -0.4]. On test the direction is the same for service (+2.8), collection (+3.0) and
listing (+4.9) but the intervals include zero.

## Resources (one thread, same machine)

| Extractor | Test, 511 pages: seconds | Median ms per page | p95 ms | Peak RSS MB (import-only baseline) |
|---|---|---|---|---|
| ours (trafilatura default) | 28.0 | 36.5 | 138.9 | 118 (48) |
| trafilatura recall mode | 24.3 | 31.9 | 116.5 | 118 (48) |
| readability-lxml | 17.2 | 26.4 | 80.4 | 57 (39) |
| Resiliparse | 1.8 | 2.3 | 7.6 | 46 (30) |

Resiliparse is about 15 times faster per page (median) and needs about 16 MB above its import baseline
against about 70 MB for trafilatura. Wall times are single runs. Dev runs partly overlapped with other
jobs on the same VM, so dev timings are noisier than test timings. The engine's real cost is network
fetching, not extraction, so the speed difference only matters for large offline re-extraction.

## The engine's failed pages

`experiments/e4_failed_pages.py` on the 141 stored HTML documents in `data/bench__v4_*.db.gz` that the
engine marked "no text" or "short text" (the same count as in the evaluation document):

| Extractor | Pages reaching 120 words | Usable (not a block page) |
|---|---|---|
| ours / trafilatura recall mode | 0 | 0 |
| readability-lxml | 0 | 0 |
| Resiliparse (main content) | 1 | 1 |
| Resiliparse (whole page, no main-content filter) | 5 | 5 |

The five whole-page recoveries are navigation menus and site chrome (journal menus, GitHub header, an
ACHR News page, a standards catalogue), not article text. Net recoverable pages: 0 to 1 of 141. This
confirms the earlier finding that failed pages are mostly app shells and cookie walls that no static
extractor reads. Note: the stored blobs are zlib-compressed; reading them as raw bytes makes Resiliparse
emit binary noise as "words", which would look like a 56-page recovery.

## Verification of the earlier run on the other thread

All F1 values on dev and test match `e4_scores_linux.txt` to three decimals for every variant that appears
in both. The required/forbidden snippet shares differ: the older script skips pages whose snippet list is
empty, WCXB's own evaluator counts an empty list as 1.0. With the official rule, forbidden text on test is
8.2% for ours and 14.1% for max(ours, Resiliparse), not 7.3% and 13.3%. The ranking is unchanged.

## Exploratory: choosing by page type

If the page type were known, using max(ours, Resiliparse) only for service, listing, forum and collection
pages (chosen on dev) gives 0.835 on dev (in-sample) and 0.873 on test against 0.865, which is +0.8 point
overall (`e4_results/routing.txt`). On test it still loses on forum (-1.1). The engine has no WCXB page
type and no classifier for it, so this is an upper bound and below the +3 threshold. It would add a
dependency and a classifier for under 1 point.

## Limits

- WCXB ground truth was drafted by an LLM and then reviewed; its author also wrote the top-scoring
  extractor (rs-trafilatura), which was not run here (no Rust toolchain was set up).
- The comment flag follows the WCXB page type (comments on for article and forum). The engine uses its own
  source_type, so the engine's behaviour on its own source mix can differ slightly.
- WCXB pages are not the engine's fetched pages. The 141-page test is the only measurement on engine data
  and has no ground truth, only the 120-word and block-page checks.
- Resiliparse received a decoded string. Given raw bytes it can detect encodings itself, which was not
  tested.
- Timing is from a Linux VM, not the Ryzen 7 Windows PC. Ratios should carry over, absolute values will not.
- The F1 metric rewards word overlap only. It does not measure order, tables or code block fidelity.

## Decision and what remains open

- Keep trafilatura as the extractor. Do not add Resiliparse as a replacement or as a parallel extractor.
- Optional and cheap, not required by the rule: `favor_recall=True` costs no runtime (it was slightly
  faster here), adds +0.3 F1 on dev [-0.1, +0.7] and +0.5 on test [-0.0, +1.2], and raises forbidden text
  by 0.4 to 0.8 points. The gain is within noise on each split alone. Adopting it is the owner's call and
  should wait for the full-engine comparison.
- Not done: full-engine comparison (E4 only covers the extraction component), and the same test on pages
  with independent human labels.
