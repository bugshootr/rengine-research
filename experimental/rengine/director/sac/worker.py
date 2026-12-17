"""Child process that runs one director program. Started by sandbox.py as a plain script.

Protocol (JSON lines): the parent writes one start line on stdin; the child writes `call`
lines on the real stdout and reads one reply line per call on stdin; the child ends with a
`done` line. `print` inside the program is captured into a buffer and sent along with each
call, so partial output survives a wall-clock kill. The program never gets files, sockets,
imports or the real stdout: every effect goes through `sdk`, which the parent meters."""
import json
import os
import re as _re
import sys
import traceback
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import policy  # noqa: E402  (same directory, stdlib only)
from urlnorm import norm_url  # noqa: E402

OUT_CAP = 400_000


class SDKError(Exception):
    def __init__(self, code, message):
        super().__init__(f"{code}: {message}")
        self.code = code


_proto = sys.stdout
_buf: list[str] = []
_buf_len = [0]


def _print(*args, sep=" ", end="\n", **_):
    s = sep.join(str(a) for a in args) + end
    room = OUT_CAP - _buf_len[0]
    if room > 0:
        _buf.append(s[:room])
        _buf_len[0] += min(len(s), room)


def _flush_out() -> str:
    s = "".join(_buf)
    _buf.clear()
    return s


def _send(obj) -> None:
    _proto.write(json.dumps(obj, ensure_ascii=False) + "\n")
    _proto.flush()


def _rpc(name, args):
    _send({"op": "call", "name": name, "args": args, "out": _flush_out()})
    line = sys.stdin.readline()
    if not line:
        os._exit(3)
    r = json.loads(line)
    if r.get("ok"):
        return r["result"]
    raise SDKError(r.get("code", "error"), r.get("error", ""))


class _WS:
    def write(self, name, data):
        return _rpc("ws_write", {"name": name, "data": data})

    def append(self, name, line):
        return _rpc("ws_append", {"name": name, "line": line})

    def read(self, name, default=None):
        r = _rpc("ws_read", {"name": name})
        return default if not r["exists"] else r["data"]

    def list(self):
        return _rpc("ws_list", {})


class _SDK:
    def __init__(self):
        self.ws = _WS()

    # ---- metered primitives (one parent call each) ----
    def providers(self):
        return _rpc("providers", {})

    def search(self, provider, query, page=1):
        return _rpc("search", {"provider": str(provider), "query": str(query), "page": int(page)})

    def fetch(self, url, max_chars=None):
        a = {"url": str(url)}
        if max_chars is not None:
            a["max_chars"] = int(max_chars)
        return _rpc("fetch", a)

    def collect(self, site, query, pages=1):
        return _rpc("collect", {"site": str(site), "query": str(query), "pages": int(pages)})

    def collected(self, since=0):
        return _rpc("collected", {"since": int(since)})

    def scholar_request(self, queries, reason=""):
        """Ask the person for manual Google Scholar searches (at most a few per run; never waits). Queries may
        use Scholar operators. Returns {accepted, ...}; a refusal is a normal reply, not an error."""
        if isinstance(queries, str):
            queries = [queries]
        return _rpc("scholar_request", {"queries": [str(q) for q in list(queries)[:20]],
                                        "reason": str(reason)[:300]})

    def scholar_status(self, since=0):
        """Requests and their state, plus the Scholar rows the person has exported so far."""
        return _rpc("scholar_status", {"since": int(since)})

    def budget(self):
        return _rpc("budget", {})

    def keep(self, url, reason="", title=""):
        """Mark a result as worth the engine's attention. Free. Every search result is already
        passed to the engine; keep adds a priority hint and a reason."""
        return _rpc("keep", {"url": str(url), "reason": str(reason)[:300],
                             "title": str(title)[:300]})

    # ---- local helpers (no parent call, no cost) ----
    def search_many(self, pairs, page=1):
        return [self.search(p, q, page) for p, q in pairs]

    def norm_url(self, url):
        return norm_url(url)

    def domain(self, url):
        h = (urlsplit(str(url)).hostname or "").lower()
        return h[4:] if h.startswith("www.") else h

    def dedupe(self, items, key="url"):
        seen, out = set(), []
        for it in items:
            k = it.get(key) if isinstance(it, dict) else it
            k = norm_url(k) if key == "url" else str(k).strip().lower()
            if k and k not in seen:
                seen.add(k)
                out.append(it)
        return out

    def kwic(self, text, terms, width=120, max_hits=5):
        text = str(text or "")
        low, hits, used = text.lower(), [], []
        for t in terms:
            t = str(t).lower()
            start = 0
            while t and len(hits) < max_hits:
                i = low.find(t, start)
                if i < 0:
                    break
                if all(abs(i - u) > width for u in used):
                    used.append(i)
                    hits.append(" ".join(text[max(0, i - width):i + len(t) + width].split()))
                start = i + len(t)
        return hits

    def term_count(self, text, terms):
        low = str(text or "").lower()
        return {str(t): low.count(str(t).lower()) for t in terms}


