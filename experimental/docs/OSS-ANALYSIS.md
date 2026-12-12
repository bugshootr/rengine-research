# Open-source alternatives: what is worth taking (2026-12-12)

Method: GitHub metadata for 15 repositories, README reading for all, source reading for
Hyperresearch (citation check, independence, quality, untrusted-content wrapping, escalation,
fetch settings). Nothing was installed or run, so no performance claim below is verified by us.

## Hyperresearch (MIT, Python, active) - the closest competitor and best reference
Claude Code / Codex skill: 16 agent steps, persistent source vault, adversarial critics,
gap fetch, citation check, ship gate.

Better than ours:
1. **Cite-check** (`core/citecheck.py`): binds every report sentence to its citation and asks
   whether the source supports it. We only verify that a quote exists in the source. A real
   quote can still fail to support the claim. **Most important gap.**
2. **Adversarial critics + gap fetch** before the report ships.
3. **Retraction flags** from OpenAlex / Semantic Scholar. Cheap for us to add.
4. **Untrusted-content fences** around fetched text in prompts. Our review prompts have none.
5. **Run budget cap** and resumable run manifest (we resume, but have no spend cap).

Not better or not compatible with your rules:
- Uses crawl4ai stealth/undetected browser (optional `magic`) and an escalation lane that sends
  bot-blocked pages to your real Chrome. We do not bypass blocks; that lane must stay off.
- The DRACO 77.7 "#1" figure is for the **hosted** Deep version, vendor-reported, 10 tasks.
  The README says the Codex port is not benchmarked.
- `full` tier takes about 1.5-2.5 h per question.
- Its Codex harness needs a write-enabled, network-enabled agent and bypasses hook trust:
  run it only in an isolated folder.
- Independence detection (MinHash 0.7 + wire-service markers) is similar to what we have; the
  wire markers (PRNewswire etc.) are a small cheap addition.

## Other complete systems
| Project | License / state | Verdict |
|---|---|---|
| open_deep_research | MIT, **archived** | Default stack is paid (Tavily + API models). Keep only its use of Deep Research Bench (100 tasks) as an external benchmark. |
| gpt-researcher | Apache-2.0, active | Needs LLM + search keys by default; its default passage filter (Jev) is a paid third party, with a local BM25 fallback. Worth copying: its filter evaluation method (frozen inputs replayed, blind pairwise judging in both orders). |
| STORM | MIT, last push 2025-09 | Perspective-guided question generation could improve our subtopic planning. Needs API keys. |

## Components
| Project | License | What it could replace | Recommendation |
|---|---|---|---|
| crawl4ai | Apache-2.0 | extraction of JavaScript pages | **Test**, stealth off, robots respected. |
| markitdown | MIT | DOCX/PPTX/XLSX input | Small add; test PDFs against pypdf before switching. |
| firecrawl | AGPL-3.0 | extraction | Skip: self-hosting needs Docker (admin), cloud is credit-limited. |
| ASReview | Apache-2.0 | screening order with active learning | **Test in simulation** on our labels: could cut LLM screening volume. |
| LLMLingua | MIT | prompt compression | Skip for now: needs torch/transformers, and compression breaks verbatim quote checks. |
| paper-qa | Apache-2.0 | evidence step | Copy the idea: LLM re-rank + per-passage contextual summary before synthesis. Defaults to paid APIs. |
| openpaper | AGPL-3.0 | - | Hosted-first app; do not copy code (AGPL). Its citation-grounded ResearchQA benchmark is a useful reference. |
| PRAW | BSD-2 | full Reddit posts and comments | Only with an approved Reddit API app (see DESIGN-MULTIPASS.md). |
| BERTopic | MIT | theme clustering | Not now: heavy dependencies; a few hundred posts can be themed by the LLM. |
| scientific-agent-skills | MIT | - | Instruction files, not an engine. I read only the README; mine checklists if needed. |
| autoresearch | no license listed | - | LLM training experiments on an NVIDIA GPU. Not relevant. |

## Suggested order, if you approve any
1. Claim-support check (our own implementation, idea from Hyperresearch).
2. Untrusted-content fences in prompts; retraction flags.
3. Component tests: crawl4ai extraction, ASReview simulation.
