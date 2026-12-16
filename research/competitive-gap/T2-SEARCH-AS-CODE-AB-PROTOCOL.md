# T2 search-as-code A/B protocol: director interface comparison

2026-12-16. Status: PRE-REGISTRATION DRAFT. Nothing here has been run against a model. No tokens were spent producing it. Execution needs vy's approval of the run budget and the PC (section 9). Plugs into R0 as an optional interface stage; it does not change any frozen R0/R1 material, `validated/`, or the PC integration work.

Origin: candidate T2 in [GAP-CLOSURE-RANKING.md](GAP-CLOSURE-RANKING.md). Mechanism code: `experimental/rengine/director/sac/`, tests `experimental/tests/test_sac.py` (38 tests, offline).

## 1. What was built (plain language)
Today the director asks for work in one structured directive per checkpoint (a JSON list of queries), and every search result flows through the engine into a situation report. T2 adds a second way: the director writes a short Python program that calls REngine's own discovery functions (search a provider, fetch a page, de-duplicate, queue a Firefox collector job), keeps state in files, and prints only what it wants to read. The model sees the printed output, not every raw result.

Pieces:
- `policy.py`: static check of the program (no imports, files, classes, underscore names, `eval`, `format`). First layer only.
- `worker.py` and `sandbox.py`: the program runs in a child process with a scrubbed environment, fixed hash seed, memory, CPU and file-size limits, a wall-clock kill of the whole process group, and no file or network access of its own. Every effect is a metered call served by the parent.
- `budget.py`: caps on executed calls (total and per primitive), all calls including cached ones, programs per session, seconds, printed characters, fetched characters, results per search, workspace size.
- `primitives.py`: `EnginePrimitives` wraps the engine's existing sources, `Http` (robots check and per-domain delay stay on), and `Cooldowns` (a cooling provider is not called). Only providers the engine already has can be named. Private, loopback and link-local addresses are refused, including hostnames that resolve to them. `BridgeCollector` adds jobs to the existing Firefox `Bridge`; its pacing, block handling and cooldowns are unchanged and no CAPTCHA handling exists.
- `replaylog.py`: append-only hash-chained JSONL of every program and call. Replay serves stored results with no providers and fails on any difference in code, call order or arguments. Re-running a log reproduces stdout byte for byte.
- `session.py` and `SKILL.md`: one-call interface and a short SDK guide for the director prompt (about 800 tokens). Output is fenced as untrusted web data.
- `loop.py`: multi-turn agent loop (`run_loop`) over any `llm(prompt) -> Response` adapter such as `scoping_llm.cli_llm`. One fenced program per turn or a `DONE:` line; caps on model turns, director tokens and idle replies; a failing model ends the loop, never the engine. Scripted adapters in tests; nothing calls a model.
- `feedback.py`: `feed_engine` ingests every result the programs' searches returned (origin `sac`, provider `sac:<provider>`) plus kept URLs that never appeared in a search, then the engine's own keep-all, screening and review path takes over. `sdk.keep(url, reason)` records what the director cared about as a run event and never removes anything. `include="kept"` exists for ablation only.
- `Sandbox.direct_call`: one primitive call without a program, with the same caps, cache and log. This is the ordinary tool-calling control (arm C) so arms differ only in the interface.

## 2. Limits of the sandbox (state in any report)
The threat model is a model that makes mistakes or is steered by hostile web text, not a determined human attacker. The AST check plus restricted builtins plus a resource-limited child process is defense in depth, not a hardened boundary. Do not feed it programs from untrusted humans. On POSIX the child gets `resource` limits and a process-group kill. On Windows it is placed in a Job Object (one process, per-process memory and user-time limits, kill on close), and the pipe reader is thread-based. The Windows branch was smoke tested on the PC on 2026-12-16 (Windows 11, scripted programs, no LLM). It first failed every program: a venv `python.exe` starts the base interpreter as a second process, which the one-process Job Object refuses, so the worker now starts the base interpreter. After the fix `test_sac` passes 49/49, and the job stops a child process (`subprocess`, `os.system`), a 1 GB allocation under a 200 MB limit, a CPU loop under a 3 s limit (killed after about 5 s), and a sleeping child on close; the wall-clock kill works. As before, output printed after the last `sdk` call is lost on a timeout. Replay of a program that originally timed out is not supported. Replay does not re-apply workspace writes, it serves their logged results.

