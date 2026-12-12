# High-throughput information discovery, retrieval and local indexing

**Research snapshot:** 2026-12-12

**Status:** static investigation and architecture proposal; no engine code executed, no packages installed, no datasets downloaded, no paid API quota used.

**Branch:** `research/high-throughput-discovery-2026-12-12`

## Executive findings

1. **The main immediate throughput constraint is scheduling, not extraction worker count.** In the experimental engine at the inspected `main` baseline, `Engine.run_queries()` calls one provider/query at a time. SearXNG is configured with a four-second inter-query delay and academic sources with three seconds. The content extractor separately uses eight threads, but honors a two-second per-domain interval, caches documents for 30 days, and processes YouTube/GitHub Agent Reach work serially. Raising worker count alone cannot make search concurrent and should not weaken host/provider limits.
2. **The most credible recall gains come from genuinely different indexes and vertical corpora.** Marginalia and Mwmbl are independent, smaller general-web indexes; YaCy is an independently operated crawl/index system. SearXNG is a metasearch orchestrator, not an index. Search wrappers around Google/Bing/Brave/etc. are not new indexes unless their actual backend is different. Academic APIs, GitHub, Stack Exchange, official platform APIs, and archives add vertical coverage but often overlap within their own domains.
3. **Archives are not equivalent to searchable web indexes.** Common Crawl's CDX indexes answer URL/capture questions; WARC/WET objects can yield document content, but there is no turnkey Common Crawl full-text web-search endpoint. Internet Archive Advanced Search is principally item metadata; Wayback CDX finds archived URL captures, not arbitrary topic matches across the historical web. IA book full-text search applies to digitized books, not the whole web.
4. **A local index improves reuse and makes subsequent research cheaper; it does not discover fresh pages by itself.** SQLite FTS5 is the lowest-friction baseline for the existing Python/SQLite engine. Tantivy is the strongest embedded high-throughput lexical alternative to benchmark. A vector index should be added only after lexical retrieval has measurable gaps. At ten million documents, full-precision HNSW vectors alone can exceed this machine's 15 GB RAM.
5. **No defensible cross-provider documents/minute or RPS comparison was available.** The repository has component-level settings and some experiments, but no controlled common-corpus benchmark of its complete search-and-fetch pipeline. The comparison below separates configured ceilings, developer claims, estimates, and unknowns rather than converting them into performance claims.
6. **Recommendation:** first benchmark a bounded, per-provider concurrent query scheduler against the current serial baseline; add Marginalia/Mwmbl through permitted public access if their current terms and quotas allow; keep provider-aware cooldowns and host politeness. Persist normalized documents and add FTS5; evaluate Tantivy and semantic retrieval later against that same store. Do not start a self-hosted web crawl or download a large archive as the first response.

## Scope, evidence rules, and overlap audit

The repository already has a 203-record general GitHub candidate ledger and ten category reports. Its search-infrastructure report includes SearXNG, Marginalia, Mwmbl, YaCy, Common Crawl's index server, provider wrappers, academic APIs, and YouTube API samples; the extraction report includes Scrapy, Crawl4AI, Resiliparse, document parsers, and transcription tools. These are carried forward as previously identified work, not claimed as new discoveries.

