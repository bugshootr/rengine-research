# H03 development benchmark and evaluation configuration

This extends the offline synthetic work with real inference on the owner-supplied H03 development sample. The 12 verified original bodies total 5,763 Unicode code points. All models operated on target bodies. Titles and ancestor bodies were excluded from extraction in this configuration. Context was available to the reviewer to interpret otherwise ambiguous target spans. No ancestor-only finding counted. Corpus, annotations, individual source IDs, predictions and server logs stay in private scratch storage. Only hashes, aggregate counts and runnable code appear in the repository.

One reviewer identified 22 scoped evidence units, including six manually flagged rare or easily lost units, before inspecting any model output. Each has one predeclared contiguous support span, one qualifier span and a stance. The reviewer found four pairs where differing contexts should both survive, zero direct contradictions under matching scope, and zero equivalent whole-document pairs among the 66 possible pairs. These development labels have no independent second reviewer. Recall for directly contradictory pairs and recall for document duplicates are undefined on this sample.

## Scoring and results

The strict evidence count requires one exact, source-linked proposal containing the full reference span. The qualifier count separately requires exact containment of the qualifier, and overlap counts flag partial evidence. Precision of source alignment is the share of emitted candidates resolving to exact offsets. Alignment is weaker than proposition support. For example, an exact product name can have the wrong relation, stance or role. The optional paragraph arm measures the pre-review support supplied in a returned passage. The figures come from [results.json](results.json).

| Arm | Full reference spans | Qualifier spans | Rare full spans | Scope contrasts with both full sides | Exact proposals |
| --- | ---: | ---: | ---: | ---: | ---: |
| Current review input, measured before inference | 22/22 | 22/22 | 6/6 | 4/4 | Input audit |
| GLiNER2.5-small | 0/22 | 1/22 | 0/6 | 0/4 | 50/50 |
| NuExtract 2.0 2B Q4_K_M, strict template | 0/22 | 0/22 | 0/6 | 0/4 | 2/2 |
| Union of raw GLiNER and NuExtract proposals | 0/22 | 1/22 | 0/6 | 0/4 | 52/52 |
| GLiNER plus original paragraph around each hit | 19/22 | 19/22 | 6/6 | 2/4 | 19/19 |
| Engine review export and import with NuExtract as its backend | 0/22 | 0/22 | 0/6 | 0/4 | 0 emitted |

Nine of twelve bodies are shorter than the engine's 80-word semantic dedup minimum. Engine document dedup with either lexical embeddings or the same local Model2Vec checkpoint emitted no links. SemHash found no document candidates at cosine thresholds 0.80, 0.90 or 0.95 across all 12 records. Exhaustive cosine maxima were 0.243 for lexical and 0.715 for Model2Vec. Zero links is consistent with the labeled negatives. The experiment has no positive whole-document duplicates and cannot rank recall.

On 52 exact extractor snippets, SemHash proposed 13 links at 0.80, including 10 exact-string links and three approximate links. Three links crossed bodies, two of them despite identical text referring to different evidence. Thresholds 0.90 and 0.95 each produced the same 10 exact-string links, two crossing bodies. Neither exact nor embedding-similar snippets were treated as claim equivalence. The links were recorded privately with endpoints, and no records, claims or source occurrences were dropped.

GLiNER proposed spans in 10 of 12 records and overlapped 15 of 22 labeled units, but mostly returned names, short modifiers or isolated actions. NuExtract had one record with two proposals, both outside the labeled support spans, and 11 valid empty results. The preliminary descriptive-key template returned one exact overlapping fragment and no complete evidence unit. That preliminary parser treated absent keys as empty, so the final adapter requires all five keys. Using the engine's actual review export and SQLite importer on the same local NuExtract model produced zero assessed records from a completed generation. The ordinary engine review backend was outside the authorized local-artifact set. The test only establishes the outcome of that engine–specialist pairing.

Expanding GLiNER hits to their original paragraphs recovered 19 labeled units, including all six rare units. Fourteen of 19 returned passages contained a full reference span. The expansion used 4,902 of the 5,763 body characters, about 85%. It omitted three units and one side of two scope-contrast pairs that the short current-engine excerpts kept. This arm routes original evidence to a reviewer and inherits the recall risk of selecting only hit paragraphs. The full body was preserved separately.

## Environment and dependencies

The runs used cloud Linux x86-64 on a Xeon Platinum 8573C with a two-CPU cgroup quota and 8 GiB limit, Python 3.13.5, two model CPU threads and no GPU. Timing includes model startup. CPU is user plus system time for the Python process and reaped child processes. Linux peak RSS for Python and the largest child are reported separately. The larger value is used as the model-process peak in the summary, since the two peaks need not coincide. No PC timing or Windows package validation was performed.

| Cloud arm | Wall time | CPU time | Peak process RSS |
| --- | ---: | ---: | ---: |
| Engine lexical offline excerpt and dedup | 0.13 s | 0.25 s | 28.4 MiB |
| GLiNER2.5-small | 12.26 s | 15.86 s | 1049.7 MiB |
| NuExtract 2.0 2B strict template | 56.01 s | 107.09 s | 1819.7 MiB |
| Engine review with NuExtract backend | 49.06 s | 93.56 s | 1783.5 MiB |
| Model2Vec + SemHash document run | 17.24 s | 17.53 s | 2391.5 MiB |
| Model2Vec + SemHash document and 52 snippet links | 10.68 s | 10.61 s | 2382.1 MiB |

The strict NuExtract and engine-review arms repeated with identical predictions using the final authenticated loopback settings. The engine review used one batch on these 12 bodies. The engine input batching cap is fixed at 2,400 estimated source-entry tokens for the holdout.

