# Writer, presentation and claim-audit variants (built, not run) | 2026-12-17
Status: reworked 2026-12-17 after vy rejected the first cost estimates as too expensive (sections 3.7x, audit +2.1x). Target now: no variant above the current writer's estimate (~290k producer tokens), claim audit at most +100k. Code and scripted-model tests only. No LLM call, no run, no score. Nothing here is validated or adopted; adoption follows the DRACO / ResearchRubrics rule (paired arms, same judge, same frozen inputs).

Covers factors 1 (writer design), 2 (claim audit), 5 (presentation) and 10 (citation check) of QUALITY-FACTOR-MAP.md.

## What each flag does
Code: `experimental/rengine/bench/writers.py`, `citecheck.py`. Flags on `python -m rengine.bench.full` and on the standalone `python -m rengine.bench.writers`.
- `--writer single` (default): the current pass. One fresh agent, tools Read/Grep/Glob, reads notes.md and the originals, writes the whole report. Default flags send the unchanged prompt (tested).
- `--writer sections`: an outline agent reads the notes (not the originals) and returns JSON (title, thesis, 2 to 5 sections). One fresh agent per section sees the whole plan and the notes, opens an original only through a targeted Grep (at most 5 file reads), writes only its body and cites inline; capped at 45k tokens each. A tool-less closing agent gets the drafted sections inline and writes the summary and the "not established" part. Code assembles the report and builds the Sources list from the cited URLs. Total capped at 300k. If the outline is unusable it falls back to the single writer and logs that.
- `--format presentation`: adds a format policy to the writer prompt: direct answer first, task's own structure and order, tables for comparisons, numbered procedures, terms defined on first use, units and dates, no repetition, caveats once, no padding. Sections get a shortened version.
- `--audit claims`: code, not a model, picks the 15 highest-risk sentences of the draft (figures, quoted passages, URLs or quotes the citation check could not match) and pulls the best-matching 900-character excerpt from the document each cites. One tool-less agent judges them from those excerpts (supported / contradicted / unsupported / not_checkable). If any are contradicted or unsupported, one tool-less minimal-edit revision applies them (no new claims or sources). A guard discards the revision if it is under 85% of the draft's length or keeps under 80% of its cited URLs. Total capped at 100k. No risky sentences means no model call.
- Deterministic citation check (always runs, no model): URLs not found in the collected material, long quoted passages not found verbatim, long paragraphs with no citation. Written to `citecheck.json`. It never edits the report; with `--audit claims` its findings are leads for the audit.

Every run writes `writer-log.json` (stage log, tokens per stage, verdict counts, whether the revision was released or rejected) next to `citecheck.json`.

## Testing on a frozen corpus (identical inputs for all arms)
`python -m rengine.bench.writers --from-work <work dir of a finished full run> --prompt-file P --out-file O --writer sections --format presentation --audit claims`
It copies index.md, the numbered documents and notes.md into a new work dir, so every arm reads the same bytes. Suggested arms: current, presentation, sections, sections+presentation, current+audit, best writer+audit. Grade all with the R0 judge (grading dominates cost).

## Token estimates (producer side, UNMEASURED)
`python -m rengine.bench.writers --estimate --notes-tokens 12000`. Assumptions printed with the table: single writer 12 tool turns and 120k tokens of originals opened; section agents 6 turns and 10k of originals; audit agents one turn each; cache re-reads at 0.1.

| variant | producer tokens | x current |
|---|---|---|
| single / plain (current) | 291,500 | 1.0 |
| single / presentation | 291,764 | 1.0 |
| sections / plain | 231,783 | 0.8 |
| sections / presentation | 232,443 | 0.8 |
| single / plain + claim audit | 320,050 | 1.1 |
| sections / presentation + claim audit | 260,993 | 0.9 |
| claim audit alone (added) | 28,550 | 0.1 |

The savings come from not re-reading the originals: the sections writer works from the notes, and the audit sees code-selected excerpts instead of documents. The risk is quality: a section that never opens an original can only be as good as the notes. If the first real runs show the notes are too thin, raise `section_read` first and re-estimate. Grading cost is separate and is the larger part of any comparison.

## Limits
- Prompts are first drafts written from the factor map, not tuned on any task; the format policy is generic and uses no rubric text.
- The audit sees only sentences that code flags and only the excerpt of the document they cite. A wrong claim with no figure, quote or citation is not examined, a wrong excerpt choice gives a false verdict, and a true claim absent from the corpus is not_checkable and left alone.
- FS-Researcher and WebWeaver section-wise gains were measured on other benchmarks with unequal effort; ODR warns that parallel section writing fragments reports. Whether sections beat a single pass on DRACO is untested.
- Tests use a scripted model. Prompt behavior with the real CLI is unverified.
- Known failing tests unchanged: test_programmatic_mode_reproduces_pre_director_baseline, test_04_screening_decisions, test_model2vec_conceptual.
