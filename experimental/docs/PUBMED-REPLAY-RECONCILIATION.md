# PubMed abstracts on/off: why the two replays differ (2026-12-12)

Two offline replays of the same three stored runs exist. The first is `experiments/e1_pipeline.py`
(HANDOFF "PubMed abstracts (E1)"), the second is `experiments/local/e1_full_replay.py`
(`LOCAL-RESULTS.md`, PR 3). Their "off" and "on" arms use the same 77 PubMed pages and the same labels,
yet a few numbers differ. This note says why, from re-computation on the committed databases
(`data/bench__v4_*.db.gz`: 57 + 20 stored pages with "Cookies must be enabled" = the 77).

| Number (off arm unless stated) | e1_pipeline | e1_full_replay | Cause | Status |
|---|---|---|---|---|
| PubMed sources with 80+ words, of 77 | 33 | 34 | Word counting rule (below) | Reproduced exactly |
| PubMed words in total | 6,840 | 6,894 | Same | Reproduced exactly |
| Precision first 60, off / on | 84.2% / 84.7% | 83.9% / 84.2% | Reranker scores of PubMed sources recomputed from each arm's text (old replay kept scores computed on the cookie page or snippet) | Explained by the PC thread; not re-run here (no reranker model offline in this container) |
| Precision first 150, off / on | 76.8% / 76.3% | 76.7% / 76.4% | Same | Same |
| Sources retained 627 to 622, distinct useful 515 to 514, coverage 84 to 84, weighted precision all 72.1% to 71.9% | | identical | none | Agree |

## Word counting rule (reproduced)

For a PubMed page that the extractor could not read, the "off" document is the best search snippet.

- `e1_pipeline.py` measures it as `MAX(length(snippet) - length(replace(snippet, ' ', '')) + 1)`
  over the source's raw results, i.e. spaces plus one. On the stored databases: **6,840 words, 33 of 77 at 80 or more**.
- `e1_full_replay.py` measures `len(text.split())` of the stored snippet document. On the same databases: **6,894 words, 34 of 77**.

Spaces-plus-one counts empty tokens when a snippet has doubled spaces or edge spaces, so it differs
from `split()` by 54 words in total and moves one source across the 80-word line. Picking the first
snippet instead of the longest gives 6,787 and 33, so the snippet choice matters too: the longest
snippet is used in both scripts. The "on" arm (76 of 77, 20,368 words) does not depend on this.

The earlier page text itself is not the "off" text: the 77 stored pages hold 1,078 words in total and none reaches 80.

## What is still unexplained

- 3 of 77 recomputed "off" reranker scores differ from the stored ones by up to 8.2 and the PC thread
  did not find why. They cannot account for the 0.3 point movements by themselves; a re-run of
  `e1_full_replay.py` on the PC with scores logged per source would settle it.
- The earlier replay's first-60 and first-150 figures (84.2/84.7, 76.8/76.3) should be treated as
  superseded by the recomputed ones, since only the latter score each arm on its own text.

## Conclusion

The differences are measurement conventions and stale reranker scores, not changes in the engine.
Neither replay shows a ranking gain from abstracts (all differences within 0.5 points); the clear
gain is readable text (34 to 76 of 77 sources with 80+ words, 6,894 to 20,368 words).
