# Actual offline hardening test record
2026-12-15. Sandbox execution, not PC. Python unittest: 42 tests passed in direct v2 tree (0.472 s); clean git apply to original v1 code, 42 tests passed (0.665 s); pinned restore_v2.py verified 7 code-file hashes and 42 tests passed (0.515 s). Existing 20 tests adapted to cursor/audit fields, 22 new regression tests. No network/model calls.

New passing regressions (test_hardening.py):
- abstract_explicit_opt_in
- accepted_view_not_pending_or_archive
- archive_member_overrides_old_version
- archive_only_reuse_then_exclude
- audit_item_validation_and_failed_gate
- bad_mailbox_does_not_block_good
- bad_worker_proposal
- boolean_schema_and_oversize_command
- byte_capped_pages
- committed_command_without_ack
- cursor_run_bound
- cursor_stale_and_query_bound
- exclusion_current_run_and_raw_audit
- expired_lease
- fresh_metadata_isolation
- index_cache_reuses_noncorpus_revision
- legacy_db_rejected
- one_version_per_archive_and_frozen_snapshot
- reuse_origin_and_provenance
- stale_worker_requeue_and_epoch
- tie_order_independent_of_previous_discovery_order
- two_connections_stale_revision

Deterministic fake-provider demo exported s1 and s5, 2/2 target, web 1/1 and academic 1/1, current per-item scripted audit, 1 pending and 1 excluded retained separately. No factual or independent relevance evaluation. No real acquisition.
Exact v2 patch SHA256 a62c0aaeb4b265e4d2b1d07360f9e2445f76c43cf826aaf5fd7540844c1807db; four GitHub parts verified as compressed SHA256 5e853b63e0f2e4d66fd917dd019f0291c5d35aefa9691b0191622d5583fffe42. Local ZIP supplied to user: 35,801 bytes, SHA256 e403bf7c831cfee386053504079d3feead9f240d0cf2f3664bc7705aa67c1813. ZIP manifest hashes verified, original reference preserved. See README.md and restore_v2.py for exact reproducibility. Production gates remain in 13-PC-INTEGRATION-GATES.md.
