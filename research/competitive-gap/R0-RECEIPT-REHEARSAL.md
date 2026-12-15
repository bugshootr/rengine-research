# R0 manual receipt rehearsal | 2026-12-15
Not a scored R0 run, live REngine trial, official task, or fixed deadline result. This narrow public-source task checks whether claim-specific links and honest receipts survive the writing step. Do not reuse it as a blind scoring task.

## Brief and result
**Brief:** If an existing SQLite table is given an FTS5 external-content index and maintenance triggers, are old rows automatically searchable? How do you rebuild and check consistency, and can a plain select prove the index is healthy?

**Answer:** No. Creating triggers does not index pre-existing rows; they apply to later changes. A plain SELECT that doesn't use the full-text index can still read the external content, so visible rows do not establish that full-text matching works. [FTS5 external-content pitfalls, §4.4.4](https://sqlite.org/fts5.html#external_content_table_pitfalls) Rebuild the external-content index from the current content table with the FTS5 rebuild command; this replaces the index, not the content table, and it is not available for contentless tables. [Rebuild, §6.12](https://sqlite.org/fts5.html#the_rebuild_command) Use the integrity-check command with rank set to 1 to compare the index to external content; a default/internal integrity check alone does not establish that match. [Integrity check, §6.7](https://sqlite.org/fts5.html#the_integrity_check_command)

## Observed receipt
- One observed web tool call, three find operations on one official public page, three section citations in final, one independent source (not three). No runtime database test.
- Two find patterns used incorrect section numbers. The tool still surfaced the relevant index and sections 6.7/6.12 in returned context. Verification means reading those passages, not counting a fuzzy hit as success. Zero further calls or retries.
- Native returned source-byte completeness, internal search/fetch counts, operator time split, and hidden tokens not measured. No predetermined deadline or budget; no use of post-hoc time as evidence of deadline compliance. Whether native ChatGPT export keeps citation targets is not established by this Markdown/GitHub test.
- Scope margin: retrieving authoritative documentation for one known project cannot estimate broad discovery or evidence-set recall. Next do a new private development brief with independent rubric freeze and paired receipts; keep item-level criteria out of the producer's access.
