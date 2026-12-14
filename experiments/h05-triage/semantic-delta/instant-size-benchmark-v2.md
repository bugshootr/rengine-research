# Revised Instant extraction / batch-size benchmark v2

Status: candidate only, after High audit v1. Keep v1 immutable. Read common research objective and codec legend in instant-benchmark-v1.md. Use mode 2 input codec and grouped line ledger for every run. No prior global ledger on extraction path. No separate AI triage.

Add these two concise mandatory checks to the common extraction prompt:
1. Bind each result, number, failure, condition and caveat to its actual speaker/product/configuration/version/workload. Do not assign orphan quantities to nearby products. Split a row when independent outcomes could be read as applying to all configurations.
2. Before returning, scan numbered source segments against your findings for omitted distinct useful details within already-cited records. Citation presence alone is not coverage. Preserve unresolved requirements, exceptions and negative results; keep uncertain statements explicitly attributed.

Return the same grouped line ledger and UNLINKED accounting as v1. Do not add a separate per-record relevance stage. Validate numeric evidence against canonical pointer-index.jsonl membership for target IDs, not merely bracket regex; bracket literals may be PIDs or other numbers. Keep source fetch, extraction and structural validation timing boundaries consistent; report additional audit timing separately. No tokenizer claim without measured tokens.

## Frozen size test
Use instant-size-cohorts-v2.json (8 disjoint subcohorts, 525 H03-pending records; prior pilot exposure not comprehensively ruled out). Suggested ABBA: small S1 and S2 separately; large S3+S4 in one extraction; large S5+S6 in one extraction; small S7 and S8 separately. Both conditions use same revised prompt and representation. Total small 260 records, large 265 records. Each arm uses whole threads, no external attachments, comparable source word volume approximately (small 14113 whitespace words; large 13634). For larger runs retain all evidence and account every target. Do not reduce source coverage to fit size. If a batch exceeds output/context limits, record failure and split; include retry cost. Validate each result and save immediately.

Compare cumulative elapsed/record and useful supported distinct units/min after High audit; material omissions and attribution flags are separate quality measures. Content densities differ and same-context tests are not independent; report exploratory results. If larger batches are faster with comparable audited quality, test another size; otherwise retain smaller size. No production changes or automatic global merging.
