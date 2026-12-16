# Tongyi DeepResearch (Alibaba Tongyi Lab) | competitor analysis, 2026-12-16
Status: public-source analysis only. No Tongyi run, no paid API, no benchmark artifacts opened. Sources read 2026-12-16: tech report (arXiv 2510.24701, v1 2025-10-28, latest revision 2026-05), IterResearch (2511.07327), WebResearcher/ReSum/AgentFold abstracts, the released repo files (raw, `main`), the DRB II paper (2601.08536), the AgentIR paper (2603.04384), Hacker News thread 45789602, and one aggregator page. Numbers marked **[text]** were read through a text extractor, not from the figures or PDF pages directly; Table 1 and the DRB II row were each seen twice across paper versions and agree.

## Verdict
Not a primary comparator for DRACO or ResearchRubrics. The vendor reports no report-writing benchmark at all (the report's own limitations section says report fidelity is still being improved), and the only independent report-style score found puts it last. It is an information-seeking model whose strength is short-answer search benchmarks. No technique below justifies a new experiment; two map onto existing REngine plans and one is a low-priority watch item. Do not run it as a baseline (needs Serper and Jina keys plus a 30B MoE host, and gives no information about the DRACO frontier).

## What it is
- **Model**: Qwen3-30B-A3B-Base fine-tuned (30.5B total, 3.3B active, 128K context, Apache-2.0). Released 2025-09-17. Training: agentic continual pretraining (32K then 128K), SFT cold start mixing ReAct and context-managed trajectories, then strictly on-policy RL with a GRPO variant (binary correctness reward, leave-one-out advantage, token-level loss, negative-sample filtering), plus weight merging. Data is fully synthetic (random-walk knowledge graphs, "atomic operation" difficulty increases, WebShaper set-theoretic formalization). Training is the product. None of it is portable to a prompted GPT/Claude director.
- **Inference modes**: native ReAct, and "Heavy" = IterResearch Research-Synthesis: n parallel IterResearch agents, then a synthesis agent merges their final reports and answers. n is not stated in anything read.
- **IterResearch round**: workspace is rebuilt every round as (question, evolving report M_t, last action, last observation). The model emits Think, new report, Action. Think is discarded. The report is the only memory. Paper claims a roughly constant ~40K workspace.
- **Tools**: Serper Google search (top 10 per query, batched queries), Jina Reader plus an LLM page extractor, Google Scholar via Serper, Python sandbox, file parser. Paper limits: 128 tool calls, 128K context, Avg@3.

## What the released code actually does (checked 2026-12-16)
Files read: `inference/react_agent.py`, `prompt.py`, `tool_visit.py`, `tool_search.py`, `run_multi_react.py`, README. I could not list the whole repo (directory pages are robots-blocked), so absence of IterResearch/Heavy code elsewhere is not proven.
- `inference/react_agent.py` is plain ReAct with full message history: default 100 LLM calls (`MAX_LLM_CALL_PER_RUN`), a 110K-token guard that forces a final answer, a 150-minute wall clock. No evolving-report rebuild and no multi-agent synthesis in this file. The Heavy mode the README advertises is not visible in the inference directory; the WebResearcher README describes Think/Report/Action and "last-k-fusion" but lists no inference code and says demos are "coming soon".
- `tool_visit.py`: fetch via `r.jina.ai`, truncate to 95K tokens, then one LLM call with a goal-conditioned extractor prompt returning JSON `rational`, `evidence`, `summary`. The prompt asks for "the full original context" in `evidence` "as far as possible". Retries shrink the page to 70% or 25K characters if the call fails. The page summarizer is a paid or hosted LLM call per page.
- Script defaults (temperature 0.6, 3 rollouts) differ from the paper's reported decoding (0.85). Reproducing the reported numbers from the released script is therefore unverified.

## Reported results
| Benchmark | ReAct (Table 1) | Heavy / Pass@3 [text] | Notes |
|---|---|---|---|
| HLE | 32.9 | Heavy 38.3, Pass@3 45.9 | |
| BrowseComp | 43.4 | Heavy 58.3, Pass@3 59.64 | OpenAI DeepResearch row in same table: 51.5 |
| BrowseComp-ZH | 46.7 | Heavy 58.1, Pass@3 63.67 | |
| GAIA / xbench-DS / WebWalkerQA / FRAMES | 70.9 / 75.0 / 72.2 / 90.6 | n/a | xbench-DeepSearch-2510: 55.0 |

All vendor-reported, short-answer, exact-match style, judged by an LLM in the authors' pipeline. Heavy compute is undisclosed, so Heavy vs ReAct is not a matched comparison. Heavy lands near its own Pass@3 on BrowseComp (about 92% of the gap recovered) and much lower on HLE (about 42%), so fusion value is task dependent.

**On our benchmarks**
- **DRACO**: no Tongyi score found (DRACO paper evaluates Perplexity, Gemini, OpenAI DR, Claude only, as far as read). **ResearchRubrics**: paper evaluates Gemini, OpenAI, Perplexity only. No Tongyi number on either.
- **DRB II** ([paper, Table 3](https://arxiv.org/html/2601.08536v1), Gemini-2.5-Pro judge): Tongyi total **29.89** (InfoRecall 22.95, Analysis 35.89, Presentation 86.13), lowest of eight systems; o3 Deep Research 45.40, Gemini-3-Pro DR 44.60. The paper text says Tongyi "consistently ranks at the bottom". How Tongyi was run (tools, model serving) is not described in what I read, so this is a product-or-default-harness result, not a ceiling for a well-resourced deployment. The pattern is informative anyway: high presentation, weak information recall, which is the opposite of our strength (discovery infrastructure).
- **DRB I RACE**: one secondary aggregator reports 40.46 overall for Tongyi against 54.54 (Onyx) and 49.33 to 43.44 (LangChain rows). I did not verify this against the leaderboard data. Treat as weak evidence.
- **BrowseComp-Plus** (fixed corpus, [AgentIR paper](https://arxiv.org/pdf/2603.04384v3), independent): Tongyi-DR as the agent scores 33.98% with BM25 and 66.27% with the authors' trained reasoning-aware retriever, i.e. retrieval quality moves this agent by about 32 points. [text]

**Community** (HN thread, about 365 points, plus aggregator page): positive anecdotes for local deep research on a healthcare question; repeated skepticism that benchmark wins transfer, that results depend on the harness and sources gathered more than the model, and that deep-research output is often bland. Local running reports range from about 12 to 60 tokens/s depending on hardware. No substantive contamination discussion. No replication of the vendor numbers found.

## Evidence quality problems
- IterResearch's own figures conflict as extracted: interaction scaling is quoted as 3.5% to 42.5% in the abstract and as 5.5% to 50.1% in section 4.4; the "constant workspace" claim has no measured report size over long runs; ReAct baselines in its table were copied from earlier papers, not rerun; the mono-agent ablation used 64K context against 40K for the iterative arm; the page summarizer and the judge are Qwen models. [text]
- EAPO gain over plain GSPO is under 1 point on average (49.1 vs 48.3) and negative on BrowseComp. Training detail, excluded anyway.
- The "up to +19.2 points over ReAct as a prompting strategy" figure is BrowseComp on DeepSeek-V3.1 (o3 +12.7) from a figure-backed comparison I could not read directly. Short-answer task, different model family from ours.

## Technique screen
Rules applied: no model training, no paid APIs, free-form discovery stays raw-text first (our H03: raw 90.85% recall, extracted 83.45%, consolidated 80.28%).

| Technique | Evidence | Strength | Fit with REngine | Expected gain on DRACO / RR | Call |
|---|---|---|---|---|---|
| Per-round workspace rebuild with an evolving report as sole memory (IterResearch) | Mono 36.5 vs Mono+Iter 41.9 average on short-answer set, confounded context sizes; BrowseComp prompting gains on o3 and DeepSeek | Weak to medium, wrong task type | Reconstructed state with discarded reasoning is what doc 06 checkpoints and Kimi K3's compaction row already cover. Using the model-written report as the only memory conflicts with our raw-beats-consolidated result | Unknown, probably none | No new test. Same conditional as the Kimi K3 row: test compact handoff only if R0 shows drift across context rollovers |
| Parallel rollouts then a fusion agent (Heavy, last-k-fusion) | Table and text: +14.9 BC, +11.4 BC-ZH, +5.4 HLE at undisclosed n | Medium for short answers, none for reports | Overlaps Q2, "no blanket swarm" decision, and LongCat's merged-planner signal (81.67 to 85.13 on a ResearchRubrics dev subset) | Unknown. Final-answer fusion does not carry over to long reports | No action. If revisited, fuse evidence ledgers, not answers, under equal total budget |
| Goal-conditioned page extraction returning verbatim evidence plus summary | Real code, no ablation in any source read | Not measured | The verbatim `evidence` field matches our provenance rules, but a per-page paid LLM pass and lossy summaries cut against our raw-first finding. The useful kernel is a locator that points to spans in the raw page | None established | Reject as a replacement for raw capture. Fold the locator idea into the existing doc-scoped find refinement (DR Tulu row) |
| Reasoning-aware retrieval queries (AgentIR, evaluated on Tongyi-DR) | Embedding reasoning with the query, without training, reported 55.54 vs 48.67 for Qwen3-Embed-4B on queries alone (same base model assumed, not confirmed [text]); trained 66.27 | Medium, independent group, fixed corpus | Only applies to our local index with the optional embedding hybrid (doc 09), not to web or academic API queries | Small, only for retrieval over captured archive | Watch item. Cheap to try once doc 09 retrieval exists: embed query plus the director's current gap statement instead of the query alone, no training |
| Hard stops: forced answer at context limit, wall clock | Code | n/a | Already in runtime budgets | none | Nothing to adopt |
| CPT, SFT, GRPO variant, EAPO, synthetic data | Paper | n/a | Needs model training | n/a | Excluded |

## Where REngine differs
Tongyi's measured weakness (information recall 22.95 on DRB II) is where REngine's own discovery layer is designed to be strong, and its measured strengths (BrowseComp-style exact answers) are not what DRACO or ResearchRubrics reward. A hybrid that borrows Tongyi's ideas would add little over the director control plane and raw index already specified.

## Open verification items (not done)
1. Confirm Heavy and Pass@3 numbers from the PDF figures, and find the n used for Heavy.
2. Find how the DRB II Tongyi entry was produced.
3. Check whether the repo contains IterResearch inference code outside `inference/`.
4. Check the DRB I RACE row (40.46) against the leaderboard data directly.
