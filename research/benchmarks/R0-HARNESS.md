# R0 evaluation harness: DRACO and ResearchRubrics
2026-12-16. Status: harness built and unit-tested offline. Nothing graded, no tokens spent, datasets not committed to the repo (downloaded only to check the loader). Decision rule (vy, 2026-12-16): adopt/reject only on the chosen benchmarks' own methodology; internal metrics are diagnostics.

Code: `experimental/rengine/bench/` (run as `python -m rengine.bench`). Tests: `experimental/tests/test_bench.py` (22, offline, fake judge). Prompts copied verbatim to `experimental/rengine/bench/prompts/` with their MIT licenses.

## 1. Primary sources (verified 2026-12-16)
| | DRACO | ResearchRubrics |
|---|---|---|
| Paper | arXiv 2602.11685 (Zhong et al., Perplexity). Paper page is CC BY-NC-ND 4.0 | arXiv 2511.07685 (Scale AI), ICLR 2026. Paper CC BY 4.0 |
| Data | HF `perplexity-ai/draco`, `test.jsonl`, MIT | HF `ScaleAI/researchrubrics`, `processed_data.jsonl` |
| Code | judge protocol: github.com/The-LLM-Data-Company/rubric (MIT). No Perplexity grader repo found | github.com/scaleapi/researchrubrics (MIT): prompts, `evaluate_single_report.py`, `calculate_compliance_score.py` |
| Size | 100 tasks, 10 domains, 3,934 criteria (415 negative), about 39.3 per task, 4 axes (factual accuracy, breadth and depth, presentation, citation quality), weights -500..+20 | about 101 prompts, 2,593 criteria (20 to 43 per task, avg 25.7), axes explicit/implicit/synthesis/etc, mandatory weights +-4/5, optional -3..3 |
| Judge (published) | Gemini-3-Pro (low thinking, temp 0.2) primary; GPT-5.2 (temp 0) and Sonnet-4.5 (no thinking, temp 0) as alternates. Binary MET/UNMET per criterion, 5 independent grading runs, mean +- SD | Gemini-2.5-Pro via LiteLLM (`gemini-2.5-pro-preview-06-05`), binary Satisfied/Not Satisfied in the released script (paper also reports ternary with partial credit 0.5; ternary prompt is not in the repo). Human agreement macro F1: binary 0.72 to 0.76 |
| Score | normalized = clip(sum(w of MET) / sum(positive w), 0, 1) x 100; also pass rate and per-axis | per task sum(score x w) / sum(positive w), no clipping in released script; mean over tasks |

Published reference points (Gemini-3-Pro judge, DRACO Table 8): Perplexity DR (Opus 4.6) 70.5, Opus 4.6 59.8, Gemini DR 59.0, OpenAI DR o3 52.1. ResearchRubrics Table 5 (binary): Gemini DR 0.615, OpenAI DR 0.597, Perplexity DR 0.487.

Dataset schema verified against the real files (downloaded 2026-12-16 after huggingface.co was allowed for the cloud environment): DRACO loads 100 tasks, 3,934 criteria, 415 negative, 4 axes (`Factual Accuracy`, `Breadth and Depth of Analysis`, `Presentation Quality`, `Citation Quality`); ResearchRubrics loads 101 tasks, 2,593 criteria, 7 axes (Explicit Criteria, Implicit Criteria, Synthesis of Information, Instruction Following, Communication Quality, References & Citation Quality, Miscellaneous). `verify_counts` reports no warnings for either. Still not verified: whether DRACO paper Appendix C.5 judge prompt equals the rubric-library per-criterion prompt. The paper says grading uses the open-source protocol of that repo, so the harness uses it. Check on the PC (section 6).

## 2. What the harness implements
- `loaders.py`: `load_draco`, `load_researchrubrics`, `verify_counts`, `select` (deterministic, domain-balanced, seeded).
- `runner.py`: `ProducerTask` (id and prompt only, so no rubric can reach the engine), `CommandProducer` (shell template with `{prompt_file} {out_file} {task_id} {deadline_s}`), `CallableProducer`, hard per-task deadline, resumable, `manifest.jsonl` (arm, seed, wall time, report sha, words, status). Reports saved as `<out>/<arm>/<benchmark>/<task_id>.md`.
- `judge.py`: three protocols. `percriterion` (rubric-library prompt, binary, query included, one call per criterion; used for DRACO), `rr-repo` (scaleapi prompts, one call per criterion, no query), `oneshot` (all criteria in one call; deviation). Disk cache so interrupted grading resumes without repeating calls, `CallBudget` hard cap on calls and estimated tokens, unparseable output marked as error (counted UNMET and reported).
- `scoring.py`: DRACO normalized, pass rate and per-axis; ResearchRubrics compliance; per-task mean and SD over repeats; per-repeat overall for the paper's mean +- SD.
- `estimate.py`: offline token estimate. CLI `grade` is a dry run unless `--confirm-spend` is passed.
- Not implemented: chunked judging of reports above about 150k tokens (the RR script chunks; our reports are far smaller, longer ones raise an error), the RR ternary prompt, Gemini or other API judges.

