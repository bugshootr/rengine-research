# Large-corpus semantic evidence benchmark

## Scope and input availability

Baseline revision `83a5552cd39f26a0bb09ea975d8a9713aa61f6d2`. The current engine baseline uses experimental keep-all selection, `llm.relevant_excerpt`, `llm.import_review` and `llm_cli.run_files`. Its standard direct review prompt allows up to six claims per source. Its quote check normalizes case, diacritics, whitespace and quotation marks. Production grouping includes document-level deduplication and Model2Vec where available. Claim-pair lexical scoring here is a component probe with the engine's bundled lexical embedder.

The H03 raw Reddrix import and original source text were unavailable in the cloud checkout and attachments. The frozen snapshot and subsequent enrichment notes were present. The snapshot reports a separate locally saved all-record audit and the research report describes 8,398 unique records, approximately 529,000 words and 7,743 eligible records without a semantic-review mark after the frozen working snapshot. The audit CSV is not the text corpus. H03 extraction, H03 recall and H03 target-PC throughput are unmeasured.

This experiment uses an explicitly synthetic paper-label workshop fixture. Its reference was authored independently of system outputs and previous H03 claims, by the same author who built the harness. It is an adversarial test fixture with 12 sources, 12 distinct reference units, 15 evidence occurrences, three singleton rare units, one opposing-claim pair, a duplicated quote with explicit copy attribution, a numerical qualifier pair, a speaker attribution, an empty body and a no-evidence source. It has no independent second human review. The batch workloads consist of 8,398 and 100,000 generated payload strings. Both can run offline against deterministic handlers.

## Cloud measurements

Measured on Linux x86-64, Intel Xeon Platinum 8573C, cgroup quota two CPUs and 8 GiB, Python 3.13.5. JSON files under [results/](results/) carry unrounded times and Linux process peak RSS. Times are single runs. They include local filesystem effects and are unsuitable for extrapolating Windows throughput.

| Input arm | Distinct spans available | Exact occurrences available | Rare units available | Both contradiction sides | Payload characters |
| --- | ---: | ---: | ---: | ---: | ---: |
| Current ranked review excerpt, lexical fallback, 2,500-char limit per source | 10/12 | 13/15 | 2/3 | 1/1 | 3,327 |
| Current 90-word segmentation, all passages | 11/12 | 14/15 | 2/3 | 1/1 | 5,402 |
| Full exact-source windows, 90 words and stride 70 | 12/12 | 15/15 | 3/3 | 1/1 | 5,403 |
| Ranked excerpt plus full exact-source windows | 12/12 | 15/15 | 3/3 | 1/1 | 8,730 |

These are pre-inference availability counts. The excerpt loses the fan-curl observation and rare cork-spacer workaround in the long fixture record. Current all-window segmentation normalizes a double space in the blue-ink quote. Exact windows recover 2 distinct units relative to the excerpt (+20% in count, +16.7 percentage points of coverage) for +62.4% payload characters. The union adds 61.6% over exact windows with zero span gain on this fixture. A boundary-crossing finding longer than the overlap can still be cut across windows. The component suite took about 12 ms and 13.5 MiB peak RSS.

The engine's normalized check accepted an accent/case/spacing alteration and rejected a verbatim three-word fragment because it requires four words. Both the engine check and a bare substring accepted a fragment beginning inside a word. The scorer therefore requires offsets, exact source text **and** independent adjudication of support, attribution, polarity, uncertainty and qualifiers. A valid substring alone cannot verify a claim.

At cosine thresholds 0.80 through 0.99 the engine lexical embedder linked one of three equivalent pairs. It missed both low-overlap paraphrase pairs and linked the 12-vs-21 numerical pair even at 0.99. The current lexical features omit standalone two-character tokens. The glossy-vs-matte qualifier pair also linked at 0.80. Both polarity-flipped pairs remained unlinked at those thresholds on this sample. These findings support a matched test of reversible candidate links with separate numeric and qualifier adjudication.

### Batch recovery

Both runners used the same deterministic response and JSON decoder, one logical item per engine answer file and llmbatch concurrency one. Engine times include constructing/checking per-item prompt files and importing saved responses on resume. llmbatch times include opening and parsing the JSONL checkpoint, with fsync enabled. The engine's typical multi-record prompt batches and normal SQLite import were outside this microbenchmark. Output files include different metadata. A resume here measures different work across arms.

