# Q2/Q3 original-output archive v1 — partial (3/12)
Date: 2026-12-15. Owner authorized archiving experiment outputs in private bugshootr/rengine-research. All three original files that were separately accessible in the current container were archived without modification. A total of 65,379 original bytes; archive 20,704 bytes. Original X2 and X3 include execution logs. Latest Pasted text.txt was identified as Chat7's completed Q3 retention audit, renamed only in archive. Nine planned primary responses remain unarchived byte-for-byte; see manifest.json. Earlier four pasted evaluations are summarized in the coordinator checkpoint, not substituted with fabricated original documents.

## Restore
Download q2-q3-originals-partial.tar.xz from this directory. From a new empty directory, use Python 3 standard library or an archive utility. Verify SHA-256 before extraction and each file after extraction, against manifest.json. Alternatively concatenate part-01.b64 through part-07.b64 in order and decode base64 to reconstruct the identical binary archive. This is a private post-experiment archive, never evidence input to a blinded research agent.

Actual checks: local archive reconstructed from encoded parts and all three contained file SHA-256 hashes matched exact local originals; all seven GitHub text part blob hashes and exact readbacks matched local originals; binary archive blob SHA matched local Git blob hash and repository readback matched. Binary blob commit 82527bbefed090bf26acc3192ce9cbb943e99ffb. No original text or benchmark protocols changed.

## Remaining inputs
Request the nine missing original responses using distinct names in manifest.json, or a ZIP/full role-labeled chat exports containing them. Do not overwrite this immutable v1 archive; add a separate supplement/version with its own hashes and merge only in an explicit restored view. Prefer full raw response and execution log over polished reconstruction. All original evidence remains in frozen input ref; original protocols and score summaries remain in their existing locations.


## Verified recovery and numerical reproduction
Added `verify_archive.py` (SHA-256 0d374af34f7ae9d7ed4bbd803f778b41d398839bdef1e1f820286ac7435e6fd7). From the repository root:

```powershell
python experiments/quality-complementarity-pilot/archive-v1/verify_archive.py experiments/quality-complementarity-pilot/archive-v1
python experiments/quality-complementarity-pilot/archive-v1/verify_archive.py experiments/quality-complementarity-pilot/archive-v1 --restore q2-q3-restored
python experiments/quality-complementarity-pilot/archive-v1/check_q3.py experiments/quality-complementarity-pilot/archive-v1
```

The restore target must be nonexistent. Both binary and full base64 set are validated when present; incomplete sets are rejected. Local tests on actual archived bytes: binary+parts, parts-only, binary-only, modified part rejected, truncated archive rejected (5/5). Script readback matched the exact locally tested Git blob. Tests used a locally adapted manifest with identical archive and file hashes; repository copy additionally contains the missing-output list. No remote PC execution.

`check_q3.py` reproduces the 34-unit verdict matrix from the original audit, and the 62/59/121/0 inventory-ID counts from X2/X3. `q3-recalculation.json` matched the local computed output exactly by Git blob hash. Strict retention A 30/34, B 24/34; difference 17.6471 percentage points. This independently checks arithmetic and inventory IDs only. Final-report ID counts and citation support remain evaluator-reported until final reports arrive.

`q3-blind-derived.json` preserves all 30 criterion scores, cited IDs, category totals, qualitative scores, citation audit summary, reported mechanical counts and the 50 listed original read ranges from the owner-supplied rendered blind evaluation. Derived record, not full original; arithmetic 15.5/30 each and 25 distinct files / 50 ranges / 1255 inclusive lines reproduced. Do not count as an additional archived original.

## Completing the archive
Place the following nine unmodified files in a supplement, keeping the response and execution journal together:
```
q2/X1.txt
q2/Y2.txt
q2/Y3.txt
q2/Y1.txt
q2/judge-V1.txt
q2/judge-blind.txt
q2/judge-retention.txt
q3/Z.txt
q3/judge-blind.txt
```
For a full chat export, preserve original export bytes first and record message extraction boundaries separately. If only a rendered transcript is available, mark it as such; never claim original byte identity. Create a new supplement directory with a manifest containing original filename, role, source conversation as identified by owner, byte length, SHA-256, Git blob SHA, any transformation, and verification state. Do not normalize text or remove logs. Reconcile against the fixed 12-role inventory; keep original v1 archive and frozen experiment artifacts unchanged. Owner confirmation of Q3 A/B mapping still pending. No new experiment execution is required.
