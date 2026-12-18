# Evidence-pack sanity check (no model calls, task 35bc9c48 is burned for tuning)

Corpus: `C:/research-pipeline/r0-full/draco-35bc-v3/corpus` (188 files, 1,334,544 est. tokens, 4,685 passages).
Tests: `python -m unittest tests.test_packs` from `experimental/`: 5 passed.

Deviations from the brief
- Scoping briefs are not stored anywhere (collection.json keeps only counts). Queries are the task text plus 8 clauses
  taken from the task text alone (`queries.json`, 9 packs, not about 6). The grading rubric was not used for queries.
- Gold items come from the rubric-linked patterns in `_work/r0_diag.py`, matched by regex in the corpus
  (`make_inputs.py`). Per criterion, up to 3 docs with most matches; each (criterion, doc) is one gold item, so item recall
  is strict (a specific doc must be hit) and criterion recall is lenient (any of 3).
- The 5 "in corpus, never read" / 4 "read, dropped" split was not re-derived. 7 criteria met by Claude-only and lost by full
  REngine, 2 more met only by the corpus arm (collider, post-treatment examples); the full arm is named `hybrid` in the grade files.
  Post-treatment concrete examples has no matching text in the corpus (0 docs), so it is not in gold.

| pack tokens each | sum of packs | passages (union) | docs covered (union) | item recall | criteria hit (any of 3 docs) |
|---|---|---|---|---|---|
| 8,000 | 71,346 | 254 | 87/188 | 5/21 (24%) | 4/7 |
| 16,000 | 142,146 | 496 | 112/188 | 10/21 (48%) | 6/7 |
| 25,000 | 222,237 | 771 | 127/188 | 13/21 (62%) | 6/7 |

Build time: about 1 s per size for all 9 packs. Per-pack docs: 13 to 23 at 8k, 24 to 39 at 16k, 34 to 52 at 25k.

At 25k, items missed: front-door/do-calculus (all 3 docs, never hit at any size), likelihood-ratio docs 079 and 101,
Fairfield-Charman doc 011, collider docs 107 and 130. Criteria with at least one doc hit at 25k: post-treatment definition,
QCA asymmetry, democratic breakdown, Fairfield-Charman, likelihood ratios, collider. Only front-door/do-calculus has no hit.
Per-item results: recall-8000/16000/25000.json.

Limits: one task, regex gold chosen by me and not validated by a judge, pack text containing a phrase does not mean a
reader would use it, and the task is burned so nothing here is a tuning signal.
