# Technical investigation: candidate research engines vs rengine-research

Date: 2026-12-12
Branch: `research/deep-engine-comparison-2026-12-12`
Base engine revision: `0bf206244c18cc0e25a0c17573285092676f0372`

## Scope and evidence rules

This investigation compares source code and public benchmark evidence for the seven requested repositories. It does **not** install dependencies, download models, run paid searches or use additional Claude/Codex quota. Stars and README claims are not treated as independent benchmarks.

Inspected revisions:

| Repository | Revision inspected | License / maintenance state |
|---|---:|---|
| `jina-ai/node-DeepResearch` | `5ece300e77c84c871f4f46a5ab13414ab53aae9f` | Apache-2.0; pushed 2026-11-13 |
| `LearningCircuit/local-deep-research` | `914586096c80aaf92a9f9f14a12769fcca6567f0` | MIT; pushed 2026-12-12 |
| `sentient-agi/OpenDeepSearch` | `ec7aa06dc5ead71821a3d92ea56e54a8a9d16ece` | Apache-2.0; pushed 2025-04-04 |
| `assafelovic/gpt-researcher` | `38bfe6814ef48dd9b8787b5f851a3c18236848ef` | Apache-2.0; pushed 2026-11-28 |
| `stanford-oval/storm` | `fb951af7744dab086e34962e9bc6fe878e145f83` | MIT; pushed 2025-09-30 |
| `langchain-ai/open_deep_research` | `1b7d2e80db9faa586165c60e09096dbbfd483a64` | MIT; archived 2026-08-21 |
| `huggingface/smolagents` | `cc4678498680a31d22755137c40b4d62e78c2ff1` | Apache-2.0; pushed 2026-12-11 |

Terminology:

- **Measured**: evidence from the current repository's stored benchmark output or source logic inspected here.
- **Developer-reported**: a project README or its own benchmark files.
- **Estimated**: a projection, never presented as measured.
- **Worth benchmarking**: a component that is plausible but lacks a matched benchmark against rengine.

## Executive conclusion

No candidate is a wholesale replacement for rengine. The best additions are components:

1. Local Deep Research's provider-neutral, parallel search architecture and build-your-own local library.
2. node-DeepResearch's search/visit/reason loop, URL ranking, answer-beating, action budgets and deterministic tool limits.
3. OpenDeepSearch's simple two-mode fetch-plus-rerank pipeline and benchmark-oriented separation of retrieval quality from synthesis.
4. GPT Researcher's source curators, embeddings/BM25 fallback, provider abstraction and worker pooling.
5. STORM's perspective-guided question generation and separate cheap/expensive role models.
6. Open Deep Research's staged summarization, compression and final-report model split, plus its multi-agent legacy.
7. smolagents' compact code/tool-agent abstraction and planning interval.

The greatest likely gain for rengine is **retrieval throughput and source reuse**, not adding more cloud synthesis calls. The existing engine already has unusually strong persistent evidence storage, SQL resumability, cross-run document reuse, exact passage evidence and coverage matrices.

The largest known analytical weakness is citation support: rengine's validation checked whether quoted text exists in a source, but it is more limited than an entailment check that proves whether the quote supports the surrounding claim. This has already been recorded in the repository's existing discovery reports.

## Current rengine implementation

Primary code:

- `validated/rengine/engine.py`: run lifecycle, planning, search, extraction, screening and stopping.
- `validated/rengine/plan.py`: subdirections, intent matrix and deterministic query templates.
- `validated/rengine/sources/searxng.py`: SearXNG metadata, paging, cache keys and provider cooldown integration.
- `validated/rengine/extract.py`: concurrent HTML/PDF/YouTube/GitHub extraction, 30-day reuse and failure retry.
- `validated/rengine/store.py`: SQLite evidence vault, raw results, documents, claims, coverage, cache and embeddings.
- `validated/rengine/rerank.py`: CPU cross-encoder passage reranking, no source elimination.
- `validated/rengine/screen.py`: calibrated relevance, promotional-content signals, exact/near/semantic deduplication.
- `validated/rengine/coverage.py`: subdirection x intent evidence matrix and exact passage support.
- `validated/rengine/background.py`: baseline calibration and relevance scales.

Key properties:

- Search is provider-oriented and paged; SearXNG results are cached for 72 hours by default.
- Retrieval is resumeable and interrupted fetches commit incremental state.
- Document extraction is parallelized across ordinary URLs with YouTube/GitHub serialized.
- Relevance is calibrated against unrelated control passages rather than a fixed global cosine threshold.
- Reuse links documents from previous runs but recomputes relevance for the current objective.
- Cross-run reuse is limited to extracted documents; not every candidate implementation caches search response and extracted text as separately addressable objects.
- Reranking currently orders sources and is not allowed to eliminate them until recall is validated.
- Coverage is demonstrated through passage evidence rather than query provenance alone.
- LLM work is used for screening, review and synthesis; screening remains a large cloud-cost surface.
- The vault separates raw results, documents, blobs, assessments, claims and coverage evidence.

Existing in-engine benchmark evidence:

