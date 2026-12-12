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
| Prompts | `prompts.json` from `exp/e7-e8`, passed verbatim by `../local/e8_run.py` |
| LLM | none. `deep` calls no model, so the "reviewed" and "cited" stages are not run |

Schedule: after the E7 long run has finished, so the two do not share provider quotas.
OpenAlex's keyless budget (about 100 searches per UTC day) does not cover six runs, so without a
free API key each topic pair (both arms) runs on its own UTC day.

## Recorded deviation

The session that runs E8 opened `research/benchmarks/e8/README.md`, which lists the reference
items, while looking for the protocol (before any E8 run). The protocol says the run session must
not read it. Mitigation: queries come only from the frozen prompt text and the engine's own
templates; no `--plan`, `--subtopic` or `--import` is passed; the flags above are the validated
defaults. `leakage_flags.csv` is still produced and reviewed.
