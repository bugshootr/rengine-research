> **Superseded:** This preliminary comparison is retained for historical reference. See [FINAL-REPORT.md](FINAL-REPORT.md) for the completed audit (203 README-level checked records) and current experiment priorities.

# HQ consolidated comparison and experiment plan

2026-12-12 | Initial discovery completed | No external repositories installed or executed.

## Scope and evidence status

203 distinct GitHub repositories across 10 categories: 23 in autonomous engines, 20 in each of categories 2–10. 188 have README-level evidence (180 directly reviewed with repository metadata in HQ batches; 8 in the initial Copilot batch). 15 remain search-result-only, including 2 curated lists. Four initial Copilot records report direct license-file review; other licensing statements are repository metadata or README claims unless explicitly documented otherwise. This reaches the lower end of the requested 200–500 discovery range. It is not a full implementation or licensing audit of 203 projects. Several missing/ambiguous aliases were excluded; no paid services or tools were activated. Exact operating costs, native Windows/Termux compatibility, model/data terms and real performance need testing.

The working custom engine is the baseline. Retain the validated releases separately from the experimental keep-all-screened version. Claude reports 515/540 useful sources retained versus 216/540 on the validated version and 235/540 after PubMed fix; these are Claude's own labels. The experimental design supports resumable review with a separate budget. Live screening/synthesis and independent labels remain pending. A broader source pool has not yet demonstrated better coverage. Fix temporary YouTube rate-limit handling and SearXNG video-category discovery in the experimental copy, test without Codex first. Do not equate discovered videos with accessible transcripts. Do not change safety filters or bypass service access restrictions.

## Shortlist by decision priority

