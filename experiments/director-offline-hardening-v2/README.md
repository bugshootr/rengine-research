# Offline reference v2 — tested hardening
2026-12-15. Actual sandbox code, not installed on the owner's PC. Original offline reference remains unchanged. This supersedes the reference implementation for future integration, not the existing validated Research Engine.

## Restore exact tested code
Python 3.10+ and existing Git, SQLite FTS5. From repository root on exp/director-control-plane-v1, with NEW destination directories:
```powershell
python experiments/director-offline-prototype/unpack.py experiments/director-offline-prototype director-offline-reference
python experiments/director-offline-hardening-v2/restore_v2.py director-offline-reference experiments/director-offline-hardening-v2 director-offline-v2
cd director-offline-v2
python -m unittest -v
python demo.py
```
The second script verifies six original source hashes, encoded/compressed/decoded patch hashes, applies the pinned diff in a new temporary directory, verifies all seven output hashes and copies them to a new directory. No download, no execution of code in the restore step, and no existing file overwritten. Git must be present. The four parts were read back from GitHub and their reassembled compressed and base64 SHA-256 matched sandbox originals. Exact restoration procedure independently executed locally with original bytes, all 42 tests passed (0.515 s). Direct patched tree also passed 42 tests (0.472 s); clean git apply test passed (0.665 s). Timings are sandbox diagnostics, not the owner's PC.

## Completed
- All three original regression failures fixed and tested: current-run excluded sources hidden except explicit audit; historical category data separated from fresh-only; reuse origin taken from frozen provenance and cannot be relabeled.
- Accepted-only vs research vs audit views; frozen archive latest accepted version per canonical identity; current member overrides historical version, including exclusion. Current implementation credits earliest member for selected archived version; this is a provisional deterministic policy, not production origin ontology. Stable canonical-ID tie-breaking independent of historic discovery order.
- Run-specific prompt/query/origin/tag observation provenance, including authorized frozen archive observations. Keep exact source text. Explicit allowed access tiers (full by default, abstract opt-in); snippets cannot be accepted.
- Revision/query/run-bound cursors; page result cap 128000 UTF-8 bytes and item cap; single oversized row rejected, not silently truncated. Input command cap 500000 bytes. Scope-specific FTS cache reused after non-corpus revisions. Still rebuilds on search/review/reuse mutations.
- Per-item audit verdict with reason, version and original evidence locator, checked against frozen sample; incomplete/disagree/uncertain audit cannot unlock export. Independent auditor identity/quality NOT established by local fixtures.
- Worker proposals validated without auto-applying; lease epochs, source-state fingerprint, explicit requeue; stale proposal rejected. Two SQLite connections tested for stale revision; not a load or concurrency stress test.
- Local mailbox per-file error isolation, replay after committed command before acknowledgement, oversize/malformed/conflicting files, temporary response file flush/fsync and replace. Trusted local single writer only. Legacy schema refused before modification rather than silently migrated.
- 20 original tests (adapted to new cursor/audit fields) plus 22 new regression tests, no network/LLM. Offline demo exports s1,s5 with two quota targets and passing scripted audit.

## Remaining production gates
Do not deploy the fixture service as a remotely writable mailbox. Actual authentication, role-scoped permissions, live GitHub transport, local provider adapters, PC database migrations, large export-to-file protocol, source identity canonicalization, complete source provenance dates/thread context, true parallel chats, actual browser bookmarklet code, real acquisition and independent relevance/embedding benchmarks remain pending. A local page cap is not a connector/model context guarantee. Export still returns full local data in memory. Long documents are not yet production passage-indexed. Scope view is a relevance filter, not an authorization boundary. Full audit is only a scripted state gate, not evidence of factual accuracy. Use new DB for v2. See 13-PC-INTEGRATION-GATES.md for required checks. Keep old archive and validated engine intact.

Patch SHA-256: a62c0aaeb4b265e4d2b1d07360f9e2445f76c43cf826aaf5fd7540844c1807db.
