"""Runner hook: feed benchmark prompts to a report producer and store the reports.

A producer receives a ProducerTask (benchmark, task_id, prompt) and nothing else, so no rubric
text can reach the engine. Producers:

- CommandProducer: runs a shell command template. Placeholders {prompt_file} {out_file}
  {task_id} {deadline_s}. The command must write the final markdown report to {out_file}.
  Use it to call the REngine director/engine CLI, a Claude-only baseline, or a hybrid arm.
- CallableProducer: wraps a Python callable (tests, in-process engine wiring).

Every run appends one line to manifest.jsonl (task, producer label, arm, seed, deadline, wall
seconds, report sha, word count, status). The hard deadline is enforced by killing the process, unless
`kill=False` (`--no-kill`): then the deadline is only passed to the command (which bounds collection) and the
command always runs to completion; wall time beyond the deadline is recorded as `overrun_s`.
Reports are saved as <out>/<benchmark>/<task_id>.md, the layout the ResearchRubrics script expects.
"""
from __future__ import annotations

import json
import os
import shlex
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Protocol

from .judge import sha
from .types import ProducerTask, Task


class Producer(Protocol):
    label: str
    def produce(self, t: ProducerTask, deadline_s: float) -> str: ...


class CallableProducer:
    def __init__(self, label: str, fn: Callable[[ProducerTask, float], str]):
        self.label, self.fn = label, fn

    def produce(self, t: ProducerTask, deadline_s: float) -> str:
        return self.fn(t, deadline_s)


def shell_quote(value: str) -> str:
    """cmd.exe does not treat single quotes as quotes, so shlex.quote is for POSIX shells only."""
    return subprocess.list2cmdline([value]) if os.name == "nt" else shlex.quote(value)


class CommandProducer:
    def __init__(self, label: str, template: str, cwd: str | None = None, kill: bool = True):
        self.label, self.template, self.cwd, self.kill = label, template, cwd, kill

    def produce(self, t: ProducerTask, deadline_s: float) -> str:
        with tempfile.TemporaryDirectory(prefix="r0_prod_") as d:
            pf, of = Path(d) / "prompt.txt", Path(d) / "report.md"
            pf.write_text(t.prompt, encoding="utf-8")
            cmd = self.template.format(prompt_file=shell_quote(str(pf)),
                                       out_file=shell_quote(str(of)),
                                       task_id=shell_quote(t.task_id),
                                       deadline_s=int(deadline_s))
            try:
                p = subprocess.run(cmd, shell=True, cwd=self.cwd, capture_output=True,
                                   text=True, timeout=deadline_s if self.kill else None)
            except subprocess.TimeoutExpired as e:
                raise TimeoutError(f"producer exceeded {deadline_s}s") from e
            if p.returncode != 0:
                raise RuntimeError(f"producer exit {p.returncode}: {p.stderr.strip()[-300:]}")
            if not of.exists() or not of.read_text(encoding="utf-8").strip():
                raise RuntimeError("producer wrote no report")
            return of.read_text(encoding="utf-8")


@dataclass
class RunRecord:
    benchmark: str
    task_id: str
    producer: str
    arm: str
    seed: int
    deadline_s: float
    wall_s: float
    status: str            # ok | timeout | error
    report_sha: str = ""
    words: int = 0
    error: str = ""
    overrun_s: float = 0.0   # wall time past the deadline (only possible without a hard kill)


def report_path(out: Path, benchmark: str, task_id: str, arm: str) -> Path:
    return out / arm / benchmark / f"{task_id}.md"


def run_tasks(tasks: list[Task], producer: Producer, out: Path, arm: str, deadline_s: float,
              seed: int = 0, log=print) -> list[RunRecord]:
    """Resumable: a task whose report file already exists is skipped (and logged as such)."""
    out.mkdir(parents=True, exist_ok=True)
    recs = []
    for t in tasks:
        rp = report_path(out, t.benchmark, t.task_id, arm)
        if rp.exists() and rp.stat().st_size > 0:
            log(f"  {t.task_id}: report exists, skipped")
            continue
        t0 = time.time()
        rec = RunRecord(t.benchmark, t.task_id, producer.label, arm, seed, deadline_s, 0.0, "ok")
        try:
            text = producer.produce(t.producer_view(), deadline_s)
            rp.parent.mkdir(parents=True, exist_ok=True)
            rp.write_text(text, encoding="utf-8")
            rec.report_sha, rec.words = sha(text), len(text.split())
        except TimeoutError as e:
            rec.status, rec.error = "timeout", str(e)
        except Exception as e:      # recorded, run continues with the next task
            rec.status, rec.error = "error", str(e)[:400]
        rec.wall_s = round(time.time() - t0, 2)
        rec.overrun_s = round(max(0.0, rec.wall_s - deadline_s), 2) if rec.status == "ok" else 0.0
        with (out / "manifest.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec.__dict__) + "\n")
        log(f"  {t.task_id}: {rec.status} {rec.wall_s}s {rec.words} words")
        recs.append(rec)
    return recs
