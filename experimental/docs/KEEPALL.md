# EXPERIMENTAL: keep all screened, with a review budget (2026-12-12)

A separate copy of the engine. The validated and PubMed-fixed versions are unchanged
(`validated-source.sha256` lists the originals the copy was made from). Not validated end to end.

## Behaviour
- Every source that passes the local filters and the LLM screen is retained. No score threshold,
  no domain penalty, no quota. Exact and near duplicates are still removed, as before.
- Heuristic score and local reranker set only the processing order. The LLM review does not change it.
- States: reviewed, pending_review, pending_screen, rejected, not_fetched
  (`status <id>`, `sources_state.csv`, report).
- Each round reviews only pending sources and screens only unscreened ones, in its own folder.
  A new synthesis replaces the old conclusions. A run stays PARTIAL while sources are pending.

## Use
Run from this folder with the original virtual environment:

    ..\research-pipeline\.venv\Scripts\python.exe research.py --db <file.db> llm-run <id> --via codex --review-budget 100

`--review-budget N|all` (per run, default 100), `--order fusion|heuristic|balanced` (default fusion).
`balanced` interleaves Reddit, YouTube, academic and web in proportion to their size. It only reorders.
Profile: `[select] mode = "threshold"` gives the old behaviour. Work on a copy of a database: this
version rewrites its `selection` table.

## Measurements (3 stored topics, labels by the model, not by a person)
| | Validated | PubMed fix | Keep all |
|---|---|---|---|
| Retained | 240 | 267 | 627 |
| Distinct useful (of 540) | 216 (40%) | 235 (44%) | 515 (95%) |
| Precision (partial = half) | 82% | 83% | 72% |

First 100 per topic in review order, distinct useful / useful Reddit / domains:
fusion 273 / 22 / 154, heuristic 267 / 11 / 153, balanced 266 / 60 / 124.

Coverage matrix: keeping more sources does not by itself fill more cells; creatine stayed at 30/49
after 40 more reviews.

Live review on Codex (creatine, two rounds of 20, no source repeated): 31.0k input tokens (9.1k
cached), 8.9k output, 205 s; 57 of 58 quotes verified; 5-hour window 96% -> 97% (rounded).
Projection for all 287 unreviewed sources on 3 topics: about 220k input, 65k output, 25 minutes,
plus synthesis. Screening of unscreened sources and synthesis were tested only with a fake model.

## Tests
66 pass: the 57 originals (selection tests run in `threshold` mode) and, in `test_keepall.py`, 8 component tests
plus one two-round command test (`python -m unittest discover -s tests`).
