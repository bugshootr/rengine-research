# H03 private parallel-processing pilot

Exact original Numbered Pack and Parallel Pilot archives supplied by the owner. The larger ZIP is stored as eleven binary pieces to fit the connector transfer limit. All eleven Git blob hashes and the smaller ZIP's Git blob hash were matched against the original local bytes before commit.

Run from repository root:

```sh
python experiments/h03-parallel-processing/prepare.py /tmp/h03-work
```

This verifies both original SHA-256 digests and extracts their contents without internet access or extra packages. Read the extracted H03-Numbered-Pack/README.md and PROMPT.md and H03-parallel-pilot/README.md. The latest cumulative checkpoint is **not included** because it was not accessible to the coordinator. Obtain the actual checkpoint and derive the confirmed completed IDs (excluding pending) before scheduling remaining work. Do not infer completion from counts or restart the full corpus. Existing restrictions in HANDOFF.md apply; no additional spending, downloads or filter bypass. Experimental only; do not merge into validated/main or change frozen comparisons.
