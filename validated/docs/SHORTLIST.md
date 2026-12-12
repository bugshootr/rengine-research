# Components worth benchmarking (living list, started 2026-12-12)

Nothing here is installed, run or integrated. Sources: `OSS-ANALYSIS.md`, `HYPERRESEARCH.md` and the
Copilot discovery reports (`bugshootr/Music-Production`, `research/github-discovery/`, commit
`ab8ff5e`, read 2026-12-12). Category 1 of 10 (complete research engines) is done and category 2
(search) has a first batch; categories 3-10 are pending (now being collected through ChatGPT).

| # | Candidate | Would improve | Benchmark on stored data | Pass condition | Codex use |
|---|---|---|---|---|---|
| 1 | Hyperresearch cite-check (MIT) | claim actually supported by its source | run on our 3 stored reports, compare with the user's blind labels | finds the unsupported claims the user marks, few false alarms | yes, small (on hold) |
| 2 | ASReview (Apache-2.0) | which sources the LLM reads first | simulate screening order on the 835 labelled sources | more useful sources per 100 read than heuristic order | none |
| 3 | crawl4ai (Apache-2.0), stealth off | sources we fail to fetch | refetch only URLs whose stored fetch failed, robots respected | more usable pages, no blocks bypassed | none |
| 4 | OpenAlex retraction flags | retracted studies in evidence | look up stored DOIs | any hit, no false flags | none |
| 5 | Wire-service markers (from Hyperresearch) | same press release counted many times | replay independence grouping | groups the known repeats, merges nothing distinct | none |
| 6 | markitdown (MIT) | DOCX/PPTX/XLSX input | fixed set of files against current extractor | equal or better text | none |
| 7 | Whole Hyperresearch run, `light` tier | alternative engine | fresh shared tasks, isolated folder | see decision test in `HYPERRESEARCH.md` | high (on hold) |

## Cite-check: can it be tried without adopting the rest?
`core/citecheck.py` is 372 lines. It resolves `[N]` citations against Hyperresearch's source
vault database, so a trial needs a small adapter that presents our sources in that shape. Its
helpers import `fetcher`, `patterns` and `scholar` from the same package. Read at signature level
only; not run.

## Complete engines from discovery (not verified by us)
Claims come from the report's README reading; no throughput at hundreds of sources is documented
for any of them.

| Priority | Candidate | Why | Check before a trial |
|---|---|---|---|
| A | Local Deep Research (MIT) | local, many search engines, local models | whether it uses our SearXNG; hardware for a local model; Windows install |
| A | insane-research (MIT per README) | Claude Code/Codex plugin; two-source rule; resumable | source count per run; permissions and hooks it needs |
| B | web-researcher-mcp (MIT) | search, read and citation check as a local tool | which providers need keys; compare citation check with cite-check |
| C | DeerFlow (MIT) | agent framework, not a research product; needs Docker recommended | only if we rebuild orchestration |
| C | AutoResearchClaw (MIT) | writes scientific papers, different goal | - |

The same decision test as for Hyperresearch applies: same tasks, at least as many useful sources,
more supported cited sentences, fits the quota.

## Search (discovery category 2, batch 1; not verified by us)
| Priority | Candidate | Test | Note |
|---|---|---|---|
| A | SearXNG `videos` category (already installed) | distinct useful videos on stored topics | see `experiments/2026-12-12-youtube/FINDINGS.md`; no new dependency |
| A | Marginalia public search (AGPL-3.0, API use) | useful pages SearXNG misses, same queries | check API terms and quota first |
| B | SearchForge (MIT, Node >=20) | idea source: provider health, rank fusion | would have caught the YouTube drop; no new index |
| C | agent-search (two projects), agntn/web, mcp-searxng, one-search-mcp | only if a gap remains | mostly wrappers over engines we already reach; several need paid keys |

## Parked
MiroThinker (model runtime), AI-Researcher (license unconfirmed, research ideation),
research-agent-skills (instruction files).
open_deep_research (archived), firecrawl and openpaper (AGPL-3.0), LLMLingua (breaks verbatim
quote checks), BERTopic (heavy), autoresearch (no license), PRAW (needs Reddit API approval).

## Actualizare 2026-12-12 (seara)
- Rapoartele GitHub citite la commit `499c282`: categoriile 1-5 gata, 6-10 in asteptare.
- Candidatul A (SearXNG `videos`) este construit si masurat in copia keep-all:
  `..\research-pipeline-keepall\docs\YOUTUBE-DISCOVERY.md`. Nicio dependinta noua.
- Inlocuit de `CANDIDATE-EVALUATION.md` (decizii si plan de experimente, 2026-12-12).
