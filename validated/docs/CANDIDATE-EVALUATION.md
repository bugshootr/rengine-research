# Candidate evaluation and experiment plan (2026-12-12)

Based on the GitHub reports FINAL-REPORT.md, CLAUDE-HANDOFF.md and MASTER_INDEX.md, on reading the
candidates' source and package metadata, and on read-only measurements of our stored runs.
**No candidate had been installed or run when this was written.** Since then E1 was run and built, and the downloads for E2-E4 were made. Every Reject below that rests on published numbers or code reading still needs a head-to-head test. "Provisional" means a test has to confirm it. Labels used in
the measurements are mine, not independent.

## This PC
Windows 11, Ryzen 7 7700 (8 cores), 15 GB RAM, no discrete GPU, 11.7 GB free on C:, Python 3.13.
No Node, Docker, Ollama or Rust. Already installed in the engine: trafilatura 2.4.0,
onnxruntime 1.32.0, fastembed 0.9.1, tokenizers, rapidfuzz.

## What the stored runs say (standing desks, heat pumps, creatine)

1. **Failed pages are mostly unreadable by any extractor.** Of 141 HTML pages with little or no
   text, 137 have under 120 visible words and none hides article text in embedded JSON. Of the
   other 4, trafilatura's high-recall mode recovered none. 77 are NCBI/PubMed pages ("Cookies must
   be enabled"), 47 are MSN app shells.
2. **Only 48% of useful sources have complete text** (300 of 627): 20% are skipped by platform
   policy, 12% are short, 9% are HTTP 403, 7% empty, the rest other failures.
3. **Excerpts cut through sentences.** 92% of the 90-word passage windows start mid-sentence, and
   93% of complete sources are longer than the excerpt the model sees.
4. **Quotes exist, support is unchecked.** Stored claims pass the verbatim-quote check (406 of 407,
   474 of 474, 349 of 349). Claims are written in Romanian, quotes are in English.
5. **No stopping rule has fired.** All runs ended on the query budget. The share of useful items
   among newly labelled sources never fell below 21% per fifth of a run.

## Decisions on the first nine

| Candidate (revision) | Licence | Decision | Evidence | What settles it |
|---|---|---|---|---|
| Hyperresearch (ea74a73, PyPI 0.13.3) | MIT | **Borrow methodology** now; whole system undecided | Needs crawl4ai (headless browser), network and write access in Codex, a Stop hook. Every source is read by subagents, so LLM use is high (unmeasured). Stealth mode is off by default. | E9 head-to-head |
| Marginalia (API; code 7434d6e) | results CC BY-NC-SA 4.0; code AGPL-3.0 | **Adopt through SearXNG's existing connector**, provisional | Independent index. The documented public key returned HTTP 429 on both tries, so no results were measured. | E5, needs a free key |
| WCXB (c039d5e) | CC-BY-4.0 | **Adopt as our extraction benchmark** | 2,008 pages, 7 types including forum and documentation. Weaknesses: ground truth drafted by an LLM then reviewed; its author also wrote the top-scoring extractor. | - |
| Resiliparse (f99e0d3, 2.1.0) | Apache-2.0 | **Rejected for our failed pages**; test for text cleanliness | Windows/3.13 wheel exists. Point 1 caps the gain on failures at 4 of 141. It is not in WCXB's published table. | E4 |
| Proofpath (7c1efc9, 0.4.12) | MIT | **Adapt one component** (local ONNX entailment); reject the package | Its fetch steps include Chrome TLS impersonation and a browser, which our rules exclude. Default model is English-only. Built around papers with reference lists. | E3 |
| Semchunk (dccb2f7, 4.1.1) | MIT | **Adopt**, provisional | 18 KB pure Python (tqdm, dill). Addresses point 3. Must beat a simple sentence-aligned version of our own splitter. | E2 |
| SnowBallSLR (065bac5) | MIT | **Borrow methodology** (log when a rule would have stopped) | Not on PyPI; the yield rule is about 30 lines. Its 1% threshold could not fire on our data (point 5). | E7 |
| AICoE (7079f5c) | AGPL-3.0 | **Borrow methodology** (codebook, then coded passages, then patterns) | Requires an Anthropic API key, which is a paid API. Do not copy code (AGPL). | E6 |
| WideSearch (9825ba7) | code MIT, data "other" | **Borrow methodology** (gold table, item-level precision and recall) | 100 English and 100 Chinese table tasks, scored partly by an LLM judge; not about finding learning resources. | E8 |

