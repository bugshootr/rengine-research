# E10 Information Quality Assessment: work-in-progress audit notes (2026-12-12)

Status: PAUSED by vy at 15:04 UTC. This is a raw notes file, not the final deliverable. No LLM was run, no model was
downloaded, `validated/` and ongoing experiments were not touched. Hugging Face is unreachable from the cloud
container (HTTP 403 from the proxy), so no model card, weight file or HF dataset was opened. Everything below comes from
shallow clones of the GitHub repositories (read through the anonymous git proxy) and one local probe on repo data.

## Audit of the listed candidates (code read, not README only)

| Candidate | Exists | License (file) | What the code does | Verdict so far |
|---|---|---|---|---|
| huggingface/datatrove | yes, active (2026-12-10) | Apache-2.0 | Heuristic filters (Gopher, C4, FineWeb, repetition), fastText filter, no fineweb-edu classifier code (only examples that call it) | Heuristics probed on our data, see below: reject for quality |
| HuggingFaceFW/fineweb-edu-classifier | HF only, unreachable | unverified | Recipe confirmed in huggingface/cosmopedia `classification/`: Snowflake arctic-embed-m, frozen backbone, 1 regression output, 512 tokens, trained on Llama-3 educational-value annotations (0 to 5) | Local CPU candidate for D, but trained for "educational, textbook-like" value; needs the bias test. Model download needs approval |
| mlfoundations/dclm | yes (last commit 2025-09) | MIT | fastText classifier (OH2.5 + r/ExplainLikeImFive vs web), model fetched from HF at setup, `train_fasttext_classifier.py` is a thin wrapper | Candidate for D as a cheap baseline; positives are instruction and explainer style, expect style bias |
| NVIDIA/NeMo-Curator | yes, active | Apache-2.0 | Large Ray/GPU framework. `fineweb_edu.py` calls `.cuda()` unconditionally; `QualityClassifier` wraps nvidia/quality-classifier-deberta (3 classes) | Do not adopt the framework. Models may be called through plain transformers; weights not verified |
| SerhiiKorniienko/bullshit-detector | yes (2026-09) | MIT | Agent skills (markdown + Python fetch). Claim types factual/prediction/opinion/anecdote; verdicts confirmed/plausible/misleading/false/unverifiable. Needs agent web search | Taxonomy and extractor prompt worth reusing. Own eval (10 cases, 480 claims, agent-curated labels): known-true confirm 0.694, known-false catch 0.692, 7% false accusation on true claims, extraction recall 0.704. Checks premises, not reasoning (its own words) |
| causalNLP/logical-fallacy | yes (2023-12) | none in repo | LOGIC dataset only (edu 3,224 rows, climate ~1,100), finetune and zero-shot scripts; models are on Google Drive, not in repo | Dataset candidate for E. No license file means terms unclear; ask before use beyond internal evaluation |
| webis-de/argbench | yes (2025-10) | none in repo | 33 datasets, 46 tasks as converters and prompts; GPU/SLURM job scripts; data not included. Quality tasks: GAQ (Ng 2020), IBM-Rank-30k, Dagstuhl-15512, evidence quality | Source of human-labelled argument-quality datasets and rating prompts; not runnable as is |
| GyoukChu/Arguinas | yes (2026-11) | none in repo | Argument reconstruction (premises, conclusion, fallacy flags) with GAAR pipeline; needs OpenAI/Anthropic keys; 241 test items | Research training data, not a scorer. Reject for E10 |
| zaynsdev/ETHOS | yes (2025-05) | none | 926 lines. The "ML fallacy detector" is an UNTRAINED linear layer on BERT embeddings (class name `FallacyClassifierPlaceholder`, prints that results are inaccurate); the rest is keyword rules ("always", "never", "all") | Reject. README claims do not match code |
| K-Dense-AI scientific-critical-thinking, peer-review | yes (2026-12) | MIT | Markdown skills plus references (GRADE, Cochrane RoB, biases, fallacies, statistics) and 8 Python lint/validation scripts for review files; no model, no benchmark | Use as rubric and checklist source only |
| google-deepmind/long-form-factuality (SAFE) | yes (2024-04) | Apache-2.0 + MIT for factscore part | Atomic-fact split, self-contained rewrite, relevance check, multi-step Google Search through Serper (paid) + OpenAI/Anthropic API | Violates no-paid-API rule. Logic reusable; LongFact prompts are generation prompts, not documents |
| shmsw25/FActScore | yes (2025-04) | MIT | Atomic facts, retrieval over a Wikipedia dump, ChatGPT or Inst-LLaMA 7B + NPM judge | Wikipedia-only knowledge source, not our documents. Reject as component |
| aic-factcheck/facticli | yes, active | CC-BY-SA-4.0 (pyproject) | Gather then judge with web search (OpenAI, Brave, Serper, Exa), source authority tiers, claim extractor prompt, AVeriTeC runner | Source-aware by design, paid APIs, share-alike license. Reject; prompt ideas only |
| advaithsarva/fact-checking-agent | yes (2026-12) | none | spaCy claims, BM25, cross-encoder/nli-deberta-v3-xsmall, domain reliability tiers. Its benchmark is 10 hand-written claims against a 6-document corpus (9/10, the miss is stopword overlap) | Toy. Reject |
| tsuchiyatakahirolab/falsify | yes (2026-11) | MIT | TypeScript/Next.js app, GPT or Gemini with web search. Eval is 8 golden cases of deterministic issue labels, no live quality run | Issue ontology (CAUSAL_OVERREACH, NUMERICAL_MISMATCH, UNSUPPORTED, SELECTIVE_CONTEXT, LEGITIMATE_CRITICISM) and a deterministic numeric check are useful ideas. Not a component |
| deshwalmahesh/claimify | yes (2025-08) | none | Unofficial 3-stage re-implementation (selection, disambiguation, decomposition prompts), tested with GPT-5 API only | No license, three LLM calls per sentence: expensive. Paper method only |
| factiverse/alignscore | yes, fork of yuh-zha/AlignScore (2026-02) | MIT | Packaged fork, Python 3.9.20 pin. Same RoBERTa-base/large alignment scorer; checkpoints on HF (unreachable) | Use upstream yuh-zha/AlignScore (MIT, last commit 2024-03) as the reference. CPU-capable claim-versus-context check, English only |
| confident-ai/deepeval | yes, active | Apache-2.0 | LLM-judge metrics (GEval, faithfulness, hallucination, 57 metric folders). PostHog telemetry is on by default (`DEEPEVAL_TELEMETRY_OPT_OUT=1` disables it); stray `a.py`, `b.py`, `c.py` at repo root | Not adopted: heavy, telemetry, LLM-only. GEval pattern can be copied |
| angrycoffeemonster/robotreviewer | yes but a 2016 fork, 24 files | none | Old web service wrapper | Reject. Upstream ijmarshall/robotreviewer: GPL-3.0, last commit 2022-06, Keras 2.1.5, SciBERT TF model, Docker, RCT reports only | Narrow RCT risk-of-bias tool; GPL-3 and TF1-era stack make it a poor fit |

