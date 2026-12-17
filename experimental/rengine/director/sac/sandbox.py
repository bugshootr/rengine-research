"""Runs one director program in a child process and serves its calls.

Parent responsibilities: static policy check, spawn with a scrubbed environment and a fixed
hash seed, wall-clock deadline with process-group kill, call caps and budget, per-session
workspace, result cache, replay log and replay mode. Programs get no imports, files or
sockets; every effect is a metered call here."""
from __future__ import annotations

import json
import os
import re
import queue
import signal
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

from . import replaylog as RL
from .budget import Budget, BudgetExceeded, Limits, est_tokens
from .policy import PolicyError, check_program
from .primitives import PrimitiveError, Primitives
from .urlnorm import norm_url

WORKER = Path(__file__).with_name("worker.py")
NAME_RE = re.compile(r"[A-Za-z0-9_.-]{1,80}")
METERED = ("search", "fetch", "collect", "collected")
CACHEABLE = ("search", "fetch")
MAX_LINE = 6_000_000


class Workspace:
    """Flat directory of small files the program keeps state in. Survives between programs of
    one session. Names are validated, sizes and counts are capped, writes are atomic."""

    def __init__(self, root: Path, limits: Limits):
        self.root, self.lim = Path(root), limits
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, name: str) -> Path:
        if not isinstance(name, str) or not NAME_RE.fullmatch(name) or name.startswith("."):
            raise PrimitiveError("bad_name", "use 1-80 chars of A-Z a-z 0-9 _ . -")
        return self.root / name

    def _total(self) -> int:
        return sum(p.stat().st_size for p in self.root.iterdir() if p.is_file())

    def _check(self, path: Path, add: int, existing: int) -> None:
        if add > self.lim.max_file_bytes:
            raise PrimitiveError("file_too_large", f"limit {self.lim.max_file_bytes} bytes")
        files = [p for p in self.root.iterdir() if p.is_file()]
        if not path.exists() and len(files) >= self.lim.max_files:
            raise PrimitiveError("too_many_files", f"limit {self.lim.max_files}")
        if self._total() - existing + add > self.lim.max_workspace_bytes:
            raise PrimitiveError("workspace_full", f"limit {self.lim.max_workspace_bytes} bytes")

    def write(self, name: str, data) -> dict:
        path = self._path(name)
        raw = (data if isinstance(data, str) else RL.dump(data)).encode("utf-8")
        old = path.stat().st_size if path.exists() else 0
        self._check(path, len(raw), old)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(raw)
        os.replace(tmp, path)
        return {"name": name, "bytes": len(raw), "kind": "text" if isinstance(data, str) else "json"}

    def append(self, name: str, line) -> dict:
        path = self._path(name)
        raw = ((line if isinstance(line, str) else RL.dump(line)) + "\n").encode("utf-8")
        old = path.stat().st_size if path.exists() else 0
        self._check(path, old + len(raw), old)
        with open(path, "ab") as f:
            f.write(raw)
        return {"name": name, "bytes": old + len(raw)}

    def read(self, name: str) -> dict:
        path = self._path(name)
        if not path.is_file():
            return {"exists": False, "data": None}
        text = path.read_text(encoding="utf-8")
        try:
            return {"exists": True, "data": json.loads(text)}
        except ValueError:
            return {"exists": True, "data": text}

    def list(self) -> list[dict]:
        return [{"name": p.name, "bytes": p.stat().st_size}
                for p in sorted(self.root.iterdir()) if p.is_file() and not p.name.endswith(".tmp")]


