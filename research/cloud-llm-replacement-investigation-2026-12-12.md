# Alternatives to expensive cloud LLM operations in autonomous research

Date: 2026-12-12
Branch: `research/cloud-llm-alternatives-2026-12-12`
Baseline: `bugshootr/rengine-research`
Baseline revision: `0bf206244c18c`
Previous technical comparison: `research/technical-engine-comparison-2026-12-12.md`

## Scope, evidence and boundaries

This is a source-and-evidence survey for reducing Claude/Codex dependence in rengine-research. It
does not modify the validated or experimental engines, does not install dependencies or models,
does not run paid APIs and does not consume LLM or search quota.

Evidence classes:

- **Measured in rengine**: repeated offline replay or benchmark output committed in this repository.
- **Measured by the candidate**: a repository or paper reports a result, but it has not been
  reproduced against rengine.
- **Developer-reported**: marketing, README or project claims.
- **Estimated**: hardware, throughput or token-savings projections with assumptions stated.
- **Not established**: no comparable result found.

Sources inspected:

- validated implementation and benchmark corpus;
- experimental implementation and experiments;
- open PR branches 1-10;
- latest technical-engine-comparison report;
- exact GitHub source for the candidates listed below.

Important: no candidate is assumed compatible with Windows CPU-only execution until a wheel,
ONNX export or direct CPU implementation has been matched to rengine.

## Executive result

The cheapest low-risk stack for the owner's Ryzen 7 7700, 15 GB RAM and no GPU is:

1. **Keep trafilatura** for extraction. It remains the measured winner on rengine/WCXB-style
   comparisons. Optional recall mode is slightly faster and slightly better, but not yet a clear
   full-engine gain.
2. **Use sentence-aligned 90-word passages** instead of rengine's shifted/fixed overlap windows.
   In the E2 replay, it improved an independent cross-encoder gold passage measure by 8.4 points,
   and semchunk was not distinguishable enough to justify its dependency.
3. **Keep the MiniLM/BGE reranker as ranking, not elimination**. Rengine's 837 AUC result used
   MiniLM and beat embeddings. Existing data should be replayed before changing cutoffs.
4. **Add deterministic number and negation checks** only as warnings or escalation signals. They
   are cheap and can catch artificial numerical/negation alterations, but they are not claim
   verification.
5. **Do not adopt mDeBERTa-v3 NLI as a claim gate**. The measured mDeBERTa run false-flagged
   71% of stored claims in quote-only mode and failed the predeclared 60% catch / 10% false-alarm
   rule.
6. **Benchmark proofpath-style ONNX NLI and MiniCheck only on human-labelled claims**. The existing
   mDeBERTa experiment does not support a conclusion about newer/better NLI models.
7. **Use few-shot static or SetFit classifiers** for source-screening labels after an independent
   calibration set is available.
8. **Use a local 1-9B model only for bounded JSON, query and claim-extraction roles**. Use
   cloud/stronger local models for synthesis and unresolved contradictions.
9. **Use exact extractive compression and caching before lossy prompt compression**. The repository
   already has a 2500-character passage budget and exact quote store. LLMLingua remains a later
   cloud prompt optimization experiment.

The largest measured source-quality gain is already from **keep-all screening plus reranking**
in the E8 replay: useful-source F1 rose from 0.568 in the validated arm to 0.939 in
keep-all-ranked screening. This is not evidence that one model is superior, but it establishes
that retrieval/selection policy is more important than simply adding a new cloud model.

## Current expensive operations

The validated engine's LLM surfaces are concentrated in:

- `validated/rengine/llm.py`: screen/review/synthesis prompts and batched JSON import.
- `validated/rengine/llm_cli.py`: Claude/Codex provider, cache accounting and retry.
- `validated/rengine/screen.py`: source scores and screening decisions.
- `validated/rengine/audit.py`: audit and review workflows.
- `validated/rengine/score.py`: source relevance/credibility/information assessment.
- `validated/rengine/coverage.py`: passage-level conceptual coverage.

Measured representative cost:

| Run | LLM input tokens | Cached input | Output tokens | LLM time |
|---|---:|---:|---:|---:|
| Creatine | 241k | 82k | 57k | 21 min |
| Standing desks | 146k | 49k | 35k | 12 min |
| Heat pumps | 208k | 73k | 49k | 17 min |

The existing report correctly counts cached input separately, but quota consumption is provider-
and CLI-specific and cannot be inferred solely from tokenizer counts.

## Open experiments already performed

### E2 passage splitting

Measured on the Ryzen 7 7700/15 GB/no-GPU PC:

