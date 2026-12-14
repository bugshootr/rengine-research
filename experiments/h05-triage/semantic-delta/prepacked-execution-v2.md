# Prepacked execution v2

Status: 50 immutable textual packs generated, exact codec round trip and canonical evidence membership checked. Source 80e450882ba885d071d1d6a70b4763c0609afc8b, baseline H03 checkpoint-partial-118.json. Production checkpoint unchanged.

## Resume
Read candidate-checkpoint-v2.json, choose an ID in remainingTextPacks. Read prepacked-v2/Pxxx.jsonl line 1 (header), then lines 2..chunkCount+1 in order. Each JSONL chunk has part/of/text; emit text only, not the pointer map. Check each displayed chunk ends with an independently emitted part/end marker; if missing, reload smaller portions and include retry time. Never interpret a chunk boundary as a record/thread boundary. Concatenate exactly. Context IDs must be announced to extractor. Header-only validation is permitted; semantic extraction requires every chunk. 14,000 character limit is a display safeguard, not a measured token guarantee.

Use firstpass-pilot-protocol-v1.md extraction requirements. Preserve exact model/tier names and distinguish speakers, claims, hypotheses, scope and dates. Preserve mixed-content comments. Specific exclusion reasons required. Do not equate citing a record with extracting all its information.

## Candidate save
Use prepack-validator-v1.js and prepack-state-v2.js. candidate(header,ledger,validator,{packBlobSha,elapsedMs,origin}) validates syntax, canonical pointers and target accounting. Use the actual immutable pack blob SHA returned by fetch_file. Do not overwrite an existing candidate. Reconcile plan with stored candidate results (recompute structural validity on audit; do not treat stored flags as proof of semantics). Save new candidate plus refreshed candidate-checkpoint-v2.json in one tree commit; use current branch head as parent and expected_sha when moving ref, no force push. If stale lease, inspect new head and re-reconcile. A later correction must be separately versioned and explicitly reconciled. Existing 3 corrected pilot results were imported as candidates, not production-accepted. Generic exclusion reasons in older results still require review.

## Measurement
Start before source access; include all retrieval, display, extraction, validation and retries; report atomic save latency separately and end-to-end including save. Prepack preparation timing: canonical map 6.184s + generation/publish groups 12.293+13.574+12.099+16.823+14.579+13.153s = 88.705s measured intervals; excludes earlier plan/index development and inter-call time. Bounded display and header-only reads improve reproducibility and reduce repeated source payload; speed gain not established. Larger source chunks may require more model-visible calls. No claim of isolated inference timing or independent semantic recall.

## Current
241 candidate targets; 4,696 remaining text targets in 47 packs; 868 external-context review targets. Before scaling, run one fresh pack on Instant, then review coverage and save behavior. External queue and cross-pack consolidation remain separate open work. No automatic production acceptance.
