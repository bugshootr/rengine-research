# E8 independent discovery benchmark: protocol and PC run sheet

Reference set: `research/benchmarks/e8/music-production-gold-v1.json` (frozen 2026-12-12, SHA-256 `1b0b37dae17319871bae42dfd06d4a8f65ca38c39938aa2e98451294859a933d`, 36 resources + 6 community probes; scoring rules in `research/benchmarks/e8/README.md`). Nothing here edits it.

## Two different questions, never combined

| | Pooled-corpus retention (preliminary, done) | Independent discovery recall (this protocol) |
|---|---|---|
| Question | Of what our engine found and the model labelled useful, how much does each variant keep? | Of 36 independently chosen resources, how many does a fresh run find, keep, review, cite? |
| Data | 835 labelled sources from 3 stored 30-query runs, other topics | Fresh runs on 3 Music Production tasks |
| Results | `experimental/docs/E7-E8-RESULTS.md` Part A (baseline F1 0.57, keep-all 0.94) | `e8_discovery_scores.json` (to be produced) |
| Limit | Circular: gold is a subset of what was found | Positive-only, 12 items per topic, one hit = 8.33 points |

The preliminary results stay as they are. Their numbers must not be quoted as discovery recall, and discovery recall must not be put into the F1 table. Precision and F1 for the new runs need independent labels on a pooled sample that includes novel finds; unmatched retained sources are never counted as false positives.

## Keeping the gold list away from the planner

1. `python extract_prompts.py ../../../research/benchmarks/e8/music-production-gold-v1.json prompts.json` writes `prompts.json` with the three task prompts only, and refuses to write if a prompt contains a reference title or creator.
2. The run session reads only `prompts.json`. It does not open the `research/benchmarks/e8/` folder, `e8_gold.py`, `score_discovery.py` inputs or any scoring output before all runs finish. If the PC checkout contains the folder, the run session still must not read it; the coordinator should pass it the prompts text directly.
3. No `--plan`, `--subtopic` or `--import` input derived from the list; planning comes from the engine's own templates and the prompt.
4. After the runs, `score_discovery.py` writes `leakage_flags.csv`: every executed query that contains a reference title, creator, host or ID. Each flag is reviewed by a person. Generic names such as a vendor in a topical query can be legitimate. A confirmed leak invalidates that run's hits for that reference, which are reported as excluded, not silently dropped.

## Arms and budgets (fix before running, record in the run log)

- Arm A: validated engine. Arm B: experimental engine (keep-all retention, YouTube discovery fix, shared cooldowns). Same machine, same day, same provider configuration (SearXNG on 127.0.0.1:8888 through the local filter proxy, Agent Reach public search, academic APIs), same `--max-queries`, `--max-iterations`, `--max-minutes`, `--raw-target`. Suggested: the experiment plan's budget for fresh tasks; the value must be written down before the first run. Arm B's retention change does not alter discovery, so discovery recall can differ only through its search-side fixes. Say so in the report.
- One run per arm per task (6 runs), fresh database per run (`--db`), `--no-reuse`, no cached results carried between arms. If any cache is reused, report it separately.
- Rate limits, robots.txt, the filter proxy and the Reddit rules in HANDOFF.md apply unchanged. Provider failures and pauses are recorded by the scorer (`provider_status`) and denominators are not reduced.

Command shape, per arm and task (topic text copied from `prompts.json`):

```
python research.py --db <runs>\<arm>_<task>.db deep "<prompt text>" --project e8-<arm> --max-queries <N> --max-iterations <K> --max-minutes <M> --raw-target <R> --no-reuse --no-export
```

## Scoring

```
python score_discovery.py --gold ../../../research/benchmarks/e8/music-production-gold-v1.json \
  --arm A:<runs>\A_theory.db:1:theory --arm A:<runs>\A_mixing.db:1:mixing --arm A:<runs>\A_synthesis.db:1:synthesis \
  --arm B:... (same for B) --out <results dir>
```

(Arms with the same name are merged per topic; repeat `--arm A:...` once per topic.) The scorer pins the gold hash in the output and reports, per arm, per topic, overall and per format:

- strict identifier recall at five fixed stages: discovered, retained, reviewed, cited, full text (a title or snippet proves discovery only; denominators stay 12 / 36 and 2 / 6),
- free-only recall (33 free items; paid and demo-only items excluded),
- community probe recall separately,
- the paired A versus B per-topic difference and the list of items found by only one arm,
- provider status counts, off-topic hits (listed, not counted), `child_candidates.csv`, `leakage_flags.csv`, and a seeded sample of unmatched retained sources (`unmatched_retained_sample_for_labelling.csv`) for independent labelling.

Child pages of a named course, manual or textbook count only after a person adds them to `--confirmed-children`; mirrors and official equivalents only through `--equivalents` with supporting URLs. Strict and verified-equivalent recall are reported separately. With 3 topics and 12 items each, report absolute differences and discordant items, not significance.

## What the PC session returns

The six run databases are not needed in the repository (they hold page text). Return: `e8_discovery_scores.json`, the three CSVs, the run log with budgets and wall-clock times per run, and the list of paused or blocked providers. Commit them under `experimental/experiments/e8_discovery/results/` on a new branch.
