# IR audit of the evidence-pack retrieval stack: pre-registration

Written before any measurement. All configurations below are run and all results reported, including negative ones.
No LLM calls. Code: `experimental/rengine/bench/packs.py` (flags `--dense --embedder --rerank --chunk-words --per-doc`, all off or at
current defaults) and `experimental/rengine/bench/beir_eval.py`.

## A. Public IR data (BEIR, test split, standard qrels)
Datasets: SciFact, NFCorpus, TREC-COVID, ArguAna. Source: the standard BEIR zips (public.ukp.informatik.tu-darmstadt.de) or, if that
host is unreachable, ir_datasets or HF datasets; a blocked host stops that source and is reported, no bypass.
Queries: all judged test queries (queries with no positive qrel are dropped). ArguAna: first 300 judged query ids in sorted order
(declared in advance to bound cross-encoder time); all configs on ArguAna use the same 300.
Metrics: nDCG@10 and Recall@100 at document level (document rank = its best passage), linear gain, own implementation (unit-tested).
Passages: `split_passages` at the stated chunk size (hard cap 1.5x). Dense and BM25 candidates are fused by RRF (k=60, top 300 each);
the cross-encoder reranks the fused top 150 passages and the final order is RRF of fused rank and cross-encoder rank.

Configurations (names as in `beir_eval.CONFIGS`; chunk 220 words = current default):
| id | chunk | dense | reranker | datasets |
|---|---|---|---|---|
| bm25 | 220 | none | none | all 4 |
| bm25+m2v | 220 | model2vec potion-multilingual-128M (local) | none | all 4 |
| bm25+m2v+ce | 220 | model2vec | MiniLM-L12 ms-marco (cached) | all 4 |
| bm25+bge | 220 | bge-small-en-v1.5 via fastembed | none | all 4, if the model can be fetched; TREC-COVID only if embedding time projected from 1,000 passages is under 45 min, else reported as skipped |
| bm25+bge+ce | 220 | bge-small | MiniLM | same as bm25+bge |
| bm25+bge+bgece | 220 | bge-small | bge-reranker-base (cached) | SciFact, NFCorpus |
| bm25@150, @300, @500 | 150/300/500 | none | none | all 4 |
| bm25+m2v@150, @300, @500 | 150/300/500 | model2vec | none | all 4 |
Note: the BEIR sets have short documents (about 170 to 230 words on average), so most documents are one passage at 300 and 500;
the chunk comparison is therefore weak evidence about long documents. No long-document set is in scope; this is a stated limitation.
Reference points published for BM25 on BEIR (nDCG@10: SciFact 0.665, NFCorpus 0.325, TREC-COVID 0.656, ArguAna 0.315 with the
Elasticsearch BM25) are context only; our BM25 differs (own tokenizer, stopwords, no stemming), so the table compares our own configurations.

## B. Sanity on the burned DRACO corpus (not a decision input)
Corpus `C:/research-pipeline/r0-full/draco-35bc-v3/corpus`, queries `out/packs-sanity/queries.json`, gold `out/packs-sanity/gold.json`
(7 criteria, 21 items), pack sizes 8k, 16k, 25k tokens: bm25; +m2v; +m2v+ce; (+bge, +bge+ce if the model is available);
bm25 with --chunk-words 150, 300, 500; bm25 with --per-doc 2, 4 (current), 8. Reported: criteria hit, strict items, docs covered, build time.

## C. Decision rule (stated now)
A component is called useful only if it improves nDCG@10 on at least 3 of the 4 BEIR sets without lowering Recall@100 on any set by
more than 0.01 absolute, and its cost in time is reported next to the gain. DRACO gold results do not enter this rule.