| 8,398 items | Fresh wall / CPU | Warm resume wall / CPU | Peak RSS | Logical file bytes |
| --- | ---: | ---: | ---: | ---: |
| Existing answer files | 4.080 / 4.062 s | 0.264 / 0.263 s | 27,628 KiB | 542,540 |
| llmbatch | 3.771 / 1.269 s | 0.035 / 0.034 s | 20,360 KiB | 2,126,455 |

| 100,000 items | Fresh wall / CPU | Warm resume wall / CPU | Peak RSS | Logical file bytes |
| --- | ---: | ---: | ---: | ---: |
| Existing answer files | 13.483 / 13.390 s | 3.641 / 3.624 s | 169,632 KiB | 6,766,670 |
| llmbatch | 46.392 / 18.426 s | 0.480 / 0.479 s | 50,220 KiB | 25,622,802 |

At 100,000 items the fresh llmbatch run took 3.44× the existing runner wall time. Resume remained 86.8% faster and peak RSS was 70.4% lower. Logical sizes exclude filesystem allocation overhead. For the 200,000-file engine arm, a filesystem with 4 KiB allocation per small file could need about 0.8 GB for file contents plus metadata. Keep at least 1.5 GiB scratch space before repeating the 100,000-item comparison on Windows.

llmbatch was 7.6% lower in fresh wall time and 86.8% lower in resume wall time in this run. Logical file bytes grew 3.92×. Both issued zero handler calls on clean full resume and two calls when resuming with two of three items pending. Both reused stale output when prompt identity stayed unchanged. A versioned llmbatch ID forced reprocessing. A future adapter must reject duplicate IDs before work and include source, text, prompt/schema, model, method and input/normalizer version in the checkpoint key. The duplicate-ID test recorded two successes for a single llmbatch ID.

The engine marks a handler failure and can retry later. Malformed JSON and a torn answer file escaped as JSONDecodeError. llmbatch recorded errors separately from an actual empty extraction and retried the failed items while preserving success. For an injected torn trailing JSONL record, llmbatch reopened the intact prefix, accepted two more results in memory and reported both successful. A fresh reopen saw only the one pre-tear record and recomputed both later results. The malformed line stays in the file, so the reader stops there again. This is a reproducible durability failure at the tested revision. Visible checkpoint verification across a second restart is essential. The fault was injected on disk as malformed bytes. It does not characterize OS kill or power-loss behavior.

The engine regression subset ran 17 tests with 16 passed and one skipped for missing Model2Vec. Python 3.13 emitted unclosed SQLite connection warnings during the existing keep-all tests. Both scorer contract tests passed. The upstream pytest suite was unavailable in the current environments.

## Matched trials once prerequisites are available

| Controlled lane | Existing arm | Candidate and combination arms | Required result |
| --- | --- | --- | --- |
| Evidence extraction | Actual direct keep-all review and import. Also run the same direct model using full exact windows to isolate passage exposure. | GLiNER2, NuExtract, local-only ctxgraph, LangExtract (one pass and repeat), ContextGem with references. Test exact windows plus the best extractor, and union compact encoder results with direct LLM results using occurrence IDs. Unions retain divergent findings and may use a larger inference budget, measured explicitly. | Distinct supported units, source-level processing states, exact support, scoped contradiction pairs, rare units, cost and latency. Separate matched-model comparisons from specialist checkpoints with different models. |
| Candidate links | Engine Model2Vec with exhaustive candidate scoring on small sets and lexical fallback as a separate arm. | SemHash/Model2Vec at common checkpoint, EntropyGuard at common compatible vectors where possible, and a vector/model ablation if an adapter requires another encoder. Test pair retrieval then adjudication then combined with extraction. | Equivalent-link precision and recall, false merges by qualifier and polarity, chain merges, independent corroboration and original occurrence counts. Never remove originals during the test. |
| Recovery | Existing answer files with usual batching and separately with one file per record. | llmbatch, Ondine deterministic handler. Add FlashQDA integrated resume and the leading extractor with the leading runner only after recovery passes. | Clean resume, interrupted process, torn state, repeated restart, malformed/empty outcomes, duplicate and changed IDs, failed-item retry, durable valid outputs and duplicate handler calls. |
| Pipeline and human review | Existing direct extraction, canonical export and manual adjudication. | DocETL static split/map, Fenic typed extraction, FlashQDA thematic extraction, Exegete blind quote adjudication. Also test pipeline plus reversible links with full source IDs. | Measure integrated evidence recovery on the same frozen inputs and synthesis questions. Measure Exegete separately by reviewer time, agreement and corrections with counterbalanced review order. |