## 3. Deviations and their effect on comparability
1. **Judge model.** Official judges are Gemini-3-Pro (DRACO) and Gemini-2.5-Pro (RR). We have Claude (Pro CLI) and GPT (Codex CLI via ChatGPT), no Gemini and no paid API. The DRACO paper itself shows the same Perplexity report scoring 50.4, 70.5 or 75.5 depending on judge, so absolute scores from a different judge are not on the published scale. Consequence: compare arms (engine, Claude-only, hybrid, T1 arms) with the same judge and prompt, and treat published numbers as context only. Do not claim a leaderboard position.
2. **Sampling control.** The CLI has no temperature or thinking setting and no separate system slot (system and user text are concatenated). Run-to-run noise is measured through repeats, not controlled.
3. **Judge cost forces fewer repeats or one-shot grading.** Faithful DRACO grading is one call per criterion with the full report each time, 5 repeats. That is far beyond a Pro window (section 4). `lite` (1 repeat) keeps the published per-criterion prompt; `oneshot` changes the protocol and its agreement with per-criterion grading is unmeasured. Any adopt/reject decision should use `percriterion` or `rr-repo`, not `oneshot`, unless a calibration on a few reports shows agreement.
4. **Judge-model blind spot.** If a Claude judge grades Claude-written reports it may favour them. Use GPT as a second judge on a sample for arm comparisons that involve a Claude-only arm.
5. **Task subset.** R0 uses 6 or 12 tasks, so only large differences are detectable; the full benchmarks are 100 and about 101 tasks. Report paired differences per task with bootstrap intervals, not a headline score.