This report is deliberately complementary to [open PR #10](https://github.com/bugshootr/rengine-research/pull/10) (`research/technical-engine-comparison-2026-12-12.md`), which already compares research engines and proposes provider-aware workers, persistent caches/library, an independent-index yielder experiment, and generic worker benchmarks. Those are not presented here as novel work. The distinct contribution here is a 147-entry inventory across indexes, archives, retrieval, vertical platforms, and local indexing; a source/index independence matrix; a precise archive-vs-search distinction; 100k/1M/10M storage projections; and test details for measuring those specific claims. [Open PR #8](https://github.com/bugshootr/rengine-research/pull/8) (`experimental/docs/API-EFFICIENCY.md`) already proposes flagged academic caching, OpenAlex `per_page=100`, usage/budget tracking and a redundancy gate; it is not part of this `main` baseline. Its owner-reported single live free-key check observed 10,000 daily credits, 10 credits per search and 1 per list; this is a narrow developer-reported observation from that PR, not a benchmark repeated here or a guarantee for every account. [PR #6](https://github.com/bugshootr/rengine-research/pull/6) addresses shared 429 cooldown behavior; [PR #5](https://github.com/bugshootr/rengine-research/pull/5) and [PR #9](https://github.com/bugshootr/rengine-research/pull/9) cover hybrid orchestration. [PR #11](https://github.com/bugshootr/rengine-research/pull/11) concerns model/API cost, not index coverage. Eleven PRs were open at inspection; none is silently treated as merged.

The authoritative repository context read was `HANDOFF.md`, `README.md`, `research/github-discovery/{MASTER_INDEX,FINAL-REPORT,shortlist.md,candidates.jsonl}`, `experimental/docs/{OSS-ANALYSIS,SHORTLIST,VALIDATION-REPORT}.md`, `validated/docs/CANDIDATE-EVALUATION.md`, and the current `experimental/rengine` discovery, provider, HTTP, extraction, store, engine, and profile files. No `.github` pull-request template exists on `main`.

Evidence labels:

- **Repository/configured:** directly visible in this repository's current code/profile.
- **Documented:** stated in an upstream README/API description or official documentation; not independently reproduced.
- **Maintainer-reported:** a benchmark or capacity claim from the project's maintainers.
- **Estimate:** arithmetic or engineering projection whose assumptions are shown.
- **Unknown:** no comparable, source-verified figure found. It is intentionally not filled with a guess.

This is not a complete license audit. Reuse requires checking the exact code, model/data license, API terms, and service policy at adoption time. Public availability is not permission to scrape, bypass access controls, or ignore robots/contract limits.

Several official non-GitHub documentation hosts failed name resolution from this research environment. Therefore current external free quotas, RPS caps, dataset-byte totals, and some service-policy details are explicitly marked unknown rather than inferred from stale secondary sources.

## Current engine: direct comparison baseline

| Area | Observed on `main` | Throughput implication / comparison |
|---|---|---|
| Discovery provider set | `experimental/rengine/sources/__init__.py` builds SearXNG (+ video category), OpenAlex, arXiv, Semantic Scholar, Crossref, Agent Reach channels, and optional Exa/Tavily if enabled/configured. | Valuable vertical APIs already exist. No additional index independence follows from adding another wrapper. Provider quality, live result count, uptime, quotas, and cross-provider overlap are not benchmarked in the repository. |
| Search scheduling | `experimental/rengine/engine.py::run_queries` chooses one ready query and awaits `src.search()` before the next. SearXNG delay is 4 s; academic delay is 3 s; API page sizes are configured at 25; Agent Reach limit is configured at 10. | Search requests are serialized across all providers, including independent providers. These are configured delays, not measured sustainable rates or permission to increase rates. |
| Fetch scheduling | `Extractor.run()` uses a `ThreadPoolExecutor(max_workers=8)` for generic fetches. YouTube and GitHub Agent Reach items are serial. `Http` uses a shared `requests.Session`; there is no explicit async client or HTTP/2 multiplexing layer. | Eight workers are not equivalent to eight requests/sec: the per-host scheduler spaces starts by the configured two seconds. Work from different hosts can overlap. |
| Backpressure and access | `Http.request()` checks robots when requested, uses the configured honest UA, retries timeouts, observes numeric `Retry-After` for 429/503 within a cap, and never disables TLS verification. The engine tracks provider cooldowns and defers repeated rate limits. | A scheduler should preserve these controls, make provider limits independent, and stop/requeue work rather than retrying faster. |
| Reuse and persistence | SQLite stores query cache, URLs, source provenance, raw results, extracted text, hashes, original response blobs (zlib level 6), embeddings, and decisions. Search cache TTL is 72 h; extracted-document TTL is 30 d; failures normally wait 24 h before retry. `reuse_previous()` checks up to 3,000 stored documents per run. | Cross-run reuse and provenance already exist; an external index service is not required to get a first local search layer. The `documents` table has no FTS index, so reuse is semantic/vector scan logic rather than an interactive persistent lexical corpus. |
| Batch APIs | PubMed abstracts are fetched in batches up to 200 IDs; OpenAlex ID resolution batches 50. Other provider searches are per query/page. | Preserve/expand genuine batch endpoints where provider terms document them. Do not simulate batching by sending parallel per-item calls. |
| Selective extraction | The pipeline screens before fetching, with a default 250 fetches per iteration and 1,500 fetch ceiling. HTML/PDF extraction is local; PubMed abstracts use the official NCBI API; retrieval reports status/reason. | A relevant source can be discovered but not fetched due to budget, access policy, robots, rate limiting, or platform restrictions. Report discovery and content separately. |
| Evidence of realized throughput | Existing PubMed experiment: 3 requests in 3.2 s, recovering abstracts for 76/77 IDs (repository handoff; one topic set). A separate extractor experiment is described in open PR #2. No matched full-engine throughput benchmark. | These do not support general provider RPS or useful documents/min estimates. Baseline queries/min, fetch completion/min, and unique useful docs/min remain **unmeasured**. |

### Historical retrieval outcomes (not generalizable rates)

The repository's stored three-topic evaluation reports **300 of 627 sources (48%) with complete text** before the experimental PubMed batch fix. Its diagnosed shortfall included sources skipped by platform policy, short pages, HTTP 403, empty text, and other failures; these are different failure classes and should not be combined into “slow network.” The later E1 PubMed experiment changed PubMed sources with 80+ words from 33/77 to 76/77, median abstract length to 239 words, using 3 API requests in 3.2 seconds. It improved content availability for this one academic vertical but did not increase useful-source count/ranking. See [`validated/docs/CANDIDATE-EVALUATION.md`](../validated/docs/CANDIDATE-EVALUATION.md), [`HANDOFF.md`](../HANDOFF.md), and [`experimental/docs/VALIDATION-REPORT.md`](../experimental/docs/VALIDATION-REPORT.md). Labels are not independent; this is not a forecast of the next task's completion rate.

### Baseline throughput arithmetic (not a benchmark)

Configured SearXNG `searxng_delay = 4.0` implies at most one scheduled request every four seconds for that source in this serial loop (15 query starts/minute before response time); academic delay of three seconds implies at most 20 starts/minute/provider before response time. A two-second per-host interval implies at most 30 scheduled HTTP request starts/minute to the normalized host when requests are queued continuously, before retries/robots. The current host normalizer strips common prefixes but does not calculate the public-suffix/registrable domain, so subdomains may be independently paced. These are **configuration-derived ceilings**, not measured outputs, guarantees, or recommendations to raise limits. The dominant real throughput is:

`unique useful full-text docs/min = discovered candidates/min × fetch completion fraction × useful-content fraction × deduplication survival`

Search result count alone is not the success metric. A result snippet, duplicate mirror, blocked page, or inaccessible source is not equivalent to a useful retrieved document.

## Ranked candidate groups

Ranking is for likely incremental value to this engine, not popularity. First-wave items are 1–12; the remaining inventory is a technical watchlist or component comparison, not a recommendation to integrate all of them.

| Rank | Candidate | Index/source independence | Likely value | Main limitation / gate |
|---:|---|---|---|---|
| 1 | Marginalia Search | Independent crawler/index focused on text-oriented and small-web sites. | Highest plausible incremental coverage of independent sites, personal blogs, niche tutorials. | API quota/terms and current query access need direct verification; repository already identified it and a previous key attempt returned 429. Public search/API availability is not a throughput guarantee. |
| 2 | Mwmbl | Independent nonprofit web crawler/index; separate corpus from SearXNG's upstreams. | Low-cost marginal recall for obscure sites. | Smaller than commercial engines; repository notes a prior 6-query probe found only 29 results and few new items; retest in paired topics, not by star count. |
| 3 | Safe concurrent scheduling across existing providers | Same providers as today; independent only by provider, not by wrapper. | Largest immediate speed hypothesis: overlap I/O while respecting each provider's concurrency/rate policy. | Current search loop is serial. Must use provider-specific semaphores, cooldown state, bounded queues, cancellation and result persistence; no blanket `gather()` burst. |
| 4 | Official vertical APIs already in the engine (OpenAlex, Crossref, arXiv, Semantic Scholar, PubMed) | Independent domain-specific datasets with some record overlap. | Structured abstracts/metadata and known-item resolution; batch APIs can yield many records/request. | Citation/metadata coverage is not general web coverage; quotas and policies vary; PubMed is abstract-only unless full text is separately open. |
| 5 | SQLite FTS5 over already retrieved material | No new discovery source; searches local corpus. | Makes past research reusable immediately; low integration burden and zero service quota. | Cannot find uncrawled/new sources; index growth/maintenance and relevance need benchmark. |
| 6 | Tantivy embedded lexical index | No new source; local index engine. | High-throughput lexical retrieval and incremental segments without a separate search service. | Rust/native packaging and Windows integration; evaluate before replacing SQLite FTS5. |
| 7 | Official platform APIs (GitHub, Stack Exchange, YouTube Data API) | Independent platform-owned indexes. | Better structured metadata and large result sets than ordinary snippets for their domains. | API quotas, authentication and restricted fields; transcripts/comment retrieval is not implied by search API access. |
| 8 | Common Crawl CDX + WARC/WET | Independent archived crawl corpus, not current live-web search. | Broad historical URL discovery and retrieval when a crawl capture exists. | Snapshot staleness, archive gaps, URL index is not topic full-text search; range requests and extraction still cost I/O. |
| 9 | Provider batching and persistent cache | Same source, fewer calls/duplicate transfers. | Strongest low-risk reduction in request overhead where native batch endpoints exist. | Only valid when upstream supports the batch shape; page/result ceilings and quota semantics differ. |
| 10 | Async pooled retrieval (HTTPX/aiohttp) | No new source. | May increase throughput for many independent, permission-cleared hosts and reduce thread overhead. | Does not make a provider allow higher rates; Python `requests.Session` already pools keep-alive connections. Compare end-to-end before migrating. |
| 11 | Domain-aware feed/API connectors (Discourse, RSS/Atom, GitHub) | Distinct site/platform data where authorization and service policies allow. | Structured source-specific text/metadata and incremental updates. | Discovery is bounded to known endpoints and pagination; no automatic access to private/logged-in content. |
| 12 | Local hybrid lexical/vector index (FTS5 + HNSW/FAISS) | No new sources. | Better recall over accumulated text and query paraphrases; useful for deduplication and query expansion. | Embeddings add CPU/disk/RAM; semantic similarity is not evidence or a safe rejection gate. |
| 13 | Internet Archive/Wayback | Independent archive/capture corpus. | Historical pages and digitized text; possible recovery of changed/removed public pages. | Wayback URL/capture lookup is not general full-text web search; archive request policy and availability apply. |
| 14 | Exa/Tavily/Brave/Jina APIs | Provider-specific; index independence not uniformly transparent. | Potential preprocessed content or semantic retrieval, and potentially large per-call output. | Free quotas, result caps, cost, data handling, and backend independence must be verified before use; no paid calls approved. |
| 15 | YaCy / self-hosted crawler | Independent local/distributed index if actually crawled by this user/community. | Control of a narrow, permitted seed corpus; offline search. | A fresh index starts nearly empty; crawling/storage/operations dominate. Not a shortcut to commercial-web coverage. |
| 16 | Open Web Index initiatives | Potential independent index/dataset. | Long-term open index infrastructure. | Public query endpoint, downloadable corpus, terms, freshness and operational access not verified in this investigation. Not counted as currently usable search coverage. |

## Search/index independence and source coverage matrix

“Independent” means a distinct primary crawl/index or first-party dataset—not a different API wrapper, ranking model, MCP server, or UI. Where a vendor does not publish enough backend provenance, independence is marked unknown.

| Provider/source family | Searchable by | Full content directly returned? | Index independence | Current engine overlap / use |
|---|---|---|---|---|
| SearXNG | Keywords, filters, site operators passed through to configured engines | Usually title/snippet/URL, not reliable full text | **No single index.** Federates configured upstream engines; deduplicate upstream identity to avoid counting the same Google/Bing/etc. twice. | Current primary web search adapter; engine set is server configuration. |
| Marginalia | Keywords and its own search syntax | Search results/snippets; page retrieval is separate | **Yes**, independent small-web crawl/index | Previously identified in repo; strongest niche/independent-web test. Prior local report notes AGPL-3.0 code with README exceptions and CC BY-NC-SA 4.0 results; inspect current API/data terms before reuse or redistribution. |
| Mwmbl | Keywords | Search results/snippets; page retrieval is separate | **Yes**, independent nonprofit index | Previously identified; validate marginal unique useful URLs. |
| YaCy | Keywords, local/distributed peer indexes | Search results; local crawl may index content | **Yes if the peer has crawled its own corpus**; a fresh installation is not web-scale | Local corpus experiment only; operational burden high. |
| Wiby / Search My Site | Keywords, scoped to small/participating sites | Search results/snippets | Separate small-web/site index; coverage is limited | Check as niche coverage, not broad-index replacement. |
| Mojeek / Brave Search | Keywords; some operators/API fields | API results/snippets; fetch separately | **Distinct crawler/indexes**, vendor-operated | Potential provider diversity, but not open-source infrastructure. Terms/quota/cost apply. |
| Exa / Tavily / Jina Search | Keywords and/or semantic prompts | Some return snippets/extracted text; exact output varies by endpoint | **Unknown / not independently verifiable here** | Candidate APIs only; don't call paid endpoints without approval. |
| Google programmable/custom search | Keywords, configured scope | Snippets and URLs | Google-backed; not an independent extra index relative to Google engine results | Limited/scope-specific; quota and product status must be checked. |
| GitHub REST/GraphQL/Search | Code, repository metadata, issues, commits, users | Structured source objects; repository file access is separate | **Yes for GitHub's platform index**, not general web | Existing Agent Reach path only retrieves selected GitHub URLs; official API offers more structured discovery subject to quota/auth. |
| Stack Exchange API | Site-specific text, tags, users, questions/answers | Structured posts/body fields depending on endpoint and filters | **Yes for Stack Exchange corpus** | Separate from ordinary web snippets; use documented endpoints and quotas. |
| Reddit official API / authorized exports | Reddit posts/comments within authorized API/export scope | Structured fields, subject to API access | **Yes for Reddit corpus** | Repository policy forbids direct Reddit fetching; only approved imports/authorized search. Do not use third-party scraping as an alternative. |
| YouTube Data API | Video/channel metadata and search | **No general transcript entitlement** from search; caption API has ownership/authorization constraints | **Yes for YouTube metadata/search index** | Existing search uses SearXNG/Agent Reach/yt-dlp; check current terms and owner authorization before transcript acquisition. |
| OpenAlex / Crossref / Semantic Scholar / arXiv / PubMed / Europe PMC | Scholarly metadata, abstracts, identifiers, citations | Abstracts/metadata and open-access links; not universally full text | Distinct scholarly indexes/registries with substantial record overlap | Current engine already uses OpenAlex, Crossref, Semantic Scholar, arXiv, PubMed abstracts. Europe PMC is an additional biomedical corpus. |
| Common Crawl | URL/domain/date/status/MIME via CDX; content via WARC/WET object | Yes, for captured pages; WET is extracted text | **Independent archived crawl** | Can discover/retrieve historical crawl records; not a continuously fresh full-text search engine. |
| Internet Archive | Item metadata; archived URL/timestamp via Wayback/CDX; full text for some digitized books | Yes for available items/captures, not every URL | **Independent archive** | Useful for historical/collection lookup, not a replacement search index. |
| Open Web Index | Public keyword/semantic search only if a usable endpoint exists | Unknown | Potentially distinct, access not verified | Watchlist; do not assume public queryability or downloadable full text. |

**Independence rule for comparisons:** log the concrete engine/API behind every result where available. Report both the provider label and primary index family. Measure marginal unique domains, documents and useful sources after canonical-URL and content deduplication. Three wrappers all forwarding to one search engine count as one index, not three recall sources.

## Archives and open web datasets

| Resource | Keyword / semantic / URL / domain query | Remote access and document retrieval | Content already extracted? | Coverage, freshness, cost and limitation |
|---|---|---|---|---|
| **Common Crawl** — [index API](https://index.commoncrawl.org/), [data](https://commoncrawl.org/get-started), [CC Index Server](https://github.com/commoncrawl/cc-index-server) | CDX index supports URL/prefix/domain and capture metadata queries. It is **not a general keyword or semantic full-text index**. | Yes: query the per-crawl CDX endpoint, then retrieve the matching WARC record by byte range from public storage. Individual retrieval is feasible but entails a separate index + range request path. | WARC = response/headers/payload; WET = extracted plain text; WAT = metadata. WET text exists for crawl records but does not make the entire corpus remotely keyword-searchable. | Regular crawl releases (typically monthly; verify current `collinfo.json` before planning). Coverage is broad but incomplete and stale for any individual URL. Public access is subject to service/request limits and bandwidth. The historical corpus is far beyond this local disk budget; exact current bytes, crawl-page counts, and request ceilings vary by release and were not queried here. Selective CDX and range retrieval, not a full download, is the feasible approach. |
| **Internet Archive / Wayback** — [Advanced Search](https://archive.org/advancedsearch.php), [Wayback CDX](https://web.archive.org/cdx/search/cdx), [API docs](https://archive.org/developers/) | Advanced Search finds archive **items and metadata**; CDX finds captures of a supplied URL/prefix/domain. Neither is a general keyword index over every archived web page. IA provides full-text search for some books/text items; that is a different collection/index. | Metadata and item files are remotely retrievable. Wayback can retrieve a chosen snapshot by URL/timestamp when available. Rate/availability policies apply; not a bulk unrestricted fetch endpoint. | Text files and OCR exist for eligible books/items; archived HTML is raw capture and needs extraction. Coverage varies by media, rights and capture. | Huge archive and very large book/OCR collections, but no single freshness/update measure for the whole archive. Free access is not equivalent to unlimited bulk bandwidth. Verify current API/automation guidance and use low request rates. |
| **Open Web Index (OWI)** — [initiative](https://openwebsearch.eu/) | A genuine searchable index would support terms/URLs only if the service exposes a query API; a public operational endpoint was **not verified** here. | Public corpus/query availability and individual document access unknown. | Unknown. | Research/infrastructure initiative, not treated as an accessible production full-text index until query endpoint, index coverage, freshness, terms and result limits are documented. |
| **Marginalia** | Keyword search against an independent index, especially text-oriented/independent sites. | Public search/API access is conditional on current service access and quota; retrieved source pages remain separate requests. | Search metadata/snippets, not a complete corpus dump. | Smaller index; useful as complement, not coverage-equivalent to commercial engines. Free API quota was not verified; prior repository research found a public-key 429. |
| **Mwmbl** | Public keyword search against its independently built index. | Search service/API details and limits should be checked before automation; source pages fetched separately. | Results/snippets, not corpus export. | Nonprofit/smaller index; freshness and absolute coverage not published in the local repository. Prior local note: 6-query probe gave 29 results and little novelty; tiny sample, not a rejection benchmark. |
| **Wiby / Search My Site** | Keyword search within their own small-web/site coverage. | Public search is available; automated API quotas and bulk access were not verified. | Results/snippets. | Small and purpose-specific coverage; test for independent blogs/tutorials. |
| **Arquivo.pt / national web archives** | Some services provide text search and URL/collection metadata, subject to their own API. | Captures/metadata can be queried remotely; snapshot fetch is separate. | Extracted text may be searchable within the archive. | Geographic/language-focused archival coverage, not current global live web. Confirm API policy and per-request caps. |

**Interpretation:** Common Crawl and Wayback are excellent *retrieval from known URL/capture* sources and may seed a historical corpus, but should not be labeled “search engines” unless a separate full-text index is demonstrated. Search engine operators that build full-text indexes over WARC files (e.g. custom Lucene/Tantivy pipelines) incur the indexing, storage, freshness and operations themselves.

## High-throughput retrieval and scheduling

### What the implementations offer

| Component / upstream | Relevant implementation areas | Useful property | What it does not prove |
|---|---|---|---|
| Current engine | `experimental/rengine/engine.py::run_queries`; `sources/base.py`; `sources/searxng.py`; `sources/academic.py` | Durable query/result ledger, partial outcomes, retries/cooldowns, configured cache, source provenance, batching for selected APIs. | Current discovery query scheduler is not concurrent; end-to-end RPS/useful-docs/min not measured. |
| Current HTTP fetcher | `experimental/rengine/net.py::RequestsTransport`, `Http`; `experimental/rengine/extract.py::Extractor.run` | Reused `requests.Session`, bounded response size, timeouts, 8 workers, robots check, per-domain start spacing, Retry-After and 30-day content reuse. | Session pooling is not HTTP/2 multiplexing; concurrency isn't a safe provider quota policy by itself. |
| Scrapy | [`scrapy/core/engine.py`](https://github.com/scrapy/scrapy/tree/master/scrapy/core), [`scrapy/core/downloader`](https://github.com/scrapy/scrapy/tree/master/scrapy/core/downloader), scheduler and downloader middlewares | Mature asynchronous event loop, per-domain/global concurrency settings, retry and persistence extension points; strong candidate for architecture patterns or a controlled authorized crawl. | Broad crawler framework migration is not automatically faster for a mostly API-driven research run. |
| Crawlee | [`packages/core/src/autoscaling`](https://github.com/apify/crawlee/tree/master/packages/core/src/autoscaling), request queue and crawler implementations | Adaptive autoscaled pool, request queues, retry/session management. | Autoscaling must be bounded by host/provider rules; browser options can be excessive for static research fetches. |
| Crawl4AI | [`crawl4ai/async_webcrawler.py`](https://github.com/unclecode/crawl4ai/tree/main/crawl4ai), [`crawl4ai/async_configs.py`](https://github.com/unclecode/crawl4ai/tree/main/crawl4ai) | Async batch crawl/extraction interface and structured output. | It does not provide a new index; browser rendering has higher CPU/RAM and must not be used to bypass blocks. Existing reports explicitly gate stealth off. |
| Frontera / Scrapy-Redis | [Frontera](https://github.com/scrapinghub/frontera), [Scrapy-Redis](https://github.com/rmax/scrapy-redis) | Distributed queues/frontier and crawl state; relevant if multiple workers collect a permitted seed corpus. | Redis/frontier complexity and network fan-out are unnecessary for one consumer PC. |
| Apache Nutch / StormCrawler / Heritrix | [Nutch](https://github.com/apache/nutch), [StormCrawler](https://github.com/apache/stormcrawler), [Heritrix](https://github.com/internetarchive/heritrix3) | Distributed or archival-scale crawl pipelines with URL frontier, fetch, parse and index integration. | These are full crawler operations, not “get thousands instantly”; require seed policy, storage, monitoring, bandwidth and robots-aware configuration. |
| FastWARC / warcio / Resiliparse | [FastWARC](https://github.com/chatnoir-eu/fastwarc), [warcio](https://github.com/webrecorder/warcio), [Resiliparse](https://github.com/chatnoir-eu/chatnoir-resiliparse) | Efficient WARC parsing and extraction for archival datasets. | Faster local parsing does not solve remote CDX lookup, bandwidth, staleness or full-text indexing. Repository's E4 results found Resiliparse faster but lower quality on WCXB and almost no recovery of its failed pages (open PR #2). |
| HTTPX / aiohttp | [HTTPX](https://github.com/encode/httpx), [aiohttp](https://github.com/aio-libs/aiohttp) | Async I/O, explicit pool limits; HTTPX can use HTTP/2 when configured and installed. | HTTP/2/async does not create upstream quota or raise allowed request rates. No engine-specific head-to-head exists. |
| Celery / Dramatiq / RQ / Huey | [Celery](https://github.com/celery/celery), [Dramatiq](https://github.com/Bogdanp/dramatiq), [RQ](https://github.com/rq/rq), [Huey](https://github.com/coleifer/huey) | Persistent task queues, retry scheduling and process separation. | Broker/worker maintenance is overhead on a single Windows PC; use only if interrupted background collection is a demonstrated need. |
| Temporal / Prefect / Dagster / Airflow | [Temporal](https://github.com/temporalio/temporal), [Prefect](https://github.com/PrefectHQ/prefect), [Dagster](https://github.com/dagster-io/dagster), [Airflow](https://github.com/apache/airflow) | Durable orchestration and scheduled incremental workflows. | Orchestrators do not improve the raw speed/coverage of an upstream index and have nontrivial operational footprints. |

### Preferred scheduler shape

Use a bounded queue per provider with: (a) provider-specific concurrency semaphore and token bucket; (b) existing shared cooldown/Retry-After; (c) global cap; (d) circuit breaker per provider; (e) deterministic fair scheduling by expected marginal coverage, not raw speed; (f) cancellation/defer on 429/403/robots or provider outage; (g) incremental persistence after each page; (h) query/page idempotency; and (i) structured result/error/provenance counters. Search concurrency should be independent of fetch concurrency. A provider returning many low-value pages must not monopolize the queue.

For retrieval, keep 8 workers as a safe baseline and compare only against small controlled increases on a local fixture or explicitly authorized source/API. Use per-host token buckets and byte/time limits; separate API calls from HTML fetches; honor `Retry-After`; use no stealth, proxy rotation, CAPTCHA handling, browser login, or anti-bot bypass. Configure a cache key from canonical URL plus fetch/extractor version and validators (`ETag`, `Last-Modified`) where permitted. Cache successes and explicit denials/failures with separate TTLs, so short-lived transient errors do not become permanent negative cache.

### Efficient content strategy

- Search first; rank/cluster/normalize candidates; fetch only useful candidates and cache across runs. Keep raw result metadata even if the body cannot be fetched.
- Prefer provider-returned structured content only when the endpoint's terms authorize it and the data is genuinely provided, not obtained by prohibited scraping. Mark the content method and completeness.
- Prefer official batch endpoints for identifier-based acquisition (e.g., PubMed EFetch) over individual webpage downloads. Keep abstracts labeled as abstracts.
- Use conditional GET and compression only where supported, parse streaming responses, enforce max bytes and timeouts, and persist each completed document promptly.
- Treat RSS/Atom, OAI-PMH, Discourse APIs, and platform REST APIs as separate connectors with their own pagination and quotas; do not infer that a public HTML page permits unrestricted bulk collection.
- Preserve `robots.txt`, site terms, authentication boundaries, privacy, and the repository's platform rules. Never retry through a different identity/client after the source has signaled a limit.

## Platform-specific and vertical retrieval

| Domain | Best compliant structured route to investigate | Beyond snippets | Boundaries / expected value |
|---|---|---|---|
| Reddit | Existing repository rule: authorized imports, approved search providers/snippets, or owner-authorized APIs/exports only. Candidates include the official API, PRAW as its client, and existing Reddrix/Agent Reach pathways only after the user’s policy. The local handoff spells the project **Reddrix** (version 1.2.18); its canonical public repository describes an unauthenticated scraper. A second no-auth MCP implementation ([eliasbiondo/reddit-mcp-server](https://github.com/eliasbiondo/reddit-mcp-server)) is likewise not an approved route. | Authorized source data may include post/comment bodies and timestamps; snippets alone do not provide full thread context. | **Do not direct-fetch or scrape Reddit** under this repository's HANDOFF rules. Reddrix, unauthenticated MCPs, and third-party archives (Pushshift/Arctic Shift) are not policy workarounds. No implementation recommendation absent approval. |
| YouTube | YouTube Data API for video/channel/search metadata; official APIs/samples and Google SDK are the support path. | Search API does not grant arbitrary full transcripts. Captions API authorization/ownership constraints apply. Creator-provided captions, permitted imports, or other explicitly authorized transcript sources can provide transcript text/timecodes. | Existing engine distinguishes discover/caption/transcript stages, respects cooldowns and serializes Agent Reach/yt-dlp. `yt-dlp` and third-party transcript libraries are conditional on platform terms, not endorsed as bypass. |
| GitHub | REST/GraphQL Search and official `gh` CLI for repository/code/issues/commits as authorized. | Structured metadata, file contents and history can exceed snippets; API paging and authentication affect limits. | Repository's current Agent Reach GitHub reader is serial and only used on selected URLs. Keep API rate limits and public/private authorization separate. |
| Stack Exchange | Official Stack Exchange API, site-specific filters, and Stack Exchange Data Explorer for permitted bulk analysis. | Question/answer bodies, tags, scores, accepted answer and links can be returned as structured fields, subject to endpoint/filter constraints. | API quotas, attribution/licensing and backoff apply. Search-provider results may be backed by the same pages and therefore overlap. |
| Forums | Discourse public API/JSON and RSS where site exposes them; otherwise robots-permitted HTML extraction. | Topic posts, reply structure and timestamps; preserve author/post IDs and thread order. | Do not assume a platform endpoint exists for every forum. No login wall/captcha bypass. |
| Hacker News / independent communities | Firebase API for HN items; Algolia HN Search is a separate search API over HN content. Public forum feeds/APIs as documented. | Structured item text, links, comments and timestamps. | HN data APIs are distinct from general web indexes but still only one community corpus. |
| Academic | Existing OpenAlex, Crossref, arXiv, Semantic Scholar and PubMed; add Europe PMC, CORE, OpenAIRE, DOAJ, DataCite, Zenodo, Unpaywall/OAI-PMH as task-specific adapters. | Metadata and abstracts are often immediately available; full text only when open and directly authorized. Reference/citation links enable snowballing. | Several services overlap in bibliographic records. Attribute source provider and DOI; do not count duplicate metadata records as independent evidence. Follow email/contact and API guidance. |
| Educational sites | RSS/Atom, institutional search/API, OAI-PMH repositories, OpenStax/OCW/OER repository catalogs where exposed. | Course pages, syllabi, lecture notes, PDFs, transcripts and repositories may be directly retrievable. | Coverage is fragmented; use query templates and domain discovery, then fetch according to site policies. Avoid assuming one central educational index. |
| Independent blogs | Marginalia/Mwmbl/Wiby plus RSS, Atom, WordPress REST, and permitted site search. | Articles and feeds often expose dates/authors and full content; fetch exact canonical page when permitted. | Strong niche coverage hypothesis; freshness and small-index recall require paired topic tests. |
| Public documentation | Official docs search APIs/site maps/RSS (e.g., versioned docs sites) and GitHub repositories/releases. | Versioned docs, changelogs, code examples and source files can be indexed/queried structurally. | Pin version and provenance; APIs can return stale docs if current version is not specified. |
| Podcasts | Podcast RSS/Atom metadata and episode audio/transcript links explicitly published by publisher; Podcast Index API (service terms/key review). | Published transcript files can be retrieved; otherwise local transcription requires lawful/authorized audio acquisition and significant CPU time. | Do not download or transcribe material where terms or access prohibit it; speech transcription is a content transformation, not a discovery index. |

## Local searchable knowledge infrastructure

### Candidate comparison

| Technology | Type / fit | Scale considerations | Windows / license / operational cost |
|---|---|---|---|
| SQLite FTS5 | Embedded lexical index in existing SQLite store; BM25 ranking. Best first step. | Good baseline for 100k; 1M remains a realistic benchmark target on NVMe with incremental writes; at 10M, index size, update/vacuum/backup/query latency need testing. FTS indexes can be several times token/posting storage depending on tokenizer and options. | SQLite ships with Python builds when compiled with FTS5; verify build flag. Low RAM, no daemon, easy Windows. SQLite public domain. |
| Tantivy | Rust embedded full-text engine; BM25, segment-based indexing, fast query path. | Strong lexical alternative for 1M–10M if SQLite FTS becomes bottleneck; immutable segments/merges require disk headroom and compaction tuning. | Rust/Python binding packaging and Windows deployment add complexity; Tantivy MIT. |
| Apache Lucene | Mature Java search library; broad analyzer/query/index capabilities. | Scales well but heap, JVM tuning, merges and schema operations are more than the current embedded app needs. | Java runtime and service/process packaging; Apache-2.0. |
| Apache Solr / OpenSearch / Elasticsearch | Search servers built on Lucene; distributed ingest/query, facets and operations. | Suitable for multi-user/service and larger collections; replicas/shards increase storage/RAM. One local PC can run them but is not the leanest 100k–1M design. | Java service, substantial RAM, ports/updates/backups; verify distribution-specific licenses (OpenSearch Apache-2.0; Elasticsearch source-available terms differ by version). |
| Meilisearch / Typesense | Operationally simple search servers with typo tolerance/facets and HTTP APIs. | Good interactive search and small/medium collections; index RAM and document storage are service-specific; compare against Tantivy/SQLite at identical schema. | Separate service binary and memory footprint; Meilisearch MIT, Typesense GPLv3 (check current repo/version). |
| Manticore / Sphinx / Xapian / Sonic / Bleve / Whoosh | Other lexical engines, varying embedded/service architecture, language and maintenance. | Some suit compact single-node text search, but no comparative benchmark on this corpus. | Check language/runtime, release activity, data compatibility and exact license before shortlisting. |
| BM25S / Pyserini | Python sparse ranking; Pyserini wraps Lucene/Anserini methods and research artifacts. | Useful fixed-corpus retrieval/relevance experiments; not necessarily an always-on incremental corpus service. | BM25S is lightweight Python; Pyserini brings Java/Python dependencies. |
| FAISS / hnswlib / USearch / Annoy / ScaNN / DiskANN | Vector nearest-neighbor libraries; not full-text search. | Add semantic candidate recall on top of lexical index. HNSW is fast but memory-hungry; IVF/PQ and disk-oriented indices trade recall/latency for memory. | Model inference and vector storage dominate CPU/RAM; licenses and native wheels vary. FAISS MIT, hnswlib Apache-2.0, USearch Apache-2.0 (verify versions). |
| Qdrant / Chroma / LanceDB / Milvus / Weaviate / pgvector / sqlite-vec | Vector DBs/extensions. | Useful for filtering, updates and metadata-integrated vector retrieval; many are unnecessary if only one local ANN index is needed. | Daemons, DB extensions or native libraries add setup/RAM; license varies. Windows setup must be validated per candidate. |
| Vespa | Integrated lexical/vector retrieval and ranking. | Powerful hybrid production engine; complexity more appropriate to service-scale requirements than a first local corpus. | JVM/container operations and tuning overhead; Apache-2.0. |

### Sizing model: explicit assumptions, not measured capacity

The repository describes a Windows 11 Ryzen 7 7700 machine with about 15 GB RAM and no discrete GPU. The following is an **estimate** using 5–10 KiB normalized text/document and 384-dimensional embeddings; actual average document size, tokenizer postings, compression, metadata and retention are unknown.

| Documents | Normalized text only | FTS/index budget (planning range) | 384-d float32 vectors (raw) | Practical conclusion on 15 GB RAM |
|---:|---:|---:|---:|---|
| 100,000 | ~0.5–1 GB | ~0.5–3 GB additional; must measure with actual tokenizer/fields | ~0.15 GB (+ ANN overhead) | SQLite FTS5 + metadata is low-risk; optional local vectors are modest. |
| 1,000,000 | ~5–10 GB | ~5–30 GB additional; full index may push disk use well above text corpus | ~1.54 GB (+ graph/allocator overhead) | Feasible on fast SSD with index/build headroom; keep vector model compact and use background indexing. RAM depends on query/index residency. |
| 10,000,000 | ~50–100 GB | ~50–300 GB additional, potentially more with stored fields/segments | ~15.36 GB before HNSW graph and process overhead | Full-precision HNSW is not a safe all-resident design on 15 GB. Requires large NVMe, streaming/segment merges, compact vectors (int8/PQ or disk-backed ANN), and likely 32+ GB RAM for comfortable indexing/search. |

Derivation: `N × average UTF-8 bytes` gives text; `N × 384 × 4` gives float32 vectors. FTS/ANN overhead ranges are conservative planning allowances, **not benchmark results or vendor guarantees**. The project must measure FTS postings, raw blob compression, HNSW overhead, compaction peak disk, and warm/cold query latency on the actual corpus. A separate raw-page blob store or retained HTML can multiply disk needs; keep original payload only where justified by audit value and policy.

### Recommended local architecture

1. Keep SQLite as canonical metadata/provenance/run database. Add a content table keyed by normalized canonical URL + content hash and `FTS5` virtual table over title, body, site, author, date, and source type. Use triggers or explicit transactional updates; include extractor version and language/tokenizer.
2. Store raw bodies once (existing content hash/blob design); keep documents in versioned records so a refresh doesn't silently erase prior evidence. Use exact URL/content hashes plus conservative near-duplicate clusters; never discard distinct sources based only on semantic similarity.
3. Index incrementally in a background batch; commit small transactions, checkpoint WAL on schedule, and run merges/vacuum only in maintenance windows. Preserve run/source/provider provenance and cache validators.
4. Start with lexical BM25 and filters. Add a small multilingual embedding model only if offline measured queries show useful paraphrase recall improvement. Store embeddings by model/version; ANN returns candidates, and lexical/reranker/quality review orders them. Semantic score cannot auto-reject sources without validated recall.
5. For 100k documents, prefer SQLite FTS5 + existing embedding persistence. For 1M, benchmark SQLite FTS5 against Tantivy and use incremental import. For 10M, separate hot metadata/FTS from cold content, consider Tantivy/Lucene segments plus disk-backed or quantized ANN; budget 32–64 GB RAM and NVMe capacity before deciding to self-host a search service. These are recommendations to test, not verified compatibility claims.

## Candidate inventory (147 distinct candidates)

This register is deliberately wider than the shortlist. It includes upstream software, APIs, datasets, search services, and protocols because the user's objective spans discovery through durable local reuse. A listing is not an endorsement, and inclusion does not imply free quota, permission for bulk access, a full-text index, or verified compatibility. Candidates already present in prior reports are marked **prior**. Licenses/quotas are not asserted here unless specifically noted in the analysis above.

### A. Search indexes, metasearch, and retrieval APIs (25)

| # | Candidate | Kind / distinguishing investigation |
|---:|---|---|
| 1 | [Marginalia Search](https://github.com/MarginaliaSearch/MarginaliaSearch) | Independent small-web index; **prior**; test marginal useful URLs and current API policy. |
| 2 | [Mwmbl](https://github.com/mwmbl/mwmbl) | Independent nonprofit index; **prior**; previous tiny probe had low novelty. |
| 3 | [YaCy](https://github.com/yacy/yacy_search_server) | Self-hosted/distributed peer search; index is only as broad as crawl/peer corpus. |
| 4 | [Wiby](https://wiby.me/) | Small-web search service; API/bulk automation terms unverified. |
| 5 | [Search My Site](https://searchmysite.net/) | Participating small-site index; useful independent-blog hypothesis. |
| 6 | [OpenWebSearch.eu](https://openwebsearch.eu/) | European open-web-search initiative; usable public corpus/query endpoint not verified. |
| 7 | [Mojeek](https://www.mojeek.com/) | Independent vendor-operated web index; not open-source; API terms/quota must be checked. |
| 8 | [Brave Search API](https://brave.com/search/api/) | Vendor API with Brave's own search index; not open-source; current free tier/limits not verified. |
| 9 | [Exa](https://exa.ai/) | Semantic/web search API; backend independence, quota and text-return terms require verification. |
| 10 | [Tavily](https://tavily.com/) | Search API for agents; quota/plan and index provenance need current verification. |
| 11 | [Jina AI Search/Reader](https://github.com/jina-ai/reader) | Search/read and URL-to-content APIs; processed-content candidate; service terms/cost/data handling apply. |
| 12 | [Google Programmable Search](https://programmablesearchengine.google.com/) | Configured-scope Google-backed search, not an extra index relative to Google. |
| 13 | [SearXNG](https://github.com/searxng/searxng) | Metasearch; current primary provider; upstream aggregation, not its own crawl index. |
| 14 | [Searx](https://github.com/searx/searx) | Historical/legacy metasearch project; distinguish from active SearXNG. |
| 15 | [4get](https://github.com/4get/4get) | Metasearch frontend; independence depends on enabled upstream engines. |
| 16 | [LibreX](https://github.com/hnhx/librex) | Metasearch frontend; not an independent index. |
| 17 | [Whoogle Search](https://github.com/benbusby/whoogle-search) | Google results proxy/UI; not an independent index; review service/terms before automation. |
| 18 | [MetaGer](https://metager.org/) | Metasearch service; upstream overlap should be measured, not inferred from result count. |
| 19 | [SearchForge](https://github.com/divyanshu-iitian/SearchForge) | Provider routing/rank fusion design; **prior**; wrappers do not create index independence. |
| 20 | [agntn/web](https://github.com/agntn/web) | Multi-provider web-search wrapper; **prior**; determine backend overlap and licensing before reuse. |
| 21 | [MetaSearchMCP](https://github.com/KGKallasmaa/MetaSearchMCP) | Search-provider orchestration; **prior**; integration wrapper, not index. |
| 22 | [mcp-searxng](https://github.com/ihor-sokoliuk/mcp-searxng) | MCP transport for existing SearXNG; **prior**; no new source coverage. |
| 23 | [one-search-mcp](https://github.com/yokingma/one-search-mcp) | Multi-tool search/extract wrapper; **prior**; audit provider terms and network scope. |
| 24 | [web_search_mcp](https://github.com/jimmytbc/web_search_mcp) | Provider fan-out/dedupe implementation; **prior**; license/provider availability unresolved. |
| 25 | [SearchAPI.io](https://www.searchapi.io/) | Search API candidate; current free quota, cost and underlying index ownership unverified. |

### B. Web archives, datasets, and index-query systems (15)

| # | Candidate | Kind / what can be queried |
|---:|---|---|
| 26 | [Common Crawl](https://commoncrawl.org/) | Public web crawl datasets; CDX URL/capture lookup, WARC/WET retrieval; not full-text search. |
| 27 | [Common Crawl Index API](https://index.commoncrawl.org/) | Remote URL/domain/capture metadata queries per crawl. |
| 28 | [Common Crawl WARC records](https://commoncrawl.org/get-started) | Captured HTTP payloads; retrieve selected offsets/ranges from object storage. |
| 29 | [Common Crawl WET records](https://commoncrawl.org/get-started) | Extracted text files, not a term-search service. |
| 30 | [Common Crawl WAT records](https://commoncrawl.org/get-started) | Metadata/link records, not a term-search service. |
| 31 | [Common Crawl AWS public bucket](https://registry.opendata.aws/commoncrawl/) | Remote object access; request/storage bandwidth still matters. |
| 32 | [CC Index Server](https://github.com/commoncrawl/cc-index-server) | Self-hosted index querying/reference implementation; **prior**; secondary-index ops. |
| 33 | [Internet Archive Advanced Search](https://archive.org/advancedsearch.php) | Item metadata/collection search, not whole-web full-text search. |
| 34 | [Wayback CDX API](https://web.archive.org/cdx/search/cdx) | URL/prefix/domain capture history, not arbitrary keyword search. |
| 35 | [Internet Archive full-text books](https://archive.org/services/search/v1/scrape) | Text/search for eligible digitized items; distinct from web archive. |
| 36 | [Internet Archive metadata API](https://archive.org/developers/) | Item metadata and file availability. |
| 37 | [Arquivo.pt API](https://arquivo.pt/) | Portuguese web archive/search; check API request limits and capture coverage. |
| 38 | [Memento Time Travel](https://mementoweb.org/) | Aggregated archived-resource discovery by original URL/time, not full-text topic search. |
| 39 | [UK Web Archive](https://www.webarchive.org.uk/) | National archive and collection search; access/use terms vary. |
| 40 | [Stanford Web Archive Portal](https://library.stanford.edu/projects/web-archiving) | Curated archived collections, not a general open crawl index. |

### C. Crawling, retrieval, WARC processing, and scheduling (25)

| # | Candidate | Kind / relevant capability |
|---:|---|---|
| 41 | [Scrapy](https://github.com/scrapy/scrapy) | Async crawler, downloader slots, queues and middleware; **prior**. |
| 42 | [Crawlee](https://github.com/apify/crawlee) | Request queues and adaptive concurrency; **prior-adjacent**; enforce policy caps. |
| 43 | [Crawl4AI](https://github.com/unclecode/crawl4ai) | Async extraction/browser crawling; **prior**; stealth stays off, no block bypass. |
| 44 | [StormCrawler](https://github.com/DigitalPebble/storm-crawler) | Distributed Apache Storm crawl pipeline. |
| 45 | [Apache Nutch](https://github.com/apache/nutch) | Hadoop-oriented crawler and indexing pipeline. |
| 46 | [Heritrix](https://github.com/internetarchive/heritrix3) | Internet Archive web-scale archival crawler; operational, not point-fetch library. |
| 47 | [Frontera](https://github.com/scrapinghub/frontera) | Distributed crawl frontier/scheduling. |
| 48 | [Colly](https://github.com/gocolly/colly) | Go scraping/crawling framework with async options and callbacks. |
| 49 | [Katana](https://github.com/projectdiscovery/katana) | Configurable web crawler; review scope, rate controls and use case carefully. |
| 50 | [HTTrack](https://github.com/xroche/httrack) | Website mirroring; useful only for permitted, bounded site snapshots. |
| 51 | [wget2](https://gitlab.com/gnuwget/wget2) | Recursive HTTP retrieval and WARC output options; not a search index. |
| 52 | [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | Personal archive/recorder; useful for retention, not broad discovery. |
| 53 | [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler) | Browser-based WARC capture for authorized archives; heavier than static fetch. |
| 54 | [pywb](https://github.com/webrecorder/pywb) | Replay/indexing of WARC collections, not a web-wide search index. |
| 55 | [FastWARC](https://github.com/chatnoir-eu/fastwarc) | High-performance WARC parsing; **prior**. |
| 56 | [warcio](https://github.com/webrecorder/warcio) | Python WARC read/write/streaming primitives. |
| 57 | [Resiliparse](https://github.com/chatnoir-eu/chatnoir-resiliparse) | Fast parsing/extraction; **prior**; local benchmark showed quality tradeoff. |
| 58 | [Trafilatura](https://github.com/adbar/trafilatura) | Current HTML extraction path; content extraction rather than discovery. |
| 59 | [newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | Article/news extraction and feed discovery; page-type-specific. |
| 60 | [Scrapy-Redis](https://github.com/rmax/scrapy-redis) | Redis-backed shared scheduler/duplicate filter. |
| 61 | [Crawlab](https://github.com/crawlab-team/crawlab) | Distributed crawler management/orchestration. |
| 62 | [crawler4j](https://github.com/yasserg/crawler4j) | Java multi-threaded crawler library. |
| 63 | [BUbiNG](https://github.com/LAW-Unimi/BUbiNG) | High-performance distributed crawler research/software. |
| 64 | [WebCollector](https://github.com/CrawlScript/WebCollector) | Java web crawling framework; verify maintenance and politeness configuration. |
| 65 | [RSSHub](https://github.com/DIYgod/RSSHub) | Feed adapters for public sources; check each route's terms and source API. |

### D. Platform, scholarly, and content-source APIs (35)

| # | Candidate | Kind / access qualification |
|---:|---|---|
| 66 | [Reddit official Data API](https://www.reddit.com/dev/api/) | Authorized API only; repository policy does not permit direct Reddit fetching. |
| 67 | [PRAW](https://github.com/praw-dev/praw) | Python client for authorized Reddit API use; requires user approval/access and current terms. |
| 68 | [Reddrix](https://github.com/Coding-Doctor-Omar/reddrix) | Existing local project reference (`HANDOFF.md` says v1.2.18 and records `FatalAntiBotBlockError`); README describes unauthenticated Reddit scraping, which is **excluded** under this repository's no-direct-fetch rule. No source code execution or access test. |
| 69 | [Arctic Shift](https://github.com/ArthurHeitmann/arctic_shift) | Historical Reddit dataset tooling; access, provenance, privacy, license and lawful use require review; not a scraping workaround. |
| 70 | [Pushshift](https://github.com/pushshift/api) | Historical Reddit archive/API; availability/access and Reddit authorization are not assumed. |
| 71 | [YouTube Data API v3](https://developers.google.com/youtube/v3) | Official metadata/search API; quota/auth applies; search does not grant arbitrary transcripts. |
| 72 | [google-api-python-client](https://github.com/googleapis/google-api-python-client) | Official Google API client; **prior**. |
| 73 | [youtube/api-samples](https://github.com/youtube/api-samples) | Official API examples; **prior**; sample code, not transcript corpus. |
| 74 | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Conditional metadata/subtitle tool; use only where permitted; not a policy bypass recommendation. |
| 75 | [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) | Third-party transcript retrieval; availability/terms and authorization must be verified first. |
| 76 | [GitHub REST API](https://docs.github.com/en/rest) | Official structured repository, issue, release, code-search endpoints; auth/rate limits. |
| 77 | [GitHub GraphQL API](https://docs.github.com/en/graphql) | Structured and field-selective GitHub queries; cost/rate limit rules apply. |
| 78 | [`gh` CLI](https://github.com/cli/cli) | Official client for authenticated/public GitHub operations; useful local integration. |
| 79 | [GH Archive](https://www.gharchive.org/) | Public GitHub event history; event metadata, not full repository source search. |
| 80 | [GitHub Archive BigQuery](https://cloud.google.com/bigquery/public-data) | Queryable event data; check billing/quota before use; no paid query approved. |
| 81 | [Stack Exchange API](https://api.stackexchange.com/) | Official structured questions/answers/tags; documented quota/backoff and attribution. |
| 82 | [StackPrinter](https://stackprinter.appspot.com/) | Printable public Q&A view; fetch within service terms, not an independent index. |
| 83 | [Stack Exchange Data Explorer](https://data.stackexchange.com/) | Read-only structured SQL datasets with refresh lag; separate from live API. |
| 84 | [Discourse API](https://docs.discourse.org/) | Site-enabled topic/post API and pagination; each instance's policy governs. |
| 85 | [Hacker News Firebase API](https://github.com/HackerNews/API) | Official item/story/comment JSON. |
| 86 | [Algolia Hacker News Search](https://hn.algolia.com/api) | Search API over HN content; independent HN-specific backend, not general web. |
| 87 | [Lemmy API](https://join-lemmy.org/docs/en/api/) | Federated forum/community API; instance-specific availability and policy. |
| 88 | [Flarum API](https://docs.flarum.org/) | Forum API where enabled; not universal across forums. |
| 89 | [OpenAlex API](https://docs.openalex.org/) | Scholarly metadata/abstracts and semantic search; current engine uses it. |
| 90 | [Crossref REST API](https://api.crossref.org/) | DOI/metadata registry and references; current engine uses it. |
| 91 | [Europe PMC REST API](https://europepmc.org/RestfulWebService) | Biomedical publications and open-access full text where available. |
| 92 | [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/) | PubMed/NCBI structured retrieval; existing engine batches abstracts, not full text. |
| 93 | [arXiv API](https://info.arxiv.org/help/api/index.html) | Scholarly metadata/abstracts; existing engine uses API. |
| 94 | [Semantic Scholar API](https://api.semanticscholar.org/api-docs/) | Papers/abstracts/citations; existing engine uses API; API-key/rate state can change. |
| 95 | [CORE API](https://core.ac.uk/services/api) | Open-access scholarly metadata/full text where licensed; account/quota terms verify. |
| 96 | [OpenAIRE Graph API](https://graph.openaire.eu/) | Scholarly outputs/projects/datasets; API access conditions verify. |
| 97 | [DOAJ API](https://doaj.org/api/v2/docs) | Open-access journal/article metadata. |
| 98 | [Unpaywall API](https://unpaywall.org/products/api) | DOI-to-open-access-location lookup; email/key policy applies. |
| 99 | [DataCite REST API](https://support.datacite.org/docs/api) | Dataset/research output metadata and DOI resolution. |
| 100 | [Zenodo REST API](https://developers.zenodo.org/) | Research outputs, files and metadata; quotas/auth for writes differ from reads. |

### E. Local lexical, hybrid, and semantic indexing (37)

| # | Candidate | Type / role |
|---:|---|---|
| 101 | [SQLite FTS5](https://www.sqlite.org/fts5.html) | Embedded inverted index; recommended first local baseline. |
| 102 | [Apache Lucene](https://github.com/apache/lucene) | Mature Java lexical/index library. |
| 103 | [Tantivy](https://github.com/quickwit-oss/tantivy) | Rust embedded BM25/index library; top lexical alternative to benchmark. |
| 104 | [Apache Solr](https://github.com/apache/solr) | Lucene-based search service. |
| 105 | [OpenSearch](https://github.com/opensearch-project/OpenSearch) | Distributed search service; heavy for single-PC first step. |
| 106 | [Elasticsearch](https://github.com/elastic/elasticsearch) | Lucene-based search service; version-specific license/terms review. |
| 107 | [Meilisearch](https://github.com/meilisearch/meilisearch) | Typo-tolerant search server; compare RAM/index size. |
| 108 | [Typesense](https://github.com/typesense/typesense) | Search server with typo tolerance/facets; service footprint/terms review. |
| 109 | [Sonic](https://github.com/valeriansaliou/sonic) | Lightweight text-search backend. |
| 110 | [Manticore Search](https://github.com/manticoresoftware/manticoresearch) | Search server descended from Sphinx; benchmark self-hosted mode. |
| 111 | [Sphinx Search](https://github.com/sphinxsearch/sphinx) | SQL-oriented search daemon; maintenance/current support check. |
| 112 | [Xapian](https://github.com/xapian/xapian) | C++ search library with bindings; embedded/index alternative. |
| 113 | [Whoosh](https://github.com/mchaput/whoosh) | Pure-Python lexical search; simple but performance/maintenance check. |
| 114 | [BM25S](https://github.com/xhluca/bm25s) | Python sparse BM25 retrieval for offline corpora. |
| 115 | [Pyserini](https://github.com/castorini/pyserini) | Lucene/Anserini retrieval and reproducible IR evaluations. |
| 116 | [Vespa](https://github.com/vespa-engine/vespa) | Integrated lexical/vector ranking platform; feature-rich but operationally larger. |
| 117 | [Quickwit](https://github.com/quickwit-oss/quickwit) | Rust search over large object-store-oriented datasets/logs. |
| 118 | [ZincSearch](https://github.com/zincsearch/zincsearch) | Search service; current maintenance/compatibility verify. |
| 119 | [Bleve](https://github.com/blevesearch/bleve) | Go embedded search/index library. |
| 120 | [ParadeDB](https://github.com/paradedb/paradedb) | PostgreSQL BM25/search extension; adds database/service operations. |
| 121 | [DuckDB FTS](https://duckdb.org/docs/stable/core_extensions/full_text_search.html) | Embedded SQL full-text extension; evaluate as analytical/local alternative. |
| 122 | [PGroonga](https://github.com/pgroonga/pgroonga) | PostgreSQL full-text extension; separate DB service. |
| 123 | [RediSearch](https://github.com/RediSearch/RediSearch) | Redis search/vector module; requires Redis operations. |
| 124 | [FAISS](https://github.com/facebookresearch/faiss) | Dense vector search library; not lexical. |
| 125 | [hnswlib](https://github.com/nmslib/hnswlib) | HNSW approximate nearest-neighbor index; memory/recall tuning. |
| 126 | [USearch](https://github.com/unum-cloud/USearch) | Compact vector search library with multiple language bindings. |
| 127 | [Annoy](https://github.com/spotify/annoy) | Read-only/static ANN trees; useful for immutable snapshots. |
| 128 | [Qdrant](https://github.com/qdrant/qdrant) | Vector database; server/embedded options and filtering. |
| 129 | [Chroma](https://github.com/chroma-core/chroma) | Vector database for local collections; test persistence and footprint. |
| 130 | [LanceDB](https://github.com/lancedb/lancedb) | Embedded/vector database with columnar storage. |
| 131 | [sqlite-vec](https://github.com/asg017/sqlite-vec) | SQLite vector extension; attractive co-location, verify index/query performance. |
| 132 | [sqlite-vss](https://github.com/asg017/sqlite-vss) | Earlier SQLite vector extension; compare maintenance/compatibility to sqlite-vec. |
| 133 | [Milvus](https://github.com/milvus-io/milvus) | Vector database, generally larger operational footprint. |
| 134 | [Weaviate](https://github.com/weaviate/weaviate) | Vector/hybrid database and service. |
| 135 | [pgvector](https://github.com/pgvector/pgvector) | PostgreSQL vector extension; useful if PostgreSQL already exists. |
| 136 | [DiskANN](https://github.com/microsoft/DiskANN) | Disk-backed ANN research/implementation for large vector sets. |
| 137 | [ScaNN](https://github.com/google-research/google-research/tree/master/scann) | Vector search library; packaging and platform compatibility review. |
| 138 | [reddit-mcp-server](https://github.com/eliasbiondo/reddit-mcp-server) | README advertises unauthenticated Reddit search; excluded under the repository's no-direct-fetch rule, listed only as a competing implementation to assess against authorized routes. |
| 139 | [OpenStax](https://openstax.org/) | Open educational textbooks; publisher content and metadata, not a general web index. |
| 140 | [OER Commons](https://www.oercommons.org/) | Educational resource catalog; check catalog access and reuse terms per item. |
| 141 | [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Main_page) | Structured discovery/content API for Wikimedia and other MediaWiki instances. |
| 142 | [WordPress REST API](https://developer.wordpress.org/rest-api/) | Structured public post/page metadata when enabled; useful for independent blogs. |
| 143 | [Ghost Content API](https://docs.ghost.org/content-api/) | Structured published posts for sites that expose the API/key. |
| 144 | [feedparser](https://github.com/kurtmckee/feedparser) | RSS/Atom parsing library for incremental blog, documentation and podcast discovery. |
| 145 | [Podcast Index API](https://podcastindex-org.github.io/docs-api/) | Podcast metadata/search service; API terms/key and limits need review. |
| 146 | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Local speech-to-text for lawfully obtained/authorized audio; CPU/GPU speed depends on model and hardware. |
| 147 | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Quantized local speech-to-text, including Windows support; transcription is not a podcast search index. |

## Quantitative comparison and limits of evidence

| Candidate/system | Requests/s or docs/min | Results/request | Quota/limits | Retrieval success, coverage, freshness | CPU/RAM/storage/bandwidth | Windows / license / cost |
|---|---|---|---|---|---|---|
| Current experimental engine | **Unknown as measured.** Config arithmetic only: SearXNG ~15 query starts/min; academic ~20/provider/min before latency. PubMed one stored test: 3 requests/3.2 s. | SearXNG payload varies by backend/page; academic `academic_per_query=25`; Agent Reach configured limit 10. | SearXNG upstream limits vary by engine; academic policies vary; provider cooldowns in code. | No common source success/coverage/freshness benchmark; 30-day successful document reuse. | Fetch workers 8; 15 MB response cap; CPU/RAM/bandwidth not measured. SQLite stores raw compressed blobs and content. | Windows 11/Python 3.13 described in project docs; code/dependencies license review already local; no new service cost. |
| Marginalia / Mwmbl / YaCy | **Unknown here.** No RPS or docs/min claim accepted without upstream reproducible benchmark. | Service-dependent; measure real API responses. | Current public quotas/terms not verified; Marginalia's prior key probe got 429. | Their independent indexes make them valuable despite unknown absolute recall; freshness not measured locally. | Remote API minimal local cost; self-hosted YaCy needs crawl storage and operations. | Marginalia AGPL-3.0 with README exceptions per prior report; Mwmbl AGPL-3.0; YaCy GPL-family; check commercial use and service terms. |
| Common Crawl | Not comparable to live search RPS. CDX lookup + S3 range fetch is a two-stage pipeline. | Index returns capture records; WARC/WET record sizes vary. | Public infrastructure/service request rules apply; exact current limit not verified. | Historical crawl coverage, snapshot-specific; cannot claim current freshness/full web coverage. | Selective ranges reduce transfer vs full crawl; full datasets are petabyte-class according to project scale, not suitable for this PC. | Free public dataset access subject to service policy; object storage bandwidth/network cost can arise. |
| Internet Archive | Not comparable as general web search. URL capture and item metadata are separate queries. | Varies by API and item. | Follow current IA API/automation policies; exact requests/min not verified. | Historical captures/items only; content may be absent, restricted or stale. | Per-item fetch/OCR/processing varies; no local resource benchmark. | Public use/access can be free but is not unlimited; archival/data rights vary. |
| Scrapy / Crawlee / Crawl4AI | **Unknown on this workload.** Published framework benchmarks are not transferable without same site mix and policy. | Depends on page/API; no uniform count. | Must configure per-host/provider concurrency; framework defaults are not authorization. | Measure completion and useful-content rate, not HTTP response rate. | Browser crawling can be much heavier than static HTTP; no local comparative data. | Scrapy BSD-3; Crawlee Apache-2.0; Crawl4AI Apache-2.0 per existing repo report; browser/runtime dependencies differ. |
| SQLite FTS5 / Tantivy / Lucene / Meilisearch / Typesense | **Unknown on this corpus;** benchmark proposed. | Not applicable; indexed documents/query results are configurable. | No external query quota; local CPU/disk caps. | Query coverage limited to ingested corpus; freshness is the collection schedule. | Use explicit sizing estimates above; measure indexing throughput, peak disk/RAM and cold/warm p95. | SQLite FTS5 no separate license (SQLite public domain); Tantivy MIT; Lucene Apache-2.0; Meilisearch core is MIT but repository also identifies Business Source License 1.1 enterprise components and a separately licensed connector; Typesense GPL-3.0 per repository metadata. Recheck exact version/component. |
| FTS/vector alternatives | **Unknown locally.** Library authors' benchmarks are not comparable to this PC/corpus unless exact model, dimensions, recall and hardware match. | top-k is a chosen query parameter. | No provider quotas when local; model/dataset download costs are out of scope here. | Need judged relevant qrels and semantic recall tests. | Estimated vector memory formula given above; HNSW graph/alloc overhead must be measured. | License/platform vary by project; native wheels, SIMD and Windows support require validation. |
| Official vertical APIs | **Unknown / endpoint-specific.** Existing PubMed batch result is one narrow experiment, not a general RPS target. | Current config: academic query size 25, PubMed batch up to 200; official endpoint caps may differ. | Terms and quotas are dynamic; use official quota documentation and user credentials, no quota consumed here. | High structured coverage within each platform, near-zero outside it; freshness varies by platform. | Usually low local CPU; network/response size depends on payload and query. | Mostly free access with API-specific terms; some require keys, contact email, attribution or paid tiers. |
| Commercial/hosted search/content APIs | **Unknown and not evaluated.** No live calls. | Vendor endpoint-specific; verify maximum results and whether continuation pages count against quota. | Current free quotas, RPS, credits and pricing not verified in this environment; not consumed. | Search index/source provenance varies; must test source overlap and content completeness. | Cost/network/data sent to third party must be evaluated; no local CPU index requirement. | Paid service risk; no adoption or quota use without explicit approval. |

**Do not compare:** a maintainer's pages/sec on an in-memory benchmark against this engine's unique useful documents/min; result records are not documents; extracted body text is not necessarily complete or useful; cache hits are not new discovery; index query speed is not corpus freshness; API free tiers are not stable contractual quotas.

## Proposed architecture and rollout

### Phase 0 — immediate, zero new service

- Keep current engine and all restrictions. Instrument per-provider query latency, result count, unique canonical URLs, new domains, retry/cooldown time, bytes, fetched/partial/failed/skipped counts, and unique useful documents after blinded relevance labels.
- Add a scheduler experiment, not a production edit: compare serial baseline with bounded provider-specific concurrency (start at 2 workers/provider; cap by documented upstream policy; global small cap). Persist results as each future completes. Disable/defer provider work on 429, 403, explicit block, or policy denial.
- Run provider selection by *expected marginal useful yield per permitted request/minute*, learned from historical query/provider outcomes. Maintain minimum exploration for each independent index so the scheduler does not starve small-web/community sources due to low raw yield. Do not use opaque quality scores to discard results.
- Use canonical URL/response validators and existing caches; continue 30-day content reuse. Batch identifiers only through officially documented batch endpoints.

### Phase 1 — independent-index paired test

- Use the same frozen query set, language, topic, per-provider page budget and timing window for current SearXNG, Marginalia, Mwmbl, and selected academic/vertical providers. Make no paid requests. Verify terms and free access first; if unavailable or rate-limited, record as unavailable, do not retry around it.
- Deduplicate by normalized canonical URL and body hash; measure index-family overlap, new domains, new unique useful sources, useful full-text documents/min, partial/failure reasons, freshness, and query latency. Pair topics and report confidence intervals by topic/domain cluster.
- Keep each provider's results even if redundant for audit; rank/fuse, don't irreversibly drop them.

### Phase 2 — local corpus index

- Prototype FTS5 over existing stored documents. Search by BM25 and filters; test incremental update, duplicate detection support, retrieval of known relevant pages and storage footprint using the committed database only. Do not download or execute an external dataset for this research task.
- Compare Tantivy on identical canonical text/fields and query set, same Windows hardware, with warm/cold latency, ingest docs/sec, peak memory, index size, compaction time, update/delete semantics and crash recovery.
- Add semantic ANN only when it increases judged relevant recall at controlled latency. Use an existing approved model only; avoid a new model download until owner approval. Evaluate hybrid rank fusion with lexical-only and semantic-only ablations.

### Phase 3 — background collection only if needed

- Use scheduled incremental crawling only for a documented seed list of public, crawl-permitted sources/feeds. A crawl frontier must include per-host budgets, robots checks, freshness policy, canonicalization, dedup and deletion/takedown handling.
- Consider distributed queues/crawlers only after single-machine benchmarks show a CPU/network bottleneck and additional hardware is approved. A distributed system cannot make disallowed access permissible.

## Controlled benchmark proposals

All tests below are proposals. No test was run as part of this research.

1. **Search provider marginal recall:** frozen 30–50 query/topic pairs across obscure tutorials, independent blogs, forum/QA, public documentation, GitHub, educational sites, scholarly, and video metadata. Matched page/result budget per provider; randomized run order. Report raw URLs, unique canonical URLs, unique domains, index-family Jaccard overlap, blinded useful sources, useful sources/request and useful sources/min. Record unavailable/quota errors and do not replace failed results silently.
2. **Search concurrency ladder:** identical authorized API queries at serial, 2-way, 4-way provider-local concurrency; separate provider and global semaphores. Track request starts/s, p50/p95 latency, results/min, error/429 rate, cooldown seconds, and useful documents/min. Stop at first limit/error; no production-domain stress test.
3. **Fetch worker ladder:** only a local fixture and/or explicitly authorized test endpoints; 1/2/4/8 workers, then only if policy permits higher. Test mixed host latencies, redirects, gzip, streaming max bytes, robots denial, 429 `Retry-After`, 5xx, timeout and duplicate requests. Measure successfully extracted useful text/min, CPU, RSS, bandwidth, retries and denial compliance.
4. **Provider-aware scheduler:** compare FIFO, round-robin, historical yield-per-query, and exploration-preserving yield-per-request. Same candidate pool and total request budget. Report coverage by index family and content type; ensure rare source families aren't starved.
5. **Local index scale:** 100k / 1M / 10M documents (synthetic fixtures or separately authorized corpus; no large download for current task). Compare FTS5/Tantivy/BM25S at identical tokenizer, fields, corpus and query set. Record ingest docs/s, incremental update cost, 50/95/99th percentile query latency, index/raw size, peak RAM/CPU, merge/vacuum duration, and restart/recovery.
6. **Hybrid retrieval:** lexical BM25 vs local semantic ANN vs reciprocal-rank fusion on blinded known-relevant query/document judgments. Measure Recall@k, nDCG@k, useful unique docs/min and false-negative audit. Include non-English and short forum posts; preserve lexical-only fallback.
7. **Extraction quality/throughput:** use the repository's WCXB and stored authorized pages, stratified by page type, with fixed tool versions. Report text precision/recall/F1 and source-specific usable-content rate alongside pages/sec, bytes/sec and RAM. Existing PR #2 reports Resiliparse faster but lower held-out quality, showing speed alone is insufficient.
8. **Cache/dedup/revisit:** replay identical URLs with ETag/Last-Modified, content changes, canonical aliases, same-body mirror and transient denial. Measure saved network bytes/time and stale/false-merge rates; do not let an error page poison content dedup.

Primary metric for live source acquisition: **blinded, unique, useful documents with enough usable content per minute**, segmented by provider family and measured under an explicit compliant budget. Secondary: coverage of query intent × source type × origin; successful full-text proportion; freshness; latency; bytes; rate-limits; cost; cache reuse. Search-wide recall cannot be claimed without a pooled, independently judged candidate set.

## Ranked improvements by impact, cost, and difficulty

| Priority | Improvement | Expected impact | Cost | Difficulty | Timing / caveat |
|---:|---|---|---|---|---|
| 1 | Instrument end-to-end useful-docs/min and provider overlap | High (makes bottleneck visible) | None | Low | Immediate; use stored runs first and labels independent from engine. |
| 2 | Benchmark bounded per-provider concurrent search scheduling | High speed potential | None for current providers | Medium | Immediate experiment; preserve per-provider limits/cooldowns and 429 handling. |
| 3 | Add FTS5 over existing stored documents | Medium-high for cross-run reuse, no new-web coverage | Free; local disk | Low-medium | Immediate prototype from existing DB; not a replacement for web discovery. |
| 4 | Paired Marginalia and Mwmbl index test | High potential coverage in independent web | Free access conditional | Low test / medium integration | First new index candidates; check quota/terms before any request. |
| 5 | Improve official API batching/structured retrieval where docs allow | Medium-high on vertical corpora | Usually free within quota | Medium | Expand only after official quota/terms review; existing PubMed batching already works. |
| 6 | Per-provider adaptive scheduler allocation with exploration floor | Medium coverage efficiency | None | Medium | After baseline telemetry; avoid overfitting provider yield or dropping source classes. |
| 7 | Async fetch transport comparison (HTTPX/aiohttp) | Low-medium, workload-dependent | Free | Medium | Benchmark on fixtures/authorized endpoints; requests already pools keep-alive connections. |
| 8 | Tantivy vs FTS5 at 100k/1M | Medium for local search latency/scale | Free | Medium | Needed only if actual FTS5 benchmark fails target. |
| 9 | Add approved feeds/APIs for forums, GitHub, Stack Exchange, repositories | Medium for targeted tasks | Free/quotas vary | Medium | Scope to public/authorized endpoints; source APIs do not imply arbitrary thread access. |
| 10 | Local semantic ANN hybrid layer | Medium recall on paraphrase queries | CPU/model/index cost | Medium-high | Only with evidence of lexical retrieval misses; local model and license approval required. |
| 11 | Query Common Crawl/Wayback for known URLs | Low-medium historical recovery | Free access; bandwidth/time | Medium | Useful for known URL/capture recovery, not generic keyword discovery. |
| 12 | Self-host broad web index / distributed crawl | Potentially high eventual coverage; low initial yield | Very high storage, bandwidth, operations | Very high | Requires hardware, seed policy, long crawl times and monitoring; not an immediate consumer-PC fix. |
| 13 | Commercial search/content APIs | Possible breadth/processed text | Paid quota and data exposure | Low-medium | Explicit approval required; not included in no-cost baseline or used here. |
| 14 | Move local corpus to OpenSearch/Elasticsearch or a vector DB | Low until current store shows bottleneck | High RAM/disk/ops | Medium-high | Not justified at 100k without benchmark; service can reduce simplicity/reliability. |

### Immediate vs additional resource requirements

- **Immediate/no additional hardware or paid service:** add telemetry; run offline benchmarks; provider scheduler prototype; FTS5 prototype against already committed data; improve cache keys/conditional requests; test current official APIs within existing authorized configuration after owner approval.
- **Conditional external service access:** Marginalia/Mwmbl, platform APIs, archive queries and any hosted extraction/search provider require checking live terms, quotas and access before requests. No quota was used.
- **Additional hardware/storage likely:** multi-million document historical corpus, local broad crawl, 10M full-text plus full-precision semantic ANN, or distributed crawler. A large local corpus also needs backup/retention and bandwidth budgets.
- **Paid service:** Exa/Tavily/Brave/Jina or other paid tiers only after explicit user approval, cost ceiling and data-handling review. No paid service has been called.

## Source list and paths for first-wave verification

| Candidate | Primary source | Exact paths/readme areas worth inspecting before a benchmark |
|---|---|---|
| Current engine | [`bugshootr/rengine-research`](https://github.com/bugshootr/rengine-research) | `experimental/rengine/engine.py::run_queries`; `experimental/rengine/net.py::{Http,RequestsTransport}`; `experimental/rengine/extract.py::{Extractor.run,fetch_one}`; `experimental/rengine/sources/{searxng,academic,apis,agentreach,base}.py`; `experimental/rengine/store.py`; `experimental/rengine/profiles/default.toml`; `HANDOFF.md`. |
| SearXNG | [upstream](https://github.com/searxng/searxng) | `searx/engines/`, `searx/search.py`, settings engine configuration and rate-limit docs. Count actual enabled engine-to-index dependencies. |
| Marginalia | [upstream](https://github.com/MarginaliaSearch/MarginaliaSearch) | `code/`, `doc/`, API/query and crawler/index docs; confirm public endpoint, quota, index freshness and result licensing. |
| Mwmbl | [upstream](https://github.com/mwmbl/mwmbl) | `mwmbl/`, `mwmbl_rank/`, `deploy/crawler/`, `docs/`; distinguish its crawler/index from query frontend. |
| YaCy | [upstream](https://github.com/yacy/yacy_search_server) | `source/net/yacy/` and crawl/index configuration; confirm peer corpus, crawl policies and hardware requirements. |
| Common Crawl | [index API](https://index.commoncrawl.org/), [cc-index-server](https://github.com/commoncrawl/cc-index-server) | CDX query docs, index format, WARC range retrieval and source manifest; do not infer full-text capability from CDX. |
| Scrapy | [upstream](https://github.com/scrapy/scrapy) | `scrapy/core/engine.py`, `scrapy/core/downloader/`, scheduler, downloader slots, robots middleware and retry middleware. |
| Crawlee | [upstream](https://github.com/apify/crawlee) | `packages/core/src/autoscaling/`, request queue, crawler concurrency and robots/session configuration. |
| Crawl4AI | [upstream](https://github.com/unclecode/crawl4ai) | `crawl4ai/async_webcrawler.py`, `async_configs.py`; inspect browser, proxy, stealth options and ensure excluded. |
| SQLite FTS5 | [official docs](https://www.sqlite.org/fts5.html) | tokenizer, external-content tables, prefix indexes, `optimize`, `integrity-check`, BM25 and tokenizer language limitations. |
| Tantivy | [upstream](https://github.com/quickwit-oss/tantivy) | schema/index writer, segment merge, query parser/BM25, Python binding availability for Windows. |
| GitHub Search | [REST docs](https://docs.github.com/en/rest/search/search) | search endpoints, result/page caps, rate-limit headers and auth scope; compare with existing Agent Reach path. |
| Stack Exchange | [API docs](https://api.stackexchange.com/) | filters, body fields, paging and backoff headers; attribution/license obligations. |
| YouTube | [Data API docs](https://developers.google.com/youtube/v3) | search quota cost, captions ownership/authorization, terms and current transcript availability; search results are not captions. |
| Internet Archive | [developer docs](https://archive.org/developers/) | Advanced Search, metadata, download/automation policy, Wayback CDX; distinguish item full-text from web full-text. |

## Conclusion

The repository already has a sound durable evidence store, selective extraction, batching for PubMed, cache reuse, source provenance, per-domain pacing and cooldown handling. Its largest clear immediate bottleneck is **serial discovery scheduling**, while the largest coverage gap is **not enough demonstrably independent search indexes and authorized vertical sources**. The largest structural gap for repeated work is the absence of a persistent lexical index over documents already stored.

The efficient path is therefore incremental and testable: measure the current funnel, safely overlap independent providers, test genuinely independent indexes, make prior retrieved content searchable with FTS5, then compare Tantivy and semantic retrieval only if the measured corpus warrants it. Archives and crawling are supporting routes with specific strengths, not a magical public full-text index. No throughput figure should be claimed until identical budgets, policies, query sets and blinded usefulness labels have been measured.