@dataclass
class ProgramResult:
    n: int
    status: str                 # ok | error | budget | timeout | policy | replay_mismatch
    stdout: str = ""            # what the director sees (truncated)
    stdout_full_chars: int = 0
    error: str = ""
    code_sha: str = ""
    calls: dict = field(default_factory=dict)
    cached: int = 0
    seconds: float = 0.0
    rpc_result_chars: int = 0   # all call results: what one-call-per-search would put in context
    budget: dict = field(default_factory=dict)
    remaining: dict = field(default_factory=dict)
    out_sha: str = ""

    @property
    def returned_tokens(self) -> int:
        return est_tokens(self.stdout)

    @property
    def tool_call_equivalent_tokens(self) -> int:
        """Estimated tokens an ordinary tool-calling director would have read for the same
        calls. A proxy for A/B reporting, not a measurement of a real run."""
        return est_tokens("x" * self.rpc_result_chars)

    def record(self) -> dict:
        return {"n": self.n, "status": self.status, "error": self.error, "calls": self.calls,
                "cached": self.cached, "seconds": round(self.seconds, 3),
                "returned_tokens": self.returned_tokens,
                "tool_call_equivalent_tokens": self.tool_call_equivalent_tokens,
                "stdout_full_chars": self.stdout_full_chars, "code_sha": self.code_sha,
                "out_sha": self.out_sha}

    def render(self) -> str:
        """Text for the director. Output is fenced as untrusted web-derived data."""
        from ..untrusted import wrap
        n_calls = sum(self.calls.values())
        parts = ", ".join(f"{k} {v}" for k, v in sorted(self.calls.items())) or "none"
        head = (f"[program {self.n} | {self.status} | calls {n_calls} ({parts}) | cached "
                f"{self.cached} | {self.seconds:.1f}s]")
        body = wrap(self.stdout, f"program-{self.n}-output") if self.stdout else "(no output)"
        err = f"\nerror: {self.error}" if self.error else ""
        rem = self.remaining
        tail = (f"[remaining: calls {rem.get('calls')}, programs {rem.get('programs')}, "
                f"seconds {rem.get('seconds')}]") if rem else ""
        return f"{head}\n{body}{err}\n{tail}".rstrip()


class _Lines:
    """Line reader over the child's stdout. A thread feeds a queue so it works on Windows,
    where select() does not accept pipes."""

    def __init__(self, stream):
        self.q: queue.Queue = queue.Queue()
        threading.Thread(target=self._pump, args=(stream,), daemon=True).start()

    def _pump(self, stream):
        try:
            while True:
                line = stream.readline(MAX_LINE + 1)
                if not line:
                    break
                if len(line) > MAX_LINE and not line.endswith(b"\n"):
                    self.q.put(b"\x00TOOBIG")
                    break
                self.q.put(line.rstrip(b"\r\n"))
        except (OSError, ValueError):
            pass
        self.q.put(b"")

    def read(self, timeout: float):
        """One line, None on timeout, b'' at EOF."""
        try:
            return self.q.get(timeout=max(0.0, timeout))
        except queue.Empty:
            return None


def popen_kwargs(os_name: str) -> dict:
    """Process-group handling per platform: a new session on POSIX, a new process group on
    Windows (the Job Object below does the actual containment there)."""
    if os_name == "nt":
        return {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
                | getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)}
    return {"start_new_session": True}


def worker_python(os_name: str) -> str:
    """On Windows a venv's python.exe only launches the base interpreter as a second process,
    which the one-process Job Object refuses. The worker is stdlib-only, so start the base."""
    base = getattr(sys, "_base_executable", None) if os_name == "nt" else None
    return base or sys.executable