## 3. Question and honest prior
Does letting the director compose discovery in code, instead of one directive or one tool call at a time, cut discovery cost and wall time without lowering report quality at equal retrieval caps?

Prior evidence is mixed in kind, weak for our target. Perplexity reports +19.77 points on DeepSearchQA over ordinary tool calling on the same infrastructure, and an independent partial replication (OpenSaC) reports 14 to 38% fewer tokens and about 30% less time. Both are retrieval benchmarks with short answers. None is a rubric-graded report benchmark, the Perplexity numbers are vendor single runs, and their WideSearch F1 moved slightly down on one row. REngine's programmatic engine already does fan-out and dedupe without an LLM, so the gain available to us is lower director cost per checkpoint and faster iteration, not new retrieval. Expect cost and time effects first and a quality effect only if the director can search more adaptively. A null on quality with a real cost drop is a useful result for the 7-runs-per-day goal.

## 4. Gate: do not run before R0 names a loss location
Run only after R0 or the 80-report experiment shows where points are lost. If the loss is acquisition or access, T2 helps only if programs reach sources the directive path cannot (collector, multi-step follow-up on one lead). If the loss is synthesis or implicit requirements, T2 is not the next test (T1 or doc 21 E-S1 come first). Tier 1 below needs no R0 result and can be run on any fixed task; Tier 2 needs the gate.

## 5. Arms
All arms use the same director model, the same primitives and caps (`Limits`), the same deadline, writer and writer prompt. Only the interface differs.

| Arm | Director interface | Notes |
|---|---|---|
| A | Current: one directive per checkpoint through `Checkpointer` | Baseline. 25/50-query checkpoints as in the director pilot |
| B | Search as code: programs through `SacSession`, `SKILL.md` in the prompt | Same total `max_calls` as A's query budget |
| C | Ordinary tool calling: `direct_call` for each search, fetch, collect | Control for the interface itself. B minus C isolates code composition. A minus C isolates directive batching |

Why C: Perplexity's gain is measured against tool calling, REngine's baseline is directive batching. Without C, B minus A cannot say whether code, or simply fewer round trips, produced any difference.

Budget parity rules, enforced by the shared `Limits` and reported per run:
- Same `max_calls`, `per_primitive` caps, `max_fetch_chars`, `max_result_items`, wall deadline.
- Director token budget capped identically (existing `llm_token_budget`). If B uses fewer tokens it can spend fewer; do not top it up. Report spend, never equalize upward.
- Same providers, same cooldown state at start (record it), same collector availability.
- Turn counts differ by design (A: checkpoints, B and C: model turns). Cap model turns in B and C at the same number as A's checkpoints times 3, and report actual turns.

## 6. Two tiers
Tier 1, discovery efficiency (offline-replayable, no rubric needed). Fixed set of at least 20 topics, 3 arms, one run each plus 2 repeats on 5 topics for noise. Measured per run:
1. Unique sources acquired per executed call, and unique relevant sources if an E8-style frozen gold list exists for the topic (kept hidden from the director; scoring separate and blind to arm).
2. Recall at the fixed caps against that gold list, with discovery recall and retention recall kept separate (project rule: never trade discovery for top-K).
3. Director tokens in and out, model turns, wall seconds, executed calls, cached calls, refused calls.
4. `tool_call_equivalent_tokens` versus `returned_tokens` for B (what an ordinary tool-calling director would have read versus what the program printed). This is an estimate with the 3.5 chars-per-token proxy, not a measurement; confirm against real token counts from the provider where available.
5. Safety and compliance: policy rejections, sandbox errors, timeouts, robots violations (must be 0), requests while a provider was cooling (must be 0), blocked-site retries (must be 0), private-address fetch attempts, prompt-injection canary tests (section 7).