Freeze the authorized local H03 export before trial. Obtain exact source IDs, parent/thread mapping, title/body text, source provenance and screening status, plus the frozen snapshot and the original question. Preserve UTF-8 bytes and SHA-256 per source and for the manifest. Run on a new output directory. Freeze a development set and a thread-separated evaluation set. Include a random stratum and prespecified tail strata for rare, contradictory, low-keyword, cross-turn, attributed and scoped findings. Use two reviewers working from original sources before seeing engine outputs, with disagreements resolved by a third adjudicator or explicit consensus. Do not derive gold solely from the old enrichment results. Capture separate actual occurrences for copied and corroborating sources. Pool previously unknown candidate findings in blinded second-pass review and report them separately before a pooled score.

Start with 48 labeled evaluation records across the strata and a disjoint 12-record development sample. Give each arm identical source IDs, objective, allowed context and versioned schema. Set the model, temperature, output cap, retries, threads, context size, maximum concurrency and deadline in the run manifest. Measure tokens with the actual tokenizer. As a provisional per-arm single-pass allocation, 48 records × (300–1,200 input and 150–450 output tokens) is about 21.6–79.2k tokens before retries. Whole-H03 proxy arithmetic uses 529k words × 1.3–1.8 tokens/word, plus 150–500 input prompt and 150–450 output tokens per 8,398 records. That is roughly 3.2–8.9M total tokens per arm before overlap, synthesis or retries. Use measured lengths, prefill and decode rates from the pilot to estimate total runtime separately. Approval for a local model and dependencies or equivalent approved model quota, and the authorized export, are required before execution. See [dependency prerequisites](DEPENDENCIES.md) for per-candidate details.

For full-engine replay, hold retrieval and corpus constant, then compare evidence-to-answer fulfillment with source-linked synthesis and equal budgets. Report absolute counts, paired differences and thread-bootstrap intervals, plus per-stratum regressions and quality against compute budget. Use a separate live discovery experiment only if the network and quota rules authorize it. Require no lost eligible record accounting and no silent contradiction or rare-unit loss before proposing an integration. No integration decision is supported by the completed runs.

## Reproduce

From the repository root with Python 3.13, or supply full script paths from elsewhere. Use an existing reviewed checkout of llmbatch at commit `74e26318403e4694cb7aaff57c03ea7342abcd99`.

```text
python experiments/semantic_evidence/test_benchmark.py -v
python experiments/semantic_evidence/benchmark.py
python experiments/semantic_evidence/batch.py --arm baseline
python experiments/semantic_evidence/batch.py --arm llmbatch --llmbatch-source PATH_TO_CHECKOUT/src
```

Run the engine regression subset from `experimental/tests`.

```text
python -m unittest -v test_components.TestLLM test_components.TestLLMRunFiles test_components.TestEmbeddings.test_lexical test_components.TestEmbeddings.test_adaptive_relevance_rejects_other_topic test_components.TestScreen test_keepall
```

Add `--count 100000` to each batch command for the larger run. The scripts use scratch checkpoints and the two batch runners are measured in separate processes. The fixture corpus SHA and reference SHA are printed in the component result. Peak RSS is emitted directly on Linux. For Windows capture runner/model working set externally.

For independent extraction scoring, retain raw tool output locally and align it to `--corpus`, `--reference` and `--predictions` JSON inputs. The corpus uses the fixture's objective and source ID/text format without fillers. Reference items follow [reference.json](reference.json). Predictions are an array of per-source rows. Each row has an `id`, a `state` from `succeeded`, `empty`, `failed` and `pending`, and an optional `claims` array. Use `succeeded` for nonempty proposals and `empty` for a valid successful zero-result output. Missing rows count as pending. Each adjudicated claim has `unit` when matched, `quote`, zero-based half-open Unicode code point offsets `start` and `end`, and reviewer-judged `context_ok`. Preserve the original proposition, source and claim IDs in the adapter's raw result artifacts. Expected supporting text is a unique contiguous span in each source. Claims must provide an exact span containing the expected reference span to contribute to the strict score. Preserve counterexamples and novel items for review. Only a reviewer-approved `adjudication: "novel_supported"` and exact span enters the novel pool. Known-supported precision uses all proposals as its denominator and repeated per-unit claims do not inflate recall. Keep private corpus text and raw outputs out of GitHub.