def child_env(os_name: str) -> dict:
    env = {"PYTHONHASHSEED": "0", "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    if os_name == "nt":
        for k in ("SystemRoot", "SYSTEMROOT", "TEMP", "TMP"):
            if os.environ.get(k):
                env[k] = os.environ[k]
        env["PATH"] = os.environ.get("SystemRoot", r"C:\Windows") + r"\System32"
    else:
        env.update({"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"})
    return env


# Windows Job Object limits (kernel32 JOBOBJECT_EXTENDED_LIMIT_INFORMATION flags)
JOB_LIMIT_PROCESS_TIME = 0x2
JOB_LIMIT_ACTIVE_PROCESS = 0x8
JOB_LIMIT_PROCESS_MEMORY = 0x100
JOB_LIMIT_KILL_ON_CLOSE = 0x2000


def job_limits(memory_mb: int, cpu_seconds: int) -> dict:
    """Pure description of the Job Object settings (testable on any OS). One process only,
    so the program cannot spawn children; killed when the job handle closes."""
    return {"flags": JOB_LIMIT_PROCESS_TIME | JOB_LIMIT_ACTIVE_PROCESS | JOB_LIMIT_PROCESS_MEMORY
            | JOB_LIMIT_KILL_ON_CLOSE, "active_processes": 1,
            "process_memory_bytes": int(memory_mb) * 1024 * 1024,
            "process_user_time_100ns": int(cpu_seconds) * 10_000_000}


def _attach_job(proc, memory_mb: int, cpu_seconds: int):          # pragma: no cover (Windows)
    """Put the child in a Job Object with the limits above. Returns the handle or None.
    Not exercised by the Linux test run. A short window exists between process start and
    assignment; the worker only starts Python in it."""
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    lim = job_limits(memory_mb, cpu_seconds)

    class IO(ctypes.Structure):
        _fields_ = [(n, ctypes.c_ulonglong) for n in (
            "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
            "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]

    class BASIC(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong),
                    ("PerJobUserTimeLimit", ctypes.c_longlong), ("LimitFlags", wintypes.DWORD),
                    ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t),
                    ("ActiveProcessLimit", wintypes.DWORD), ("Affinity", ctypes.c_size_t),
                    ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]

    class EXT(ctypes.Structure):
        _fields_ = [("Basic", BASIC), ("Io", IO), ("ProcessMemoryLimit", ctypes.c_size_t),
                    ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                    ("PeakJobMemoryUsed", ctypes.c_size_t)]

    k32.CreateJobObjectW.restype = wintypes.HANDLE
    k32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    k32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p,
                                            wintypes.DWORD]
    k32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    h = k32.CreateJobObjectW(None, None)
    if not h:
        return None
    info = EXT()
    info.Basic.LimitFlags = lim["flags"]
    info.Basic.ActiveProcessLimit = lim["active_processes"]
    info.Basic.PerProcessUserTimeLimit = lim["process_user_time_100ns"]
    info.ProcessMemoryLimit = lim["process_memory_bytes"]
    ok = k32.SetInformationJobObject(h, 9, ctypes.byref(info), ctypes.sizeof(info)) and \
        k32.AssignProcessToJobObject(h, wintypes.HANDLE(int(proc._handle)))
    if not ok:
        k32.CloseHandle(h)
        return None
    return h


def _close_job(h) -> None:                                       # pragma: no cover (Windows)
    if h:
        import ctypes
        ctypes.WinDLL("kernel32").CloseHandle(h)