| Splitter | G1 cross-encoder gold held | Change vs current |
|---|---:|---:|
| Current 90-word window | 44.7% | baseline |
| 35-word shifted control | 42.0% | -2.7 |
| Sentence-aligned 90-word | 53.1% | +8.4 |
| semchunk | 55.6% | +10.9 |
| semchunk with overlap | 48.7% | +4.0 |

Sentence-aligned and semchunk are both materially better than the fixed window; they are
statistically close to each other. Sentence alignment is the low-dependency default.

### E3 local entailment

Measured with mDeBERTa-v3-base-mnli-xnli:

- 339 MB model
- 813 MB peak RSS
- 40.7 pairs/second in the local run
- 71% false flags on stored "assumed supported" claims
- 80.1% catch rate on synthetic number/negation/other-quote alterations
- 9.5% false flags for a deterministic number/negation warning

The mDeBERTa gate is rejected. The free number/negation combination met the trigger by
construction, not because it understood entailment.

### E4 extraction

On held-out WCXB:

| Extractor | Overall F1 | Relative to trafilatura |
|---|---:|---:|
| Trafilatura current | 0.865 | baseline |
| Trafilatura recall | 0.871 | +0.5 point |
| Resiliparse | 0.802 | -6.3 points |
| readability-lxml | 0.768 | -11.2 points |

Resiliparse was 12-15x faster for extraction, but the engine's actual cost is network retrieval
and the quality loss is too high. This is a no-go for replacement or parallel main extraction.

### E7/E8

E7 data is a replay/long-run measurement, but stopping behavior did not demonstrate a simple
query-count rule without independent real-world recall labels.

E8 pooled gold replay shows:

| Arm | Useful-source recall | Useful-source F1 |
|---|---:|---:|
| validated | 40.0% | 0.568 |
| validated plus PubMed fix | 43.5% | 0.602 |
| heuristics only | 57.0% | 0.708 |
| keep all screened | 95.4% | 0.939 |
| top 100 reranker | 49.1% | 0.657 |
| top 100 fusion | 50.4% | 0.667 |

The top-100 arms reduce recall and absolute useful sources; keep-all is the stronger result.

### E10 intrinsic quality

An offline probe of 725 stored documents found datatrove's Gopher/C4/FineWeb filters unsuitable
as source-quality gates:

- academic pass all 4: 8.0%;
- forum pass all 4: 12.2%;
- 59 of 65 academic documents with stored evidence >=7 failed at least one filter;
- stored source-aware quality scores did not separate pass/fail documents by depth/evidence.

This rejects generic web-pretraining filters for rengine's source corpus.

## Task-by-task replacement matrix

| Operation | Deterministic candidate | Small neural candidate | Local general-LLM role | Hybrid cloud escalation | Best current decision |
|---|---|---|---|---|---|
| Research planning | intent matrix, query templates, keyword decomposition | SetFit 100-300M for intent classification | 3-9B JSON/subdirection generation | small cloud if ambiguity or novel topic | Deterministic baseline; local 3-9B optional |
| Query generation | templates, operators, dedup, provider routing | T5/BART query variation models where available | 3-9B with strict JSON | cloud only for low-yield gaps | Deterministic + local 3-9B |
| Semantic relevance | calibrated embeddings, lexical BM25 | bge-base 100M, bge-small, Model2Vec 8-64M | 3-9B labels only on uncertain pairs | cloud only for disputed top sources | Existing embeddings plus reranker |
| Intrinsic quality | length, sentence structure, structure, self-reference, numeric integrity | fine-tuned SetFit/Model2Vec, HHEM, AlignScore | 3-9B rubric classification | cloud for conflict/risk | Specialized classifier after independent labels |
| Misleading/promotional content | CTA/affiliate/sponsored/word-list/clickbait heuristics | SetFit/Model2Vec trained on labelled rengine data | 3-9B classification | cloud for persuasive contested text | Deterministic + few-shot classifier |
| Logical flaw | number/negation/causation/scope regex, sample-size and time checks | mDeBERTa NLI/AlignScore/MiniCheck | 3-9B for argument extraction | cloud only for unresolved inferences | Deterministic first; NLI candidate not adopted yet |
| Claim extraction | regex, sentence split, claim-like-score | GLiNER/SetFit-style span classifier | 3-9B JSON extraction | cloud for complex compound claims | Sentence alignment + local 3-9B |
| Claim verification | exact quote and identifier checks | MiniCheck, proofpath NLI, AlignScore | 3-9B judge on only ambiguous pairs | strong cloud as tiebreaker | Local specialized gate; human/NEI abstention |
| Contradiction detection | number mismatch, negation, dates, populations | mDeBERTa/DeBERTa/AlignScore | 3-9B pair classifier | cloud for domain reasoning | Pair construction locally, cloud escalation |
| Semantic deduplication | MinHash, RapidFuzz, URL/title normalization | static embeddings + cross encoder | 3-9B not needed | none | Deterministic + static embeddings |
| Information clustering | MinHash, BM25, MMR, greedy embedding clusters | BGE/Model2Vec embeddings | 3-9B topic naming only | optional cloud topic refinement | Existing embedding clustering |
| Context compression | fixed/sentence-aligned excerpts, exact offsets | LLMLingua-2, semchunk (already tested), sentence encoders | 3-9B extractive summarization | cloud only for report synthesis | Sentence-aligned exact excerpts |
| Evidence synthesis | coverage matrix and claim ledger | 7B specialist checkers only | 7-9B synthesis | cloud for final report | local intermediate; selective cloud final |
| Report generation | templates, citations, tables, deterministic assembly | 7B local reporter | 7-9B first draft | stronger cloud for prose/contradictions | deterministic + small local + selective cloud |