## 4. Token estimate for R0 (grading only; producers excluded)
Offline, `python -m rengine.bench estimate --tasks 6 12`. Tasks are split evenly between DRACO and ResearchRubrics. Judge call input counted as system prompt (measured from the real files) + report + query + criterion + CLI overhead, cache reads included (pessimistic). **Unmeasured assumptions:** report 8,000 tokens, CLI overhead 3,000 per call, output 120 tokens per call, and one Pro 5-hour window = 1,000,000 tokens (the repo's planning convention; the real limit is not published and varies). Measure one real call first and rescale.

| mode | tasks | DRACO calls | RR calls | total grading tokens | 1M windows |
|---|---|---|---|---|---|
| faithful (DRACO 5 repeats, RR 1) | 6 | 590 | 77 | 8,455,438 | 8.5 |
| lite (1 repeat each) | 6 | 118 | 77 | 2,409,590 | 2.4 |
| oneshot x3 (deviation) | 6 | 9 | 9 | 289,548 | 0.29 |
| faithful | 12 | 1,179 | 154 | 16,898,067 | 16.9 |
| lite | 12 | 236 | 154 | 4,819,180 | 4.8 |
| oneshot x3 | 12 | 18 | 18 | 579,096 | 0.58 |

Per arm. An A/B with 3 arms multiplies grading by 3. Producer tokens are extra and unknown; the 1M-token baseline run cap used earlier would add about one window per report if producers consume the cap.

Recommendation (for vy to decide): R0 at 6 tasks, `lite` grading, one arm first: about 2.4M tokens or 2 to 3 windows spread over a day, plus producers. Cheaper option for pipeline checks only: `oneshot` (0.3M), not for decisions. Faithful 5-repeat grading is not feasible on Pro at these sizes.

## 5. How to run (after approval)
```
python -m rengine.bench inspect  --benchmark draco --data data\draco\test.jsonl
python -m rengine.bench select   --benchmark draco --data ... --n 3 --seed 7
python -m rengine.bench produce  --benchmark draco --data ... --n 3 --seed 7 --out runs\r0 --arm engine --deadline 3600 --cmd "<engine command using {prompt_file} {out_file}>"
python -m rengine.bench grade    --benchmark draco --data ... --n 3 --seed 7 --out runs\r0 --arm engine --protocol percriterion --repeats 1 --max-calls 140 --max-est-tokens 2000000            # dry run
... same plus --confirm-spend after vy approves the budget
python -m rengine.bench score    --benchmark draco --data ... --n 3 --seed 7 --out runs\r0 --arm engine
```
The engine arm's wrapper is `rengine/bench/producer.py` (run `produce` with `--cwd experimental`):

```
--cmd "python -m rengine.bench.producer --prompt-file {prompt_file} --out-file {out_file} --task-id {task_id} --deadline {deadline_s}"
```

It plans the search from the prompt, collects with the engine, screens and reviews with `llm-run`, and writes one report from the quote-checked claims. Limit per task: `--max-tokens` (default 1,000,000). `--dry-run` uses no network and no tokens. Tested offline only; no live run yet. Use the same contract for Claude-only and hybrid arms.

Owner decision, 2026-12-16: the R0 baseline is plain Claude research with no REngine (`python -m rengine.bench.claude_only`, same arguments; tools are WebSearch and WebFetch only; same model, deadline and token limit). It is compared with the full intended architecture (director-led collection, Claude's own research, and the corpus). The engine-only producer above is a diagnostic, not an R0 arm. The full-architecture producer is not built yet. Neither producer has run live.

## 6. Needs you
1. Fetch the two datasets on the PC (the cloud copy is not persisted): `perplexity-ai/draco` file `test.jsonl` and `ScaleAI/researchrubrics` file `processed_data.jsonl`, into `C:\Users\DailyUser\Claude\RE\data\bench\`, then run `inspect` for both (expect no warnings). The PC thread can do this; no action from you unless it is blocked.
2. Approve the R0 grading mode and budget (section 4) and the judge (Claude CLI, optionally GPT as second judge) before any `--confirm-spend` run.
3. Open item for me or the PC thread: verify DRACO Appendix C.5 text against the harness prompt from the arXiv PDF.


## Deadline-driven collection (2026-12-17, standing rule from vy)

`python -m rengine.bench.full ... --end-at 14:30 [--reserve-seconds N]` (HH:MM next occurrence in local time, ISO datetime, or `+90m`). **`--end-at` is the end of the whole run** (vy, 2026-12-17). Collection runs until exactly end minus the reserve; the default reserve is max(1800 s, 30% of the total), an unmeasured estimate. Without `--end-at` the old behavior (and the 10-round floor) is unchanged. The run refuses to start if under 5 minutes of collection would remain.

- Fetching the pages found, reading and writing are never cut by time. If the reserve was too small they finish after the end time. Actual durations go to `post-timing.json` in the work dir (`fetch_seconds`, `research_seconds`, `synthesis_seconds`, `post_collection_seconds`, `overrun_seconds`) so the reserve can be calibrated. Token budgets still apply to those phases.
- The R0 runner (`rengine.bench produce --deadline`) kills the command at the deadline by default. Add `--no-kill` for deadline runs: the deadline is then only passed to the command, which uses it to bound collection, nothing is killed, and `manifest.jsonl` records `overrun_s`. Use the same `--deadline` as the command's `--end-at` equivalent, i.e. the run length in seconds.
- The director may not stop early: `DONE:` is refused while time remains, with a rotating instruction to widen or vary queries. `max_turns`, the round floor and the program/call caps do not bind (caps scale with the time); only the director token cap (450k), a model error, or the collection end stop it.
- Each turn the director is told the time left and a phase: breadth (first half), depth/gap-filling (to 85%), wrap-up/verification (last 15%). Google queue depth is shown. Per-program wall time is cut to the time left. Older turns are shortened.
- Provider errors come back as program output and the director skips that provider. Google pages still queued at the collection end are dropped.
- Usage-window pauses (Claude Pro 5-hour window): a pause is wall-clock time and does not move the collection end; it is cut short there. A limit hit late also leaves less window for the later phases, which draw on the same quota and wait per the existing `patient` rule (they are not cut). Start deadline runs with a fresh window.
- **Director token cap scales with measured usage** (`bench/tokenrate.py`, history in `~/.rengine-producer/director-usage.json`). Cap = pooled rate (tokens per collection-minute over all logged runs) x collection minutes available x margin (2.0 until 3 real runs exist, then 1.5), floored at 150k and capped at half of the run's total token budget so the later phases are never starved. Every collection appends tokens, seconds, rounds, status and the cap used; the pooled rate therefore moves toward real runs automatically. Seed: 75k tokens for 3 rounds (2026-12-16) with the duration assumed at 9 min (not recorded), about 8.3k tokens/min; it is flagged and outweighed as real minutes accumulate. `collection.json` reports the cap, its inputs and what bound it (`rate`, `floor`, `ceiling`). Without a history path (tests) the fixed 450k remains. Hitting the cap still ends collection early (`token_cap`). The cap counts the search loop only, not the scoping call.
