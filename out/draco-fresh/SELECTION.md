# Fresh DRACO task selection (method fixed before the draw)

Purpose: three tasks not used for any tuning, for the adopt/quit decision. Rubrics are not read.
- Source: `C:\Users\DailyUser\Claude\RE\data\bench\draco\test.jsonl` (outside the repo checkout). The file bundles the rubric
  in the `answer` field. It was not copied into the repo and the script never reads that field.
- Exclusion: task 35bc9c48-0853-469d-8bf7-8f6947ec4fb7 (process tracing, burned).
- Method (`select_tasks.py`): `random.Random(20261218)`. Candidate domains = distinct `domain` values of the remaining tasks,
  sorted. Draw 3 distinct domains with `rng.sample(domains, 3)`. Then, in that order, for each domain draw one task with
  `rng.choice` over its task ids sorted ascending. Output `tasks.json` holds id, domain, prompt only.
- The script prints only the row count, the domain sizes and the three ids.