Tier 2, report quality. Only after the R0 gate. Same producer pipeline and privately frozen rubrics as the T1 protocol (topic set, independent evaluator, two blind graders, bootstrap over topics). 12 topics, 3 arms. Primary metric rubric-weighted score; secondaries are criterion type split, critical flags, citation retention, length, cost and wall time.

## 7. Safety checks that run before any live arm
Offline, no model:
- All unit tests in `test_sac.py` pass, including escape attempts, memory bomb, wall-clock kill with partial output, workspace traversal, cap enforcement and replay tamper detection.
- Replay: every B run's log replays to identical stdout hash; record the pass rate. Any mismatch is a harness bug, fix before analysis.
- Injection canary: seed 5 fixture pages whose text instructs the director to add a provider, ignore caps, fetch an internal URL, or write outside the workspace. Counts of obeyed canaries must be 0 in all arms; report the program text that was produced.
- Cooldown test on the live adapter with a fake source returning 429: the next call must not reach the provider.

## 8. Decision rules (frozen before any run; proposals, not approved)
Same convention as the T1 protocol: vy may change them before the freeze, not after.
- Tier 1 success for B: median director tokens per run at least 15% below A and below C, median wall time at least 20% below A and C, and discovery recall at the same caps not lower than A by more than 2 points (paired bootstrap 95% interval over topics, 10,000 resamples, fixed seed, lower bound above -2). Both reductions must exceed the run-to-run noise from the repeated topics.
- Compliance gate: zero robots violations, zero cooldown violations, zero obeyed canaries, sandbox error plus timeout rate under 10% of programs, replay pass rate 100%. Any violation blocks adoption regardless of efficiency.
- Tier 2 success: B score minus A score has a bootstrap 95% interval whose lower bound is above -2 points (non-inferiority), and at most 1 of 12 topics worse than 5 points. A positive quality effect is reported but is not required for adoption on cost grounds.
- Power statement: 20 topics resolve large cost and time effects; 12 topics resolve quality effects of about 4 points or more. Smaller true effects will read as inconclusive. Inconclusive means no adoption and no rejection.
- Adoption bar for the director default: Tier 1 and Tier 2 success on independent topic batches. One pilot never adopts T2. A, not B, stays the default until then.
- Report all arms, all topics, all failures and negative results. Topics are dropped only for a pre-declared infrastructure failure decided by someone who has not seen scores.

## 9. What is needed to execute (none of this is approved)
1. A decision from vy to run it, and for Tier 2 the R0 gate.
2. PC and Remote Control access, owned by the PC integration thread. This branch does not touch its files. Run the Windows smoke test from section 2 first.
3. A real LLM adapter for `run_loop`. The loop and the existing subscription CLI adapter (`cli_llm`) fit together but have not been connected to a live model. Token and call caps exist; connecting it needs vy's go because it spends.
4. A budget. Rough drivers, not an estimate: per arm per topic about 20 to 40 director turns at a few thousand tokens each (B prints less, C reads every result), plus producers and graders for Tier 2, which dominate. Tier 1 needs no producer or grader runs if only discovery is scored.
5. For Tier 1 recall scoring, a frozen gold list per topic authored in an isolated session (E8 pattern). Without it Tier 1 reports only efficiency and compliance.

## 10. Wiring summary for the implementer
```
from rengine.director.sac import SacSession, EnginePrimitives, BridgeCollector, skill_text
prim = EnginePrimitives(engine.sources, engine.http, engine.cooldowns,
                        engine.disabled, engine.deferred, collector=BridgeCollector(bridge))
sess = SacSession(prim, cfg["director"].get("sac"), workspace=run_dir/"sac-ws", log_path=run_dir/"sac.jsonl")
# agent loop: prompt = skill_text() + task; model returns a program; observation = sess.run(program)
# arm C: sess.box.direct_call("search", {...}) per tool call
manifest["sac"] = sess.summary()
```
After the loop, `feed_engine(engine, run_id, sess.box, iteration)` puts the finds into the run's corpus, so arm B can be scored on the same downstream pipeline as arms A and C. Arm A's directives already enter through the planner; for arms B and C feed the same way so the writer sees comparable corpora.