- Two held-out topics improved selection precision from roughly 71% to 84% after junk-only filters, reranker ordering and Codex screening, with a 95% interval difference of about -1 to +27 points.
- 823 of 823 sampled quotes were found verbatim in their source.
- 40 of 40 random claim/quote pairs supported the claim.
- 13 of 15 conclusions were fully supported, and 2 were partial.
- Three representative runs used 146k-241k input tokens, 35k-57k output tokens and 12-21 minutes of LLM time.
- Search and reading added about 6 minutes.
- About 7% of a Codex five-hour window was used in one example run.
- The reranker benchmark showed MiniLM AUC 0.837 and embeddings AUC 0.747 on the local corpus.
- MiniLM at 90% recall/retained 100% recall and could drop about 31% of ranked candidates; at 95% recall it could drop about 23%.

These measurements have important limits: the labels were not independent, the before/after runs used different search results, and true recall was not measured.

## Direct engine comparison

### 1. node-DeepResearch

Repository: <https://github.com/jina-ai/node-DeepResearch>
Best fit: high-throughput iterative answer search and action-bounded research.

**Search and retrieval**

- `src/agent.ts`: central loop; the agent chooses structured actions: search, visit, reflect, answer or code.
- `src/tools/jina-search.ts` and `src/tools/jina-dedup.ts`: Jina search, query deduplication and search-result handling.
- `src/tools/brave-search.ts`, `serper-search.ts`: alternative providers.
- `src/tools/research-planner.ts`, `query-rewriter.ts`: plan subproblems and rewrite queries from current findings.
- `src/utils/url-tools.ts`: URL filtering, normalization, ranking, hostname diversity and deduplication.
- `src/utils/axios-client.ts`: HTTP connection pool with 200 sockets and 50 free sockets.
- `src/tools/jina-rerank.ts`: batched reranking with Jina reranker-v2-base-multilingual.
- `src/tools/jina-latechunk.ts`, `embeddings.ts`: late chunking and batched Jina embeddings.
- `src/tools/build-ref.ts`: maps answer passages back to supporting URLs.

The central loop stops when total tracked tokens reach `regularBudget`. URL selection is capped at 5 per step, search queries at 5 per step, reflection questions at 2, and search is disabled after 50 candidate URLs. Subproblem execution can fan out concurrently. Ordinary search can perform an initial search pass and a rewritten follow-up pass from the same findings.

**LLM operations**

There is no fixed call count. Each step calls a structured agent model once to choose and populate the next action. Additional calls are made for:

- query deduplication and rewrite;
- planning subproblems;
- answer evaluation and strict freshness/quality checks;
- question/evidence evaluation;
- page extraction and reading;
- subproblem research;
- SERP clustering and result classification;
- final polishing/reduction;
- reference and image matching.

The loop keeps structured knowledge items, action/step history, visited URLs and all candidate URLs. It maintains a token tracker and a regular budget plus beast/final mode. Context is compressed by storing concise knowledge items rather than replaying every raw document. It does not persist an engine-wide SQLite evidence vault; persistence and cross-run reuse depend on host integration.

**Local AI**

The README documents Ollama or LM Studio through an OpenAI-compatible base URL and gives an example `qwen2.5-7b`. The code allows custom reasoning/tool models, but the node project is unusually sensitive to structured JSON and tool-schema support. It also depends heavily on Jina search/reader/reranker and embeddings for several operations. A 1-9B model is plausible for JSON routing, query deduplication and simple visits, but not established by an independent local benchmark.

**Analytical quality**

Advantages:

- URL and document passage reranking;
- candidate URL diversity per hostname;
- explicit answer evaluation;
- answer-to-source reference matching;
- separate answer reduction and finalization;
- subproblem decomposition.

Limitations:

- The 1-search/1-page loop can become repetitive unless query rewriting and action stopping are well configured.
- `build-ref.ts` is an answer-to-passage matching process, not a complete entailment verifier.
- The hosted/Jina ecosystem adds API and network dependence.
- It is optimized around concise answers, not full academic long-form research.

**Component classifications**

- Directly reusable: URL normalization/deduplication, 5-URL and 5-query limits, hostname diversity, visited-URL state, answer-beating and token stopping.
- Worth adapting: subproblem fan-out, query rewrite/dedup and passage-level reference binding.
- Worth benchmarking: Jina reranking versus the existing MiniLM/BGE reranker on rengine's frozen corpus.
- Already more effectively implemented: persistent evidence vault and coverage matrix.
- Unsuitable under our constraints: Jina-hosted dependence as a default, because rengine prioritizes no paid API and local execution.

**License and integration**

Apache-2.0. Integration is medium: implement small Python equivalents or a sidecar, but do not copy the TypeScript loop blindly. Reuse concepts and deterministic data structures.

### 2. Local Deep Research

Repository: <https://github.com/LearningCircuit/local-deep-research>
Best fit: local/private research, academic retrieval and provider breadth.

**Search and retrieval**

