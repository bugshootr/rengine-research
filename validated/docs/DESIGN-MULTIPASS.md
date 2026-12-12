# Design: optional Reddit-first multi-pass mode (proposal, not implemented)

The current mixed mode stays the default. `--reddit-first`, `--mix` and `reddit_guided_share`
already exist; this adds budgets per pass, a community-analysis step and claim verification.

## Passes
| Pass | Does | Output |
|---|---|---|
| 0. Independent plan | Before any Reddit result is seen: subtopics, questions, general queries. Frozen. | plan.json |
| 1. Reddit discovery | Own query and post budget | posts/comments/snippets |
| 2. Community analysis (LLM) | Recommendations, experiences, criticisms, disagreements; each with quote, source, content level, author count | community.json |
| 3. General research | Frozen plan (share 1-g) + queries from pass 2 (share g) | sources |
| 4. Verification | Each community claim: supported / contradicted / mixed / not found in non-Reddit sources, with the passage | claim table |
| 5. Gap fill | Only for empty coverage cells and unverified important claims | sources |

## Configuration
```toml
[research]
mode = "mixed"              # "mixed" (current) | "multipass"

[multipass]
reddit_queries = 20
reddit_max_items = 300
general_queries = 40
gap_queries = 10
guided_share = 0.3          # g: share of pass 3 driven by Reddit findings
max_llm_tokens = 600000     # stop and report when reached
[mix]                       # source distribution inside passes 3 and 5
web = 1
academic = 1
video = 0.5
```

## Content level, stored per Reddit source
| Level | Meaning | May support |
|---|---|---|
| `post_and_comments` | full thread from an authorized source | experiences, disagreement, consensus |
| `post` | post body only | that author's experience |
| `comments_export` | comments from your own export | those comments |
| `snippet` | search-engine excerpt | discovery only; never a confirmed experience |

The report shows counts per level. "Many users say" requires distinct authors at `post` level
or better.

## Authorized access
1. **Official Data API** (via PRAW). Explicit approval is required before any API access
   ([Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy)).
   As summarised by search results from Reddit's help pages (not read page by page), developer
   access is aimed at moderation tools, commercial use needs written approval, and research goes
   through [Reddit for Researchers](https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program).
   A personal research engine does not obviously fit any of these. Do not count on it.
2. **Your own exports / authorized datasets** via `research.py import` (already works).
3. **Search snippets** (`site:reddit.com`) and Agent Reach public search (already works).

Not used: scraping, unofficial JSON endpoints, mirrors or archives of unclear authorization,
or anything that goes around your filters. Today, without item 1, pass 1 is mostly `snippet`
level, which limits what multi-pass can show. That is the main risk of this mode.

## Build estimate
Passes 0, 3, 5 reuse existing code. New: pass 2 and 4 prompts and import, content-level field,
budgets, report section, tests.
