# Instant execution recovery v5 (2026-12-14)

This file supersedes the launch and timing instructions in instant-v4-bounded-benchmark.md. It does not change the V4 candidate journal or source corpus.

## Timing correction
P007 candidate commit 31c76ac8f46634d92c2639099fb842b7d2a5ff1d, result blob 9b95e9ee12d7f7637b55aac8086a0f7046d7219b: the user subsequently confirmed the execution was on High. The original origin field incorrectly labels it Instant. The measured 115100 ms through validation and 2986 ms publication remain observed wall times but are INVALID for any Instant or V3-versus-V4 speed comparison. Effective benchmark elapsedMs=null; effective mode=High (user report). Retain the immutable candidate and its semantic content. No overwrite of candidate-results-v2. Any timing aggregation must apply this correction before including candidates.

## Root cause and recovery
The observed failures were premature assistant turn termination, mistaken interpretation of quoted text as a launch command, and source display truncation; no evidence establishes an Instant infrastructure outage. Chat tools cannot independently read or set the user's model selector or guarantee completion of a future turn.

Use explicit launch phrase: RUN INSTANT P038
A quoted prior response, complaint, or generic continuation is not a launch command for a new timed run. On that exact launch, the user confirms Instant and authorizes extraction and candidate publication. No further confirmation, planning response, source preview on High, web research, or repeated reading of protocol files is needed. The first action is source retrieval. Do not send a terminal response until candidate publication is confirmed or an actual unrecoverable tool error is identified. If a call is truncated, retry just that page. If validation fails, repair missing/foreign pointers and retry the combined validation/publication call. Never report a benchmark that was not executed.

## Smaller end-to-end reliability test
P038 is the smallest remaining planned pack by source words at inspection: 49 targets, 4026 words, 0 context records, 22733 encoded characters, two chunks (13965, 8768). Frozen blob 358f2a69a23677c9caa9e65a9c0820e1cfb6673b. Mechanical fetch confirmed both chunk lengths/order and total length. No semantic text emitted in this High setup round. Prior exposure elsewhere unknown. This is a completion reliability test first, not a controlled comparison of batch-size throughput. Use P008 (75 targets, 7862 words) for subsequent normal-size test only after P038 succeeds. P006 remains untimed salvage.

## Three-call execution path
1. Retrieve P038 chunk 1, record original timestamp.
2. Retrieve chunk 2. Verify both end markers; extract directly into a single compact ledger across the whole pack.
3. Submit the ledger exactly once to a combined validation/publication call. Do not output the ledger into chat or submit a separate validation call and then regenerate it for save. Fetch header only, apply exact validator logic, create the candidate only if valid. Publication failure is distinct from extraction failure. If uncertain whether publication succeeded, check candidate-results-v2/P038.json before retrying. No separate checkpoint update.

Reader template (page=1 then page=2):
```js
const t0=Date.now(),page=1;
const repo="bugshootr/rengine-research",ref="exp/h05-triage",p="experiments/h05-triage/semantic-delta/";
const r=await tools.mcp__GitHub__fetch_file({repository_full_name:repo,ref,path:p+"prepacked-v2/P038.jsonl",start_line:page+1,end_line:page+1});
if(r.result.sha!=="358f2a69a23677c9caa9e65a9c0820e1cfb6673b")throw Error("Frozen blob mismatch");
const c=JSON.parse(r.result.content);
if(c.part!==page||c.of!==2||c.text.length!==[13965,8768][page-1])throw Error("Chunk integrity");
text({t0,page,chars:c.text.length});text(c.text);text("END P038 PAGE "+page);
```
Keep original t0 from page 1. Do not reset the timing origin.

Final-call requirements: fetch P038 header line 1, assert frozen SHA, validate ledger via prepack-validator-v1.js logic (four nonempty fields per semantic row; numeric pointer membership, target evidence per row, complete target accounting, no cited/excluded overlap; specific exclusions in # UNLINKED); apply prepack-state-v2.js schema, origin explicitly user-reported Instant. Calculate elapsedMs immediately after validation; create_file candidate-results-v2/P038.json; report commit SHA, rows, unique evidence, covered/excluded, elapsed, publication and total, records/min and words/min. Report any interrupted/mode-changed run as untimed. Keep full semantic content, distinct observations, conditions, uncertainty and counterexamples. Do not optimize by discarding records or reducing recall.

Validator preflight on existing P007: exact reproduced validator logic returned identical stored result (25 rows, 445 evidence pointers, 65 covered, 5 excluded, 0 errors). Three injected faults (missing exclusions, foreign pointer, duplicate exclusion) all rejected. Fetch plus tests 702 ms. No new semantic extraction in this High round.

## Failure interpretation
If P038 succeeds, proceed to normal-size P008 on Instant with the same combined validation/publication path. If P038 still terminates without a concrete tool error, do not claim a technical outage or benchmark result. The remaining problem is turn execution reliability; use a new dedicated extraction conversation with this exact launch and protocol as its only operational context, or a separately authorized persistent execution environment. Neither has been tested here. Do not change model mode automatically.