class _Json:
    def loads(self, s):
        return json.loads(s)

    def dumps(self, o, indent=None):
        return json.dumps(o, ensure_ascii=False, sort_keys=True, indent=indent, default=str)


class _Re:
    I = IGNORECASE = _re.I
    M = MULTILINE = _re.M
    S = DOTALL = _re.S

    def search(self, *a, **k): return _re.search(*a, **k)
    def match(self, *a, **k): return _re.match(*a, **k)
    def fullmatch(self, *a, **k): return _re.fullmatch(*a, **k)
    def findall(self, *a, **k): return _re.findall(*a, **k)
    def finditer(self, *a, **k): return _re.finditer(*a, **k)
    def sub(self, *a, **k): return _re.sub(*a, **k)
    def split(self, *a, **k): return _re.split(*a, **k)
    def compile(self, *a, **k): return _re.compile(*a, **k)
    def escape(self, s): return _re.escape(s)


def _builtins():
    import builtins as b
    names = ("abs all any bool dict enumerate filter float int isinstance issubclass iter len "
             "list map max min next range repr reversed round set slice sorted str sum tuple zip "
             "chr ord divmod pow frozenset bin hex oct format hash True False None Exception "
             "ValueError KeyError IndexError TypeError AttributeError RuntimeError "
             "StopIteration ZeroDivisionError ArithmeticError LookupError").split()
    d = {n: getattr(b, n) for n in names}
    d["print"] = _print
    return d


def _limits(cfg):
    try:
        import resource
    except ImportError:                       # not POSIX: the parent's wall clock still applies
        return
    mb = int(cfg.get("memory_mb", 512)) * 1024 * 1024
    for what, val in ((resource.RLIMIT_AS, mb),
                      (resource.RLIMIT_CPU, int(cfg.get("cpu_seconds", 60))),
                      (resource.RLIMIT_FSIZE, 0), (resource.RLIMIT_CORE, 0)):
        try:
            resource.setrlimit(what, (val, val))
        except (ValueError, OSError):
            pass


def main():
    for stream in (sys.stdin, sys.stdout):
        try:
            stream.reconfigure(encoding="utf-8", newline="\n") if stream is sys.stdout \
                else stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    cfg = json.loads(sys.stdin.readline())
    sys.stdout = open(os.devnull, "w")
    sys.stderr = open(os.devnull, "w")
    _limits(cfg)
    err = ""
    code_name = ""
    try:
        tree = policy.check_program(cfg["code"])
        co = compile(tree, "<program>", "exec")
        from collections import Counter, defaultdict
        ns = {"__builtins__": _builtins(), "sdk": _SDK(), "json": _Json(), "re": _Re(),
              "SDKError": SDKError, "Counter": Counter, "defaultdict": defaultdict}
        exec(co, ns)
    except SystemExit:
        raise
    except BaseException as e:               # noqa: BLE001 - report everything to the parent
        line = 0
        for fr in traceback.extract_tb(e.__traceback__):
            if fr.filename == "<program>":
                line = fr.lineno
        code_name = getattr(e, "code", "")
        err = f"{type(e).__name__}: {str(e)[:500]}" + (f" (line {line})" if line else "")
    _send({"op": "done", "out": _flush_out(), "error": err, "code": code_name})


if __name__ == "__main__":
    main()
