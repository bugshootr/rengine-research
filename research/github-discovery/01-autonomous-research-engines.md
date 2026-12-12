# 1. Autonomous deep research engines

**Research date:** 2026-12-12. **Scope:** complete systems, recursive/multi-pass research, agent orchestration and academic research automation. The user's previously named repositories (including GPT Researcher, Open Deep Research, Hyperresearch, STORM and others) were excluded except as comparison points.

## Search and evidence method

Searched GitHub repository metadata/README indexes with multiple targeted phrases for deep research agents, autonomous research, multi-agent research, web research agents and agentic literature review. Reviewed README content for eight candidates (linked below); inspected top-level license files for four. Search listings supplied activity dates/stars. No source was cloned, installed or executed. Feature statements below are README-documented unless explicitly marked as assessed; benchmark numbers are maintainer-reported. Search queries and unresolved verification needs are in `checkpoint.md`.

## Candidates

The 23 discovered repositories, their URLs and verification statuses are in `candidates.jsonl`. Strong initial candidates: Local Deep Research, DeerFlow, insane-research, AutoResearchClaw, MiroThinker, AI-Researcher, web-researcher-mcp and research-agent-skills. Others found but not technically vetted: `Imbad0202/academic-research-skills`, `Imbad0202/academic-research-skills-codex`, `Orchestra-Research/AI-Research-SKILLs`, `wanshuiyin/Auto-claude-code-research-in-sleep`, `google-research/paper-orchestra`, `tarun7r/deep-research-agent`, `kidzik/web-research-agent`, `OpenLAIR/dr-claw`, `machinelearningZH/deep-research`, `Sibyl-Research-Team/AutoResearch-SibylSystem`, `Weizhena/Deep-Research-skills`, `monarch-initiative/deep-research-client`, `brycewang-stanford/lit-review-agent-tools`, `AI4Scientist/awesome-autoresearch` and `handsome-rich/Awesome-Auto-Research-Tools`.

## Ranked findings

See [shortlist.md](shortlist.md) for per-project evaluation of verified functions, advantages, licensing, hardware/API costs, Windows/Termux, Claude/Codex integration, published benchmarks, limitations and replacement/complement roles.

### Assessment

- **Best local-first complete-system lead:** [Local Deep Research](https://github.com/LearningCircuit/local-deep-research), because its README explicitly combines 10+ search engines, academic/private-document sources and local model inference. Project claims approximately 95% SimpleQA in a specified setup; this says nothing by itself about exhaustive recall, citation quality or thousands of sources/task.
- **Best extensible orchestration foundation:** [DeerFlow](https://github.com/bytedance/deer-flow). Its current 2.0 is a general super-agent harness (LangGraph-based, memory, subagents, sandbox, tools); the earlier research-specific implementation remains on a 1.x branch. Consider for custom development, not as evidence of higher throughput than the named systems.
- **Best subscription-friendly workflow lead:** [insane-research](https://github.com/fivetaku/insane-research) and [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw). The former installs as Claude Code/Codex plugin and uses the CLI runtime; the latter README explicitly describes Claude Code through ACP. These can avoid separate LLM API billing only if the existing subscription provides the required CLI usage and usage complies with its terms; search/API tools may have independent costs.
- **Most significant caveat:** none of the reviewed systems documents a verified throughput benchmark for hundreds/thousands of heterogeneous sources in one task. That capability likely requires a separate deduplication, extraction, semantic screening, batch extraction/synthesis and evidence store pipeline, investigated in later categories.

## Follow-up needed

1. Inspect detailed Windows setup, minimum hardware, provider quotas and exact license files for Local Deep Research, DeerFlow and the CLI plugins.
2. Test reproducibility of reported benchmark protocols and whether they evaluate deep-research coverage or merely answer accuracy.
3. Determine whether Local Deep Research/DeerFlow can accept existing Claude Code/Codex subscription sessions without API keys (not shown in inspected docs).
4. Review next category: search infrastructure.

## HQ follow-up audit (2026-12-12)

All 15 previously search-only records were checked against their README and repository metadata. The 23-record category includes three curated lists and one upstream skill distribution; they are not independent engines. The initial eight ranked findings remain useful. Follow-up classification below supersedes the earlier unverified status. No installations, source execution or independent throughput measurements.

| Repository | License (metadata/README) | Last push UTC | Role and limits |
|---|---|---|---|
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | CC BY-NC 4.0 (README; metadata NOASSERTION) | 2026-12-12 | Academic writing/research skills for Claude Code; noncommercial license restriction; methodology only pending review. |
| [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) | CC BY-NC 4.0 (README; metadata NOASSERTION) | 2026-11-26 | Codex packaging of ARS upstream, not independent engine; noncommercial restriction. |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | MIT | 2026-10-11 | AI research from idea to paper; ML-specific skill library, not broad source discovery. |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | MIT | 2026-12-02 | ARIS methodology and research workflow; approval monitoring documented for macOS; unattended execution not authorized. |
| [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra) | Apache-2.0 | 2026-12-09 | Multi-agent paper writing from experimental logs/materials; not general web search replacement. |
| [tarun7r/deep-research-agent](https://github.com/tarun7r/deep-research-agent) | MIT | 2026-04-04 | Python 3.11+ LangGraph four-agent workflow, credibility and citations; no verified scale/cost advantage. |
| [kidzik/web-research-agent](https://github.com/kidzik/web-research-agent) | Apache-2.0 | 2025-02-19 | Python Claude-based web assistant with small default search counts; README clone points to another owner; inspect lineage before considering. |
| [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw) | GPL-3.0 + AGPL-3.0 (README; metadata NOASSERTION) | 2026-12-09 | Full-stack research workspace with Claude Code plugin; component licenses and resource footprint unverified. |
| [machinelearningZH/deep-research](https://github.com/machinelearningZH/deep-research) | MIT | 2026-11-28 | Iterative search within own documents, DOCX exports; not external web discovery. |
| [Sibyl-Research-Team/AutoResearch-SibylSystem](https://github.com/Sibyl-Research-Team/AutoResearch-SibylSystem) | MIT badge (README; metadata unconfirmed) | 2026-03-25 | Autonomous scientific discovery and GPU experiment execution; high deployment/authorization burden; not broad web engine. |
| [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) | MIT | 2026-08-23 | Two-phase human-in-loop Claude Code/OpenCode/Codex research skill; useful scoped outline and investigation reference. |
| [monarch-initiative/deep-research-client](https://github.com/monarch-initiative/deep-research-client) | Unconfirmed | 2026-12-12 | Unified Python/CLI research provider client including local Claude Code; useful comparative harness candidate; per-provider billing and license unknown. |
| [brycewang-stanford/lit-review-agent-tools](https://github.com/brycewang-stanford/lit-review-agent-tools) | CC0-1.0 | 2026-12-07 | Curated literature review tools with maintainer-reported runs; discovery index, not independent software engine. |
| [AI4Scientist/awesome-autoresearch](https://github.com/AI4Scientist/awesome-autoresearch) | Unconfirmed | 2026-12-04 | Curated research automation projects; reference index, not a component. |
| [handsome-rich/Awesome-Auto-Research-Tools](https://github.com/handsome-rich/Awesome-Auto-Research-Tools) | CC0-1.0 | 2026-12-07 | Curated scientific research tools; reference index, not a component. |

README blob SHA in ledger. New follow-up candidate: monarch deep-research-client for comparison adapters, contingent on license and provider cost. ARS Claude/Codex pair should be treated as one project family. No new complete-system candidate displaces Hyperresearch or Local Deep Research for priority testing.
