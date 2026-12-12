# Experiments run on the owner's PC (2026-12-12)

Ryzen 7 7700, 15 GB RAM, no GPU, Windows 11, Python 3.13. Scripts and raw results are in
`experiments/local/`. Nothing in `validated/` or `HANDOFF.md` changed. No LLM or Codex calls.

All three tests reuse the three stored runs (standing desks, heat pumps, creatine). Relevance labels
are the earlier model-made ones, not independent.

## PubMed abstracts off and on, full offline pipeline

`e1_full_replay.py`. Screening and dedup were re-run for every document in both arms, and reranker
scores of PubMed sources were recomputed from each arm's text (the earlier E1 replay kept scores
computed on the cookie page or snippet).

| Fusion order, three runs | Off | On | Change |
|---|---|---|---|
| PubMed sources with 80+ words, of 77 | 34 | 76 | +124% |
| PubMed words in total | 6,894 | 20,368 | +195% |
| Sources retained | 627 | 622 | -0.8% |
| Distinct useful retained | 515 | 514 | -1 |
| Weighted precision, all | 72.1% | 71.9% | -0.2 points |
| Weighted precision, first 60 | 83.9% | 84.2% | +0.3 points |
| Weighted precision, first 150 | 76.7% | 76.4% | -0.3 points |
| Coverage cells, of 147 | 84 | 84 | 0 |

**Why five sources left the selection:** all five are PubMed records of works whose full text was
already retained (PMC, MDPI, DOI page). With only a cookie page or snippet they could not be matched;
with an abstract they can, and every 5-word sequence of each abstract is in the retained copy. One is
a second URL form of the same PMID. The "one distinct useful" drop is a matching artifact: that
record's title is truncated, so the title key counted it as a separate work. No work was lost.

Recomputing reranker scores moved first-60 precision by 0.2 points, so the earlier conclusion (much
more readable text, no better ranking) holds. 74 of 77 recomputed "off" scores equal the stored ones;
3 differ (up to 8.2) and I have not found why. About 8 to 11 s per run and arm, 2.3 GB peak memory, abstracts read
from the local cache.

## E2: passage splitting

`e2_splitters.py`. 150 documents (50 per topic) longer than the 2,500-character excerpt. All variants
use 90 words, the same embedder and the same excerpt selection. For `current` the harness output is
identical to the engine's on every document.

No hand-marked supporting passages exist, so there are two automatic references. **G1:** the three
sentences per document that the local cross-encoder scores highest. **G2:** quotes stored from earlier
LLM reviews; that LLM only saw `current` excerpts, so G2 favours `current` by construction. The
control, which is `current` shifted by 35 words, shows how much.

| 2,500 characters | G1 kept | G1 change (95% interval) | G2 kept | Passages starting mid-sentence |
|---|---|---|---|---|
| current | 44.7% | | 99.5% | 78.5% |
| control: shifted windows | 42.0% | -2.7 (-7.8 to +2.0) | 49.5% | |
| sentence-aligned (ours) | 53.1% | +8.4 (+4.0 to +13.1) | 66.6% | 0.1% |
| semchunk 4.1.1 | 55.6% | +10.9 (+6.2 to +15.6) | 62.8% | 0.2% |
| semchunk + 20-word overlap | 48.7% | +4.0 (-0.4 to +8.7) | 57.1% | 26.9% |

- **Go rule (+5 points on G1):** met by both sentence-aware splitters. Counting a sentence as kept
  when all its words are present in any order of passages gives +7.5 and +9.5.
- **semchunk against our own sentence splitter:** +2.5 points (-1.6 to +6.2), not distinguishable.
  The plan required semchunk to beat it, so the simple one is enough and adds no dependency.
- **G2** falls for every variant, and falls most for the shifted control (-50 points). It measures
  "different passages from before", not lost support, so it is not evidence either way.
- **At 85% of the budget:** semchunk keeps +5.7 points on G1 with 12% fewer tokens, ours +2.0 with 14%.
  Neither reaches the "15% fewer tokens" branch.
- **Cost:** under 1 s of splitting for 150 documents for any variant.

**Full engine** (the splitter also replaces the reranker's and coverage passages):

| | Coverage cells of 147 | Precision first 60 / 150 | Distinct useful first 60 / 150 |
|---|---|---|---|
| current | 84 | 84.2% / 76.8% | 168 / 383 |
| sentence-aligned | 85 | 84.2% / 76.8% | 168 / 383 |
| semchunk | 81 | 83.9% / 76.8% | 169 / 385 |
| semchunk + overlap | 86 | 84.2% / 76.7% | 168 / 384 |

Ranking and coverage do not move. Any gain is in what the reviewing LLM gets to read, which this test
cannot show without LLM calls.

**Verdict:** adopt sentence alignment for review excerpts, provisionally. Confirm with marked passages
or one LLM review comparison before it goes into the validated engine.

## E3: claim checking with mDeBERTa

`e3_entailment.py`. Pairs from the 823 stored claims (Romanian) with verified quotes (English), plus
altered copies that are unsupported by construction: changed number (242), added or removed "nu"
(300), quote from another source (300). The stored pairs were **not** hand-checked, and the plan's 150
hand-labelled pairs were not made.

| Rule | Stored pairs flagged | Number | Negation | Wrong quote |
|---|---|---|---|---|
| mDeBERTa, P(entailment) < 0.5 | 71.0% | 83.1% | 92.7% | 100% |
| mDeBERTa says contradiction | 0.0% | 0.0% | 19.7% | 0.0% |
| Free check: numbers | 2.4% | 100% | 3.0% | 29.0% |
| Free check: negation words | 7.0% | 4.1% | 93.7% | 24.0% |
| Free checks combined | 9.5% | 100% | 93.7% | 46.7% |

- **mDeBERTa fails the go rule** (at most 10% false alarms). It calls 71% of stored claims neutral.
  It does handle short Romanian and English test sentences correctly; the stored claims add framing
  ("the article reports that ...") and context that the quote alone does not state.
- Giving it the title and 60 words around the quote made this worse (96.5% flagged). This variant was
  added after seeing the first result.
- At a threshold tuned to flag 10% of stored pairs it catches 34% of altered ones.
- **The free checks meet the numbers in the go rule (80% caught, 9.5% flagged), largely by
  construction:** two of the three alteration types are exactly what they test. On wrong quotes they
  catch under half. Treat them as cheap warnings, not as support checking.
- A gate on stored runs would withhold 71% of claims with the model, 9.5% with the free checks.
- **Cost:** 339 MB model, 0.8 GB peak memory, about 25 to 40 pairs per second.

**Verdict:** reject mDeBERTa as a claim gate in this form. It might work with claims written without
framing and in English; that needs new claims, which costs LLM quota.

## Found on the way

`rengine/sources/academic.py` reports HTTP 429 as `http_429` with no kind and no `Retry-After`, and
`ratelimit.classify("http_429")` returns "temporary" (no word boundary after the underscore). The
engine therefore starts no cooldown for OpenAlex, arXiv, Semantic Scholar or Crossref limits and asks
again until five failures. Read from the code and seen in this run's responses; not fixed here.

## E7: long search run

In progress. The criteria and the 600-query plan were committed before the run started
(`results/e7_frozen.json`, `results/e7_plan.json`). Results will be added here.

## Limits

One labeller (a model), three English topics, stored pages rather than fresh fetches. G1 comes from a
ranking model, not from a person. E3's unsupported examples are artificial.
