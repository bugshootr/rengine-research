# Offline Director prototype — verified reference bundle
2026-12-15. Actual Python implementation and tests, developed in the ChatGPT sandbox, not integrated into the PC engine. Normal ChatGPT remains the required operational Director; this bundle contains no live browser automation, model inference, credentials or network provider.
The exact tested source and logs are stored as five base64 pieces of a compressed tar archive to bridge the sandbox-to-GitHub transfer. All five parts were read back, length/hash checked and reassembled; decoded archive SHA-256 matches the original sandbox archive (14,048 bytes):
`9296acae0b25e291d2397a77079f84ed19c2ea9c2ca6a77f5480c4b0670aec09`.
Restore with Python 3.10+ and no new dependencies, from repository root:
```powershell
python experiments/director-offline-prototype/unpack.py experiments/director-offline-prototype director-offline-reference
cd director-offline-reference
python -m unittest -v
python demo.py
```
Destination must not already exist. The unpacker verifies encoded archive, decoded archive and individual file manifest, and rejects unexpected member names/types; it does not execute restored code. This exact unpack process was tested locally and all 20 tests passed again after restoration.
Contents: prototype.py (SQLite state, versioned documents, query provenance, scoped FTS5, selection, quota/audit gates, durable command replay, local mailbox, task leases); test_prototype.py; import_bookmarklet.py (CSV importer, leads only); benchmark_retrieval.py (H03 raw ZIP parser, lexical scan/BM25, optional local model2vec+RRF, held-out judgments); test_tools.py; demo.py; demo-result.json; test-log.txt; README.md with critical gaps; MANIFEST.json.
The prototype's fake providers use fixed canonical IDs. No remote authentication, real GitHub worker, source collection, browser extension, real parallel chats, semantic embedding benchmark or independent relevance-throughput benchmark has been completed. Do not deploy as a network service or overwrite existing engine. Inspect actual P0 implementation and integrate on a separate experimental branch.
Actual H03 diagnostic: ../local-index-probe/H03-RAW-DIAGNOSTIC-2026-12-15.md (all 41 files, 8398 parsed records, 36 exact lexical posting list vs scan comparisons, and a 25-record exploratory relevance review). These are not production FTS5 performance or semantic recall benchmarks.
