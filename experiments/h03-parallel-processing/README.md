# H03 private parallel-processing pilot

Exact original Numbered Pack, Parallel Pilot, and cumulative checkpoint 002 supplied by the owner. The larger archives are split into binary pieces to fit the connector transfer limit. Checkpoint 002's three Git blob hashes were matched against the uploaded local bytes.

Run from repository root in a fresh workspace:

```sh
python experiments/h03-parallel-processing/prepare.py /tmp/h03-work
```

This verifies all three original SHA-256 digests and extracts their contents offline. Read the extracted H03-Numbered-Pack/README.md and PROMPT.md, H03-parallel-pilot/README.md, and H03-Numbered-Progress-002/README-progress.md. The checkpoint archive is extracted into its own directory. Use its processed-ids.json, not inferred ranges. It contains 2,301 unique processed IDs (6,097 remaining), including 471 new IDs beyond the 1,830 legacy IDs. All 22 known pending IDs are excluded from the completed list. Verify against the source pack before scheduling work; topic-005.txt is the recorded next batch. Semantic audit, external verification, and global deduplication are still pending. Preserve the checkpoint unchanged and output new results separately. Existing restrictions in HANDOFF.md apply; no additional spending, downloads or filter bypass. Experimental only; do not merge into validated/main or change frozen comparisons.
