# Why YouTube is missing from two of three topics (2026-12-12)

Evidence: stored `queries` and `events` tables of the three runs, engine source, and one probe
query per missing topic through each route. No engine change.

## What happened
| Run | YouTube searches | Result |
|---|---|---|
| standing desks | 7 done, 5 never executed | 49 videos, 17 transcripts, then rate limited (6 fetches lost) |
| heat pumps | 5 failed, 3 never executed | RATE_LIMITED (retry hint about 58 min), 0 videos |
| creatine | 5 failed, 4 never executed | RATE_LIMITED (retry hint about 3-4 min), 0 videos |

## Causes
1. One HTTP 429 starts a fixed one-hour cooldown (`sources/agentreach.py`), ignoring the retry hint.
2. Calls during the cooldown fail instantly and count as errors, so 5 are reached within seconds and
   the channel is disabled for the whole run (`engine.py`). Remaining queries are never retried.
3. There is no second route: `searxng_categories` is general, science, news. No `videos`, so SearXNG
   returned 0 YouTube results in all three runs.
4. Likely trigger (inference): transcript downloads of the standing desks run, run shortly before.

## Probe today
| Query | Agent Reach | SearXNG `videos` |
|---|---|---|
| creatine cognitive performance | 10 videos | 69 results, 47 YouTube |
| heat pump cold climate performance | 10 videos | 116 results, 91 YouTube |

Google Videos (CAPTCHA), DuckDuckGo Videos (access denied) and Vimeo did not respond; they stay
off. The probe counts results, not their usefulness, and does not test transcript downloads.

## Proposed fixes, not applied
1. Honour the retry hint; do not count a cooldown as a failure; keep those queries pending.
2. Send video-intent queries to SearXNG `videos` (discovery without the rate-limited route).
3. Pace transcript downloads and leave the rest pending for the next run.

Test: replay the two missing topics' queries, count distinct useful videos, check that no query is
dropped. Transcript limits remain the real constraint; a video without a transcript has only its
title and description.
