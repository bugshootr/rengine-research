# Writer, presentation and claim-audit variants (built, not run) | 2026-12-17
Status: code and scripted-model tests only. No LLM call, no run, no score. Nothing here is validated or adopted; adoption follows the DRACO / ResearchRubrics rule (paired arms, same judge, same frozen inputs).

Covers factors 1 (writer design), 2 (claim audit), 5 (presentation) and 10 (citation check) of QUALITY-FACTOR-MAP.md.

## What each flag does
Code: `experimental/rengine/bench/writers.py`, `citecheck.py`. Flags on `python -m rengine.bench.full` and on the standalone `python -m rengine.bench.writers`.
- `--writer single` (default): the current pass. One fresh agent, tools Read/Grep/Glob, reads notes.md and the originals, writes the whole report. Default flags send the unchanged prompt (tested).
- `--writer sections`: an outline agent reads notes and index and returns JSON (title, thesis, 2 to 8 sections with purpose). One fresh agent per section sees the whole plan, writes only its body, cites inline. A closing agent writes the summary and the "not established" part from the drafted sections. Code assembles the report and builds the Sources list from the URLs cited, so no agent writes a reference list. If the outline is unusable it falls back to the single writer and logs that.
- `--format presentation`: adds a format policy to the writer prompt: direct answer first, task's own structure and order, tables for comparisons, numbered procedures, terms defined on first use, units and dates, no repetition, caveats once and next to the claim, no padding. The sections writer gets a shortened version per section.
- `--audit claims`: after the draft, a fresh agent audits at most 40 load-bearing claims against the original documents (no web), with verdicts supported / contradicted / unsupported / not_checkable and verbatim quotes. If any claim is contradicted or unsupported, one revision agent applies minimal edits (add no claims or sources). A guard discards the revision if it is under 85% of the draft's length or keeps under 80% of its cited URLs.
- Deterministic citation check (always runs, no model): URLs not found in the collected material, long quoted passages not found verbatim in any document or the notes, and long paragraphs with no citation. Written to `citecheck.json`. It never edits the report. With `--audit claims` its findings are given to the audit agent as leads.

Every run writes `writer-log.json` (stage log, tokens per stage, audit verdict counts, whether the revision was released or rejected) next to `citecheck.json`.

## Testing on a frozen corpus (identical inputs for all arms)
`python -m rengine.bench.writers --from-work <work dir of a finished full run> --prompt-file P --out-file O --writer sections --format presentation --audit claims`
It copies index.md, the numbered documents and notes.md into a new work dir, so every arm reads the same bytes. Suggested arms: current, presentation, sections, sections+presentation, current+audit, best writer+audit. Grade all with the R0 judge (grading dominates cost).

## Token estimates (producer side, UNMEASURED)
`python -m rengine.bench.writers --estimate --notes-tokens 12000`. Planning numbers from assumptions printed with the table (12 tool turns per agent, cache re-reads at 0.1, 120k original-document tokens opened by a single writer, 6 sections, 30 audited claims). Replace with usage.json values after the first real run.

| variant | producer tokens | x current |
|---|---|---|
| single / plain (current) | 291,500 | 1.0 |
| single / presentation | 292,160 | 1.0 |
| sections / plain | 1,081,451 | 3.71 |
| sections / presentation | 1,085,411 | 3.72 |
| single / plain + claim audit | 604,450 | 2.07 |
| sections / presentation + claim audit | 1,398,361 | 4.8 |

The sections writer is the expensive one under these assumptions because each section agent re-reads notes and originals. If measured cost is that high, a cheaper variant (sections reading notes only, originals via Grep on demand) is the first thing to try, and the total must stay inside the 1M run cap with the director and research stages.

## Limits
- Prompts are first drafts written from the factor map, not tuned on any task; the format policy is generic and uses no rubric text.
- The audit can only check against collected documents. A true claim absent from the corpus is not_checkable and is left alone, a wrong claim that a document appears to support is not caught.
- FS-Researcher and WebWeaver section-wise gains were measured on other benchmarks with unequal effort; ODR warns that parallel section writing fragments reports. Whether sections beat a single pass on DRACO is untested.
- Tests use a scripted model. Prompt behavior with the real CLI is unverified.
- Known failing tests unchanged: test_programmatic_mode_reproduces_pre_director_baseline, test_04_screening_decisions, test_model2vec_conceptual.
