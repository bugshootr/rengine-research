# Thematic consolidation protocol v1

Goal: make all corrected findings usable by AI to update the baseline migration report, without silently losing distinct claims. This is a read/write candidate stage, not production acceptance.

## Inputs and ownership
- Read consolidation-v1/packet-manifest-v1.json, then the assigned packets. Header is JSONL line 1; each subsequent line is a JSON object with text. Retrieve chunks in bounded ranges, display exact text and verify chunkLengths; do not treat a truncated tool response as read.
- P headings own primary rows; X headings are cross-theme reference rows. Row format: rowId|subject|claim|qualifier|canonicalPointerExpression. Some historical V3 rows have the narrative in the qualifier field: read BOTH fields. All fields are part of the evidence.
- Every primary row must be represented. Crosslinks can support a grouped claim but never count as additional primary coverage. Additional global facet leads are candidates only; do not assert content not read. No theme can delete another theme's primary rows.
- Use facet-index-v1.json for candidate routing. Lexical scores and shared facets do not establish equivalence, and lack of a match does not establish novelty. The lexical diagnostic found 5/12 chosen pairs; facet rules cover 12/12 of the same tuned examples, not an independent benchmark.

## Semantic operation
1. Read ALL P rows in the packet, retaining original heading and attribution. Read X rows when using them; prioritize related X rather than reprocessing entire unrelated themes. No raw corpus re-extraction by default.
2. Identify distinct information, case-specific configurations, scope, time, workloads, results, mechanisms, recommendations, conditions, quantitative details, caveats, failures and contradictions.
3. Group equivalent propositions or complementary facets under coherent subtopics. Separate different speakers, tests, versions, outcomes, and speculative vs measured evidence. Never convert independent anecdotes into verified prevalence. Do not equate related claims.
4. Atomize selectively when a compound row mixes independent facts. Keep tightly coupled configuration, symptom, attempted remedy and outcome together. Shared headings and metadata may reduce repetition; no arbitrary compression target. If uncertain, preserve original detail in a scoped unit rather than omit it.
5. Link every unit to the exact corrected row IDs supporting it. Multiple row references support only the scope described, not all pointers in those rows indiscriminately. Original canonical pointers and record IDs remain resolvable through packet and corrected-index-v1 parts. Do not invent pointer mapping.
6. Retain all unresolved media leads as uninspected, context-only findings as context, and non-H03 adjacent material explicitly scoped. Do not add operational bypass/abuse details. Do not turn old reports into current verified facts. Do not infer external content.
7. For each primary row compare its entire original text to all mapped units; repair omissions. A row link alone does not prove semantic preservation. Report any ambiguity rather than making an unsupported merge. Cross-theme equivalences beyond declared X are deferred to a global reconciliation; use optional crossThemeLeads with exact row IDs only.
8. Build compact candidate JSON: schema thematic-consolidation-v1; theme; packetBlobSha; status candidate; primaryIds/secondaryIds copied exactly from header; units [{id,topic,claim,rows}]; validation; limitations; elapsedMs (null if not reliable). Unique unit IDs within each theme, compact English consistent with input. Keep all original corrected files unchanged.
9. Reproduce validator-v1.js exactly and verify all primary rows covered, no foreign refs and no duplicate unit IDs. Publish append-only consolidation-v1/results/<theme>.json. For a very large theme, intermediate work may be saved separately under consolidation-v1/partials/<theme>/, but no final result until all primary rows are represented and compared. Report exact missing rows if blocked.
10. Continue the entire assigned queue without confirmation. Measure elapsed time and confirm each commit. Structural coverage is not semantic acceptance.

## After worker completion
Global check of all results and source identity, cross-theme grouping/duplicate reconciliation, independent targeted semantic retention check, media review, compact retrieval representation and comparison with baseline report. Keep immutable corrected rows and candidate provenance. Do not modify the baseline report or production checkpoint in this stage.

Pilot references: results/coexistence.json and results/ergonomics.json. Media-only rows are preserved separately in results/media.json with deferred_media status. A result can be larger than input if semantic preservation requires it; no loss in order to hit a reduction percentage.