## Rest of the shortlist

| Candidate | Decision | Reason |
|---|---|---|
| Mwmbl | Reject | Measured: 6 queries gave 29 results, few new, one link repeated across queries. |
| readability-lxml | Reject | WCXB held-out F1 0.726 against trafilatura 0.833 (forum, dev: 0.466 against 0.585). |
| rs-trafilatura | Cannot use yet | Best on WCXB, but no Windows wheel and no Rust here. |
| MiniCheck | Defer | English models, same language problem as proofpath. |
| Local Deep Research | Defer | Its reported benchmark setup is a 27B model on an RTX 3090; this PC has no discrete GPU. |
| DeerFlow | Reject for now | Needs Node (Docker recommended); an orchestration layer, no known gain. |
| insane-research | Defer | First run executes a setup script silently; review it first. |
| GPT Researcher, Open Deep Research | Methodology only | Expect API keys. |
| FlashRank, BM25S, GEPA, DSPy | Defer | Wait for independent labels. |

## Experiment plan

Rules: isolated folder in the experimental copy; thresholds fixed before looking at results; no
paid services; the validated versions stay unchanged.

**E0. Independent labels (prerequisite for adopting anything).** Your `blind-labels.csv` (65 items).

### Offline or no-LLM (Codex tokens: 0, money: 0)

| ID | Test | Download | Data and metric | Go if |
|---|---|---|---|---|
| E1 | NCBI pages through NCBI's official API (E-utilities) | none | the 77 PubMed pages: share returning an abstract of 80+ words | at least 80%. **Done: 75 of 76 distinct IDs (99%), median 239 words, one request.** Abstracts only, not full text. Built into the experimental copy; pipeline result in the handoff note: retained 627 -> 622 (duplicates), ranking unchanged |
| E2 | Current windows vs sentence-aligned (ours) vs semchunk | semchunk + tqdm, dill (under 1 MB) | 60 sources, supporting passages marked on full text first: share contained in the excerpt, tokens | +5 points at equal budget, or 15% fewer tokens with no loss |
| E3 | Entailment: multilingual mDeBERTa (ONNX) vs free number/negation checks | model 322 MB | 150 claim-quote pairs including altered negatives, labelled by hand: unsupported caught, false alarms, abstentions | 60%+ caught, 10% or fewer false alarms |
| E4 | trafilatura (current and high-recall) vs Resiliparse on WCXB dev | resiliparse, fastwarc, brotli, click (about 4 MB); WCXB dev about 94 MB | F1 by page type | +3 F1 on forum and documentation, no loss on articles |
| E5 | Marginalia against SearXNG, same 18 queries | none (needs your free key) | new useful URLs, distinct domains | adds 10%+ useful |
| E7 | Stopping rules on a long search-only run (500+ queries, about 35 min of searching) | none | where each rule stops, useful items lost after that point | loses 5% or less |
| E8 | Gold list of 30-60 known Music Production resources | none | share found by discovery, per origin and format | baseline first, then compare changes |

E3 note: Romanian is not among that model's 27 training languages, so it works across languages
without having been trained for it. If it fails, the alternative is writing claims in English too,
which costs output tokens.

### Needs model quota (held until you authorize)

| ID | Test | Resources | Metric |
|---|---|---|---|
| E6 | Codebook-style community coding vs current review, one Reddit corpus | two review passes on the same sources; our measured review cost is about 31k input and 9k output tokens per 40 sources | reasons and dissent captured, passage attribution |
| E9 | Hyperresearch vs our engine, 2 shared tasks, light tier first | install with crawl4ai and a browser (size not measured); our run uses 150-240k input tokens and 20-30 min, Hyperresearch unmeasured and probably several times that | useful sources retained, supported cited sentences, Reddit and YouTube found, tokens, time, resume |

## Order
E1 is done and built into the experimental copy. Then E2 and E4, then E3 (needs labelling), E8 alongside. E9 only after E0 and E3, so both
systems are judged with the same checks.

## Limits of this evaluation
Static reading plus measurements of three English-language topics. No candidate performance was
measured except Mwmbl and E1. PubMed/MSN shares may differ on other topics.
