# V4 Instant benchmark: bounded reading and completion protocol

Supersedes only the benchmark retrieval/timing procedure, not extraction quality requirements or V4 append-only publication. Do not execute semantic extraction on High. User reports the active mode; the tools cannot independently identify model configuration.

## Known state
- P006: 80 targets (corrects earlier informal count of 76), 7,249 words, SHA 8db7c5e3008b5208739137f17214f0ae9adf5327. Previously exposed across turns/modes; salvage as an untimed candidate on Instant, not a clean benchmark.
- P007: 70 targets, 7,365 words, SHA 341bc282978587ef208b0afc92c6ecf13b0dc764. Only metadata and mechanical integrity statistics emitted in this High optimization round. Earlier exposure elsewhere cannot be ruled out.
- P006 and P007 are absent from candidate-results-v2/ when inspected. Recheck before writing.
- Mechanical test: both full JSONL packs fetched in parallel in 505 ms; headers fetched in parallel in 436 ms (separate operation). All checks passed: count/order of chunks, lengths, concatenated character count, unique target/context record set, pointer presence. These are connector wall times, not extraction times or model display completeness.
- P006 full-source emission previously truncated despite successful retrieval. Do not print full packs or header pointer maps.

## Exact benchmark sequence (P007 first)
1. In a single Instant turn, start a wall-clock timestamp with Date.now() before first source retrieval. Read the bounded page(s) using the code below. Keep all source text in model context. Do not end the turn between pages. No separate triage. No source display in High.
2. Use a single compact ledger across the whole pack: topic headers, four pipe-delimited fields; preserve distinct relevant propositions, scope, configuration, numerical values, versions, attribution, disagreement, exceptions and unresolved links. Use numeric evidence pointers. List exclusions with specific reasons in # UNLINKED. Do not infer missing context. Read every page before final validation.
3. Apply prepack-validator-v1.js, using frozen header, not a guessed target count. If structural errors occur, repair before publication. A structural pass is not semantic recall.
4. Calculate elapsedMs = Date.now() minus the original timestamp after validation, before publication. Save using prepack-state-v2.js schema and create_file exactly once at candidate-results-v2/P007.json. Record publication and total wall time separately in response; if needed keep append-only timing observation outside candidate-results-v2/. If interrupted or switched mode, set elapsedMs=null; never label resumed work a fresh benchmark.
5. Confirm commit SHA and report target count, covered/excluded, unique evidence, rows, elapsed through validation, publication time and total, plus records/min and words/min. Compare with V3 excluding publication for like timing scope. No claim that differing cohorts establish causality. Do not re-run semantic extraction in High; later High audit is a distinct step.
6. If any page is missing its end marker, retrieve that exact page separately and include recovery time. Never stop merely because output was truncated. Do not display both all text and a JSON-escaped duplicate. Use a bounded raw text result and one short metadata object.

## Tested read plan
P006 chunks: [11979,13755,13806,3664] chars. P007 chunks: [13985,13836,13766,842] chars.
P007 page sequence: chunk 1, chunk 2, chunks 3+4 (14,608 chars combined). P006: four separate chunks (3+4 exceed 16,000 chars). Page cap is a conservative character heuristic, not a guaranteed token bound. End markers are mandatory. Underlying material remains unchanged.

## Code Mode reader
Use this template once per page (change page indices only). The original timestamp is emitted on the first call; keep that exact value, do not reset between calls. For first page use first=1,last=1; next 2,2; finally 3,4. The immutable blob SHA is checked each time. This code reads the entire file internally and emits only the specified chunk slice, avoiding source-output truncation.

```js
const t0=Date.now();
const id="P007",first=1,last=1;
const expectedSha="341bc282978587ef208b0afc92c6ecf13b0dc764";
const r=await tools.mcp__GitHub__fetch_file({
 repository_full_name:"bugshootr/rengine-research",
 ref:"exp/h05-triage",
 path:"experiments/h05-triage/semantic-delta/prepacked-v2/"+id+".jsonl"
});
if(r.result.sha!==expectedSha)throw Error("Frozen blob mismatch");
const [h,...c]=r.result.content.split("\n").filter(Boolean).map(JSON.parse);
if(c.length!==h.chunkCount||!c.every((x,i)=>x.part===i+1&&x.of===h.chunkCount&&x.text.length===h.chunkLengths[i])||c.map(x=>x.text).join("").length!==h.encodedChars)throw Error("Pack integrity failure");
const page=c.slice(first-1,last).map(x=>x.text).join("");
if(first<1||last>c.length||first>last||page.length>16000)throw Error("Page bounds");
text({id,sha:r.result.sha,first,last,chars:page.length,totalPages:h.chunkCount,targets:h.targetIds.length,words:h.words,startMs:t0});
text(page);
text("END-OF-SOURCE-PAGE "+id+" "+first+"-"+last+" "+page.length);
```

The above uses raw text emission and omits the pointerMap from visible output. On final validation fetch header line 1 only. Use exact validator logic, and disclose if reproduced rather than run directly. The first call's timestamp is the timing origin; subsequent page startMs values are diagnostic only. Do not accidentally include previous-turn idle time in a valid fresh benchmark.

## Decision gate
V3 reference B: 379 records/115,466 ms = 196.94 records/min, excluding publication; source cohorts and exposure differ. P007 matching that rate would take about 21.3 seconds through validation. This is a comparator, not a guaranteed target. V4's principal demonstrated improvement is publication path reduction, not yet measured semantic inference speed. Before mass production, require completed fresh Instant benchmark, targeted source-first High audit, and explicit handling of material omissions. Continue candidate extraction on Instant only.
