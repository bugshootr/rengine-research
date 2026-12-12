# Ranked shortlist (provisional)

Ranking values technical fit for broad web research at scale, local/modular operation, inspectable evidence and achievable cost—not popularity. Repository documentation and benchmark claims are not independent validation. No candidate has been load-tested at hundreds or thousands of sources per task.

| Rank | Project | Role | Confidence |
|---|---|---|---|
| 1 | [Local Deep Research](https://github.com/LearningCircuit/local-deep-research) | Best local-first complete-system candidate; broad search integrations, private-document search and configurable local/cloud LLMs. | High for documented feature set; throughput unverified |
| 2 | [DeerFlow](https://github.com/bytedance/deer-flow) | Best extensible agent harness; subagents, filesystem, memory, sandbox, MCP and long-horizon task runtime; research-specific lineage is now v1.x. | High for harness features; 2.0 research quality/scale unverified |
| 3 | [insane-research](https://github.com/fivetaku/insane-research) | Best ready-to-use Claude Code/Codex workflow in this pass: seven phases, 3–5 parallel agents, source grades, cross-checks, resume state. | README verified; per-task source ceiling unreported |
| 4 | [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw) | Strong autonomous scientific-paper pipeline; distinctive ACP/Claude Code backend can avoid a separate LLM API key when the user's CLI subscription permits it. | README/license verified; not general-purpose web research |
| 5 | [MiroThinker](https://github.com/MiroMindAI/MiroThinker) | Research-agent model/runtime ecosystem with published BrowseComp-family evaluations; strongest model/benchmark candidate, not established here as a turnkey free research stack. | README/license verified; advertised scores are project-reported |
| 6 | [AI-Researcher](https://github.com/HKUDS/AI-Researcher) | Scientific-innovation workflow and benchmark suite; more relevant to automated research ideation than broad web-source synthesis. | README verified; license not confirmed |
| 7 | [web-researcher-mcp](https://github.com/zoharbabin/web-researcher-mcp) | Useful evidence-aware local MCP acquisition layer: searches/reads primary sources and checks citations; complement, not a deep-research orchestrator. | README/license verified; provider limits/cost vary |
| 8 | [research-agent-skills](https://github.com/KalarisLabs/research-agent-skills) | Large Claude Code/Codex-compatible skills collection with research and citation-verification skills; best used to augment an existing agent harness, not a stand-alone engine. | README verified; benchmark and catalog claims need task-level reproduction |

## Technical assessment of leading candidates

### Local Deep Research — https://github.com/LearningCircuit/local-deep-research

- **Verified capability:** README describes 10+ search engines, web and academic research (including arXiv/PubMed), private documents, a local web application, and connectors for local models such as Ollama/llama.cpp as well as hosted providers. The README links a SimpleQA benchmark page and advertises approximately 95% for a specified model/configuration; this is a project-published result, not a general accuracy or large-corpus throughput guarantee.
- **Distinctive advantage:** Best match for local-first experimentation and avoiding per-call LLM charges; provider breadth provides modular search. MIT license verified from `LICENSE`.
- **Requirements/cost:** Python project with packaged/Docker deployment indicated; a local model shifts cost to RAM/VRAM/CPU/GPU. Hosted model/search APIs may incur charges or impose quotas. Exact minimum hardware and API costs depend on selected model/providers and are not established in this pass.
- **OS/integration:** Windows support and MCP/agent integration details need direct verification. Android/Termux suitability is unverified; assume no until dependencies are tested. It can use configured model providers, but no evidence that it can consume an existing Claude Code or Codex subscription as a billing substitute.
- **Maintenance/maturity:** Search listing showed 9.7k stars and update 2026-12-12; active project, but star count is not maturity evidence.
- **Limitations/role:** A promising replacement candidate, but no demonstrated ingestion of hundreds/thousands of sources per question was found. Benchmark only tests the author's stated setup/task; its result must not be extrapolated to other configurations.

### DeerFlow — https://github.com/bytedance/deer-flow

- **Verified capability:** Current README says 2.0 is a ground-up rewrite into a general-purpose harness with planning/subagents, filesystem, memory, sandboxed execution, MCP, browser control, and model-agnostic OpenAI-compatible providers. Its earlier deep-research framework remains on the `main-1.x` branch; do not conflate v1 research behavior with v2.
- **Distinctive advantage:** Broadest documented orchestration/runtime surface in this group; usable as a base for custom large-scale research with explicit source management and workflow instrumentation.
- **License/requirements/cost:** MIT. Documented local development requires Python 3.12+ and Node.js 22+; Docker is recommended. Model API cost depends on selected provider; compatible local models can avoid hosted inference charges, subject to compute needs.
- **OS/integration:** README includes a coding-agent setup prompt and documents Claude Code/Codex-compatible agent usage, MCP, and Docker/local development. Windows can plausibly run through Docker/WSL but was not certified by a Windows-specific statement in the inspected README; Android/Termux not established. Existing Claude/Codex subscription usage as a model backend is not documented.
- **Maintenance/maturity:** Search listing showed 86k stars and update 2026-12-12; active and substantial. No reproducible research-throughput benchmark was identified in the inspected README.
- **Limitations/role:** Replacement for an orchestration layer, not a proven out-of-box high-volume research product. Sandboxed command execution makes careful deployment/security configuration important. Extensive customization likely needed for source deduplication, sampling and evidence audit.

### insane-research — https://github.com/fivetaku/insane-research

- **Verified capability:** README documents a seven-phase Claude Code plugin workflow: scoping, query planning, parallel web/academic agents, triangulation, synthesis, QA and packaged report; grades sources A–E; key claims are required to have two independent sources; sessions can be resumed from state. Codex install path is also documented.
- **Distinctive advantage:** Ready-made, citation-oriented workflow with direct coding-agent compatibility; this is an effective prototype/methodology to compare against custom pipelines.
- **License/requirements/cost:** README declares MIT. Requires Claude Code CLI and web search (built-in WebSearch or search MCP); Codex plugin installation is documented. LLM charge may be covered by an eligible CLI subscription; search provider limits and any separately billed tools still apply.
- **OS/integration:** Claude Code/Codex integration is explicit. Underlying coding-agent CLI platform requirements apply; Android/Termux compatibility and Windows-specific support were not verified.
- **Maintenance/maturity:** Search listing showed update 2026-12-02 and 304 stars. Relatively small plugin; maturity and operation at high source counts are unproven.
- **Limitations/role:** Claims of triangulation/quality controls are documented design, not independent evidence that citations are correct. Agent counts are 3–5; no batching, rate-limit, cost or thousand-source benchmark is stated. Complementary workflow or baseline, not a proven throughput replacement.

### AutoResearchClaw — https://github.com/aiming-lab/AutoResearchClaw

- **Verified capability:** README describes idea-to-paper autonomous scientific research and OpenClaw integration, model/provider setup, budget guardrails and a Claude Code agent backend via ACP/acpx (README says no API keys required for that route). MIT license verified.
- **Distinctive advantage:** Explicitly supports routing work through Claude Code rather than a separate paid LLM API, subject to the user's subscription/CLI terms. Has cost threshold monitoring and pause behavior.
- **Requirements/cost:** Multiple pipeline agents and scientific-paper workflow; precise hardware/software minimums and per-run costs vary by backend and data/search providers. Other model backends and academic APIs may need keys; Semantic Scholar key is described as optional for higher limits.
- **OS/integration:** README calls out cross-platform support and ACP/OpenClaw. Claude Code access is explicit; Codex support was not verified. Windows version details and Android/Termux support were not verified.
- **Maintenance/maturity:** Search listing showed 15k stars and update 2026-12-12; license MIT. README includes a paper, but no independent benchmark of general web-research breadth or throughput was reviewed.
- **Limitations/role:** Research-paper/experiment production is not equivalent to topic research across large collections of heterogeneous web sources; more complex setup and significant unattended-run risks. Complement for scientific R&D, not leading general web-research replacement.

### MiroThinker — https://github.com/MiroMindAI/MiroThinker

- **Verified capability:** README describes a research/prediction agent ecosystem, model releases and evaluations including BrowseComp and related benchmarks. The README's model score claims are developer-reported; license file is Apache-2.0.
- **Distinctive advantage:** Benchmark focus on difficult browsing/research tasks and open model artifacts can inform or power a local research stack.
- **Requirements/cost:** README notes API keys for its quick start; self-hosting model inference requires hardware sized to selected checkpoint, not a low-resource phone. Exact run costs and minimum hardware need checkpoint-specific verification.
- **OS/integration:** No verified direct Claude Code/Codex subscription backend or Android/Termux path. Local deployment may be possible on supported inference frameworks but remains model/configuration dependent.
- **Maintenance/maturity:** Search listing showed 8.5k stars and update 2026-12-12. Benchmark artifacts and model results are published; scores do not establish end-to-end source-count capacity or factual reliability in a user's domain.
- **Limitations/role:** Treat primarily as model/research runtime candidate rather than complete low-cost application until deployment, licenses for model weights/data, and inference costs are examined. Potential component/research comparison.

### AI-Researcher — https://github.com/HKUDS/AI-Researcher

- **Verified capability:** README presents autonomous scientific innovation, paper-generation workflows, resource filtering, and a benchmark suite. The benchmark/dataset claims are project documentation, not reproduced here.
- **Distinctive advantage:** Research-ideation/academic evaluation is its focus; differs from general web-research assistants.
- **License/requirements/cost:** A top-level `LICENSE` path was not available in this read, so license remains unconfirmed. README demonstrates API-key setup (including OpenRouter); hosted inference therefore costs depend on provider. Hardware and full OS matrix require further review.
- **Integration/maintenance:** No direct Claude Code/Codex subscription backend or Android/Termux compatibility verified. Search listing showed 5.9k stars and update 2026-12-12.
- **Limitations/role:** Scientific ideation is not evidence of high-volume source processing; consider as a methodology/evaluation reference pending license and setup review.

### web-researcher-mcp — https://github.com/zoharbabin/web-researcher-mcp

- **Verified capability:** README describes local MCP tooling for searching and reading web/primary sources (including filings, court records, patents and academic material) and checking citations. It says no API key is needed to start; particular providers are optional/configured and some require keys (e.g. Brave and EDGAR contact email). MIT license verified.
- **Distinctive advantage:** Modular acquisition and citation-check layer with MCP interface; potentially useful inside Claude/Codex rather than building browser retrieval from scratch.
- **Requirements/cost:** Local MCP server; free/default sources and configured provider quotas can vary. Paid/API-key costs are provider-specific; no single operating cost can be asserted.
- **OS/integration:** README has a Windows Claude Desktop configuration example and describes MCP integration; Codex and Android/Termux compatibility still need verification.
- **Maintenance/maturity:** Search listing showed 106 stars and update 2026-12-09. Small/early project; no large-corpus benchmark found.
- **Limitations/role:** Retrieval/citation tool, not autonomous planner or synthesis system. Best complementary component; validate provider coverage, source identity and citation checks for chosen workload.

### research-agent-skills — https://github.com/KalarisLabs/research-agent-skills

- **Verified capability:** README presents 280+ open skills with research, writing, citation verification and review workflows; explicitly supports Claude Code, Codex and other agent harnesses. It presents its own benchmark claims (including task wins and citation-check results); treat these as maintainer-reported pending reproduction. MIT declared in README.
- **Distinctive advantage:** Broad portable skill catalog and explicit installation routes; can compose existing coding-agent subscriptions into guided workflows without an application-specific API key.
- **Requirements/cost:** Agent CLI/runtime and whatever research, model or MCP providers each skill uses; costs/requirements are skill-specific.
- **OS/integration:** Claude Code plugin marketplace and Codex/other-harness installs are documented. Windows/Android/Termux compatibility is inherited from the host agent and dependencies, not uniformly established.
- **Maintenance/maturity:** Search listing showed update 2026-12-12 and 270 stars. Large scope; quality and security need skill-by-skill review.
- **Limitations/role:** Skills are instructions/integration assets, not a high-throughput crawler or source store. Best complementary system and methodological reference, not a stand-alone replacement.


## Category 2 preliminary shortlist (batch 1)

| Rank | Candidate | Incremental value |
|---:|---|---|
| 1 | [divyanshu-iitian/SearchForge](https://github.com/divyanshu-iitian/SearchForge) | Node ≥20; REST/MCP/CLI; explicit source routing; provider health, rank fusion and provenance; SearXNG and public specialized APIs, Jina rate limits. CI badge. Test category-routing and marginal gain; no independent new index. |
| 2 | [MarginaliaSearch/MarginaliaSearch](https://github.com/MarginaliaSearch/MarginaliaSearch) | Independent search index focused on non-commercial, human-authored web content; public API access and quotas require verification. Full self-host requires considerable disk; use permitted public API rather than building a new index. Particularly promising for obscure music tutorials and personal sites. |
| 3 | [agntn/web](https://github.com/agntn/web) | Node ≥26; common schema for thirteen providers, batch/fan-out, URL deduplication and provenance; CLI/library/MCP. Most providers need keys; local SearXNG option. README advertises existing-login Codex search; do not use that route before terms/authentication review. No paid APIs approved. |
| 4 | [cedarsaam/agent-search](https://github.com/cedarsaam/agent-search) | Python ≥3.10; SearXNG, parallel fetch, chunk citations, query expansion, typed GitHub searches via gh, Tavily-compatible endpoint, Claude Code/Codex MCP. LLM-dependent modes need backend; evaluate retrieval-only mode separately. Official-source boosting may underweight community content. |
| 5 | [brcrusoe72/agent-search](https://github.com/brcrusoe72/agent-search) | Native Python ≥3.11 or Docker, reachable SearXNG; domain scoring, dedupe, mode routing and documented mocked tests. Evaluate standard native mode only; do not use Tor, proxy or browser paths to circumvent filters or site restrictions. |
| 6 | [ihor-sokoliuk/mcp-searxng](https://github.com/ihor-sokoliuk/mcp-searxng) | Node ≥22; STDIO/HTTP MCP wrapper around existing SearXNG. Directly useful for point searches by coding agents. Little additional discovery breadth. Use existing trusted local instance. |

Full ranked batch and limitations: [02-search-infrastructure.md](02-search-infrastructure.md). This is a separate category ranking, not a cross-category comparison.


### Category 2 batch 2: recommended tests

- [mwmbl/mwmbl](https://github.com/mwmbl/mwmbl): Independent nonprofit web index, explicitly smaller than commercial indexes; test public authorized search for incremental obscure educational URLs; do not build a local index first.
- [youtube/api-samples](https://github.com/youtube/api-samples): Official YouTube API examples; priority to diagnose missing video discovery with the Data API search endpoint and its quota. Samples are a reference, not a crawler. No transcript access implied.
- [googleapis/google-api-python-client](https://github.com/googleapis/google-api-python-client): Python SDK for Google discovery APIs; potential authorized YouTube search adapter, requires configured API credentials and quota review; existing subscription does not imply API allowance.
- [sweetcornna/free-search-mcp](https://github.com/sweetcornna/free-search-mcp): Current README describes Rust single-binary MCP, scoped search/exec/ask, multiple verticals and no signup for basic usage. Evaluate only authorized source adapters, inspect permissions and network routes; no automatic agent/auth reuse.
- [KGKallasmaa/MetaSearchMCP](https://github.com/KGKallasmaa/MetaSearchMCP): Python FastAPI + MCP provider orchestration, normalized JSON, dedupe and partial failure handling. Candidate design for unified provider contracts, likely overlaps existing SearXNG; avoid parallel wrappers and inspect provider terms.
- [castorini/pyserini](https://github.com/castorini/pyserini): Reproducible sparse/dense IR toolkit, prebuilt indexes and judgments, REST/MCP. Use for offline rank-fusion/query-expansion experiments; local index retrieval does not replace public web discovery; Java/ML dependencies may be heavier.

Cross-batch priority: independent indexes Marginalia and Mwmbl; official YouTube discovery; then SearchForge/MetaSearchMCP as provider-routing references. Pyserini is a benchmark tool, not a web index replacement.


## Category 3 provisional shortlist (batch 1)

- [Murrough-Foley/web-content-extraction-benchmark](https://github.com/Murrough-Foley/web-content-extraction-benchmark): WCXB: 2,008 human-reviewed pages, 7 page types, 1,613 domains, held-out split; benchmark extraction on forums/docs/course pages rather than news only. Dataset/code license needs inspection. Published counts are authors' claims.
- [chatnoir-eu/chatnoir-resiliparse](https://github.com/chatnoir-eu/chatnoir-resiliparse): Optimized HTML/text parsing, encoding/content-type utilities and extraction; native extensions, build/coverage badges. Compare static fallback vs Trafilatura on stored HTML, including block-page classification.
- [docling-project/docling](https://github.com/docling-project/docling): Python 3.10+ structured PDF/document conversion, layout, reading order, tables and OCR; local model dependencies. Good for technical books and academic evidence, not required for simple text PDFs.
- [jsvine/pdfplumber](https://github.com/jsvine/pdfplumber): Character-level positions and tables, visual debugging, page metadata; tests documented for Python 3.10–3.14. Excellent lightweight comparison to pypdf for machine-generated PDFs; OCR not its core function.
- [mozilla/readability](https://github.com/mozilla/readability): Firefox Reader View article body extraction from DOM; Node requires DOM library. Compare recall/boilerplate leakage, especially non-article pages.

Full ranking: [03-content-extraction.md](03-content-extraction.md).


### Category 3 batch 2: recommended tests

- [buriy/python-readability](https://github.com/buriy/python-readability): Python readability-lxml main-text/title extraction; easy static fallback, README documents reproducible real-page benchmark. Compare on same forum/tutorial corpus, not article-only scores.
- [rushter/selectolax](https://github.com/rushter/selectolax): Cython/Lexbor HTML5 parser, CSS selectors, CI; lightweight DOM parsing and access-denial page detection. Native wheel/build availability must be checked for 3.13/Termux.
- [scrapinghub/extruct](https://github.com/scrapinghub/extruct): Extract embedded structured HTML metadata. Good complementary author/date/course/video schema extraction, without LLM. Not a body extractor.
- [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF): Layout-aware PDF engine, positional evidence, CPU Markdown conversion per current README. Commercial/AGPL and model terms need review. Compare with pdfplumber/Docling for page-linked citations.
- [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper): CTranslate2 local ASR, INT8 CPU/GPU, PyAV bundles decoding; published speed benchmarks depend on hardware. Transcribe only lawfully obtained audio; no video downloading or access bypass.
- [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp): Local native Whisper implementation, Windows MSVC/MinGW documented, CPU/GPU and quantized models. Strong candidate for low-memory authorized transcription; Termux deployment and accuracy need separate tests.
- [tkarabela/pysubs2](https://github.com/tkarabela/pysubs2): Python subtitle parsing/editing library with coverage badge, robust format normalization; retain timecodes and segment IDs in authorized transcript ingestion. Does not retrieve videos or captions.

Cross-batch priority: WCXB benchmark, Resiliparse/readability-lxml, extruct, Docling/pdfplumber, authorized local ASR. Compare against Firecrawl Local and Crawl4AI previously identified.


## Category 4 provisional shortlist (batch 1)

- [PrithivirajDamodaran/FlashRank](https://github.com/PrithivirajDamodaran/FlashRank): Small local CPU rerankers and optional listwise models; compare with MiniLM/FastEmbed at matched useful-source recall. Cross-encoder token cap requires passage selection; model terms separate.
- [AnswerDotAI/rerankers](https://github.com/AnswerDotAI/rerankers): Unified reranking API with optional model dependencies, useful to isolate backend swaps. Python 3.8–3.11 badge; verify 3.13 rather than assume. Remote models not approved.
- [xhluca/bm25s](https://github.com/xhluca/bm25s): Sparse-matrix BM25 in Python/NumPy, no Java or Torch; compare with lexical+semantic ordering, especially CPU/Android fallback if dependencies work.
- [MinishLab/model2vec](https://github.com/MinishLab/model2vec): Static token lookup models for dense/sparse retrieval and classification; very fast CPU claimed by vendor, validate actual difficult subset AUC and RAM. Useful for low-resource retrieval, not as sole filter.
- [huggingface/setfit](https://github.com/huggingface/setfit): Few-shot text classifiers using sentence-transformer examples; train on labelled calibration sets only, compare transfer and subgroup recall on fresh domains. ML dependencies/model cost.
- [cleanlab/cleanlab](https://github.com/cleanlab/cleanlab): Detect label errors, outliers/duplicates and select cases for relabeling; useful for Claude's noisy benchmark labels. Requires credible independent labels/probabilities; not a truth judge.

Full ranking: [04-intelligent-screening.md](04-intelligent-screening.md).


### Category 4 batch 2: recommended tests

- [ekzhu/datasketch](https://github.com/ekzhu/datasketch): MinHash/Jaccard/LSH similarity, Python ≥3.11 NumPy/SciPy. Candidate near-duplicate grouping; never use shared block-page text to discard distinct items.
- [rapidfuzz/RapidFuzz](https://github.com/rapidfuzz/RapidFuzz): Fast Python/C++ fuzzy matching and test badge; compare normalized resource titles/authors/URLs for duplicate candidate generation, then confirm by evidence.
- [ChenghaoMou/text-dedup](https://github.com/ChenghaoMou/text-dedup): MinHash-LSH and several corpus deduplication algorithms, reproducible benchmark suite. Useful offline duplicate error audit and threshold calibration; not a hard gate.
- [asreview/synergy-dataset](https://github.com/asreview/synergy-dataset): SYNERGY+ study selection dataset, sparse inclusion labels and bibliographic metadata. Useful external screening benchmark; scientific-study inclusion not general music-learning relevance; verify constituent data terms.
- [beir-cellar/beir](https://github.com/beir-cellar/beir): Heterogeneous IR benchmark and evaluation toolkit; compare rerankers and sparse/dense retrieval using standard judgments. Separate from real-world source utility and discovery.
- [terrier-org/pyterrier](https://github.com/terrier-org/pyterrier): Composable IR pipelines, sparse/dense/learned retrieval, reranking and experiments; testing badge. Compare fixed corpora and model choices with Pyserini; may be excessive for 500–2,000 sources.

Cross-batch priority: validate keep-all-screened first; offline BM25S/FlashRank/SetFit/Model2Vec ranking, RapidFuzz/MinHash duplicate audit, SYNERGY/BEIR benchmark and independent labels. No automatic rejections from rank alone.


## Category 5 batch 1 provisional shortlist

- [isaacus-dev/semchunk](https://github.com/isaacus-dev/semchunk): Python semantic boundary splitting, overlapping chunks and source offsets with interchangeable token counters. CI/coverage badges; developer RAG benchmark not reproduced. Strong candidate for evidence-preserving passage selection.
- [oguzhankir/omnichunk](https://github.com/oguzhankir/omnichunk): Structure-aware text/code/document chunking with traceable ranges and explicit budgets; CI and coverage badges. Useful for preserving headings and original evidence spans.
- [feyninc/chonkie](https://github.com/feyninc/chonkie): Lightweight Python chunking package, optional semantic chunking and coverage badge. Compare fixed-size and boundary-aware splitting; inspect dependency/model costs. Canonical metadata returned feyninc/chonkie.
- [ingridtoulotte/context-compressor](https://github.com/ingridtoulotte/context-compressor): Deterministic extractive compression, provenance/constraint checks, Python ≥3.8 and CI badge. Claimed losslessness must be independently tested for dropped negation, uncertainty and counterevidence.
- [benbrandt/text-splitter](https://github.com/benbrandt/text-splitter): Rust splitter with Python bindings, semantically sensible chunk boundaries and size limits. Compare offsets, speed and wheel support with semchunk; no LLM API required.

Full ranking: [05-llm-efficiency.md](05-llm-efficiency.md).


## Category 5 batch 2 provisional shortlist

- [verivus-oss/llm-cli-gateway](https://github.com/verivus-oss/llm-cli-gateway): MCP gateway for native Claude Code/Codex sessions, durable jobs, resume, cache telemetry and structured prompts. CI/security claims need review; existing llm-run already works. Compare narrowly, no credential reuse beyond authorized native CLI, no extra paid API or broad permissions.
- [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines): Constrained structured output generation; potential local screening backend schema reliability. Not a guarantee of correct labels; CLI provider compatibility unverified.
- [guidance-ai/guidance](https://github.com/guidance-ai/guidance): Constrained generation and interleaved control, mock-model validation. Local test reference for structured review records; direct Codex/Claude CLI integration not established.
- [huggingface/tokenizers](https://github.com/huggingface/tokenizers): Rust tokenizers and model-specific tokenization, CI badge. Use accurate local token budget only for supported tokenizer; avoid duplicate dependency if tiktoken sufficient.
- [grantjenks/python-diskcache](https://github.com/grantjenks/python-diskcache): Local disk/file-backed Python cache, older last push. Existing SQLite may suffice. Exact cache key should include source content hash, objective, model, rubric and prompt version.

Full ranking: [05-llm-efficiency.md](05-llm-efficiency.md).


## Category 6 batch 1 provisional shortlist

- [Liyan06/MiniCheck](https://github.com/Liyan06/MiniCheck): Grounded fact-checking models and LLM-AggreFact benchmark (EMNLP 2024). Compare local claim–passage entailment against independent human labels; sentence-level unsupported claims, negations and combined evidence; check model licenses/hardware separately.
- [Yigtwxx/proofpath](https://github.com/Yigtwxx/proofpath): Offline-first CLI checks existence, retraction, passage retrieval and entailment. README documents Windows/Linux/macOS and no API key; local models and authorized retrieval still need tests. Strong direct candidate for citation audit.
- [aberaio/sourcecheck](https://github.com/aberaio/sourcecheck): Citation identity, metadata/retraction checks via Crossref/OpenAlex, claim grounding and abstention. Especially useful as an evidence-integrity design reference; actual license, non-academic coverage and performance require audit.
- [boheling/deltasci](https://github.com/boheling/deltasci): Python ≥3.10 deterministic identifier/metadata/retraction verification, no API key claimed. Claim-to-abstract support is narrower than general entailment; use for reference identity, not proof of truth.
- [princeton-nlp/ALCE](https://github.com/princeton-nlp/ALCE): Automatic LLM Citation Evaluation benchmark separates correctness and citation quality; paper/code, older Python 3.9.7/CUDA dependencies. Borrow citation precision/recall methodology rather than installing unchanged.

Full ranking: [06-evidence-verification.md](06-evidence-verification.md).


## Category 6 batch 2 provisional shortlist

- [yuh-zha/AlignScore](https://github.com/yuh-zha/AlignScore): Text-pair factual consistency metric with published dataset comparisons; local model dependencies. Use as second opinion, not automatic claim rejection; older implementation.
- [stanford-futuredata/ARES](https://github.com/stanford-futuredata/ARES): Synthetic training and small classifiers for relevance/faithfulness plus prediction-powered inference. Useful calibrated evaluator design with independent human labels; training effort and domain transfer need tests.
- [confident-ai/deepeval](https://github.com/confident-ai/deepeval): Pytest-like LLM evaluation, G-Eval and hallucination metrics. Potential regression suite; configurable judges and local-model options do not guarantee low cost or independence.
- [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas): RAG application evaluation and synthetic test generation. Useful for faithfulness/context metrics; verify actual judge/model setup and avoid using model labels as independent truth.
- [truera/trulens](https://github.com/truera/trulens): OpenTelemetry traces and evaluation, groundedness/context relevance feedback. Vendor-reported benchmark not reproduced; tracing optional, avoid heavy stack unless needed.

Full ranking: [06-evidence-verification.md](06-evidence-verification.md).


## Category 7 batch 1 provisional shortlist

- [retkowski/aicoe](https://github.com/retkowski/aicoe): LLM-assisted qualitative workflow from open coding through code consolidation and pattern discovery; paper and dashboard. Adapt concept to authorized Reddit/forum discussions and resource recommendations. Existing Claude API-oriented backend, separate costs/compatibility unverified.
- [ZvanAllen/qualframe](https://github.com/ZvanAllen/qualframe): Local directed codebook application with exact passage review, accept/edit/reject and benchmark comparisons. Particularly relevant for reproducible user/LLM community coding and preserving negative experiences.
- [ckaestne/thematic-analysis](https://github.com/ckaestne/thematic-analysis): Staged LLM coding, aggregation, codebook review, themes and resumable worker. Evaluate workflow methodology; model backend, license and costs need inspection.
- [PerttuHamalainen/LLMCode](https://github.com/PerttuHamalainen/LLMCode): Researcher-aligned qualitative coding toolkit; online discussions explicitly mentioned. Useful coding alignment and disagreement protocol. README documents OpenAI/Azure APIs, local support in development; no paid API use approved.
- [Leibniz-HBI/orm-argument-mining](https://github.com/Leibniz-HBI/orm-argument-mining): Aspect-based argument-mining workflow with notebooks and issue-specific stances/value references. Use as method for extracting reasons for and against courses/tools instead of sentiment alone; license and runtime needs review.

Full ranking: [07-community-analysis.md](07-community-analysis.md).


## Category 7 batch 2 provisional shortlist

- [ddangelov/Top2Vec](https://github.com/ddangelov/Top2Vec): Topic modelling and contextual topic spans, published EMNLP findings. Compare to BERTopic for multi-aspect comments; older push and model requirements; clusters do not measure truth.
- [mariask2/topics2themes](https://github.com/mariask2/topics2themes): Computer-assisted coding of recurrent themes with topic models, word embeddings and nearest neighbours; published studies include discussion forums. Method reference, license/compatibility unconfirmed.
- [compdemocracy/polis](https://github.com/compdemocracy/polis): Large-scale deliberation, statement/vote opinion-space mapping and test workflows; Docker required. Useful consensus/disagreement methodology, but Reddit upvotes are not equivalent to structured votes; do not infer representativeness.
- [quanteda/quanteda](https://github.com/quanteda/quanteda): R quantitative corpus/text analysis and sentiment extension. Useful reproducible frequency/co-occurrence baseline; separate R dependency, no integration needed initially.
- [cbail/textnets](https://github.com/cbail/textnets): R text-network analysis for co-occurring terms/document relationships, published method. Useful alternative to topic clustering; older project, not necessary for production pipeline.

Full ranking: [07-community-analysis.md](07-community-analysis.md).


## Category 8 batch 1 provisional shortlist

- [s-matysik/SnowBallSLR](https://github.com/s-matysik/SnowBallSLR): Bidirectional citation snowballing, configurable quantitative stopping rules, capture-recapture estimates with assumption diagnostics and hash-verified replay. Python 3.12 install tested by author. Strongest saturation/replay reference; citation searching alone cannot estimate web-wide recall.
- [Synectic-Research/research-scan](https://github.com/Synectic-Research/research-scan): Deterministic model-free CLI for scholarly retrieval, citation expansion, coverage per criterion and DOI verification; delegates planning/ranking to agent. Particularly close to our modular approach; academic scope, provider/auth limits and runtime need tests.
- [nealhaddaway/citationchaser](https://github.com/nealhaddaway/citationchaser): R/Shiny forward/backward citation chasing using Lens metadata, published methodology. Useful complementary discovery and provenance reference; verify current Lens API terms and license. No need for R deployment initially.
- [elizagrames/litsearchr](https://github.com/elizagrames/litsearchr): Keyword co-occurrence and reproducible Boolean search-term development; use for terminology discovery from accepted sources and independent query planning. Older R project; methodology rather than new dependency.
- [taehojo/reviewfast](https://github.com/taehojo/reviewfast): Ranking-only screening with decision model Jev and statistical stopping, Python/MCP/manual review. Author reports retrospective 51-review evaluation. Model gateway needs separate access; criterion valid for defined screened corpus under assumptions, not internet-wide coverage.

Full ranking: [08-research-methodology.md](08-research-methodology.md).


## Category 8 batch 2 provisional shortlist

- [chosolbee/Stop-RAG](https://github.com/chosolbee/Stop-RAG): Value-based retrieval control for iterative RAG, Python 3.11 and BM25/Contriever corpora. Methodology for marginal-value stopping, not validated on thousands of heterogeneous URLs.
- [RUC-NLPIR/FlashRAG](https://github.com/RUC-NLPIR/FlashRAG): Python reproduction toolkit with 36 benchmark datasets and 23 methods including adaptive/iterative retrieval. Strong shared comparison harness; heavy research dependencies, existing web pipeline not replaced.
- [AkariAsai/self-rag](https://github.com/AkariAsai/self-rag): ICLR 2024 adaptive retrieval and reflection-token critique with trained 7B/13B models. Borrow retrieve/critique pattern, not necessarily model or old implementation. Model terms and hardware separate.
- [jzbjyb/FLARE](https://github.com/jzbjyb/FLARE): Active retrieval triggered by low-confidence upcoming content; original Elasticsearch/Wikipedia setup. Concept for targeted gap filling; CLI may not expose needed logprobs. Older reference.
- [StonyBrookNLP/ircot](https://github.com/StonyBrookNLP/ircot): ACL 2023 interleaved retrieval and reasoning for multi-step questions, Python 3.8 original environment. Borrow subquestion/evidence-driven follow-ups; don't install obsolete dependencies.

Full ranking: [08-research-methodology.md](08-research-methodology.md).


## Category 9 batch 1 provisional shortlist

- [ByteDance-Seed/WideSearch](https://github.com/ByteDance-Seed/WideSearch): Broad information-seeking with structured outputs and gold tables. Closest external benchmark to resource discovery at scale; dataset terms separate. Evaluate completeness, item-level accuracy and field fidelity, not just report prose.
- [texttron/BrowseComp-Plus](https://github.com/texttron/BrowseComp-Plus): Fixed ~100k human-verified document corpus per README, designed to isolate retrieval from agent capability. Excellent controlled evaluation reference; full corpus/index cost and QA-to-education transfer need assessment.
- [imlrz/DeepResearch-Bench-II](https://github.com/imlrz/DeepResearch-Bench-II): Hierarchical expert-report rubrics for information recall, analysis and presentation. README currently specifies GPT-5.5 leaderboard evaluation; historical Gemini scores not directly comparable. Adapt rubric and retain independent human grading.
- [Ayanami0730/deep_research_bench](https://github.com/Ayanami0730/deep_research_bench): Original long-report benchmark, RACE and citation measures, published datasets/leaderboard. Current evaluator migration makes historical score comparisons unsafe without matched judges. License needs file-level verification.
- [ByteDance-BandAI/ReportBench](https://github.com/ByteDance-BandAI/ReportBench): Expert academic surveys as gold references, evaluates citation consistency and uncited factual statements. Useful citation recall and report grounding design; academic-only gold references may omit legitimate alternatives.

Full ranking: [09-automated-optimization.md](09-automated-optimization.md).


## Category 9 batch 2 provisional shortlist

- [gepa-ai/gepa](https://github.com/gepa-ai/gepa): Reflective evolutionary search over prompts/configurations with Pareto objectives and full execution traces. Strong automated optimizer candidate only after reliable independent metrics; avoid test-set feedback and uncontrolled costs.
- [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy): Modular Python LM programs and prompt optimization algorithms, published research. Candidate for screening/review prompt optimization; CLI backend integration and actual token consumption unverified.
- [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo): CLI/library for LLM app evaluation and red-teaming. Useful regression fixtures and malicious webpage prompt-injection tests; no cloud sharing or new model APIs without approval.
- [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai): Evaluation framework from UK AISI, extensible tool-use/multi-turn tests and model grading, Python ≥3.11.5 development. Candidate for reproducible agent experiments and isolated runs.
- [optuna/optuna](https://github.com/optuna/optuna): Automatic hyperparameter optimization, Python 3.13 listed. Good offline budget, query-mix and chunk-size search; constrain coverage/retention and cost; avoid overfitting or expensive automatic live search.

Full ranking: [09-automated-optimization.md](09-automated-optimization.md).


## Category 10 batch 1 provisional shortlist

- [agentskills/agentskills](https://github.com/agentskills/agentskills): Portable SKILL.md specification with progressive disclosure, instructions and optional scripts/resources. Prefer small versioned project skills shared by Claude Code and Codex; review executable content before approval.
- [SystemicVoid/agentic-research-skills](https://github.com/SystemicVoid/agentic-research-skills): Evidence-disciplined paper discovery, corpus review, report arbitration and claim support status. Explicit Claude Code/Codex support. Borrow narrowly scoped instructions rather than installing all prompts; skill content does not prove reliability.
- [Hongyi-Li-sz/structured-research-workflow](https://github.com/Hongyi-Li-sz/structured-research-workflow): Instruction-only portable research skill with action plan, evidence triage and reproducible experiments; Claude/Codex project paths documented. No scripts/binaries per README. Good low-dependency workflow reference.
- [bsq415/research-rigor-skill](https://github.com/bsq415/research-rigor-skill): Human-led evidence-gated research, claim map and reproducibility workflow for Codex/Claude; validation workflow badge. Optional executable checks need inspection. Adapt to general research, not automatic scientific truth.
- [scdenney/open-science-skills](https://github.com/scdenney/open-science-skills): Social-science and digital-humanities research skills, parallel Claude/Codex libraries, evidence audit and reproducibility workflows. Noncommercial restriction: reference only pending license and use review; not unrestricted OSS dependency.

Full ranking: [10-agent-integration.md](10-agent-integration.md).


## Category 10 batch 2 provisional shortlist

- [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk): Official Python MCP client/server SDK with tool/resource/prompt APIs and v2 migration docs. If needed, expose narrow read-only corpus search and evidence lookup; existing CLI may already suffice.
- [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp): MCP server/client framework and test workflow. Candidate simpler developer layer for narrowly scoped research tools; compare with official SDK rather than adding both.
- [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector): Official MCP inspection/CLI tooling for protocol testing and CI. README warns about secret storage when no OS keychain, including Termux; never transfer tokens or persist plaintext secrets. Use only if testing a new server.
- [OWASP/MCP-Security-Testing-Guide](https://github.com/OWASP/MCP-Security-Testing-Guide): Security boundary and threat/authorization/development guidance, testing catalog. High-value reference for untrusted webpages, tool poisoning, least privilege and approval handling; not a software dependency.
- [github/github-mcp-server](https://github.com/github/github-mcp-server): Official GitHub MCP with repository/code/issue/PR tools and remote/local options. Existing GitHub integration works; if evaluating locally use authorized account and read-only minimal scopes; no unrestricted writes.

Full ranking: [10-agent-integration.md](10-agent-integration.md).


## Cross-category decision priorities

See [FINAL_COMPARISON.md](FINAL_COMPARISON.md) for the consolidated shortlist and ordered experiments. Prioritize measured marginal value, not installations or additional breadth for its own sake.


## Final cross-category priorities (2026-12-12)

The full comparison, priority matrix, targeted code excerpts and controlled experiment plan are in [FINAL-REPORT.md](FINAL-REPORT.md). It supersedes batch-local ranking for selection of experiments. No runtime evaluation yet.