- `src/local_deep_research/web_search_engines/`: provider implementations, availability and fallback.
- `src/local_deep_research/advanced_search_system/candidate_exploration/parallel_explorer.py`: five workers, eight queries per round, three rounds in the default breadth explorer.
- `src/local_deep_research/utilities/research_content_cache.py`: shared cache for page/RAG fetches in a research run.
- `src/local_deep_research/utilities/research_content_store.py`: persisted content store.
- `src/local_deep_research/advanced_search_system/strategies/langgraph_agent_strategy.py`: agent decides engine and follow-up questions.
- `src/local_deep_research/embeddings/`: Ollama/OpenAI/sentence-transformer embedding providers.
- `src/local_deep_research/advanced_search_system/evidence/evaluator.py`: evidence scoring.
- `src/local_deep_research/text_optimization/citation_formatter.py`: citation formatting.
- `src/local_deep_research/metrics/`: token, cost and phase timing.

Supported source classes include SearXNG, Tavily, Google, Brave, arXiv, PubMed, Semantic Scholar, Wikipedia, GitHub, Elasticsearch, Wayback, The Guardian, local collections and LangChain retrievers. This repository is the strongest shortlist candidate for local/private source architecture.

Search can run across engines and in threads. The adaptive LangGraph strategy can choose specialized engines, decompose questions and expand candidates. It is designed for LLM-generated follow-ups, so throughput depends heavily on model latency and query quality.

**Caching**

The project has shared in-run content caching and durable content storage. A stronger library mode indexes private documents and makes future runs reusable. rengine has similar document persistence, but the LDR search-engine factory and vector-store integration are more mature. Cache invalidation and embedding-index update behavior should be measured rather than assumed.

**LLM operations**

There is no fixed call count: it varies by strategy.

- Standard pipeline modes generate atomic facts/questions and follow-up searches.
- LangGraph agent strategy makes model calls for tool/engine selection, follow-up synthesis and final synthesis.
- Source findings are summarized and stored as intermediate findings.
- Citation handling can verify and format source references.
- The research system has settings for iterations and questions per iteration.
- Parallel exploration adds an LLM query-generation call, then one or more search calls per round.
- Cost, token and phase metrics exist.

Main efficiency mechanisms are strategy choice, source limits, in-run caching and model/provider separation.

**Local AI and hardware**

Developer/community benchmark table:

| Local model | SimpleQA | xbench-DeepSearch |
|---|---:|---:|
| Qwen3.6-27B | 95.7% (287/300) | 77% (77/100) |
| Qwen3.5-9B | 91.0% (182/200) | 59% (59/100) |
| gpt-oss-20B | 85.3% (295/346) | not reported |

These are repository-reported community benchmarks, not independently reproduced. CPU-only 15 GB RAM feasibility is not established for the 27B/20B models. Small 1-9B behavior should be tested separately against rengine's discrete operations: query generation, page relevance, claim extraction and synthesis. Qwen3.5-9B is the strongest published small/local candidate in this repository, but 15 GB RAM may require quantization and CPU is likely to be slower.

**Analytical quality**

Strengths include atomic-fact decomposition, evidence retrieval, source-quality/journal filtering and a persistent library. Limitations include high complexity and the 2500+ open issue count, SQLCipher/privacy claims that require security review, and benchmark risk from contamination and LLM grading.

**Components**

- Worth directly integrating conceptually: adaptive engine switching, shared content cache, library indexing and provider-neutral LLM endpoints.
- Worth adapting: egress/SSRF controls, but the engine should remain compatible with rengine's offline proxy rules.
- Worth benchmarking: LangGraph parallel explorer with a frozen rengine query budget.
- Already implemented more effectively: rengine's per-run exact evidence vault and subdirection coverage matrix.
- Unsuitable for direct wholesale adoption: its high dependency stack and CPU/15 GB uncertainty.

**License**

MIT.

### 3. OpenDeepSearch

Repository: <https://github.com/sentient-agi/OpenDeepSearch>
Best fit: lightweight source reranking and a clear benchmarkable search primitive.

**Search and retrieval**

- `src/opendeepsearch/serp_search/serp_search.py`: Serper or SearXNG.
- `SerperAPI.get_sources`: organic/title/link/snippet/date and up to 10 returned organic results.
- SearXNG: up to 20 results, configurable engines and general category.
- `src/opendeepsearch/context_scraping/crawl4ai_scraper.py`: Crawl4AI extraction.
- `src/opendeepsearch/context_building/process_sources_pro.py`: top-source selection, HTML fetch and reranking.
- `src/opendeepsearch/ranking_models/infinity_rerank.py`: local or server-backed GTE-Qwen2-7B embeddings.
- `src/opendeepsearch/ranking_models/jina_reranker.py`: Jina reranker API.
- `src/opendeepsearch/ranking_models/chunker.py`: chunking before reranking.
- `src/opendeepsearch/ods_agent.py`: search, process, context and one final completion call.

Default mode processes at most 2 sources and special-cases a Wikipedia source. Pro mode fetches and reranks more content. Its default source processor fetches only organic sources and reranks chunked document text, using top_results=5.

**LLM efficiency**

The standalone `ask()` path normally performs:

1. one SERP request;
2. optional HTML scraping;
3. one final LiteLLM completion.

It can use no LLM for search-plus-rerank retrieval. Pro mode costs more through extra fetching/reranking, but there is no rengine-style iterative claim extraction or coverage loop.

**Local AI**

