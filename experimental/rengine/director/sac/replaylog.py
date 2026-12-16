"""Deterministic replay log: an append-only JSONL with a hash chain.

Every primitive call a program makes is one record (name, args, result or error). Replay
serves the stored results in order and refuses to continue if the program makes a different
call, so a run can be re-executed offline and must produce the same output. The chain makes
silent edits detectable (`verify_chain`)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


def dump(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class ReplayMismatch(Exception):
    pass


class LogWriter:
    def __init__(self, path: Path | None):
        self.path = Path(path) if path else None
        self.records: list[dict] = []
        self.prev = "0" * 64
        if self.path and self.path.exists():           # continue an existing log
            for rec in read_log(self.path):
                self.records.append(rec)
                self.prev = rec["h"]

    def append(self, rec: dict) -> dict:
        body = dict(rec, seq=len(self.records), prev=self.prev)
        body["h"] = sha(dump(body))
        self.records.append(body)
        self.prev = body["h"]
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(dump(body) + "\n")
        return body


def read_log(path: Path) -> list[dict]:
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.append(json.loads(line))
    return out


def verify_chain(records: list[dict]) -> None:
    prev = "0" * 64
    for i, rec in enumerate(records):
        body = {k: v for k, v in rec.items() if k != "h"}
        if rec.get("seq") != i or rec.get("prev") != prev or sha(dump(body)) != rec.get("h"):
            raise ReplayMismatch(f"log chain broken at record {i}")
        prev = rec["h"]


class ReplayCursor:
    """Serves the logged calls of one stored session, program by program."""

    def __init__(self, records: list[dict]):
        verify_chain(records)
        self.programs: list[dict] = []
        cur = None
        for rec in records:
            if rec["type"] == "program_start":
                cur = {"start": rec, "calls": [], "end": None}
                self.programs.append(cur)
            elif rec["type"] == "call" and cur is not None:
                cur["calls"].append(rec)
            elif rec["type"] == "program_end" and cur is not None:
                cur["end"] = rec
        self.index = -1
        self.pos = 0

    def begin(self, code_sha: str) -> dict:
        self.index += 1
        self.pos = 0
        if self.index >= len(self.programs):
            raise ReplayMismatch("log has no further program")
        prog = self.programs[self.index]
        if prog["start"]["code_sha"] != code_sha:
            raise ReplayMismatch(f"program {self.index}: code differs from the logged one")
        return prog

    def next_call(self, name: str, args_sha: str) -> dict:
        calls = self.programs[self.index]["calls"]
        if self.pos >= len(calls):
            raise ReplayMismatch(f"program {self.index}: more calls than logged")
        rec = calls[self.pos]
        if rec["name"] != name or rec["args_sha"] != args_sha:
            raise ReplayMismatch(f"program {self.index} call {self.pos}: expected "
                                 f"{rec['name']} {rec['args_sha'][:8]}, got {name} {args_sha[:8]}")
        self.pos += 1
        return rec
