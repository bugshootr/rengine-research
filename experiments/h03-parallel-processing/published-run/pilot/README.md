# Parallel extraction pilot (H03)

Offline dispatch and reconciliation for the existing H03 Numbered Pack. No model calls, no network access, no packages required. The dispatcher preserves each original batch in full, including the context of previously processed records, rather than introducing a new representation. It verifies source file hashes and exact assignment coverage. Pending IDs must not be included in the prior confirmed list. Workers save independent results; reconciliation invokes the original resolver, rejects invalid/incomplete batches and duplicate/unexpected result files, and reports missing batches and pending records. Mechanically accounted IDs are model-reported, not independently verified semantic coverage. Do not overwrite any original checkpoint or frozen comparison.

## Run with the real checkpoint

Export the exact completed R IDs (JSON list) from the current checkpoint, excluding pending IDs. Do not infer completion from a batch number or count. `[]` is only for a new run.

```
python dispatch.py plan /path/H03-Numbered-Pack --done completed.json --workers 3 --output dispatch.json
```

Assign each worker the jobs in its corresponding `workers` entry. Each worker reads the original pack's PROMPT.md, and for each assigned batch reads all its text and processes only `new_ids`. The prior ID list is in the manifest. Each worker saves one raw JSON response in `outputs/worker-01/topic-004.json` (use its real worker and batch names). Do not write to another worker's directory. Keep an unprocessed ID pending, never claim to have read it. Worker output schema remains the original pack schema.

```
python dispatch.py merge /path/H03-Numbered-Pack dispatch.json outputs --output reconciliation.json
```

`confirmed_ids_for_resume` in the reconciliation file is the mechanically accounted union of prior IDs and accepted worker output IDs. Preserve actual prior claims separately; the reconciliation file contains only newly accepted resolved reports, not a fully merged semantic inventory. Missing/invalid batches remain unaccepted. Review the report before deciding to resume. Keep source identity, source links, exact references and all prior work. This tool is a prototype for the numbered format; arbitrary future corpora require a compatible manifest and resolver.

## Comparison protocol

First benchmark sequential versus three concurrent workers on the exact same small set of new complete discussions, with the same model, reasoning level, instructions, result schema and input bytes. Use independent contexts per task even in the sequential arm. Use separate output folders. For a live experiment, create a separate pilot subset or have the coordinator explicitly assign the same chosen whole batches to each arm; do not run the full-corpus plan as a benchmark. Each arm performs the same mechanical validation and semantic consolidation. Measure end-to-end wall time, total usage when observable, completion, recall of distinct supported information, rare details, qualifiers and contradictions, and source correctness. Compare blind where feasible. Assess whether higher total usage is acceptable. No paid API, extra credits, downloads or actual agent launches authorized by this package. If a hosted agent mode is permitted and available, use its native orchestration rather than unsupported browser automation. Stop on quota or access restrictions. Do not send private corpus material to a new external service without authorization.

## Results

`results.json`: load-distribution simulation on the 41 original batches (8,398 records, 4,087,311 numbered characters) before any checkpoint exclusion. LPT sorts jobs by input characters and assigns each to the least-loaded worker. This is a balancing proxy, not a measured runtime; it assumes equal constant processing rates per character and no shared bottleneck or orchestration/merge overhead. Four synthetic mechanical tests passed: absent result, pending retained, incomplete response rejected, duplicate/unexpected result rejected. No LLM-generated output in this pilot. Real recent checkpoint and current remaining usage allowance unavailable here. No repo or prior pack changes.

## Sources
- https://learn.chatgpt.com/docs/agent-configuration/subagents
- https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits
- https://www.anthropic.com/research/multi-agent-research-system
- https://arxiv.org/abs/2603.08329 (SPD-RAG; preprint; QA, not exhaustive claim extraction)
- https://aclanthology.org/2024.emnlp-main.552/ (SummHay)
- https://ucbepic.github.io/docetl/concepts/operators/
