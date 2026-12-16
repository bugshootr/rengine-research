"""Budget tracking for director programs. Pure bookkeeping, no I/O."""
from __future__ import annotations

import math
from dataclasses import dataclass, field


def est_tokens(text: str) -> int:
    """Same proxy as the rest of the project (3.5 characters per token)."""
    return math.ceil(len(text or "") / 3.5)


class BudgetExceeded(Exception):
    def __init__(self, what: str, limit, used):
        super().__init__(f"budget exceeded: {what} (limit {limit}, used {used})")
        self.what, self.limit, self.used = what, limit, used


@dataclass
class Limits:
    max_calls: int = 120                  # executed primitive calls (search, fetch, collector)
    per_primitive: dict = field(default_factory=lambda: {
        "search": 80, "fetch": 40, "collect": 20, "collected": 40})
    max_rpc: int = 2000                   # every child-to-parent call, cached or not
    max_wall_seconds: float = 120.0       # per program
    max_total_wall_seconds: float = 900.0  # per session
    max_programs: int = 25                # per session
    max_stdout_chars: int = 6000          # what the director sees from one program
    max_fetch_chars: int = 30000          # per fetched page handed to the program
    max_result_items: int = 50            # items per search
    max_workspace_bytes: int = 50_000_000
    max_file_bytes: int = 5_000_000
    max_files: int = 200
    max_keep: int = 500
    memory_mb: int = 512
    cpu_seconds: int = 60

    @classmethod
    def from_cfg(cls, cfg: dict | None) -> "Limits":
        base = cls()
        for k, v in (cfg or {}).items():
            if hasattr(base, k):
                setattr(base, k, v)
        return base


class Budget:
    """Counts calls per primitive and per session. `charge` raises BudgetExceeded before the
    call is made, so a refused call costs nothing but is logged by the caller."""

    def __init__(self, limits: Limits | None = None):
        self.limits = limits or Limits()
        self.calls: dict[str, int] = {}
        self.cached = 0
        self.rpc = 0
        self.programs = 0
        self.wall = 0.0
        self.refused = 0

    @property
    def executed(self) -> int:
        return sum(self.calls.values())

    def start_program(self) -> None:
        if self.programs >= self.limits.max_programs:
            raise BudgetExceeded("max_programs", self.limits.max_programs, self.programs)
        if self.wall >= self.limits.max_total_wall_seconds:
            raise BudgetExceeded("max_total_wall_seconds", self.limits.max_total_wall_seconds,
                                 round(self.wall, 1))
        self.programs += 1

    def count_rpc(self) -> None:
        self.rpc += 1
        if self.rpc > self.limits.max_rpc:
            self.refused += 1
            raise BudgetExceeded("max_rpc", self.limits.max_rpc, self.rpc - 1)

    def charge(self, name: str) -> None:
        cap = self.limits.per_primitive.get(name)
        used = self.calls.get(name, 0)
        if cap is not None and used >= cap:
            self.refused += 1
            raise BudgetExceeded(f"calls:{name}", cap, used)
        if self.executed >= self.limits.max_calls:
            self.refused += 1
            raise BudgetExceeded("max_calls", self.limits.max_calls, self.executed)
        self.calls[name] = used + 1

    def program_seconds(self) -> float:
        return max(0.0, min(self.limits.max_wall_seconds,
                            self.limits.max_total_wall_seconds - self.wall))

    def remaining(self) -> dict:
        lim = self.limits
        return {"calls": max(0, lim.max_calls - self.executed),
                "per_primitive": {k: max(0, v - self.calls.get(k, 0))
                                  for k, v in lim.per_primitive.items()},
                "programs": max(0, lim.max_programs - self.programs),
                "seconds": round(max(0.0, lim.max_total_wall_seconds - self.wall), 1)}

    def snapshot(self) -> dict:
        return {"calls": dict(self.calls), "executed": self.executed, "cached": self.cached,
                "rpc": self.rpc, "programs": self.programs, "wall": round(self.wall, 3),
                "refused": self.refused}
