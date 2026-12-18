# Director cost breakdown and offline query-plan counterfactuals (no model calls; task 35bc9c48 is burned, sanity check only)

Run analysed: `C:/research-pipeline/r0-full/draco-35bc-v3` (12-17 full REngine run, director stopped by its token cap at 507,084 tokens,
20 turns, 19 logged programs, 831.8 s of director time = about 42 s per turn, collection phase 2,043 s). Script: `analyze.py`; raw numbers: `analysis.json`.

## What the logs contain, and what they do not
- Logged exactly: every program's code, every SDK call with arguments and results (`sac.jsonl`), Google rows with queued query
  and time (`google.csv`), the manual Scholar rows, the corpus index, and the director totals (507,084 tokens, 20 rounds, 831.8 s).
- **Not logged: per-turn token usage, the director's replies beyond the code block, and what each program printed back to the director.**
  The per-turn table below is therefore a model, not a measurement. It uses the actual loop code (head, history, 6-pair shrink rule),
  the actual code size of each program, an observation size at the 6,000-character cap (an upper bound), a CLI overhead of about 4,400 tokens
  estimated from the scoping call (5,266 input tokens minus an estimated 873-token prompt), and 3.7 characters per token.
- The model reaches 380,063 tokens at the observation cap, not 507,084. The 127,021 token (25%) gap is shown as "unexplained". Likely
  contributors: reasoning or planning text counted in the CLI's output tokens, a larger CLI overhead than my estimate, and the
  characters-per-token error. The shares below are shares of the reported 507,084, so the other rows are lower bounds.
- Cached tokens were negligible (about 5,000 in total): each stateless `claude -p` call re-pays its whole prompt at full price.

## 1. Where the tokens went
| component | tokens | share of reported 507,084 |
|---|---|---|
| unexplained_gap (reported minus model; likely hidden reasoning/planning output, longer prompts, token-ratio error) | 127,021 | 25% |
| cli_overhead | 87,855 | 17% |
| fixed_head_resent | 38,116 | 8% |
| history_resent(replies+observations) | 239,844 | 47% |
| output(plan+code) | 14,248 | 3% |

Per turn (modeled):
| turn | modeled input tok | of which history | modeled output tok | cum modeled tok | code chars | queries | providers | URLs first seen | docs found so far (of 186) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6299 | 0 | 685 | 6984 | 1765 | 18 | google:18 | 480 | 78 |
| 2 | 8440 | 2142 | 1020 | 16445 | 2686 | 39 | google:15, openalex:9, crossref:9, semanticscholar:4, arxiv:2 | 492 | 158 |
| 3 | 10831 | 4533 | 300 | 27576 | 706 | 0 |  | 9 | 163 |
| 4 | 12687 | 6388 | 678 | 40941 | 1744 | 5 | searxng:5 | 102 | 164 |
| 5 | 14823 | 8525 | 520 | 56284 | 1310 | 4 | searxng:4 | 80 | 165 |
| 6 | 16842 | 10544 | 488 | 73614 | 1222 | 0 |  | 1 | 166 |
| 7 | 18837 | 12539 | 391 | 92843 | 956 | 1 | google:1 | 0 | 166 |
| 8 | 18889 | 12590 | 816 | 112548 | 2125 | 16 | openalex:16 | 261 | 167 |
| 9 | 19007 | 12709 | 610 | 132165 | 1557 | 8 | openalex:8 | 1 | 167 |
| 10 | 19508 | 13209 | 938 | 152611 | 2460 | 12 | crossref:5, searxng:7 | 223 | 171 |
| 11 | 19972 | 13673 | 1203 | 173786 | 3188 | 12 | openalex:6, crossref:1, searxng:5 | 246 | 172 |
| 12 | 20749 | 14451 | 1072 | 195607 | 2828 | 5 | searxng:5 | 68 | 172 |
| 13 | 21454 | 15155 | 411 | 217472 | 1011 | 0 |  | 0 | 172 |
| 14 | 21739 | 15440 | 1030 | 240241 | 2712 | 15 | crossref:11, openalex:4 | 231 | 172 |
| 15 | 22168 | 15869 | 371 | 262779 | 899 | 0 |  | 0 | 172 |
| 16 | 22260 | 15962 | 1003 | 286042 | 2638 | 14 | openalex:3, crossref:8, searxng:3 | 229 | 172 |
| 17 | 22579 | 16280 | 996 | 309616 | 2618 | 9 | searxng:6, openalex:3 | 141 | 172 |
| 18 | 22695 | 16396 | 765 | 333076 | 1984 | 8 | searxng:8 | 115 | 173 |
| 19 | 22737 | 16438 | 805 | 356618 | 2093 | 6 | openalex:6 | 59 | 173 |
| 20 | 23300 | 17001 | 145 | 380063 |  |  |  |  |  |

