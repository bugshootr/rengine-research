# API efficiency (experimental)

Goal: more research runs per day within legitimate provider limits, without losing discovery.
Everything below is behind flags in `[sources]`. The `default` profile keeps the baseline
behaviour (comparable with earlier runs and with the running E7); `api_efficient` switches all
optimizations on. Ablation: a new profile with `extends = "api_efficient"` and one key set back to
`false` or its baseline value. `validated/` is unchanged.

| Flag | Baseline | `api_efficient` | What it does |
|---|---|---|---|
| `api_usage_tracking` | true | true | Passive. Records every academic request (live, cache hit, guard stop), credits used and the remaining daily budget in `api_state.db` next to `cooldowns.db`. Report: `python -m rengine.apistate [profile]`. |
| `academic_cache` / `academic_cache_days` | false / 14 | true / 14 | Persistent cache of successful academic searches across runs. Key: provider, normalized query (case and whitespace), page, page size. Errors are never cached. The API key is not part of the key. |
| `openalex_per_page` | 0 (= 25) | 100 | OpenAlex results per request (documented maximum 100). Only OpenAlex; arXiv, S2 and Crossref keep 25. |
| `openalex_use_key`, `openalex_key_env` | true, `OPENALEX_API_KEY` | same | Key from the environment or `.env` (only that variable is read, nothing is copied into the environment). Sent as `Authorization: Bearer`, never in the URL. |
| `api_budget_guard`, `api_budget_reserve` | false, 0 | true, 0 | Amounts are in OpenAlex credits (free key: 10000/day; a search costs 10, a list/filter request 1; per_page 100 costs the same as 25, measured on a live key). When the credits left after the last live response are below the next request's cost plus `api_budget_reserve` (credits), no request is sent until `X-RateLimit-Reset` (midnight UTC). The cost is the last observed `credits-used` for that kind of request, falling back to `openalex_search_cost` (10) and `openalex_list_cost` (1). The query goes through the shared cooldown (deferred, not failed). Dollar headers (`*-usd`) are stored for display only. |
| `academic_redundancy_gate` (+ `_providers`, `_window`, `_max_new`, `_probe_every`) | false | true | arXiv and Semantic Scholar only. After `window` (8) consecutive live queries that added zero sources new to the run (from any provider), their remaining queries are marked `skipped_redundant`, except every 6th, which runs as a probe. A probe that adds a source re-enables the provider. Queries are skipped only on measured zero marginal contribution. |
| `canonical_arxiv` | false | true | `arxiv.org/abs/ID`, `/pdf/IDvN` and `doi.org/10.48550/arXiv.ID` become one source. Without it the same paper counts as new when arXiv returns it after OpenAlex, which also makes the gate blind. Side effect: fewer duplicate sources in the corpus. |
| `searxng_exclude_duplicate_engines`, `searxng_keep_engines` | false, [] | true, [] | For each direct provider that is active, the SearXNG engine on the same index (`openalex`, `arxiv`, `semantic scholar`, `crossref`) is left out of the SearXNG request. The engine list comes from SearXNG `/config` (once per run); if that fails, the normal categories are used. Keeps every other science engine (PubMed, Google Scholar, CORE ...). |

## Measuring (runs on the PC)

1. Same topic, objective, query plan and budget, two runs: `--profile default` and
   `--profile api_efficient`, on separate DBs. For a fair cache test, run the efficient profile
   twice and report both (cold and warm cache).
2. `python bench/api_compare.py base.db efficient.db --json out.json`. It reports academic requests
   (live, cache, skipped, deferred), wall time, sources per minute, academic sources per live
   request, and recall of the baseline's academic and retained sources (canonicalized). Below 95%
   it prints REGRES; the lost sources must be looked at before promotion.
3. `python -m rengine.apistate` for per-day requests, 429s and the remaining OpenAlex budget.

## Limits of what was verified here

- Tests use a simulated transport. Nothing was run against the live APIs (the cloud container has
  no access to them). Header names (`X-RateLimit-*`, `Retry-After`) and the `Authorization: Bearer`
  form follow the OpenAlex documentation; confirm with one real request on the PC.
- Header names and credit units were confirmed with one live request on the free key (limit 10000
  credits, search 10, list 1; `x-ratelimit-limit/remaining/credits-used` are credits, the dollar values
  are in `-limit-usd`, `-remaining-usd`, `-cost-usd`). per_page 100 costs the same as 25.
- The gate and the engine exclusion change which requests are made, so they can change coverage.
  They are measured, not assumed redundant. Per-source SearXNG overlap is visible in `raw_results`
  (`engines` in the payload) and in `api_compare`.
- The cache also affects the E7 comparability: do not enable it on a run that is being compared to
  an uncached one without reporting both.