Additional alternatives cloned and read so far:

| Candidate | License | Notes |
|---|---|---|
| Liyan06/MiniCheck (the URL `yale-nlp/MiniCheck` does not exist) | Apache-2.0 code | Sentence-level claim vs document support, chunks of 400 to 500 tokens, models roberta-large, deberta-v3-large, flan-t5-large (770M), Bespoke-7B (non-commercial per README); LLM-AggreFact benchmark. CPU feasible for the small models; weights on HF, unreachable. Direct competitor to AlignScore and to our rejected mDeBERTa gate |
| yuh-zha/AlignScore | MIT | Upstream of the factiverse fork |
| princeton-nlp/QuRating | no license file in repo | Four pairwise criteria (writing style, facts and trivia, educational value, required expertise), QuRater-1.3B, 250K GPT-3.5 judgments. The authors document domain, topic, role and language biases themselves. Useful as a prompt design and as a bias warning |
| Yixiao-Song/VeriScore | Apache-2.0 | Verifiable-claim extraction, Serper retrieval, API or fine-tuned models via Unsloth. Retrieval part violates our rules; extraction prompts reusable |
| prometheus-eval/prometheus-eval | Apache-2.0 | Open rubric-based judge models (7B and up, vLLM). Local judge candidate only with a GPU |
| huggingface/cosmopedia | Apache-2.0 | Contains the fineweb-edu style regression-head training script |