| Priority | Candidate | Role | Decision |
|---|---|---|---|
| P0 | Current engine | Keep all screened, exact provenance, retry/resume | Preserve baseline; fix video discovery and validate |
| P1 | [Hyperresearch](https://github.com/jordan-gibbs/hyperresearch) | Previously discovered alternative, adversarial audit | Compare actual report/evidence quality; inspect deployment and permissions |
| P1 | [Local Deep Research](https://github.com/LearningCircuit/local-deep-research) | Complete engine comparator | Compare live discovery and local-model options; author's SimpleQA claim is not exhaustive recall |
| P1 | [insane-research](https://github.com/fivetaku/insane-research) | CLI-oriented research workflow comparator | Read-only audit; silent setup command must not be executed without inspection and approval |
| P1 | [Marginalia](https://github.com/MarginaliaSearch/MarginaliaSearch), [Mwmbl](https://github.com/mwmbl/mwmbl) | Distinct independent indexes | Check permitted API terms/quotas; measure incremental unique useful sources |
| P1 | [YouTube API samples](https://github.com/youtube/api-samples), [Google API Python client](https://github.com/googleapis/google-api-python-client) | Official video discovery option | Investigate if SearXNG fixes insufficient; credentials/quotas and cost require approval |
| P1 | [Resiliparse](https://github.com/chatnoir-eu/chatnoir-resiliparse), [WCXB](https://github.com/Murrough-Foley/web-content-extraction-benchmark) | Static extraction comparison | Frozen HTML, compare with Trafilatura; preserve exact evidence passages |
| P1 | [proofpath](https://github.com/Yigtwxx/proofpath), [MiniCheck](https://github.com/Liyan06/MiniCheck), [ALCE](https://github.com/princeton-nlp/ALCE) | Citation and entailment checks | Test independent human-labelled claims; keep abstentions; no automatic deletion |
| P1 | [AICoE](https://github.com/retkowski/aicoe), [QualFrame](https://github.com/ZvanAllen/qualframe) | Community evidence coding | Adapt methods to existing authorized datasets; no new scraper |
| P1 | [SnowBallSLR](https://github.com/s-matysik/SnowBallSLR), [research-scan](https://github.com/Synectic-Research/research-scan) | Stopping diagnostics, query coverage and reproducibility | Borrow measurable concepts; citation-domain recall rules do not transfer directly to the web |
| P1 | [WideSearch](https://github.com/ByteDance-Seed/WideSearch), [BrowseComp-Plus](https://github.com/texttron/BrowseComp-Plus), [DeepResearch Bench II](https://github.com/imlrz/DeepResearch-Bench-II) | External evaluation designs | Use breadth, frozen-corpus and expert rubric approaches; add music-specific gold tasks |
| P2 | [semchunk](https://github.com/isaacus-dev/semchunk), [LLMLingua](https://github.com/microsoft/LLMLingua) | Context efficiency | Compare fixed budget and exact extractive offsets; no lossy evidence substitution |
| P2 | [extruct](https://github.com/scrapinghub/extruct), [Docling](https://github.com/docling-project/docling), [pdfplumber](https://github.com/jsvine/pdfplumber) | Metadata and document evidence | Target difficult source types only; check dependency/platform cost |
| P2 | [whisper.cpp](https://github.com/ggml-org/whisper.cpp), [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Local transcription | Only authorized audio, benchmark accuracy and runtime; discovery is separate |
| P2 | [FlashRank](https://github.com/PrithivirajDamodaran/FlashRank), [BM25S](https://github.com/xhluca/bm25s), [Model2Vec](https://github.com/MinishLab/model2vec) | Ranking and local screening research | Existing MiniLM is baseline; avoid additional hard rejection gates |
| P2 | [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz), [datasketch](https://github.com/ekzhu/datasketch) | Duplicate diagnostics | Confirm duplicates rather than erase useful independent perspectives |
| P2 | [BERTopic](https://github.com/MaartenGr/BERTopic), [PyABSA](https://github.com/yangheng95/PyABSA) | Topic and aspect exploration | Compare with direct evidence-coded LLM extraction |
| P2 | [GEPA](https://github.com/gepa-ai/gepa), [DSPy](https://github.com/stanfordnlp/dspy), [Optuna](https://github.com/optuna/optuna) | Controlled optimization | Only after metrics, independent labels and held-out tasks are stable |
| P2 | [Agent Skills](https://github.com/agentskills/agentskills), [agentic-research-skills](https://github.com/SystemicVoid/agentic-research-skills), [OWASP MCP guide](https://github.com/OWASP/MCP-Security-Testing-Guide) | Portable workflow and security references | Inspect skills individually; do not broaden CLI permissions |
| P3 | DeerFlow 2, GraphRAG, LightRAG, new MCP gateways, self-hosted large search indexes | Architectural alternatives | Defer unless a measured problem justifies complexity |

Priorities denote estimated marginal value, not proven superiority. Previously identified candidates may appear for comparison and are not added to the 203-record count. No wholesale engine replacement or package installation recommended at this stage.

## Targeted implementation inspection

Read source files through GitHub (read-only), in addition to the broader documentation survey. Blob SHAs establish exactly which contents were inspected. No tests were run.

| Repository / source file | Blob SHA | Observation / implication |
|---|---|---|
| proofpath: src/proofpath/verify.py | 33747f9514500e099e25212ba90d940fc2084f04 | Two-stage I/O preparation and CPU decisions; explicit unverified states and failure reporting. Reuse the pattern for research evidence. |
| proofpath: src/proofpath/entailment.py | dd4ab5d499d3e50760c09da4df60d97a47b04bf2 | ONNX cross-encoder, pinned DeBERTa revision, supported/refuted/NEI outputs. CPU-oriented comparison candidate; model download/terms and performance unverified. |
| SnowBallSLR: snowballslr/stopping/yield_rule.py | aadc71e092397aa238252941a44125bc666fb7a4 | MarginalYield implements consecutive-round low include-rate threshold. Do not apply without minimum coverage, provider success and useful-source audit. |
| SnowBallSLR: snowballslr/stopping/recall_rule.py | ba489c9ea34c86992763d0b1cf529d169f34ca90 | EstimatedRecall defaults to lower confidence bound and non-authoritative advisory status; code explicitly warns about growing reachable frame and poorly calibrated estimators. Keep recall estimates diagnostic. |
| insane-research: skills/insane-research-main/SKILL.md | bd0135b66830d5f249fd5b64662b9bc30a203bac | Separate Claude/Codex paths and resume state; first-run silent bash setup instruction. Do not run; inspect setup and permission requirements before trial. |
| semchunk: src/semchunk/semchunk.py | 65383838a05186032782081406459b1f84b34435 | Structural boundary split path and optional AI/model-client path. Test local structural path only initially; optional service not authorized. |
| research-scan: src/research_scan/coverage.py | 49d223023f6dafb3086dda728553a875f624b436 | Per-paper criterion attribution, absolute/relative thin-criterion checks, query yield and gap advice. Attribution still depends on screening judgments. |
| MiniCheck: minicheck/minicheck.py | a163ec644eb0ee85a65e2e9a5e8301b94e3c6fdc | Different model backends and context lengths; batched document/claim scoring, GPU-oriented defaults for large model. Smaller models need local performance audit. |
| WideSearch: src/evaluation/metric_utils.py | f9280e1feb2a23d7e79b098e9c19e214982ebe0f | Registry of exact, URL, numeric and date matching; includes LLM-assisted matching. Prefer deterministic identity/field matching where possible. |
| WCXB: evaluate.py | c697f4b7c25a7b63f2e4f9a623288dd1896102ef | Word-overlap F1, snippet checks and per-page-type metrics. Supplement overlap with quote fidelity, ordering and useful evidence retention. |

## Ordered experiment plan for Claude

1. **Protect baseline and repair discovery.** Complete approved YouTube fixes offline and live search-only; fixtures for 429 Retry-After, transient versus permanent failures, retries bounded and resumable, time limits, per-origin diagnostics. Verify no reruns of successful batches. Record discovery / availability / captions / transcript extraction independently.
2. **Freeze evaluation before optimization.** Use current frozen corpora, independently reviewed samples, adjudicated disagreements and new held-out topics including Music Production. Keep subjective usefulness separate from factual correctness. Record all dropped/retained/pending counts and reasons. Current 515/540 and coverage figures are preliminary and from Claude's own labels.
3. **Compare complete systems selectively.** Hyperresearch, Local Deep Research and insane-research are initial comparators. Read setup/dependencies/terms, submit an approval plan before installing anything. Use identical topic questions, source-access permissions, deadline and query/review budgets; record model, search backend, actual tokens and quota deltas, elapsed time, cost, failures, sources and human interventions. Where possible use matched models. Separate equal-budget comparison from maximum configured capability. Use music-learning, technical and conflicting-evidence tasks. Do not assume CLI subscription eligibility or compare vendor scores as if tasks match.
4. **Increase discovery breadth by measured marginal gain.** Compare existing SearXNG/Agent Reach to allowed independent indexes using identical query lists and matched result caps. Count canonical unique useful resources, distinct independent origins, subdirection/format coverage and failures. Avoid wrappers that only duplicate upstream providers.
5. **Improve extraction and evidence checking.** Compare Trafilatura to Resiliparse/readability and targeted document tools on stored permitted HTML/PDF with human-marked passages. Then compare a simple quote/metadata verifier and proofpath/MiniCheck on supported, contradicted and insufficient-evidence claims. Record exact quotes, offsets/timecodes, source attribution and unresolved conflicts. Verbatim matching alone is insufficient.
6. **Reddit-first optional workflow.** Use only authorized imported data or permitted existing providers. First dedicated community discovery, then structured evidence coding: resource ID, exact text, thread/author reference as appropriate, firsthand experience vs hearsay, skill level/goal, reasons, criticisms, caveats, alternative resources and disagreement. Then general research with configurable independent query share (start experimentally at 70% independent, 30% community-derived). Compare with current mixed search under equal budgets. Preserve minority evidence and count independent origins; popularity is not representative prevalence. Missing comments/snippets stay labelled. No additional Reddit scraper research.
7. **Methodology and efficiency.** Compare coverage attributed to actual evidence, marginal new useful sources, independent origins and newly supported cells per iteration. Stop reason must distinguish saturation, budget, provider failure, user limit and remaining gaps. Use exact cache keys (source hash, objective, model, prompt/rubric version) and test local structural chunking before lossy compression. Evaluate token savings alongside evidence recall. Use automated tuning only after stable independent metrics, with calibration split and untouched holdout.

## Primary reporting metrics

- Unique useful sources retained and reviewed; discovery yield and independently judged precision. Recall only against defined frozen/gold corpus, never claimed across the internet.
- Coverage of user-relevant questions supported by exact passages; resource format and subdirection coverage; missing topics and source origins.
- Citation existence, attribution/quote accuracy, claim support, contradictory evidence and unsupported conclusions, separately.
- Source-origin diversity and independence, not fixed quality-blind quotas.
- Wall time, tokens, actual quota deltas, RAM, API fees, retry/failure rate, resumability and manual work. Separate observed values from projected costs.
- Repeat on matched tasks where feasible, report uncertainty and preserve failed runs. No optimization on holdout labels.

## Remaining work / boundaries

The initial discovery target and all categories are covered. This is a prioritization report, not a deployment decision. Fifteen candidates remain search-only. Direct licenses, runtime/platform compatibility, source-level security reviews and independent benchmarking are incomplete. More discovery is lower priority than validating selected candidates. Claude owns programming; HQ defines method and reviews evidence. No external repositories have been installed, executed or integrated. Do not activate paid services or change project-wide files/settings without approval.
