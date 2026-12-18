# Packs: front-door miss diagnosis and optional dense rank (no model calls; task 35bc9c48 is burned, nothing here is tuning)

## 1. Why front-door/do-calculus is missing (`diagnosis.txt`, `diagnose_frontdoor.py`)
Gold docs 126 (Pearl hierarchy paper), 127 (causal graphical model chapter), 128 (Pearl, Causality): 49 passages
mention front-door or do-calculus (16, 16, 17).
- Vocabulary mismatch is the main cause. No query contains front-door, do-calculus, back-door, adjustment or
  identifiability. The passages share only generic words with queries (causal, pearl, identification, confounder).
  Best BM25 rank of the best passage per doc: 89 / 51 / 208, all under the `confounders` query; under the other 8
  queries 800 to 3,500 or no shared term. Across all 49 passages the best rank in any query is: 1 in the top 71, 2 in the
  top 90, 7 in the top 199, median about 600.
- Budget is the second cause. The `confounders` pack stops at fused rank 71 (8k), 90 (16k), 199 (25k), so only 0, 1 and 3
  of the 49 passages are taken (3 at 25k).
- Per-document cap hits 1 passage at 16k and 5 at 25k. Dedupe hits none. Packs-excluding-earlier-packs hit none.
- Gold strictness: the 3 passages taken at 25k (pids 3937, 3984, 3989) do not contain the literal gold phrases
  ("do-calculus", "do calculus"), so item recall counts them as misses although they are front-door/do-calculus text
  from the right documents. The front-door criterion is therefore partly a gold-phrase artefact, partly real.

## 2. Dense rank (`rengine/bench/packs.py`, flag `--dense`, default off)
Per query, a cosine ranking of passages (top 300) is fused with the BM25 ranking by RRF at equal weight. Embedder:
`rengine.embed.get_embedder("model2vec")`, model minishlab/potion-multilingual-128M already in `experimental/.models`,
run with HF_HUB_OFFLINE=1 (no download; fails loudly rather than falling back to the lexical hash). Fixed before
measuring; no tuning. Needs the venv Python (`C:\\research-pipeline\\research-pipeline\\.venv`), system Python has no model2vec.
Tests: 7 pass (2 new: fake embedder finds a passage that shares no word with the query and BM25 alone does not; CLI default is off).

## 3. Results on the same gold (`comparison.json`, recall-*.json)
| per pack | mode | criteria hit | strict items | docs covered | build time |
|---|---|---|---|---|---|
| 8k | BM25 | 4/7 | 5/21 | 87 | 0.9 s |
| 8k | +dense | 5/7 | 7/21 | 78 | 8.0 s |
| 16k | BM25 | 6/7 | 10/21 | 112 | 1.0 s |
| 16k | +dense | 6/7 | 9/21 | 112 | 7.8 s |
| 25k | BM25 | 6/7 | 13/21 | 127 | 1.1 s |
| 25k | +dense | 6/7 | 12/21 | 131 | 8.1 s |
The dense run time is mostly one-off embedding of 4,685 passages (about 7 s).

Reading: +1 criterion and +2 items at 8k (QCA asymmetry, democratic breakdown), no gain at 16k and 25k, one item
worse at each (QCA asymmetry docs). Front-door/do-calculus stays at 0 hits at every size. The differences are one or two
items on one task and a hand-built gold set, so they are within noise; there is no evidence that dense helps here.
Why it does not fix front-door (`dense-frontdoor-ranks.txt`): the dense rank also does not put these passages
near the top. Under `confounders` only 1 of 49 is in the dense top 100 (best 94); under 5 of the 9 queries none is in the top 300.
The queries do not mention the concept, so a similarity ranker has no more to go on than BM25 does.

## 4. Implication
The miss is a query gap, not a ranker gap: the packs only retrieve what the queries ask for. What would help is queries
that name sub-concepts (for example one per rubric-free implicit requirement from the scoping step, now saved in
collection.json by PR 35), or a larger pack for the confounders brief. That is untested here and would need a different task
because this one is burned.
