# E2 downstream validation plan: sentence-aligned vs current excerpts (2026-12-12)

Status: plan, nothing run. Decision it serves: the owner prefers our own sentence-aligned splitter over semchunk and wants its
benefit confirmed by downstream evidence retention and LLM review before it reaches `validated/`.
What is known offline (PR 3, `LOCAL-RESULTS.md`): sentence alignment keeps +8.4 points of the top-reranked sentences (CI +4.0 to +13.1)
at equal text budget, ranking and coverage do not move, and the G2 reference (quotes from earlier reviews) is biased toward `current`
because those reviews only saw `current` excerpts. Only an LLM review can show whether the model uses what it is shown.

## Design

| | |
|---|---|
| Population | Stage 1: the first 60 documents (20 per topic, fixed order) of the 150 of the E2 G1 set; stage 2: all 150 (50 per topic, longer than the 2,500-character excerpt) from the three stored runs, taken from `experiments/local/results/e2_component.json`. Frozen list, no resampling. |
| Arms | **C** current 90-word windows. **SA** sentence-aligned, 90-word target, same 2,500-character budget, same reranker selection of passages. Nothing else differs. |
| Prompt, model, CLI | The review prompt of the stored runs, same Codex CLI settings as the calibration (isolated, no tools), same batch size 18. |
| Order | Source order shuffled once with a fixed seed and identical in both arms. Arm order alternates by batch to spread quota or time-of-day drift. |
| Cost | Stage 1: 60 documents, 193k tokens, 8 calls, 14 minutes. Stage 2 (only if the stage 1 interval straddles the threshold): all 150, 466k, 18 calls, 31 minutes (`TOKEN-ESTIMATES.md`). Needs the owner's approval of the quota and must not overlap the hybrid pilot (cap 1M). Dry run first: one batch per arm, about 52k tokens. |

## Measures, fixed before the run

Primary (no new labels): **G1 sentence retention in verified claims.** A G1 sentence is retained when a verified quote covers at least half of its words.
There are 450 G1 sentences in the 150 documents (180 in stage 1). Report retained share per arm and the paired difference per document with a bootstrap 95% interval.

Secondary:
1. Verified claims per source, and the share of quotes found verbatim in the **full** text (not only the excerpt).
2. Share of quotes that begin and end at a sentence boundary.
3. Claim support on a blind sample: 40 claim-quote pairs per arm, arm labels hidden, labelled supported / partial / unsupported by the owner or a model that did not write the claims. Needs independent labels.
4. Review score differences (relevance, evidence) on the same sources, as a drift check.
5. Tokens in and out, seconds per call.

## Decision rule

Promote sentence alignment to an experimental default when all hold: G1 retention in verified claims improves by 5 points or more with the lower bound above 0; verified-quote rate does not fall by more than 1 point; claim support on the blind sample is not worse; tokens per call within 5% of C.
If retention is within the interval of zero but tokens fall by 15% or more with no loss, report it as an efficiency gain, not a quality gain.
Promotion into `validated/` is a separate owner decision after this. A negative result is written up in full.

## Limits

G1 comes from a cross-encoder, not a person; the blind sample is the independent check. One CLI, one model family, three English topics, 150 documents. Sampling noise between two LLM calls on the same input is unknown: run one arm twice on 30 documents (about 50k tokens) to measure it before reading small differences.