[artifacts.json](artifacts.json) records the approved upstream file revisions and hashes. The three weight hashes match the hub's metadata, and the llama.cpp archive hash matches the release's published digest. Only safetensors/GGUF weights, JSON tokenizer/model metadata and the verified CPU runtime archive were fetched. The two isolated CPython 3.13 Linux dependency locks record exact packages and allowed wheel hashes. Disk use excluding caches was approximately 966 MiB for the GLiNER environment, 290 MiB for its checkpoint, 78 MiB for the SemHash environment, 507 MiB for the Model2Vec checkpoint, and 1,000 MiB for the GGUF and unpacked runtime together.

The GLiNER2 2.2.0 package used the 74M boundary checkpoint GLiNER2.5-small, the CPU-oriented successor in the family. It loaded with Transformers 5.27.1. Transformers 4.57.6 failed on the checkpoint's list-form tokenizer metadata. That older Transformers version is also incompatible with Model2Vec 0.11.0's declared Hub dependency. SemHash 0.6.0 and Model2Vec 0.11.0 were run in their own environment. The hashes and setup are Linux-specific. Verify Windows CPU wheels, extract the pinned Windows llama.cpp build separately, and rerun while measuring working set and paging before estimating PC throughput.

The completed inference used local files, verified TLS for asset retrieval through the managed cloud proxy, offline hub flags, and llama.cpp bound only to loopback. The final reproducibility harness supplies an ephemeral local API token, disables the UI and restricts CORS. This token is local authentication for llama.cpp. No paid API was used.

## Reproduce privately

Set `H03` to the authorized sample path and `ART` to a private directory outside the checkout containing the artifacts indexed in [artifacts.json](artifacts.json). Stage and verify the referenced artifact hashes. Unpack the pinned llama.cpp archive into `$ART/llama`. Set `RUN` to a new private result directory. Use the existing managed proxy and TLS policy when installing the reviewed libraries. From this directory on the Linux cloud host:

```sh
uv venv --python python3.13 "$ART/gliner-env"
uv venv --python python3.13 "$ART/sim-env"
uv --system-certs pip sync --require-hashes --no-build --python "$ART/gliner-env/bin/python" gliner-lock.txt
uv --system-certs pip sync --require-hashes --no-build --python "$ART/sim-env/bin/python" sim-lock.txt

python3.13 test_h03.py -v
python3.13 run.py engine --corpus "$H03" --private-output "$RUN/engine.json"
"$ART/gliner-env/bin/python" run.py gliner --corpus "$H03" --model "$ART/gliner" --private-output "$RUN/gliner.json"
python3.13 run.py nuextract --corpus "$H03" --model "$ART/nu/NuExtract-2.0-2B-Q4_K_M.gguf" --llama-server "$ART/llama/llama-b13171/llama-server" --private-output "$RUN/nu.json"
python3.13 run.py engine-review --corpus "$H03" --model "$ART/nu/NuExtract-2.0-2B-Q4_K_M.gguf" --llama-server "$ART/llama/llama-b13171/llama-server" --private-output "$RUN/review.json"
"$ART/sim-env/bin/python" run.py model2vec --corpus "$H03" --model "$ART/potion" --private-output "$RUN/sim-doc.json"
"$ART/sim-env/bin/python" run.py model2vec --corpus "$H03" --model "$ART/potion" --predictions "$RUN/gliner.json" --predictions "$RUN/nu.json" --private-output "$RUN/sim-combined.json"
python3.13 aggregate.py --corpus "$H03" --reference "$RUN/reference.private.json" --engine "$RUN/engine.json" --gliner "$RUN/gliner.json" --nuextract "$RUN/nu.json" --model2vec "$RUN/sim-combined.json" --model2vec-documents "$RUN/sim-doc.json" --engine-review "$RUN/review.json"
```

Add `--nuextract-legacy` to the NuExtract command with a separate output path to reproduce the preliminary template. The private reference root has `units`, `scope_contrasts`, `direct_contradictions` and `document_equivalent_pairs`. Each unit needs a unique `id`, `source_id`, half-open `start` and `end` offsets for support, nested half-open `qualifier_start` and `qualifier_end` offsets, `rare` and a stance. Relation arrays consist of pairs of unit IDs, except document-equivalent pairs which use source IDs. Only the aggregate is suitable for publication.

## Freeze for the independent 48-record set

Use the committed [configuration](config.json), hashes, dependency locks and this code as one fixed development release. Run all scored arms. Keep GLiNER's 0.30 threshold and 90/65 word windows, NuExtract's final strict template at temperature zero and seed 42, its separate direct-review comparator, and all three SemHash thresholds. Keep the 0.90 threshold as the central similarity reporting point, with 0.80 and 0.95 as fixed sensitivity points. Use original paragraphs for the contextual extension with zero deletions by any link. The preliminary permissive template is diagnostic only. The development scorer treats overlap as diagnostic and requires exact spans for the primary endpoint.

Before receiving predictions for the 48, assign unit IDs, qualifiers, stance and relation pairs with independent annotators using authorized original bodies. Include known same-scope contradiction and equivalent pairs or report those endpoints as undefined again. Report separately the blinded semantic correctness and completeness of propositions. Reference spans in this pilot do not determine whether an extracted paragraph itself is a well-formed or complete answer. The current engine's ordinary local/general-model review and full-corpus replay remain separate unresolved comparisons. The completed development results support preserving source spans and testing links as review hints. They do not support using either extractor or SemHash to suppress records.
