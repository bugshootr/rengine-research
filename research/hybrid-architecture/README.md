# Hybrid Hyperresearch-style architecture: design package (2026-12-12)

Design, plus **Phase 0 of the implementation in `experimental/` (no LLM, no new dependency)**.
Nothing in `validated/` or `HANDOFF.md` touched. Upstream code was read, not run. No LLM
execution has happened; the pilot is waiting for approval (`04-PILOT-PLAN.md`).

| Document | Content |
|---|---|
| [01-UPSTREAM-MAPPING.md](01-UPSTREAM-MAPPING.md) | How Hyperresearch, Local Deep Research and insane-research really work (code and prompts), licences, rule conflicts, and a reuse / adapt / ours / exclude table of 24 components |
| [02-HYBRID-ARCHITECTURE.md](02-HYBRID-ARCHITECTURE.md) | Director plus programmatic infrastructure plus AI verification, directive protocol and validator, three modes, intervention frequency, topologies, state tables, integration list, cost model, plan |
| [03-BENCHMARK-METHODOLOGY.md](03-BENCHMARK-METHODOLOGY.md) | Arms, public-benchmark feasibility, Music Production task design, isolation, protocol, metrics, statistics, accepted adoption thresholds, staged cost, blockers |
| [04-PILOT-PLAN.md](04-PILOT-PLAN.md) | Pilot configuration and budget for approval: 1 M gross token cap, single director at 25 and 50 queries against programmatic, scripted and random controls |
| [05-TOKEN-ESTIMATES.md](05-TOKEN-ESTIMATES.md) | Token estimates for E2, E6 and E9 before their LLM runs |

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
   but needs an LLM endpoint; vy deferred the CLI shim until the pilot shows a benefit, so its
   published numbers are context only.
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
| Hybrid P0 (schema, validator, replay, fake directors) | **approved and done** | none | none | none |
| Hybrid pilot (`04-PILOT-PLAN.md`) | **approve configuration** (cap of 1 M gross set by vy) | yes, 920 k planned | none | none |
| Music Production v2 gold (8 to 10 tasks) | **confirm tasks and strata** | none | independent compilation, then ratification | none |
| Pooled blind labelling per task | yes | none | **yes, up to 150 items per task** | none |
| WideSearch, xbench, SimpleQA subsets | yes | yes, answerer plus grader | none | datasets from Hugging Face and OpenAI storage, small; check PC filter and terms |
| BrowseComp, DRACO | **separate approval** | **high** | none | datasets; DRACO needs a report mode and a judge |
| LDR arm | **deferred by vy** until the pilot shows a benefit | yes, high | none | LDR and its dependencies in a separate environment, large |
| insane-research arm | yes | yes | none | plugin (small); setup script must be reviewed first |

## Decisions

Settled by vy on 2026-12-12: P0 approved and implemented; pilot cap 1 M tokens; LDR shim deferred;
report mode in scope as a separate optional mode (discovery-only stays available); adoption
thresholds accepted with modifications (A1 direct baseline, +5 points Recall@100 with interval
above zero, 2% useful-source tolerance, 2x wall-clock, quality-versus-budget curves).

Still open, all in `04-PILOT-PLAN.md`, section 8: approve the pilot configuration, name two
topics and the director model, choose how quota is observed, approve building the `LLMDirector`
(tested with a fake CLI only).

## Phase 0 in one paragraph

`experimental/rengine/director/` holds the schema, validator, situation report, scripted,
expansion, random and replay directors and the checkpoint runtime. `[director] mode =
"programmatic"` is the default and reproduces the unmodified engine exactly (golden digest test).
The unmodified engine turned out to be non-deterministic across processes unless
`PYTHONHASHSEED=0`; this affects every arm comparison. Details in `02`, section 14.
