# H03 frozen evaluation: coordinator scoring (2026-12-13)

Scope: separate 48-record, thread-separated evaluation set. No tuning or changes to the frozen extraction configuration. Scored owner-supplied private prediction archive against the previously prepared provisional reference. Raw sources, predictions, and labels remain private. All 48 source text hashes and all eight prediction/measurement file hashes in the supplied operational manifest matched. Corpus SHA-256: 111159d083da8ee370b43f85499299aa97b19981548f5e53c25c3f7d4e11cc76. Reference SHA-256: fbf297ede7ddbbe23d7f3f814c209674201767b713ec98cc89c9acb4ff2ed5ad. Archive reports frozen commit 494ab9a1f6956b0356bc54aabae233f390cff160. This is a separate scoring pass, not an independent rerun of the models or an independent verification of cloud execution/network traces.

Reference: 87 candidate information units, 33 reviewer-flagged rare/easily missed units, nine scope-contrast pairs, 33 positive records and 15 without labeled relevant units. Single AI reviewer before holdout predictions, not independently adjudicated or exhaustive human gold. No confirmed same-scope contradiction pairs or equivalent whole-document pairs; those recall endpoints are undefined. Some spans contain several sentences to preserve qualification. Full span containment is an input/evidence availability endpoint, not semantic extraction correctness or final answer quality.

| Arm | Full reference spans | Qualifier spans | Rare full spans | Scope contrasts both sides | Exact / unique proposals | Characters |
|---|---:|---:|---:|---:|---:|---:|
| Full original bodies (oracle availability, not model run) | 87 | 87 | 33 | 9 | N/A | 26946 |
| Current lexical review excerpts (pre-inference) | 85 | 85 | 32 | 9 | N/A | 26079 |
| GLiNER2.5-small | 0 | 11 | 0 | 0 | 209/209 | 2720 |
| NuExtract 2.0 2B Q4_K_M | 3 | 5 | 2 | 0 | 26/28 | 1328 |
| Union of raw proposals | 3 | 15 | 2 | 0 | 230/232 | 3977 |
| GLiNER hits expanded to original paragraphs | 81 | 83 | 32 | 9 | 87/87 | 21686 |
| Existing review workflow with NuExtract backend | 0 | 0 | 0 | 0 | 0/0 | 0 |

Unique proposals are keyed by source ID, start, end, quote and category, consistent with the frozen aggregate scorer. Union raw count 237 (235 exact); five repetitions removed. GLiNER overlapped 71 reference units, but contained none completely. NuExtract had 39 empty records, including 24 of 33 with labeled evidence; two proposals lacked exact offsets, and two exact proposals contained the three complete reference spans. GLiNER produced proposals on all 33 labeled-positive records (43 total); this does not establish semantic completeness. Paragraph expansion had 57 of 87 passages containing at least one full reference span. Compared with current excerpts, it recovered two previously omitted units but lost six others, net -4, reducing characters 16.8%. Full original bodies would add only 3.3% characters to current excerpts on this sample and expose all 87 reference spans; do not generalize to all H03. Existing engine + NuExtract failed all 48 imports (JSONDecodeError; one length termination). Ordinary generalist review backend untested. No final-answer evaluation or full blinded semantic precision adjudication performed.

Dedup: 1,128 document pairs, no labeled positive equivalence pairs. SemHash at .80 generated three document links between different texts/experiences; at .90/.95 zero. Existing document dedup no links. Of 235 exact input snippets, at .90 SemHash linked 56, including 21 cross-source links and 45 exact-string links (categories overlap); .80: 68, 34 cross-source, 42 exact; .95: 52, 19 cross-source, 48 exact. Similarity and identical strings cannot establish semantic claim equivalence. No automatic deletions; need separate adjudicated positive/negative claim-pair benchmark.

Cloud measurements, reported by supplied archive (Linux, two CPU quota, 8 GiB limit; includes startup; peak of individual processes, not simultaneous whole-machine RSS):
| Arm | Wall s | CPU s | Max process MiB |
|---|---:|---:|---:|
| Current lexical offline | 0.216 | 0.272 | 30.2 |
| GLiNER | 30.006 | 37.516 | 1021.0 |
| NuExtract | 308.666 | 547.412 | 1966.9 |
| Existing review + NuExtract | 244.105 | 444.667 | 1985.8 |
| SemHash/Model2Vec documents | 8.376 | 7.985 | 2378.1 |
| SemHash/Model2Vec combined | 8.273 | 7.775 | 2378.6 |

Network note from Codex describes a narrow previous owner-approved exception for artifact downloads; the evaluation reports no additional downloads and only loopback application destinations. This is reported provenance, not independently verified authorization history. No network changes or new execution authorization in this document.

Decision proposal: do not adopt the tested compact models as standalone extractors or hard screening gates. Keep their results as negative/diagnostic evidence. Do not select or reject SemHash globally based on a negative-only document sample. Next priority: direct generalist LLM review against full exact source bodies/windows, then LangExtract/ContextGem on the same approved backend, matched budgets, schema, and disjoint evaluation. Freeze new arms before any new holdout; this 48-record set is now exposed and no longer a fresh holdout for tuning. Distinguish evidence-span exposure, correct propositions, distinct usable units, and source-linked synthesis. Test batch recovery and dedup separately. Further model downloads or backend use require authorization under HANDOFF. No Windows measurements, no full-corpus run, no changes to validated/ or frozen earlier reports. Do not merge/adopt without owner decision.