LiteLLM supports OpenAI-compatible, Ollama and other providers. The default answer model is an environment-configurable Gemini/OpenRouter model. Infinity reranking can use GTE-Qwen2-7B-instruct locally, while Jina reranking is API-oriented. No independent local 1-9B benchmark is provided in the repository. The repository reports SimpleQA parity and better FRAMES performance than closed-source alternatives, but benchmark configuration is not enough to prove rengine-specific gains.

**Limitations**

- Retrieval is shallow unless pro mode is enabled.
- It has little persistent memory or cross-run reuse.
- It lacks rengine's source independence, claim extraction and coverage diagnostics.
- Default source processing appears Wikipedia-biased in some branches.
- The inspected source has potentially stale/incorrect container assumptions in `process_sources()` when a `SearchResult` wrapper is handled as a data mapping; this must be tested on a clean environment.
- No active push since 2025-04-04.

**Component classification**

- Worth adapting: chunk-and-rerank selected content rather than rerank entire pages.
- Worth benchmarking: GTE-Qwen2-7B-instruct versus existing rengine embeddings and MiniLM/BGE reranker.
- Already implemented more effectively: query matrix, exact provenance, coverage and caching.
- Unsuitable: as a complete engine replacement.

**License**

Apache-2.0.

### 4. GPT Researcher

Repository: <https://github.com/assafelovic/gpt-researcher>

**Search and retrieval**

- Retrievers include ArXiv, Bing, Brave, DuckDuckGo, Exa, Google, OpenAlex, PubMed Central, SearX, SerpAPI, Serper, Tavily and Semantic Scholar.
- MCP retrievers and custom retrievers add extensibility.
- Scrapers include BeautifulSoup, Playwright/browser, Firecrawl, Tavily Extract and PDF.
- `gpt_researcher/utils/workers.py`: bounded worker pool.
- `gpt_researcher/utils/rate_limiter.py`: process-wide async delay for scraper requests.
- `gpt_researcher/context/compression.py`: splitting, embedding filtering and BM25/lexical fallback.
- `gpt_researcher/skills/researcher.py`: initial search, sub-query planning and parallel web passes.
- `gpt_researcher/skills/deep_research.py`: recursive breadth/depth loops with a semaphore.
- `gpt_researcher/skills/context_manager.py`: page, vector and previously written-content retrieval.
- `gpt_researcher/skills/curator.py`: source curation.

The deep skill starts from breadth queries, instantiates nested researchers, semaphores each level and halves breadth as depth decreases. It records learnings, follow-up questions, visited URLs and sources. Context is capped to 25k words in `trim_context_to_word_limit`.

**LLM operations**

The standard run may call:

- agent-role selection;
- strategic sub-query generation;
- source curating/compression;
- each subtopic report or synthesis;
- final report generation.

Deep research adds a plan/follow-up call, one search-query-generation call, one nested research pass per breadth item, one learning/citation extraction call per result and recursively repeated calls. Call count grows with breadth/depth and is therefore not fixed.

The project has strategic/smart/fallback model roles and reasoning-effort settings. Provider fallback exists. Context is trimmed before recursive synthesis and embeddings can filter chunks.

**Local AI**

Generic providers support Ollama/OpenAI-compatible endpoints. Scraping and retrieval can be local/cloud independently. The repository does not provide a strong 1-9B or 15 GB CPU benchmark for rengine. No source result is enough to compare token cost.

**Quality**

Advantages: provider breadth, nested researcher parallelism, source curation, MCP integration and an extensive scraper set. Risks: recursive nested runs can repeat extraction and synthesis, context grows quickly, and source support/citation logic is weaker than rengine's separate claim/evidence store.

**Component classifications**

- Directly reusable concept: process-wide scraper rate limiter and bounded worker pool.
- Worth adapting: select lexical fallback before embeddings, and nested-research context propagation.
- Worth benchmarking: Scraper backend matrix, 25k-word compression and source curator.
- Already implemented more effectively: exact source/cache/resume evidence.
- Unsuitable: recursive nested cloud calls as a default under Claude/Codex limit pressure.

**License**

Apache-2.0.

### 5. STORM

Repository: <https://github.com/stanford-oval/storm>

**Architecture**

- Personas generate perspective-guided questions.
- Dialogue-style questions are answered from search results.
- Search results become an information table.
- An outline is generated.
- Sections are generated and polished.
- Runner threading can parallelize retriever and article steps.

Exact implementation paths:

- `knowledge_storm/storm_wiki/engine.py`
- `knowledge_storm/storm_wiki/modules/knowledge_curation.py`
- `knowledge_storm/storm_wiki/modules/outline_generation.py`
- `knowledge_storm/storm_wiki/modules/article_generation.py`
- `knowledge_storm/storm_wiki/modules/article_polish.py`

**LLM efficiency**

STORM's main efficiency concept is role-specific models:

- cheap question/persona/conversation models;
- separate outline model;
- article-generation model;
- article-polish model.

Original setup used gpt-4o-mini for conversation and question asking, gpt-4 for/azure gpt-4o for outlines and gpt-4o for article generation/polish. Modern code is not limited to OpenAI.

Call count scales with perspectives x turns x search queries plus sections. The project omits one turn of expert answer when building later conversation context, and limits recent dialogue history. These are useful context-compression patterns.

**Retrieval**

Its retriever abstraction can run queries concurrently. Search top-k and collected reference top-k are configurable. It is not a general provider, rate-limit or persistent cache framework; the search backend supplies those properties.

