# `favor_recall=True` full-engine comparison: protocol for the PC thread (2026-12-12)

Run after E8, so the two do not share provider quotas. No LLM, no new dependency, no change to `validated/`. Nothing in this protocol edits the engine: the second arm is a flag in the experimental copy only.

## Question
Does trafilatura with `favor_recall=True` (everything else as in `rengine/extract.py: extract_html`) retain more useful sources than the current setting when the same pages go through the whole offline engine?

## What is already known
WCXB held-out, 511 pages, F1: current 0.865, recall mode 0.871 (+0.6%); dev 1,497 pages: 0.823 vs 0.826. Forum 0.800 to 0.821, listing 0.755 to 0.763, product 0.724 to 0.739; collection 0.637 to 0.634; articles 0.941 to 0.944. Recall mode keeps more boilerplate (forbidden-text share 8.1% vs 7.3%). On the engine's 141 failed pages the extractor is not the cause (137 have under 120 visible words). So a full-engine gain, if any, is small and concentrated in forum and listing-type pages.

## Inputs (identical for both arms)
1. The 835 labelled sources of `validated/experiments/2026-12-12-ranking/corpus.json` (labels in `labels.json`), restricted to those whose stored document is HTML-derived (`method` not `pdf`, `snippet`, `pubmed-efetch`).
2. One fetch of each URL on the PC, with the engine's own fetcher: honest User-Agent, robots.txt, per-host delay, shared cooldowns, filter proxy, certificate verification on. Save the raw HTML in a PC-local folder keyed by URL hash. **Never commit it** (page text); record only the hash list and fetch outcomes.
3. A URL that fails or has changed beyond recognition (title differs, or fewer than 50% of the stored words) is excluded from both arms and counted.

## Arms
A: current `extract_html`. B: the same function with `favor_recall=True` through an environment variable or profile key, default off, in `experimental/` only. Both read the same saved HTML. Offline screening, dedup, scoring and selection run on each arm's text from the same stored run settings (keep-all, PubMed abstracts on).

## Measures (fixed now)
Primary: **distinct useful sources retained** (labels: relevant or partial, near-duplicate titles counted once) and the **share of fetched pages reaching the 120-word "complete" threshold**.
Secondary: weighted precision of retained, first 60 and first 150 by the engine's order; coverage cells of 147; words per source; share of retained text that is boilerplate on a 40-page blind sample (hand-checked); extraction seconds and peak memory; per-origin and per-page-type breakdown (forum, article, listing, product, documentation).
Labels: pages whose extracted text changes the labelled judgment need a re-label by a person who does not see the arm (list them; the number is expected to be small).

## Decision rule
Keep as an experimental option; promote it to the experimental default when: distinct useful retained rises by 2% or more or the complete-page share rises by 3 points or more; weighted precision of the first 150 does not fall by more than 1 point; no loss on articles in the WCXB re-score (already confirmed). Otherwise leave the flag off and record the result. An effect on forum pages only is reported as such, not averaged away.

## Cost and risks
About 700 to 835 fetches at the engine's per-host delay: plan 40 to 60 minutes of fetching, minutes of CPU for both arms, no tokens. Page drift between the original run and today is the main threat; the exclusion rule above bounds it. Fetching creates the same load as a research run, so the cooldown and robots rules apply unchanged.