Not yet audited: MiniCheck and AlignScore model sizes and CPU speed (cannot download), HHEM, Nemotron-CC quality labels
(upstream data), a fallacy-detector with real trained weights, argument-quality models trained on GAQ or Dagstuhl.

## Probe 1: pretraining heuristic filters on our stored sources (no model, no network)

`offline/heuristic_filters_on_stored.py`, output in `results/heuristic_filters_on_stored.txt`. datatrove 0.11.0 filters
(Gopher quality, Gopher repetition, C4, FineWeb) on 725 stored fetched texts from the hold and smoke databases.

- Pass all four filters: academic 8.0%, forum 12.2%, article 61.4%, news 54.8%, docs 81.8%.
- Of 104 documents the stored source-aware LLM review gave evidence >= 7, 73 (70.2%) fail at least one filter, among them
  59 of 65 academic documents.
- Stored LLM scores of documents that pass vs fail all four filters: depth 5.78 vs 5.39, evidence 5.05 vs 5.21, expertise 6.31 vs 6.35.
  The filters do not separate the LLM-rated quality at all.
- Main reasons: too few sentences (304), below alpha threshold (210), short document (209).
- Limit: these filters were designed for pretraining pages, and the stored texts include snippets and abstracts. The point is
  narrow: they must not be used as a quality signal for retrieved research sources, and they would delete informal and
  academic text alike.

## Probe 2: the stored source-aware review (R0) itself

`../source-blind-quality/analyze_stored_reviews.py` (340 sources). Spearman between criteria: depth and evidence 0.86,
evidence and expertise 0.72 (halo). Words in the full text vs depth 0.77 (so depth mostly tracks how much text was seen).
Mean depth by extraction label: complete 6.40, failed 2.54, skipped 2.97. Source type explains 32% of the variance of
expertise and 15 to 16% of depth and evidence (confounded with true quality). 46 to 63% of all scores sit between 6 and 8.
Prompt entries show the origin directly (URL and type line) and Reddit excerpts contain handles and popularity counters
inside the text (35 of 340 entries with u/ or r/ strings, 22 with point or comment counters), so masking must scrub excerpts
as well as metadata.

## Token model (source-blind pass), see `../source-blind-quality/token_model.py`

Per source, mid assumption: current review 1,410 tokens; review plus a separate blind pass 2,652 (+88%); fold-in, source-aware
1,572 (+11%); fold-in with masked entries 1,534 (+9%). Benchmark budget tiers: dry run 0.19M, lean 1.31M, standard 3.98M tokens
(assumed answer sizes, low to high band about +-3%). None of it is approved or run.

## Still to write when work resumes

1. E10 technical audit document (clean version of the tables above, plus the extra alternatives and a no-go list).
2. Candidate shortlist: what merits direct comparison, what needs GPU or downloads.
3. Architecture: claim-level layer, separate scores (relevance, intrinsic quality, credibility, factual verification,
   informational value), keep-all, fold-in with existing screen and review calls.
4. Benchmark A to G with the nine example classes, Music Production items, counterfactual origin and writing-style tests,
   metrics, resources, staged plan (Stage 0 offline on repo data first).
5. Open the docs PR from this branch (not opened yet).