class Sandbox:
    def __init__(self, primitives: Primitives | None, limits: Limits | None = None,
                 workspace: Path | None = None, log_path: Path | None = None,
                 replay_records: list[dict] | None = None, python: str | None = None):
        self.prim = primitives
        self.budget = Budget(limits or Limits())
        self.limits = self.budget.limits
        self.ws = Workspace(workspace or Path(tempfile.mkdtemp(prefix="sac-ws-")), self.limits)
        self.log = RL.LogWriter(log_path)
        self.cursor = RL.ReplayCursor(replay_records) if replay_records is not None else None
        self.python = python or worker_python(os.name)
        self.cache: dict[tuple, dict] = {}
        self.results: list[ProgramResult] = []
        self.direct_result_chars = 0
        self.seen: dict[str, dict] = {}     # every search result returned, first sighting
        self.kept: dict[str, dict] = {}     # urls the program marked with sdk.keep

    # ------------------------------------------------------------------ one program
    def run(self, src: str) -> ProgramResult:
        n = len(self.results) + 1
        code_sha = RL.sha(src)
        res = ProgramResult(n=n, status="ok", code_sha=code_sha)
        try:
            check_program(src)
        except PolicyError as e:
            res.status, res.error = "policy", str(e)
            return self._finish(res, src, logged=False)
        try:
            self.budget.start_program()
        except BudgetExceeded as e:
            res.status, res.error = "budget", str(e)
            return self._finish(res, src, logged=False)
        replaying = self.cursor is not None
        if replaying:
            try:
                self.cursor.begin(code_sha)
            except RL.ReplayMismatch as e:
                res.status, res.error = "replay_mismatch", str(e)
                return self._finish(res, src, logged=False)
        else:
            self.log.append({"type": "program_start", "n": n, "code_sha": code_sha, "code": src})
        t0 = time.monotonic()
        before = dict(self.budget.calls)
        cached0 = self.budget.cached
        out, err, code, status = self._execute(src, res, t0, replaying)
        res.seconds = time.monotonic() - t0
        self.budget.wall += res.seconds
        res.calls = {k: v - before.get(k, 0) for k, v in self.budget.calls.items()
                     if v - before.get(k, 0)}
        res.cached = self.budget.cached - cached0
        res.stdout_full_chars = len(out)
        res.stdout = self._truncate(out)
        res.out_sha = RL.sha(out)
        res.status = status if status != "error" or code != "budget" else "budget"
        res.error = err
        if not replaying:
            self.log.append({"type": "program_end", "n": n, "status": res.status,
                             "out_sha": res.out_sha, "error": err})
        else:
            end = self.cursor.programs[self.cursor.index]["end"]
            if end and (end["out_sha"] != res.out_sha or end["status"] != res.status):
                res.status, res.error = "replay_mismatch", \
                    "program output or status differs from the logged one"
        return self._finish(res, src, logged=True)

    def direct_call(self, name: str, args: dict) -> dict:
        """One primitive call without a program: the ordinary tool-calling control arm. Same
        caps, cache, workspace rules and log as program calls, so arms differ only in the
        interface. Returns {"ok", "result"} or {"ok": False, "code", "error"}."""
        if self.cursor is not None:
            raise RuntimeError("direct_call is not available in replay mode")
        if name not in METERED + ("providers", "budget", "ws_write", "ws_append", "ws_read",
                                  "ws_list", "keep"):
            return {"ok": False, "code": "unknown_call", "error": name}
        scratch = ProgramResult(n=0, status="ok")
        reply = self._dispatch(name, args, scratch, False)
        self.direct_result_chars += scratch.rpc_result_chars
        return reply

    def _finish(self, res: ProgramResult, src: str, logged: bool) -> ProgramResult:
        res.budget = self.budget.snapshot()
        res.remaining = self.budget.remaining()
        self.results.append(res)
        return res

    def _truncate(self, out: str) -> str:
        cap = self.limits.max_stdout_chars
        if len(out) <= cap:
            return out
        return out[:cap] + f"\n[truncated: {len(out) - cap} more characters not shown; " \
                           f"print less or write to the workspace]"

    # ------------------------------------------------------------------ child I/O
    def _execute(self, src, res, t0, replaying):
        proc = subprocess.Popen([self.python, "-s", str(WORKER)], stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                env=child_env(os.name), cwd=str(self.ws.root),
                                **popen_kwargs(os.name))
        job = _attach_job(proc, self.limits.memory_mb, self.limits.cpu_seconds) \
            if os.name == "nt" else None
        lines = _Lines(proc.stdout)
        deadline = t0 + self.budget.program_seconds()
        out_parts: list[str] = []
        err, code, status = "", "", "ok"

        def send(obj):
            proc.stdin.write((json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8"))
            proc.stdin.flush()

        try:
            send({"code": src, "memory_mb": self.limits.memory_mb,
                  "cpu_seconds": self.limits.cpu_seconds})
            while True:
                line = lines.read(max(0.0, deadline - time.monotonic()))
                if line is None:
                    status, err = "timeout", f"wall clock {self.budget.program_seconds():.0f}s"
                    break
                if line == b"\x00TOOBIG":
                    status, err = "error", "child message too large"
                    break
                if not line:
                    status, err = "error", "child exited without a result"
                    break
                msg = json.loads(line)
                out_parts.append(msg.get("out", ""))
                if msg["op"] == "done":
                    err, code = msg.get("error", ""), msg.get("code", "")
                    status = "error" if err else "ok"
                    break
                send(self._dispatch(msg["name"], msg["args"], res, replaying))
        except (BrokenPipeError, ValueError, OSError) as e:
            status, err = "error", f"sandbox I/O: {type(e).__name__}"
        finally:
            if os.name == "nt":
                proc.kill()
                _close_job(job)
            else:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):
                    pass
            try:
                proc.stdin.close()
            except OSError:
                pass
            proc.wait()
        return "".join(out_parts), err, code, status

    # ------------------------------------------------------------------ call service
    def _dispatch(self, name: str, args: dict, res: ProgramResult, replaying: bool) -> dict:
        args_sha = RL.sha(RL.dump(args))
        if replaying:
            return self._replay_call(name, args_sha, res, args)
        try:
            self.budget.count_rpc()
            cached = False
            key = (name, args_sha)
            if name in CACHEABLE and key in self.cache:
                result, cached = self.cache[key], True
                self.budget.cached += 1
            else:
                if name in METERED:
                    self.budget.charge(name)
                result = self._call(name, args)
                if name in CACHEABLE:
                    self.cache[key] = result
            self._observe(name, args, result)
            reply = {"ok": True, "result": result}
            self.log.append({"type": "call", "name": name, "args": args, "args_sha": args_sha,
                             "result": result, "error": None, "cached": cached})
        except BudgetExceeded as e:
            reply = {"ok": False, "code": "budget", "error": str(e)}
            self.log.append({"type": "call", "name": name, "args": args, "args_sha": args_sha,
                             "result": None, "error": {"code": "budget", "message": str(e)},
                             "cached": False})
        except PrimitiveError as e:
            reply = {"ok": False, "code": e.code, "error": str(e)}
            self.log.append({"type": "call", "name": name, "args": args, "args_sha": args_sha,
                             "result": None, "error": {"code": e.code, "message": str(e)},
                             "cached": False})
        except Exception as e:      # a provider bug must not kill the session
            reply = {"ok": False, "code": "internal", "error": f"{type(e).__name__}: {e}"[:300]}
            self.log.append({"type": "call", "name": name, "args": args, "args_sha": args_sha,
                             "result": None, "error": {"code": "internal",
                                                       "message": reply["error"]},
                             "cached": False})
        if reply["ok"]:
            res.rpc_result_chars += len(RL.dump(reply["result"])) if name in METERED else 0
        return reply

    def _replay_call(self, name, args_sha, res, args_obj=None) -> dict:
        try:
            rec = self.cursor.next_call(name, args_sha)
        except RL.ReplayMismatch as e:
            return {"ok": False, "code": "replay_mismatch", "error": str(e)}
        if rec["cached"]:
            self.budget.cached += 1
        elif name in METERED and not rec["error"]:
            self.budget.calls[name] = self.budget.calls.get(name, 0) + 1
        if rec["error"]:
            return {"ok": False, "code": rec["error"]["code"], "error": rec["error"]["message"]}
        self._observe(name, args_obj, rec["result"])
        if name in METERED:
            res.rpc_result_chars += len(RL.dump(rec["result"]))
        return {"ok": True, "result": rec["result"]}

    def _observe(self, name: str, args: dict, result) -> None:
        if name == "search":
            for r in result.get("results", []):
                self.seen.setdefault(norm_url(r["url"]), dict(r, provider=args["provider"],
                                                              query=args["query"]))
        elif name == "keep":
            self.kept.setdefault(norm_url(args["url"]), {"url": args["url"],
                                 "reason": args.get("reason", ""), "title": args.get("title", "")})

    def _call(self, name: str, args: dict):
        lim = self.limits
        if name == "providers":
            return self.prim.providers()
        if name == "search":
            page = max(1, min(int(args.get("page", 1)), 20))
            r = self.prim.search(args["provider"], args["query"], page)
            r["results"] = r.get("results", [])[:lim.max_result_items]
            return r
        if name == "fetch":
            cap = min(int(args.get("max_chars") or lim.max_fetch_chars), lim.max_fetch_chars)
            return self.prim.fetch(args["url"], max(100, cap))
        if name == "collect":
            return self.prim.collect(args["site"], args["query"], int(args.get("pages", 1)))
        if name == "collected":
            return self.prim.collected(int(args.get("since", 0)))
        if name == "scholar_request":
            return self.prim.scholar_request(args.get("queries") or [], str(args.get("reason", "")))
        if name == "scholar_status":
            return self.prim.scholar_status(int(args.get("since", 0)))
        if name == "budget":
            return self.budget.remaining()
        if name == "keep":
            u = str(args.get("url", ""))
            if not u.startswith(("http://", "https://")):
                raise PrimitiveError("bad_url", "only http(s) URLs")
            if len(self.kept) >= lim.max_keep and norm_url(u) not in self.kept:
                raise PrimitiveError("keep_cap", f"limit {lim.max_keep}")
            return {"kept": True, "total": len(self.kept) + (norm_url(u) not in self.kept)}
        if name == "ws_write":
            return self.ws.write(args["name"], args["data"])
        if name == "ws_append":
            return self.ws.append(args["name"], args["line"])
        if name == "ws_read":
            return self.ws.read(args["name"])
        if name == "ws_list":
            return self.ws.list()
        raise PrimitiveError("unknown_call", name)


def replay(records: list[dict], programs: list[str], limits: Limits | None = None) -> list[ProgramResult]:
    """Re-run `programs` against a stored log with no primitives. Raises nothing: each result
    has status ok or replay_mismatch."""
    sb = Sandbox(None, limits=limits, replay_records=records)
    return [sb.run(p) for p in programs]
