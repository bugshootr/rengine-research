# Hybrid Hyperresearch-style architecture: design package (2026-12-12)

Design and investigation only. No implementation, no paid API, no new dependency, nothing in
`validated/` or `HANDOFF.md` touched. Upstream code was read, not run.

| Document | Content |
|---|---|
| [01-UPSTREAM-MAPPING.md](01-UPSTREAM-MAPPING.md) | How Hyperresearch, Local Deep Research and insane-research really work (code and prompts), licences, rule conflicts, and a reuse / adapt / ours / exclude table of 24 components |
| [02-HYBRID-ARCHITECTURE.md](02-HYBRID-ARCHITECTURE.md) | Director plus programmatic infrastructure plus AI verification, directive protocol and validator, three modes, intervention frequency, topologies, state tables, integration list, cost model, plan |
| [03-BENCHMARK-METHODOLOGY.md](03-BENCHMARK-METHODOLOGY.md) | Arms, public-benchmark feasibility, Music Production task design, isolation, protocol, metrics, statistics, staged cost, blockers |

## Findings that change plans

1. **Hyperresearch is mostly prompts.** Code enforces storage, ranking, independence clustering,
   cite-check triage and a ship gate. Its spend counter is self-reported, nothing meters tokens,
   and its published DRACO 77.7 is the hosted product on 10 tasks. A `full` run is roughly 43 to
   60 model sessions. Its fetch layer (stealth option, browser windows for social sites, no
   robots.txt check, User-Agent `hyperresearch/0.1`) cannot be used under our rules.
2. **Best parts to take:** the phrase-by-phrase scope audit, the loci scoring formula for budget
   allocation, the "what source would overturn this" corpus critic, independence-as-one-voice,
   stance fields on claims, mechanical-then-LLM cite checking, untrusted-content fencing.
3. **insane-research** contributes one good pattern (a script that alone can produce the file
   synthesis reads) and one blocker: its access layer rotates TLS fingerprints and fetches
   Reddit RSS, which we cannot allow. **Local Deep Research** is the strongest agentic baseline
   but needs an LLM endpoint, and the only free route on this PC is a CLI shim (decision needed).
4. **Public benchmarks mostly grade answers, not discovery.** WideSearch (item-level F1 on a
   subset) and our Music Production tasks carry the main evidence; xbench and SimpleQA are cheap
   regression checks; BrowseComp and DRACO are optional and expensive. Answer leakage is a
   documented problem (models have found and decrypted BrowseComp answers), so isolation and a
   post-hoc leak audit are part of the protocol.
5. **Multi-agent is not assumed better.** One public data point says token use explains most of
   the gain; the plan compares single, sequential and multi-agent topologies at identical token
   caps, with a random-director and a scripted-director control.

## Remaining experiments: what each needs from vy

Compiled from `HANDOFF.md`, vy's decisions of 2026-12-12, and this design. The main thread owns
the authoritative list for E0 to E9; check it before acting on this table.

| Item | Approval | LLM quota | Independent labels | Download |
|---|---|---|---|---|
| E7 600-query run completion | already given | none | none | none |
| E8 live discovery run | budgets and go | none (search only) | none (gold list frozen) | none |
| E2 confirmation by LLM review | yes (review cost) | yes, existing review cost (about 31 k in, 9 k out per 40 sources, per arm) | helpful | none |
| `favor_recall=True` full-engine evaluation | no new approval | none for the retrieval part; LLM review if used for retention | helpful | none |
| E0 independent labels | n/a | none | **yes, vy's blind labels** | none |
| E5 Marginalia | free key by email to the provider | none | none | none |
| E6, E9 (Hyperresearch head to head) | **yes** | **yes, high** | yes | Hyperresearch install with Crawl4AI and a browser (size not measured) |
| Hybrid P0 (schema, validator, replay, fake directors) | **approve to start** | none | none | none |
| Hybrid P1 to P3 pilot | **token cap** | yes, about 1 M tokens for S1 (estimate) | none | none |
| Music Production v2 gold (8 to 10 tasks) | **confirm tasks and strata** | none | independent compilation, then ratification | none |
| Pooled blind labelling per task | yes | none | **yes, up to 150 items per task** | none |
| WideSearch, xbench, SimpleQA subsets | yes | yes, answerer plus grader | none | datasets from Hugging Face and OpenAI storage, small; check PC filter and terms |
| BrowseComp, DRACO | **separate approval** | **high** | none | datasets; DRACO needs a report mode and a judge |
| LDR arm | **decision on a CLI shim or skip** | yes, high | none | LDR and its dependencies in a separate environment, large |
| insane-research arm | yes | yes | none | plugin (small); setup script must be reviewed first |

## Decisions requested
1. Approve hybrid P0 (no LLM, no dependency).
2. Set a token cap for the pilot (S1) and an upper bound for S2.
3. LDR: build a shim, or cite published numbers only.
4. Report mode (DRACO, end-to-end QA) in scope or not.
5. Confirm adoption thresholds in `03`, section 5.5.