## Ranked candidate implementations

### 1. BM25S

- Repository: <https://github.com/xhluca/bm25s>
- Exact implementation: `bm25s/` Python and NumPy/SciPy backend.
- License: MIT.
- Role: sparse query/result ranking.
- CPU/RAM: low; Python/NumPy; no GPU requirement.
- Strength: fast local baseline and no model weight.
- Weakness: lexical only; no synonym/word-order reasoning.
- Integration: low.
- Cloud savings: substantial only if it replaces embedding or reranker calls, not cloud synthesis.
- Verdict: **Worth benchmarking** alongside rengine BM25/lexical fallback.

### 2. datasketch

- Repository: <https://github.com/ekzhu/datasketch>
- Exact implementation: MinHash, LSH and Jaccard APIs.
- License: MIT.
- CPU/RAM: low.
- Role: candidate generation for near duplicates.
- Weakness: configurable threshold may over/under-group republished articles.
- Integration: low.
- Benchmark: rengine should test exact/near/semantic duplicate classes, not only all duplicate text.
- Verdict: **Worth adapting** for MinHash candidate generation before existing semantic confirmation.

### 3. RapidFuzz

- Repository: <https://github.com/rapidfuzz/RapidFuzz>
- License: MIT.
- Role: title, URL, author and DOI string matching.
- CPU/RAM: very low.
- Speed: C++ extension; batch throughput should be high on CPU.
- Weakness: can miss paraphrases and can falsely match short titles.
- Integration: low.
- Verdict: **Worth adapting** to normalized source identity, not hard source rejection.

### 4. FlashRank

- Repository: <https://github.com/PrithivirajDamodaran/FlashRank>
- Exact implementation: `flashrank/Ranker.py`
- License: Apache-2.0 for the repository.
- Models: TinyBERT ~4 MB, MiniLM ~34 MB, rank-T5 ~110 MB, Zephyr 7B GGUF optional.
- CPU: default ONNX models require no Torch/Transformers.
- RAM/VRAM:
  - TinyBERT/MiniLM: estimated few hundred MB CPU RAM.
  - Rank-T5: ~300-500 MB CPU RAM estimated.
  - Zephyr 7B: several GB CPU RAM, no GPU required for GGUF but slow.
- Independent benchmark: repository has little detailed throughput data; developer claims and
  zero-shot IR references are not rengine measurements.
- Strength: low dependency, Windows-friendly ONNX.
- Weakness: TinyBERT may reduce complex passage discrimination; 512-token limit.
- Integration: low-medium.
- Verdict: **Worth benchmarking** against rengine's current MiniLM/BGE reranker.

### 5. BGE reranker and FlagEmbedding

- Repository: <https://github.com/FlagOpen/FlagEmbedding>
- License: MIT.
- Candidate models: bge-reranker-base, bge-reranker-large, BGE-M3, BGE v2 multilingual.
- CPU/RAM:
  - base: several hundred MB RAM; 278M-class parameters.
  - large: likely 1-2 GB RAM depending quantization/runtime.
  - M3 reranking: heavier and slower.
- Independent benchmark: strong public BEIR/other IR results, but most are not web-research
  source quality.
- Strength: bilingual/multilingual relevance and high-quality cross-attention.
- Weakness: model license and weights must be checked separately; CPU speed lower than TinyBERT.
- Integration: medium.
- Verdict: **Worth benchmarking**. It may complement or replace rengine's existing MiniLM for
  order-only ranking.

### 6. Model2Vec