**Quality**

The strongest architectural advantage is discovery breadth through perspectives. The potential weakness is that simulated expert conversations can be expensive and become less grounded as dialogue grows. It does not replace exact claim verification or rengine's independent-origin logic.

**Component**

- Directly reusable concept: cheap persona/question model plus expensive final model.
- Worth adapting: perspective-guided subdirections and query expansion.
- Already implemented similarly: rengine explores subdirections and has deterministic templates.
- Unsuitable: full simulated dialogue as a default for low-token operation.

**License**

MIT.

### 6. Open Deep Research

Repository: <https://github.com/langchain-ai/open_deep_research>

The repository was archived 2026-08-21, so it should not be used as a live maintenance dependency.

**Architecture**

`src/open_deep_research/deep_researcher.py` stages:

1. optional clarification;
2. structured research brief;
3. lead supervisor;
4. concurrent sub-research units;
5. tool calls and findings;
6. compression;
7. final report.

It uses structured clarification output, research brief output, supervisor tools, researcher iterations and compressed notes.

**LLM operations**

- clarification model call only if enabled;
- one structured brief call;
- supervisor model call per iteration;
- delegated researcher calls;
- search API summarization;
- findings compression;
- final report model call.

The README reports 58 million tokens for the default GPT-4.1 run on 100 Deep Research Bench tasks, about 580k tokens/task, and $45.98. Claude Sonnet 4 used 138.9 million tokens and $187.09. GPT-5 used 204.6 million tokens and an independent reported RACE score of 0.4943. These numbers are vendor-reported and differ from rengine's benchmark scale.

**Search and caching**

Default Tavily, with MCP, native web-search and configurable provider support. It has no rengine-level durable evidence cache and is not suitable as a maintenance target while archived.

**Component**

- Worth adapting: separate summarization/compression/report models and iterative compression.
- Worth benchmarking: compression of tool output before subproblem context is passed upstream.
- Unsuitable: wholesale replacement or production dependency after archive.

**License**

MIT.

### 7. smolagents

Repository: <https://github.com/huggingface/smolagents>

**Role**

smolagents is an agent framework, not a complete research engine. The Open Deep Research example combines:

- a tool-calling search agent;
- Serper Google search;
- an in-memory/text browser;
- page up/down/finder/archive tools;
- document and image inspection;
- a code agent as manager;
- managed-agent handoff;
- planning every four steps;
- 20 managed-agent steps and 12 manager steps.

Relevant files:

- `examples/open_deep_research/run.py`
- `examples/open_deep_research/scripts/run_agents.py`
- `examples/open_deep_research/scripts/text_web_browser.py`
- `examples/open_deep_research/scripts/text_inspector_tool.py`

**LLM efficiency**

Efficiency is structural: planning intervals, bounded steps and managed specialist agents. However, each step and document inspection can trigger an LLM call. The example sets 8192 completion tokens and high reasoning effort for o1, which is expensive and makes it unsuitable as a low-cloud-token default.

**Local AI**

LiteLLMModel can use local OpenAI-compatible providers. CodeAgent depends on reliable code and tool-call behavior, so 1-9B benchmarks are task-dependent. There is no evidence that small local models can replace the manager reliably for high-stakes synthesis.

**Components**

- Directly reusable concept: bounded specialist agents and planning intervals.
- Worth adapting: code-executed deterministic transformations around agents.
- Worth benchmarking: local 3-9B tool/coding model routing.
- Already implemented more effectively: rengine's no-agent SQLite search/evidence pipeline.
- Unsuitable: another runtime/framework replacing the validated engine wholesale.

**License**

Apache-2.0.

## Detailed technical comparison matrix

