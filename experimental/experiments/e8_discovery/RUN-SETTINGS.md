# E8 run settings, frozen 2026-12-12 before the first run

Extends `PROTOCOL.md` (branch `exp/e7-e8`). Owner approved running E8 on 2026-12-12.

| Setting | Value (validated engine defaults, both arms) |
|---|---|
| `--max-queries` | 400 |
| `--max-iterations` | 6 |
| `--max-minutes` | 0 (no limit) |
| `--raw-target` | 500 |
| Flags | `--no-reuse --no-export`, fresh `--db` per run |
| Arm A | `validated/` engine, unchanged |
| Arm B | `experimental/` engine |
| Order | theory A, B; mixing B, A; synthesis A, B |
| Prompts | `prompts.json` from `exp/e7-e8`, passed verbatim by `../local/e8_run.py` (reads a `prompts.json` beside it) |
| LLM | none. `deep` calls no model, so the "reviewed" and "cited" stages are not run |

Schedule: after the E7 long run has finished, so the two do not share provider quotas.
The owner's OpenAlex key is attached to both arms by `../local/e8_launch.py`; engine files are unchanged.

## Who runs it

A clean session that has never opened the reference set runs E8 from an isolated folder holding
only the prompts, these settings, a trimmed protocol and the two scripts. The session that ran
E2, E3 and E7 opened `research/benchmarks/e8/README.md` before any E8 run, so it does not run E8;
it prepared that folder and scanned it for reference titles and URLs.