- Repository: <https://github.com/MinishLab/model2vec>
- License: MIT for repository; inspect each pretrained model card.
- Exact implementation: `model2vec/`, static dense/sparse lookup and classifier.
- Models:
  - blink-8M ~7.7M / ~30 MB
  - blink-multilingual-64M
  - shimmer sparse ~76k / under 1 MB
- CPU/RAM: deliberately low, no Torch/Transformers for inference.
- Speed: developer claims up to 30,000x on CPU for static encoding; independent rengine
  throughput is absent.
- Quality: developer reports close to MiniLM in some 26 classification datasets and sparse
  retrieval benchmarks.
- Weakness: static embeddings lose context and are weak on negation, logical scope and niche
  terminology.
- Integration: low.
- Verdict: **Best CPU fallback** for bulk clustering, high-volume classification and sparse
  retrieval; keep it secondary to contextual reranking.

### 7. SetFit

- Repository: <https://github.com/huggingface/setfit>
- License: Apache-2.0.
- Exact implementation: `setfit/`, small sentence-transformer classifier.
- Resource:
  - backbone 22-110M typical;
  - few-shot training can run CPU;
  - fastonnx examples exist.
- Quality: developer/paper claims strong 8-example-per-class performance versus large models.
- Independent benchmark: broader few-shot benchmark evidence exists in the paper, but not
  rengine's source-quality classes.
- Weakness: domain shift and hidden popularity cues in labels.
- Integration: medium.
- Verdict: **Worth benchmarking** only with origin-blind, hand-labelled rengine categories.

### 8. mDeBERTa-v3 NLI

- Model/reference: `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`
- Repository candidate: proofpath implementation uses cross-encoder NLI.
- License: repository and model terms must be checked separately.
- Model: ~339 MB quantized in rengine E3; 813 MB peak RSS.
- Measured speed: 40.7 pairs/sec on CPU in rengine E3.
- Measured quality: fails the 60% catch / 10% false-alarm gate.
- Weakness: framing/context causes false neutrality; poor numerical and contradiction handling.
- Verdict: **Rejected in its current rengine application**. Retest as a second model only if a
  materially better model or claim extraction format is introduced.

### 9. proofpath

- Repository: <https://github.com/Yigtwxx/proofpath>
- License: MIT for repository.
- Exact implementation:
  - `src/proofpath/entailment.py`
  - `src/proofpath/profiles.py`
  - `src/proofpath/numerics.py`
  - `src/proofpath/model_gate.py`
  - `src/proofpath/pipeline.py`
- Default model:
  - cross-encoder/nli-deberta-v3-base
  - 244 MB declared model profile
- Accurate model:
  - MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli
  - 643 MB
  - proofpath reports macro-F1 0.697 vs 0.580 on SciFact dev in its bake-off.
- CPU: ONNX, dynamic int8/AVX2 and no Torch/Transformers.
- RAM:
  - default: estimate 1-2 GB peak.
  - accurate: estimate 2-4 GB peak with 15 GB RAM machine.
- Hardware:
  - default CPU only.
  - accurate CPU 15 GB feasible only under limited batch.
- Independent benchmark: SciFact bake-off is a candidate's reported benchmark, not rengine-independent.
- Strength: abstention states, numerical rules, exact citation passages and consent for model download.
- Weakness: academic citation orientation and English-only limitation.
- Verdict: **Worth benchmarking**, especially for claim support, but never as a truth oracle.

### 10. MiniCheck

- Repository: <https://github.com/Liyan06/MiniCheck>
- License: Apache-2.0 for code.
- Exact implementation: `minicheck/minicheck.py`, `minicheck/inference.py`.
- Models:
  - MiniCheck-RoBERTa-Large ~355M
  - MiniCheck-DeBERTa-v3-Large ~435M
  - MiniCheck-Flan-T5-Large ~770M
  - Bespoke-MiniCheck-7B
- CPU:
  - 355M/435M/770M may fit 15 GB RAM with quantized or CPU limits.
  - 7B is poor as a 15 GB CPU-only default.
- VRAM:
  - 355M/435M: 1-3 GB likely.
  - 770M: 3-6 GB in FP16/INT8.
  - 7B: 8-12 GB minimum plus context; 16-24 GB more practical.
- Developer benchmark: claims flan-t5-large reaches GPT-4 on LLM-AggreFact and Bespoke-7B is SOTA.
- Independent benchmark: LLM-AggreFact is public and broad, but domain transfer and RAGness
  need rengine testing.
- Throughput: repository claims >500 documents/minute with the 770M and 7B on an A6000 (48 GB).
  This is not measured on rengine hardware.
