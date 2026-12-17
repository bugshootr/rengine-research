"""Director token cap derived from measured usage instead of a fixed number.

Every collection logs (director tokens, seconds, rounds) to a JSON history. The cap for the next run is
  pooled rate (tokens per collection-minute, all entries) x minutes available x margin,
clamped between FLOOR and a ceiling tied to the run's total token budget, so the director can never starve
the reading and writing phases. The pooled ratio moves toward real runs automatically as minutes accumulate.

Seed: the one measurement so far (2026-12-16: about 75k tokens for 3 rounds). Its duration was not recorded,
so it is entered as 3 rounds at an assumed 3 minutes each (9 min); that assumption is flagged `seed` and
only matters until real runs outweigh it."""
from __future__ import annotations

import json
import time
from pathlib import Path

SEED = {"tokens": 75_000, "seconds": 540.0, "rounds": 3, "seed": True, "note": "2026-12-16, duration assumed"}
FLOOR = 150_000
CEILING_SHARE = 0.5       # of the run's total token budget
MARGIN_FEW, MARGIN_MANY, MANY = 2.0, 1.5, 3


def load(path: Path | None) -> list[dict]:
    try:
        rows = json.loads(Path(path).read_text("utf-8")) if path else []
    except (OSError, ValueError):
        rows = []
    return [SEED] + [r for r in rows if r.get("tokens", 0) > 0 and r.get("seconds", 0) > 0 and not r.get("seed")]


def record(path: Path | None, tokens: int, seconds: float, rounds: int, status: str, cap: int) -> None:
    if not path or tokens <= 0 or seconds <= 0:
        return
    path = Path(path)
    try:
        rows = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        rows = []
    rows.append({"tokens": int(tokens), "seconds": round(seconds, 1), "rounds": rounds, "status": status,
                 "cap": cap, "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=1), "utf-8")


def cap_for(path: Path | None, seconds_available: float, total_budget: int) -> tuple[int, dict]:
    """(cap, explanation). The explanation goes into collection.json."""
    rows = load(path)
    real = [r for r in rows if not r.get("seed")]
    tokens, seconds = sum(r["tokens"] for r in rows), sum(r["seconds"] for r in rows)
    per_min = tokens / (seconds / 60.0)
    margin = MARGIN_MANY if len(real) >= MANY else MARGIN_FEW
    ceiling = int(total_budget * CEILING_SHARE)
    raw = per_min * (max(0.0, seconds_available) / 60.0) * margin
    cap = int(max(min(FLOOR, ceiling), min(raw, ceiling)))
    return cap, {"cap": cap, "tokens_per_minute": round(per_min), "minutes": round(seconds_available / 60.0, 1),
                 "margin": margin, "uncapped": int(raw), "floor": FLOOR, "ceiling": ceiling,
                 "real_runs": len(real), "seed_included": True,
                 "bound_by": "ceiling" if raw > ceiling else "floor" if raw < FLOOR else "rate"}
