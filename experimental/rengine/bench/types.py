"""Plain data types. A ProducerTask carries the prompt only: the rubric type is separate so a
producer can never receive criteria by accident."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Criterion:
    cid: str
    requirement: str
    weight: float
    axis: str = ""

    @property
    def negative(self) -> bool:
        return self.weight < 0


@dataclass(frozen=True)
class Task:
    benchmark: str            # "draco" | "researchrubrics"
    task_id: str
    domain: str
    prompt: str
    criteria: tuple[Criterion, ...]
    meta: dict = field(default_factory=dict, compare=False, hash=False)

    def producer_view(self) -> "ProducerTask":
        return ProducerTask(self.benchmark, self.task_id, self.prompt)


@dataclass(frozen=True)
class ProducerTask:
    """Everything a report producer is allowed to see."""
    benchmark: str
    task_id: str
    prompt: str