- Weakness: sentence/chunk support, model licenses, Bespoke commercial terms.
- Verdict: **Top specialized benchmark candidate** after proofpath.

### 11. AlignScore

- Repository: <https://github.com/yuh-zha/AlignScore>
- License: MIT.
- Exact implementation: `alignscore/AlignScore`.
- Checkpoints:
  - base RoBERTa 125M
  - large RoBERTa 355M
- CPU: base feasible on 15 GB RAM; large feasible with limited batch.
- Developer benchmark:
  - base: SummaC 87.4, TRUE 82.5, other-datasets average 44.9.
  - large: 88.6, 83.8, 49.3.
- Strength: multiple 4.7M-example alignment tasks, sentence/chunk support.
- Weakness: old PyTorch 1.12 setup, spaCy dependency, English-oriented, checkpoint/code licensing
  details need audit.
- Verdict: **Worth benchmarking** as a second opinion. It is a research metric, not a substitute
  for source retrieval or contradiction resolution.

### 12. MiniCheck + LLMLingua combination

LLMLingua is not a verifier. It is a way to reduce final-context cost. It should sit after exact
passage selection and only preserve:

- claim;
- exact quote;
- source ID/date/type;
- negation/number tokens;
- uncertainty/caveat sentences.

This avoids lossy compression of evidence. The repository is MIT. LLMLingua-2 is faster but must
be evaluated for dropped negative/number/qualifier tokens.

### 13. semchunk

- Repository: <https://github.com/isaacus-dev/semchunk>
- License: MIT.
- Role: semantic boundary-aware split.
- In rengine E2: +10.9 G1 points vs current, 0.36 sec split 150 docs.
- Verdict: rengine's sentence-aligner gave +8.4 and tied within uncertainty. **Already
  implemented more effectively enough** that adding semchunk is unnecessary until
  quote-preserving coverage is independently labelled.

### 14. datatrove

- Repository: <https://github.com/huggingface/datatrove>
- License: Apache-2.0.
- Role: corpus filtering/dedup at scale.
- E10 result: generic pretraining filters misclassify academic and forum sources.
- Verdict: **Unsuitable as source quality filter**. Use only for local corpus cleanup and cache
  dedup with source-aware thresholds.

### 15. SetFit/Model2Vec static classifier combination

This is the best low-resource intrinsic-quality architecture:

- Model2Vec/SetFit creates 8-64M or 22-110M embeddings.
- Add a small classifier for:
  - promotional;
  - first-hand experience;
  - summary;
  - method/result;
  - unsupported assertion;
  - evidence quality.
- Train only on origin-blind independent labels.

CPU-only throughput is the main advantage. A GPU is unnecessary for inference at this scale.

### 16. llama.cpp local general-purpose

- Repository: <https://github.com/ggml-org/llama.cpp>
- License: MIT.
- Role: Windows CPU/GPU local inference for query, claim and synthesis models.
- 15 GB RAM CPU:
  - 1-3B Q4: feasible.
  - 3-4B Q4: feasible at limited context.
  - 7-9B Q4: feasible but slow, 8-10 GB RAM plus context likely.
- 8 GB VRAM:
  - 1-4B full Q4/KV reasonable.
  - 7-8B partial offload; CPU-heavy.
- 12 GB VRAM:
  - 7-9B Q4 with reasonable context.
  - 14B partial.
- 16 GB VRAM:
  - 14B Q4 or 9B with longer context.
- 24 GB VRAM:
  - 14-20B Q4/Q6 or 7-9B with long context.

Good role separation:

- 1-3B: structured JSON and query rewrites.
- 3-4B: claim extraction and intent classification.
- 7-9B: local review/draft.
- 14-20B: synthesis and difficult contradiction review.

The model weights carry separate licenses. This report does not claim that local 7-9B equals
Claude/Codex on a research task.

## Specialized local models and algorithms worth separate GPU/CPU trials