| Area | rengine | node-DeepResearch | Local Deep Research | OpenDeepSearch | GPT Researcher | STORM | Open Deep Research | smolagents |
|---|---|---|---|---|---|---|---|---|
| Search providers | SearXNG + Agent Reach + academic/APIs | Jina, Brave, Serper, DuckDuckGo | Many web/academic/local engines | Serper/SearXNG | Broad provider and MCP set | Retriever abstraction | Tavily/MCP/native providers | Example: Serper + browser |
| Parallelism | Query loop sequential; extraction 8 threads | search/URL/subproblem Promise.all | ThreadPool, 5 workers default | async source fetches | async workers/semaphore/deep recursion | 10-thread retriever/article defaults | concurrent LangGraph researchers | planning/managed agents |
| Caching | 72h search cache, 30-day documents, SQLite blobs/embeddings | not engine-wide persistent vault | in-run content cache and library/store | minimal | visited URLs/vector context | backend-dependent | state/checkpoints, no complete evidence cache | no engine vault |
| Full-text retrieval | HTML/trafilatura, PDF, YouTube subtitles, GitHub | Jina Reader/processURLs | broad web/PDF/library ingestion | Crawl4AI/HTML reranking | BeautifulSoup/browser/Firecrawl/PDF | retriever backend | tool/API dependent | browser/HTML/PDF inspectors |
| Obscure-source discovery | query matrix, intent, Reddit/GitHub/YouTube/academic | iterative reflection/query rewrite | meta engines/local library/LangGraph | rerank broad SERP | recursive subqueries/MCP | persona perspectives | supervisor delegation | search-agent browsing |
| LLM routing | batch-like cloud CLI for screening/review | structured action model | strategy/provider configurable | LiteLLM provider; final completion | strategic/smart/fallback roles | role-specific cheap/expensive LMs | summarize/research/compress/report models | LiteLLM model across agents |
| Context efficiency | exact 150/90-word passages, reused docs | knowledge items, URL lists, token budgets | findings, cache and strategy limits | top reranked chunks | 25k-word trim, embedding/lexical compression | recent 4-turn history and 2500-word conversation limit | compression nodes and notes | browser text limits and step limits |
| Local support | embeddings/reranker local; search and CLI hybrid | Qwen 2.5 7B example | strongest native local stack | LiteLLM and local rerank servers | generic Ollama/OpenAI-compatible | LiteLLM/huggingface adapters | Ollama guidance | LiteLLM/local endpoints |
| Quality assessment | source, intent, evidence, independence and claims | answer evaluator and reference binding | evidence/evaluator, journal quality | semantic reranking | curation and similarity compression | source-grounded dialogue | compression and report generation | agent output evaluation only if custom |
| Citation checking | quote exists; support check is pending | passage/URL binding | formatted citations/citation handler | context/citation not strong | citations in nested output | extracted information | report notes/citations | no dedicated verifier |
| Persistent resume | strong SQLite | host-dependent | database/history | none strong | visited state/context | runner state/backend | LangGraph state | host/process state |
| License | repository-private | Apache-2.0 | MIT | Apache-2.0 | Apache-2.0 | MIT | MIT | Apache-2.0 |

## Local and specialized model strategy

Recommended local-capable model families and candidates:

- 1-3B: routing, query formatting, URL relevance labels and JSON repair. Only benchmarked as a CPU fallback in rengine's own hardware profile.
- 3-9B: query expansion, claim extraction, contradiction identification and short evidence summaries.
- 9-27B: synthesis, research review and difficult instruction following.
- Embeddings: bge-small/bge-base/model2vec; test against rengine's static embedding baseline.
- Rerankers: existing MiniLM, BGE reranker-base, Jina reranker-v2 and Qwen/GTE embeddings. The existing benchmark already found MiniLM and BGE better than the embedding-only baseline.
- Entailment/NLI: existing repository discovery identified proofpath/MiniCheck/mDeBERTa-family candidates. No model should be downloaded until licensing and resource approval.

Operations safely delegated first:

1. JSON repair and output schema;
2. query variation and deduplication;
3. relevance labels after passages are frozen;
4. claim/quote extraction with exact offsets;
5. source type classification;
6. contradiction candidate generation;
7. initial summary drafting.

Operations requiring stronger supervision:

1. claim-support entailer;
2. final contradiction resolution;
3. probability/confidence assignment;
4. final report synthesis;
5. recommendation or medical/financial conclusions.

CPU feasibility estimate for approximately 15 GB RAM:

- 1-4B quantized and reranker/embedding models are plausible.
- 7-9B quantized may be feasible with limited context and CPU if swap is carefully controlled.
- 20-27B is not a reliable 15 GB RAM assumption; GPU or aggressive quantization will be required.
- A cloud-backed synthesis model plus local 3-9B screening is a better expected design than 27B-only CPU synthesis.

No local/cloud performance result is claimed as independently verified here.

## Analytical quality gaps and mitigations

### Source selection

Rengine's adaptive embedding calibration is better than a fixed cosine threshold, but its screening benchmark also showed false-reject risk. Keep rengine's recall-first policy for source elimination.

Adopt from node-DeepResearch:

- explicit 50-candidate search cap;
- top-k URL ranking;
- hostname diversity;
- visit deduplication.

Adopt from Local Deep Research:

- engine selection based on query type;
- private/local document retrieval;
- persistent library.

### Claim extraction

Rengine stores claims and exact quotes. It does not yet prove that the quote semantically entails the report claim. Add a claim-support step, as a staged verification gate rather than an LLM rewrite.

### Contradiction detection

Do not use the LLM only to issue a boolean contradiction label. Store:

- claim text;
- exact quote;
- source/time;
- relationship: supports, contradicts, qualifies, insufficient;
- uncertainty;
- source independence.

### Factual verification

Use deterministic URL/title/date/DOI checks first. Then use local NLI only for candidate pairs. Reserve the cloud LLM for unresolved contradictions and report synthesis.

### Citation accuracy

Preserve exact offsets, source hashes and quote text. A citation is complete only when:

- the quote is verbatim;
- the claim is entailed;
- source identity and date are correct;
- source independence is known;
- the relationship is not overstated.

## Ranked component adoption

