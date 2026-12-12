# Hyperresearch as a replacement for our engine (desk review, 2026-12-12)

Source: README, profiles, step skills and several core modules of `jordan-gibbs/hyperresearch`
(MIT, 0.13.3). **Not installed or run**, so nothing here is a measured comparison.

## What it is
Not a standalone engine: a set of agent instructions plus a CLI and source vault. The agent
(Claude Code or Codex) plans, searches, spawns fetcher subagents that read sources, drafts, has
four critics attack the draft, patches it and checks citations.

## Compared with ours
| | Hyperresearch | Ours |
|---|---|---|
| Sources, standard tier | 55-80 target (min 45); dissertation 300-450 | no fixed target; hundreds discovered |
| Who reads sources | LLM subagents | code first, LLM on a subset |
| Coverage rule | each question item needs 3+ sources | coverage matrix, no minimum per item |
| Verification | quote gate, cite-check of claim vs source, 4 critics, patch pass | quote verified verbatim only |
| Time | ~1.5-2.5 h (`full`) | ~20-30 min |
| LLM use | high (every source read by an agent) | 150-240k tokens in per run |
| Permissions | agent needs write access and network | evaluator has no tools |
| Reddit / forums | through agent web search; no dedicated pass | dedicated discovery options |

## Judgement
- **Worth reusing:** the cite-check design (mechanical triage, then an LLM on the doubtful pairs
  and every sentence with a number), the critics' four angles, the "3 sources per question item"
  rule, retraction flags, untrusted-content fences.
- **Not a drop-in replacement:** its standard tier keeps no more sources than ours does, so it is
  not built for the broad collection you want; the Codex port is unbenchmarked by its authors.
- **Cost risk (my estimate, unmeasured):** a `full` run could exceed one Codex Plus 5-hour window.
  Start with `light`, then one `full` on Claude Code.
- **Rules for a trial:** isolated folder, stealth/magic and the Chrome escalation lane off, no paid
  search providers, no hook-trust bypass unless you approve it after I show you the hooks.
- **Its DRACO "#1" claim** is for the hosted paid version on 10 tasks, self-reported.

## Decision test
Replace our engine only if, on the shared tasks, it retains at least as many useful sources, has a
higher share of supported cited sentences, and fits your quota.