| Candidate | Task | Architecture | Approx size | Best hardware | Measured? |
|---|---|---|---:|---|---|
| FlashRank TinyBERT | reranking | 2-layer cross encoder | 4 MB | 15 GB CPU | developer only |
| FlashRank MiniLM | reranking | 12-layer cross encoder | 34 MB | 15 GB CPU | rengine has separate MiniLM benchmark |
| BGE reranker-base | reranking | cross encoder | 278M | CPU or 4-8 GB GPU | external IR only |
| Model2Vec blink-8M | embedding/classifier | static lookup | 7.7M | 15 GB CPU | developer/external |
| shimmer | sparse retrieval | static sparse | 76k | 15 GB CPU | developer/external |
| SetFit + MiniLM | few-shot classes | sentence-transformer | 22-110M | 15 GB CPU | paper external |
| MiniCheck Flan-T5-Large | entailment | seq2seq | 770M | CPU 15 GB or 8 GB GPU | developer benchmark |
| MiniCheck DeBERTa-Large | entailment | cross encoder | 435M | CPU 15 GB or 4-8 GB GPU | external/public benchmark |
| AlignScore base/large | consistency | RoBERTa | 125M/355M | CPU 15 GB | paper reported |
| proofpath default | NLI | DeBERTa-v3-base ONNX | 244 MB profile | CPU 15 GB | proofpath SciFact dev |
| proofpath accurate | NLI | DeBERTa-v3-large ONNX | 643 MB | CPU 15 GB/8+ GB GPU | proofpath SciFact dev |
| mDeBERTa-v3-base | NLI | cross encoder | 339 MB quantized | CPU 15 GB | rengine measured, rejected |
| HHEM 2.1-class | groundedness | encoder | model-weight dependent | CPU/GPU | external, not rengine |
| BARTScore | consistency | seq2seq | ~400M | CPU 15 GB | external paper |
| LLMLingua-2 | compression | BERT token classifier | model/card dependent | CPU 15 GB | paper/developer |
| 1-3B general | JSON/query | decoder | 1-3B | CPU 15 GB | not rengine tested |
| 7-9B general | review/draft | decoder | 7-9B Q4 | CPU 15 GB / 8-12 GB GPU | no rengine match |
| 14-20B general | synthesis | decoder | 14-20B Q4 | 16-24 GB GPU | no rengine match |

Candidate quality relative to frontier cloud models:

- Cross-encoders and NLI are competitive in narrow evaluation, but not with cloud general reasoning.
- Static embeddings are much cheaper and faster but weaker in scope/negation.
- MiniCheck 770M has a developer claim of GPT-4-level performance on LLM-AggreFact, which is
  task-dependent and should not be interpreted as equal research quality.
- AlignScore is competitive in narrow factual-consistency benchmarks and behind/around GPT4
  on aggregate metrics in 2023-era results.
- 7-9B general local models can be close to strong smaller cloud models on structured tasks,
  but should not be assumed to match Claude/Codex synthesis.

## Ranked experiments

1. **Sentence-aligned chunking validation**: confirm the E2 result on independent human passages.
2. **Claim-support MiniCheck/proofpath pilot**: 300 human-labelled claim-passage pairs including
   support, refute, NEI, negation, numbers and wrong attribution.
3. **FlashRank/MiniLM/BGE reranker replay**: frozen rengine corpus, equal candidate and passage
   budgets, useful-source recall and precision.
4. **Static classifier IQA**: few-shot labels for promotional, superficial, evidence-bearing,
   contradictory and specialist writing.
5. **Local 3-9B structured pilot**: query JSON, claim extraction and 1-2-batch review only.
6. **NLI context format**: claim + exact quote vs claim + 60-word context vs claim + selected
   paragraph, calibrate confidence and abstentions.
7. **Deterministic constraint gate**: numbers, dates, units, percentages, negation and attribution.
8. **Semantic dedup stack**: RapidFuzz -> MinHash -> static embeddings -> final cross encoder.
9. **Compression**: exact sentence/paragraph evidence -> LLMLingua-2 only for final cloud prompt.
10. **Hybrid complete engine**: local triage plus one small cloud review, compare against current
    Claude/Codex arm at equal useful-source budgets.

Do not rerun mDeBERTa as a gate without a materially different claim format or model. Do not rerun
generic pretraining filters. Do not rerun WCXB extraction alternatives at full priority after E4
established trafilatura's quality advantage.

## Controlled benchmark proposals

### Component A: reranking

Candidates:

- lexical/BM25 current;
- static Model2Vec/Shimmer;
- FlashRank TinyBERT;
- rengine MiniLM;
- rengine BGE;
- MiniLM plus rengine calibration.

Metrics:

- NDCG@10/50/100;
- useful-source recall;
- cloud tokens per useful source;
- passages/second;
- RAM/VRAM;
- Windows CPU latency.

### Component B: claim support

Candidates:

- exact quote only;
- deterministic number/negation;
- proofpath default;
- proofpath accurate;
- AlignScore base/large;
- MiniCheck Flan-T5-Large;
- MiniCheck DeBERTa-Large.

Labels:

- supported;
- refuted;
- insufficient evidence;
- wrong population/time;
- wrong number/unit;
- negation reversal;
- cross-source swap.

Primary metric:

- recall of human-confirmed unsupported claims at <=10% false-abstain/alarm.

Secondary:

- abstention accuracy;
- false support;
- false refute;
- latency and RAM.

### Component C: intrinsic quality

Candidates:

- hand heuristics;
- datatrove heuristic (no-go, reference only);
- Model2Vec classifier;
- SetFit classifier;
- 3-9B local rubric;
- cloud rubric.

Labels must include non-English, academic, informal, forum, commercial and scientific text.
The origin and author popularity must be masked for intrinsic quality.

### Component D: planning and query generation

Candidates:

- rengine templates;
- 1-3B structured local;
- 3-9B local;
- cloud.

Metrics:

- unique useful sources/query;
- covered checklist items/query;
- duplicate query rate;
- provider-call cost;
- LLM tokens.

### Full-engine equal-budget arm

- baseline rengine;
- rengine + sentence alignment;
- rengine + local reranker/classifier;
- rengine + local 3-9B planning/claims;
- rengine + strong cloud final.

All arms must use:

- identical frozen topics;
- identical source access;
- identical query and fetch budgets;
- same machine;
- same token counter;
- blind labels;
- independent human adjudication;
- paired bootstrap intervals.

## Cheapest and fastest expected stack

For a CPU-only 15 GB machine:

1. **Search/discovery**: rengine provider templates, provider-aware cache/cooldown and keep-all.
2. **Text splitting**: sentence-aligned 90-word passages; no overlapping package needed.
3. **Sparse retrieval**: BM25S or rengine lexical fallback.
4. **Static embeddings**: Model2Vec/Shimmer for bulk clustering and candidate classification.
5. **Reranking**: existing MiniLM/BGE if 200-500 MB is available; otherwise FlashRank
   TinyBERT/MiniLM ONNX.
6. **Deduplication**: RapidFuzz + URL normalization + MinHash, followed by static/semantic
   confirmation.
7. **Claim extraction**: deterministic sentence split plus constrained 1-3B JSON model.
8. **Claim support**: deterministic number/negation + proofpath default NLI after human-labelled
   validation.
9. **Synthesis**: 7-9B local draft only if quality is established; otherwise deterministic
   coverage/claim assembly and cloud final.

Estimated throughput and savings:

- Static/MinHash/deterministic steps should add negligible cloud tokens.
- Reranking 1,000-2,000 passage pairs with a 4-34 MB ONNX model is estimated minutes on CPU,
  not hours, depending on passage length.
- Local 1-3B JSON calls could replace most Claude/Codex prompt-routing calls, saving an estimated
  30-50% of planning/query call tokens.
- Local entailment may replace 40-60% of isolated claim review calls, but only after it beats
  an independent label set.
- Sentence alignment and exact excerpts could cut 10-20% of cloud prompt tokens with no evidence
  loss if it preserves the claims.
- A local 7-9B draft can reduce premium synthesis tokens, but not necessarily if the result
  requires cloud correction.

These are estimates. No local inference benchmark was run.

## Hardware configurations

### 15 GB RAM CPU-only Windows

Recommended:

- FlashRank TinyBERT or MiniLM ONNX
- BM25S/Model2Vec/Shimmer
- MinHash/RapidFuzz
- proofpath default NLI ONNX
- 1-3B GGUF general model
- optional 3-4B quantized query/claim model

Avoid:

- Bespoke MiniCheck-7B
- 20-27B general models
- vLLM
- distributed datatrove
- Ray/GPU frameworks

### 8 GB VRAM

- 3-9B general GGUF Q4
- 7-9B partial offload
- proofpath accurate in CPU/ONNX or modest GPU
- MiniCheck 770M in FP16/INT8
- AlignScore 355M

### 12 GB VRAM

- 7-9B mostly GPU
- 14B partial GPU
- MiniCheck 7B with low context/4-bit may fit, but still expensive
- batch rerankers and NLI models

### 16 GB VRAM

- 14B Q4
- 9B with long context
- 7B specialized verifier and prefix caching
- FlashRank/BGE reranker plus NLI concurrently

### 24 GB VRAM

- 14-20B Q4 general
- 7B verifier under prefix caching
- local synthesis and claim support concurrently
- 24 GB is useful only after a frozen quality benchmark proves local 14-20B synthesis
  materially beats a 7-9B or cloud escalation design

## Recommended architecture