1. **Persistent cross-run retrieval cache/library** — Local Deep Research adaptation. High impact on discovery and repeat runs. Medium integration difficulty.
2. **Claim-support NLI gate** — existing proofpath/MiniCheck idea, but benchmark first. High quality impact and low direct runtime cost if local.
3. **Three-stage chunked reranking** — node-DeepResearch/OpenDeepSearch adaptation. Candidate-level reranker, passage chunking, final evidence selection.
4. **Adaptive provider engine switching** — Local Deep Research. High throughput for academic/news/technical/local sources. Medium risk due provider limits.
5. **Role-specific local models** — STORM/Open Deep Research model routing. High token-saving potential. Requires independent benchmark.
6. **Process-wide and per-provider cooldown coordinator** — rengine already has components; GPT Researcher pattern useful to strengthen cross-run coordination.
7. **Parallel subproblem fan-out** — node-DeepResearch/Open Deep Research. High throughput but repeat-research risk.
8. **Perspective-guided subdirections** — STORM. Low/medium cost and may improve conceptual coverage.
9. **Agent framework integration** — smolagents only as a secondary runtime. High complexity and low immediate benefit.
10. **Recursive breadth/depth nested reports** — GPT Researcher/Open Deep Research. Defer: likely token multiplication.

## Ranked experiments

1. **Frozen-corpus reranker comparison**: rengine MiniLM/BGE vs node-DeepResearch Jina reranker-v2 vs GTE Qwen embeddings vs lexical fallback.
2. **Search-provider yielder**: SearXNG only vs SearXNG + LDR-style academic/provider routing vs independent index, matched query and result budgets.
3. **Claim-support gate**: quote-only vs local NLI entailment vs cloud entailment, on 100-300 independent labels.
4. **Query rewrite/dedup**: deterministic templates vs node-DeepResearch-style LLM rewrite/dedup vs hybrid.
5. **Role model routing**: cloud only vs local 3-9B query/claim roles with cloud synthesis vs local all.
6. **Retrieval cache**: no cache vs search cache vs search+document cache vs library/indexed cache.
7. **Parallel extraction**: current eight-thread extraction vs provider-aware worker and retry tuning.
8. **Full-engine pilot**: rengine vs Local Deep Research vs node-DeepResearch, then GPT Researcher, using 2 frozen tasks and matched budgets.
9. **STORM perspective expansion**: fixed templates vs cheap-model perspective expansion vs no expansion.
10. **Stopping rules**: current coverage/saturation vs marginal yield and provider-success confidence.

## Controlled benchmark methodology

Use 8 fresh tasks: two music-learning, two health/science, one consumer decision, one technical how-to, one contested claim and one low-cost operational task.

Freeze before any run:

- objective text;
- 8-12 checklist items;
- source permissions;
- search provider/result caps;
- fetch/worker limits;
- token and wall-clock budgets;
- machine/GPU/CPU profile;
- model and prompt/revision IDs.

Primary metrics:

- unique sources discovered;
- unique sources fetched successfully;
- useful sources retained;
- useful sources per minute;
- discovery recall against the pooled result set;
- independent origin recall;
- checklist concept coverage;
- source/citation precision;
- claim support rate;
- contradiction-resolution accuracy;
- cloud input/output tokens;
- cloud tokens per useful source;
- wall time;
- RAM/VRAM and CPU;
- resumable/retry state.

Run types:

1. component replay on frozen corpus;
2. component live run with source/output logging;
3. two-task full-engine pilot;
4. eight-task matched full-engine comparison;
5. complementary combinations of the best components.

Use blind, system-name-hidden labels, paired bootstrap intervals and both judge orders for pairwise report comparisons. The judge model must differ from the writer. Never claim recall over all relevant internet sources.

## Proposed optimized rengine architecture

1. **Persistent query and source ledger**
   - cache key includes provider, query, page, language, category and TTL;
   - source record includes final URL, fetch method, text hash, extraction timestamp and provider;
   - document cache includes raw and normalized text.

2. **Deterministic discovery**
   - preserve rengine's subdirection x intent matrix;
   - route provider types by intent;
   - add LDR-style engine switching;
   - add node-DeepResearch-style URL ranking and hostname diversity.

3. **Parallel retrieval**
   - provider-aware workers;
   - per-provider cooldown/Retry-After state;
   - bounded ordinary HTML/PDF fetch;
   - serial YouTube/GitHub where required;
   - one in-run fetch cache and one cross-run content cache.

4. **Local triage**
   - 1-9B query/JSON/claim extraction model;
   - MiniLM or BGE reranker;
   - embeddings for clustering and passage clustering;
   - exact text and domain heuristics for cheap screening.

5. **Deterministic + local verification**
   - exact quote lookup;
   - URL/date/DOI validation;
   - local NLI candidate support;
   - contradiction grouping;
   - evidence independence.

6. **Small cloud escalation**
   - unresolved contradiction;
   - high-value synthesis;
   - novel report structure;
   - quality audit of a random sample.

7. **Cloud-free final assembly**
   - rengine coverage matrix;
   - exact claim and quote links;
   - final language assembly only from verified claims.

## Estimated impact

These are estimates, not measured results:

- A shared search/document cache could reduce repeated fetches and cloud context reuse by 10-30%.
- A local 3-9B query/claim role could move 30-60% of repeated LLM operations off Claude/Codex.
- A Reranker-plus-passage cutoff could reduce context by 20-50%, if recall stays within 5 points.
- Engine-aware routing could increase useful academic/technical source yield by 10-25% on matched topics.
- A local entailment candidate gate could catch most obvious quote-support failures before cloud review.
- Perspective-guided subdirections could improve checklist coverage by 5-15% on broad topics.
- Recursive GPT Researcher-style nesting could increase tokens 2-5x with no guaranteed quality gain.