Reading: a turn costs 6,300 tokens at the start and 23,000 by turn 20, because every previous program and observation is re-sent.
About 72% of what was paid is CLI overhead and re-sent context (17% + 8% + 47%), not new searching; modeled plan-plus-code output is 3%, with the unexplained 25% possibly holding more output.
"Docs found so far" counts corpus documents whose URL appeared in any logged result by that turn, plus 24 documents from Scholar exports made before the run (they count from turn 0).

## 2. Yield curve (documents discovered, of 186 corpus files)
Found by the end of: turn 1 (7k modeled tokens, 1%): 78; turn 2 (16k, 3%): 158; turn 5 (56k, 11%): 165; turn 10 (153k, 30%): 171; turn 19 (357k, 70%): 173.
By share of the 507k: 25%: 167, 50%: 172, 75%: 173, 100%: 173. 13 corpus files (all full text) never appear in any logged result (they came in through
other routes such as the Scholar CSV import or open-access resolution).
Caveat: Google results arrive asynchronously (queued by the program, delivered to the director by later `collected` calls), and are attributed to the program that queued them. This is the right basis for the corpus (the collector keeps running), and an optimistic basis for what the director had seen at that turn.

Gold documents (21 in `out/packs-sanity/gold.json`, 7 criteria):
| criterion | doc | first found at program | provider | modeled cum tokens | finders |
|---|---|---|---|---|---|
| bayesian-identification-criteria | 126.md | 1 | google | 6984 | 1 |
| bayesian-identification-criteria | 127.md | 1 | google | 6984 | 1 |
| bayesian-identification-criteria | 128.md | 1 | google | 6984 | 1 |
| bayesian-pt-attribution+bayesian-formaliza | 079.md | 1 | google | 6984 | 1 |
| bayesian-pt-attribution+bayesian-formaliza | 094.md | 1 | google | 6984 | 2 |
| bayesian-pt-attribution+bayesian-formaliza | 101.md | 1 | google | 6984 | 2 |
| bayesian-pt-attribution+bayesian-formaliza | 011.md | 0 | scholar_pre | 0 | 3 |
| bayesian-pt-attribution+bayesian-formaliza | 040.md | 5 | searxng | 56284 | 3 |
| bayesian-pt-attribution+bayesian-formaliza | 099.md | 1 | google | 6984 | 4 |
| collider-bad-controls | 088.md | 2 | openalex | 16445 | 2 |
| collider-bad-controls | 107.md | 1 | google | 6984 | 1 |
| collider-bad-controls | 130.md | 1 | google | 6984 | 1 |
| democratic-breakdown-integration | 023.md | 0 | scholar_pre | 0 | 1 |
| democratic-breakdown-integration | 035.md | not found by logged calls |  |  | 0 |
| democratic-breakdown-integration | 099.md | 1 | google | 6984 | 4 |
| post-treatment-conditioning-definition | 028.md | 3 | scholar | 27576 | 2 |
| post-treatment-conditioning-definition | 032.md | 1 | google | 6984 | 3 |
| post-treatment-conditioning-definition | 129.md | 1 | google | 6984 | 1 |
| qca-causal-asymmetry | 014.md | 0 | scholar_pre | 0 | 1 |
| qca-causal-asymmetry | 039.md | not found by logged calls |  |  | 0 |
| qca-causal-asymmetry | 117.md | 2 | openalex | 16445 | 1 |
18 of 21 gold documents are found by the logged calls or the pre-run Scholar exports; 16 of them in turns 1 to 2. 2 are never found by any logged call (035, 039).

