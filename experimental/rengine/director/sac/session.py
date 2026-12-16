"""One director's search-as-code session: a Sandbox plus the text the director reads.

`SacSession.run(src)` returns the string to put in the director's context. `skill_text()`
returns the short SDK guide to put in its prompt (the Search-as-Code pattern: a short guide,
not tool schemas for every primitive)."""
from __future__ import annotations

import json
from pathlib import Path

from .budget import Limits
from .primitives import Primitives
from .sandbox import ProgramResult, Sandbox

SKILL = Path(__file__).with_name("SKILL.md")


def skill_text() -> str:
    return SKILL.read_text(encoding="utf-8")


class SacSession:
    def __init__(self, primitives: Primitives, cfg: dict | None = None,
                 workspace: Path | None = None, log_path: Path | None = None):
        self.limits = Limits.from_cfg(cfg)
        self.box = Sandbox(primitives, self.limits, workspace, log_path)

    def run(self, src: str) -> str:
        return self.box.run(src).render()

    def run_result(self, src: str) -> ProgramResult:
        return self.box.run(src)

    def summary(self) -> dict:
        """Session totals for the run manifest (A/B protocol section 6)."""
        rs = self.box.results
        return {"programs": len(rs), "statuses": [r.status for r in rs],
                "budget": self.box.budget.snapshot(),
                "returned_tokens": sum(r.returned_tokens for r in rs),
                "tool_call_equivalent_tokens": sum(r.tool_call_equivalent_tokens for r in rs),
                "log_records": len(self.box.log.records),
                "log_head": self.box.log.prev}

    def summary_json(self) -> str:
        return json.dumps(self.summary(), sort_keys=True)