Acceptance should require a quality-neutral or positive result and a measurable resource gain, not a star count or developer claim.

## Staged implementation roadmap

**Stage 0 - measurement only**

1. Freeze 8 tasks and 100-300 hand-labelled claim/quote pairs.
2. Instrument provider requests, useful sources, retrieval time, cache reuse and model token/cost data.
3. No engine or model replacement.

**Stage 1 - cheapest retrieval gain**

1. Add source-cache and provider-cooldown diagnostics.
2. Add adaptive provider routing and engine success/failure telemetry.
3. Benchmark worker and retry settings.
4. Add no-dependency context-bounded chunk reranking.

**Stage 2 - local triage**

1. Test 1-9B local models for query and claim JSON only.
2. Test MiniLM/BGE/GTE reranker passage ordering on frozen corpus.
3. Add local NLI as a candidate support classifier, not an elimination gate.

**Stage 3 - quality gate**

1. Add exact quote and claim support tables.
2. Detect contradictions and source independence.
3. Escalate unresolved cases to a smaller cloud model first, then the existing premium model.

**Stage 4 - full comparison**

1. Run 2-task pilots of rengine vs LDR and node-DeepResearch.
2. Compare GPT Researcher and STORM components, not as full replacements.
3. Open Deep Research and smolagents remain references unless maintenance or licensing barriers are resolved.
4. Integrate only components that win paired resource/quality measurements.

**Stage 5 - optional architecture change**

Only if stages 1-4 pass:

1. add an indexed local library;
2. add adaptive LangGraph-style tool routing;
3. add bounded subproblem fan-out;
4. remove high-token recursive synthesis.

## Regressions and safeguards

- Parallel provider requests can trigger rate limits; keep per-provider cooldown and global concurrency.
- Reranker/embedding recall may drop with small quantized models; never use it as a hard reject gate without recall measurements.
- Shared caches can serve stale evidence; use source hash and TTL.
- Cross-run reuse can bias toward one model/provider's historical corpus; keep origin metadata.
- LLM query rewrite can overfit the original source results; retain direct template queries.
- NLI can misread negation, Romanian and long legal/medical passages; preserve insufficient/NEI states.
- Local 1-9B models can produce malformed JSON and unstable citations; use schema validation and deterministic repair.
- PDF/JavaScript extraction can create misleading text; preserve failure and source method.
- Legal/licensing risk: respect robots.txt, terms and no-bypass rules. Crawl4AI/browser escalation must remain read-only and compliant.

## Data and licensing notes

- node-DeepResearch: Apache-2.0.
- Local Deep Research: MIT.
- OpenDeepSearch: Apache-2.0.
- GPT Researcher: Apache-2.0.
- STORM: MIT.
- Open Deep Research: MIT, archived.
- smolagents: Apache-2.0.
- LDR has SQLCipher, local collection and SearXNG security features; security claims require a separate audit before adoption.
- ODS has a heavy local reranking path but also hosted reranker options.
- STORM and GPT Researcher may require external model/search credentials.

## References

- Current repository:
  - `https://github.com/bugshootr/rengine-research`
  - `validated/rengine/engine.py`
  - `validated/rengine/store.py`
  - `validated/rengine/extract.py`
  - `validated/rengine/rerank.py`
  - `validated/rengine/screen.py`
  - `validated/rengine/coverage.py`
- node-DeepResearch:
  - `https://github.com/jina-ai/node-DeepResearch`
  - `src/agent.ts`
  - `src/tools/jina-rerank.ts`
  - `src/tools/jina-latechunk.ts`
  - `src/utils/url-tools.ts`
- Local Deep Research:
  - `https://github.com/LearningCircuit/local-deep-research`
  - `src/local_deep_research/search_system.py`
  - `src/local_deep_research/advanced_search_system/candidate_exploration/parallel_explorer.py`
  - `src/local_deep_research/utilities/research_content_cache.py`
  - `src/local_deep_research/embeddings/`
- OpenDeepSearch:
  - `https://github.com/sentient-agi/OpenDeepSearch`
  - `src/opendeepsearch/ods_agent.py`
  - `src/opendeepsearch/context_building/process_sources_pro.py`
  - `src/opendeepsearch/ranking_models/infinity_rerank.py`
  - `src/opendeepsearch/serp_search/serp_search.py`
- GPT Researcher:
  - `https://github.com/assafelovic/gpt-researcher`
  - `gpt_researcher/skills/deep_research.py`
  - `gpt_researcher/skills/researcher.py`
  - `gpt_researcher/context/compression.py`
  - `gpt_researcher/utils/rate_limiter.py`
- STORM:
  - `https://github.com/stanford-oval/storm`
  - `knowledge_storm/storm_wiki/engine.py`
  - `knowledge_storm/storm_wiki/modules/knowledge_curation.py`
- Open Deep Research:
  - `https://github.com/langchain-ai/open_deep_research`
  - `src/open_deep_research/deep_researcher.py`
  - `README.md`
- smolagents:
  - `https://github.com/huggingface/smolagents`
  - `examples/open_deep_research/run.py`
  - `examples/open_deep_research/scripts/run_agents.py`