```text
Deterministic discovery
  + provider templates
  + BM25/lexical fallback
  + URL/title/dedup cache
  + provider cooldown

CPU triage
  + sentence-aligned passages
  + static embeddings
  + FlashRank/MiniLM/BGE reranking
  + few-shot quality/promotional classifier

Local structured analysis
  + 1-3B JSON/query router
  + claim extraction
  + exact quote/number/negation checks
  + proofpath/MiniCheck candidate support

Selective escalation
  + unresolved contradiction
  + 7-9B local synthesis
  + stronger cloud final only
  + unsupported/NEI/abstain state retained

Deterministic assembly
  + claim ledger
  + exact citations
  + coverage matrix
  + report template
```

## Implementation roadmap

1. **Add independent labels** for 300 claim-passage pairs and 300 source-quality pairs.
2. **Adopt sentence alignment** provisionally, after one human excerpt review.
3. **Add deterministic number/negation/attribution warnings** to claims; never treat as truth.
4. **Replay FlashRank/MiniLM/BGE on the frozen E8 corpus**.
5. **Add RapidFuzz + MinHash dedup as candidates**, keeping existing semantic confirmation.
6. **Benchmark proofpath default and MiniCheck Flan-T5-Large** as local support gates.
7. **Benchmark a 1-3B local model** for schema and query generation only.
8. **Add local 3-9B review** only if claim support, prompt schema and abstention pass.
9. **Add LLMLingua-2** only after exact passages are protected and negative/number retention is
   measured.
10. **Run the equal-budget complete-engine comparison** before a cloud model is removed.

## Known weaknesses and failure modes

- Exact quoted text can exist while the surrounding claim overstates it.
- NLI models confuse neutral, support and contradiction; always preserve NEI.
- Number/negation rules catch only simple alterations.
- Static embeddings can miss negation and scope.
- Rerankers optimize relevance, not truth or source independence.
- Few-shot classifiers inherit label/popularity bias.
- Pretraining quality filters reject academic and informal sources.
- Sentence alignment can improve extraction but not correct flawed source selection.
- Local LLM output can hallucinate source IDs and claims; constrain it to existing IDs and
  exact passage text.
- Compression can remove caveats and numbers.
- GPU availability changes throughput, not the need for independent labels.

## References and exact source paths

### rengine repository

- `https://github.com/bugshootr/rengine-research`
- `validated/rengine/llm.py`
- `validated/rengine/llm_cli.py`
- `validated/rengine/screen.py`
- `validated/rengine/score.py`
- `validated/rengine/audit.py`
- `validated/rengine/coverage.py`
- `validated/rengine/rerank.py`
- `validated/docs/VALIDATION-REPORT.md`
- `validated/docs/EXPERIMENT-PLAN.md`
- `experimental/docs/LOCAL-RESULTS.md` on PR branch
- `experimental/docs/E4-EXTRACTION-RESULTS.md` on PR branch
- `experimental/experiments/local/e2_splitters.py`
- `experimental/experiments/local/e3_entailment.py`
- `experimental/experiments/local/results/e2_component.json`
- `experimental/experiments/local/results/e3_entailment.json`
- `research/e10-iqa/WIP-AUDIT-NOTES.md`

### Open PRs

- PR 1: E7/E8
- PR 2: E4 extraction
- PR 3: E2/E3/E7/E8 local experiments
- PR 4: handoff/fold in
- PR 5: hybrid architecture design
- PR 6: API cooldown
- PR 7: estimates/protocol
- PR 8: API efficiency
- PR 9: hybrid phase-zero profiles
- PR 10: latest technical engine comparison

### Candidate repositories

- FlashRank: <https://github.com/PrithivirajDamodaran/FlashRank>
- rerankers: <https://github.com/AnswerDotAI/rerankers>
- FlagEmbedding/BGE: <https://github.com/FlagOpen/FlagEmbedding>
- Model2Vec: <https://github.com/MinishLab/model2vec>
- SetFit: <https://github.com/huggingface/setfit>
- BM25S: <https://github.com/xhluca/bm25s>
- datasketch: <https://github.com/ekzhu/datasketch>
- RapidFuzz: <https://github.com/rapidfuzz/RapidFuzz>
- text-dedup: <https://github.com/ChenghaoMou/text-dedup>
- MiniCheck: <https://github.com/Liyan06/MiniCheck>
- proofpath: <https://github.com/Yigtwxx/proofpath>
- AlignScore: <https://github.com/yuh-zha/AlignScore>
- FActScore: <https://github.com/shmsw25/FActScore>
- VeriScore: <https://github.com/Yixiao-Song/VeriScore>
- LLMLingua: <https://github.com/microsoft/LLMLingua>
- datatrove: <https://github.com/huggingface/datatrove>
- llama.cpp: <https://github.com/ggml-org/llama.cpp>
- semchunk: <https://github.com/isaacus-dev/semchunk>