## 3. Counterfactuals (replaying the logged queries in order; discovery, not ingestion)
| plan | corpus docs discovered (of 186) | gold docs (of 21) |
|---|---|---|
| stop at 100k | 166 | 18 |
| stop at 200k | 172 | 18 |
| stop at 300k | 172 | 18 |
| full 507k | 173 | 18 |
| only first query of each program | 44 | 3 |
| drop near-duplicate queries (Jaccard>=0.8 on terms) (30 queries dropped) | 154 | 18 |
- Stopping at 100k loses 7 of 173 discovered documents (4%) and no gold document. At 200k it loses 1.
- Running only the first query of each program loses most of the corpus (44 of 173): the first program and the second carry many queries each, so this is not a small change.
- Dropping 30 near-duplicate queries (term Jaccard of 0.8 or more with an earlier query, any provider) loses 19 documents (11%) and no gold document. These are queries that reused earlier terms on another provider, which does find different documents, so this is a poor rule on its own.

Per provider:
| provider | corpus docs found | found only by this provider | gold docs |
|---|---|---|---|
| openalex | 52 | 37 | 2 |
| searxng | 23 | 1 | 6 |
| google | 58 | 37 | 11 |
| crossref | 48 | 33 | 0 |
| semanticscholar | 0 | 0 | 0 |
| arxiv | 0 | 0 | 0 |
| scholar | 6 | 4 | 1 |
| scholar_pre | 24 | 17 | 3 |
| fetch | 13 | 1 | 1 |
Semantic Scholar and arXiv found nothing in the corpus (Semantic Scholar was rate limited). Crossref found 33 documents nobody else found, but none of the gold documents. Google found 11 of the 21 gold documents; SearXNG found 6.

## 4. What the modeled cost would be with cheaper context handling (model only; quality effect measured only by the replays above)
| variant (model only) | modeled tokens | vs model baseline |
|---|---|---|
| baseline model (obs at 6000-char cap, 6 turn pairs in full) | 380,063 | +0% |
| observations capped at 1500 chars | 259,658 | -32% |
| observations 1500 chars + only 2 turn pairs kept in full | 217,336 | -43% |
| observations 1500 chars + 2 pairs + 12 turns instead of 20 | 115,686 | -70% |

yield {'25%': 167, '50%': 172, '75%': 173, '100%': 173}
These are reductions of the modeled part, not of the 25% unexplained part, so real savings could be proportionally different.

## 5. Findings and limits
1. Discovery is front-loaded: the first two programs (57 queries across Google, OpenAlex, Crossref) discovered about 91% of everything ever discovered (158 of 173) and 16 of the 18 findable gold documents. The next 18 turns added 15 documents for about 90% of the tokens.
2. The cost per turn is mostly resend: CLI overhead (17%), the fixed head (8%) and re-sent history (47%) are 72% of the reported total even before the unexplained 25%.
3. Cheaper plans suggested by the data: more queries per program (the early programs show it works), fewer turns, shorter observations, fewer older pairs kept in full. These are hypotheses; the replays show discovery barely changes after turn 5 on this task, but this is one burned task and discovery of a document is not use of it.
4. Related earlier result (out/packs-dense): the packs missed front-door/do-calculus because the queries never named it, although the documents were in the corpus. More director turns do not fix that by themselves.
5. Limits: per-turn tokens are modeled, 25% of the total is unexplained, observations are assumed at the cap, 90 of the 100 Scholar rows were exported before the run and count as pre-run, and the gold documents come from regex patterns tied to the rubric of this burned task. Nothing here was tuned on gold.
