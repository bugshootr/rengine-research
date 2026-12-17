"""Mid-run Google Scholar requests from the director to the person.

Scholar blocks automation, so a person runs the searches by hand with the bookmarklet and exports a CSV to the
imports folder (Downloads). The director may ask for such searches while it collects, when it finds a gap:

  sdk.scholar_request(["query one", "author:smith intitle:x"], "why these are needed")
  sdk.scholar_status(since=0)   # requests, their state, and the Scholar rows imported so far

A request is written to <work>/scholar-requests/ (request-NNN.md, OPEN.md, log.jsonl) and printed as one
"NEEDS YOU" console line that the Remote Control session relays. The run never waits for the person: exports
that arrive before the corpus is built or before reading starts are imported (see `full.imports`), later ones are
not. Requests close `lead_seconds` before collection ends so an export has time to land, are capped in number
and spacing, and every request, its fulfilment and the number of new results go to log.jsonl.
No model call, no network, no browser automation of Scholar."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

MAX_REQUESTS = 3
MAX_QUERIES = 5
MAX_QUERY_CHARS = 200
MIN_GAP_S = 600.0      # between two requests
STALE_S = 1800.0       # an unanswered request stops blocking the next one after this long
LEAD_S = 900.0         # no request later than this before the end of collection
SCHOLAR = "bookmarklet:google scholar"


def norm_query(q: str) -> str:
    return " ".join(str(q).lower().split())


def clean_query(q) -> str:
    return " ".join(re.sub(r"[\x00-\x1f\x7f]", " ", str(q)).split())[:MAX_QUERY_CHARS]


class ScholarDesk:
    """`folder`: where the person's exports land. `since`: Unix time; older files are ignored (same rule as
    `full.imports`). `collection_end`: Unix time at which collection ends. `known`: optional callable returning
    URLs the run already has, so new-result counts mean new to the run."""

    def __init__(self, work: Path, folder: Path, since: float, collection_end: float, *, known=None,
                 now=time.time, emit=print, max_requests: int = MAX_REQUESTS, lead_seconds: float = LEAD_S,
                 min_gap: float = MIN_GAP_S, stale: float = STALE_S):
        self.dir = Path(work) / "scholar-requests"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.folder, self.since, self.end = Path(folder), since, collection_end
        self.known, self.now, self.emit = known, now, emit
        self.max_requests, self.min_gap, self.stale = max_requests, min_gap, stale
        total = max(0.0, collection_end - now())
        self.lead = min(lead_seconds, total / 4)      # a short run must still be able to ask once
        self.requests: list[dict] = []
        self.rows: list[dict] = []                    # Scholar rows imported so far (title, url, info, query)
        self._files: dict[str, tuple[float, int]] = {}   # file name -> (mtime, size) already read
        self._urls: set[str] = set()                  # normalized URLs of imported Scholar rows
        self._asked: set[str] = set()

    # ------------------------------------------------------------------ log
    def log(self, event: str, **data) -> None:
        rec = {"t": round(self.now()), "event": event, **data}
        with (self.dir / "log.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    @property
    def closes_at(self) -> float:
        return self.end - self.lead

    def _clock(self, t: float) -> str:
        return time.strftime("%H:%M", time.localtime(t))

    # ------------------------------------------------------------------ requests
    def request(self, queries, reason: str = "") -> dict:
        """Called by the director's program. Never blocks. Returns {accepted, ...} or {accepted: False, reason}."""
        self.poll()
        t = self.now()
        qs, seen = [], set()
        for q in (queries if isinstance(queries, (list, tuple)) else [queries]):
            q = clean_query(q)
            if q and norm_query(q) not in seen:
                seen.add(norm_query(q))
                qs.append(q)
        refusal = self._refusal(t, qs)
        if refusal:
            self.log("refused", reason=refusal, queries=qs)
            return {"accepted": False, "reason": refusal, **self._limits(t)}
        qs = [q for q in qs if norm_query(q) not in self._asked][:MAX_QUERIES]
        req = {"id": len(self.requests) + 1, "t": round(t), "reason": clean_query(reason)[:300],
               "queries": qs, "answered": {}, "state": "open", "new_results": 0, "results": 0}
        self.requests.append(req)
        self._asked.update(norm_query(q) for q in qs)
        self._write(req)
        self.log("requested", id=req["id"], queries=qs, reason=req["reason"], closes_at=round(self.end))
        self.emit(self._console(req))
        return {"accepted": True, "id": req["id"], "queries": qs, "answer_by": self._clock(self.end),
                "note": "The person runs these by hand when available. Do not wait: keep collecting. "
                        "Results appear in sdk.scholar_status() once exported.", **self._limits(t)}

    def _refusal(self, t: float, qs: list[str]) -> str:
        if not qs:
            return "no usable query"
        if len(self.requests) >= self.max_requests:
            return f"request cap reached ({self.max_requests} per run)"
        if t > self.closes_at:
            return f"requests closed at {self._clock(self.closes_at)}: an export could not land before collection ends"
        if self.requests:
            last = self.requests[-1]
            age = t - last["t"]
            if age < self.min_gap:
                return f"wait {int(self.min_gap - age)} s: one request per {int(self.min_gap // 60)} minutes"
            if last["state"] in ("open", "partial") and age < self.stale:
                return "the previous request is still open; the person has not answered it yet"
        if all(norm_query(q) in self._asked for q in qs):
            return "these queries were already requested"
        return ""

    def _limits(self, t: float) -> dict:
        left = self.max_requests - len(self.requests)
        return {"requests_left": max(0, left), "requests_close_at": self._clock(self.closes_at),
                "seconds_to_close": max(0, int(self.closes_at - t))}

    # ------------------------------------------------------------------ import and fulfilment
    def poll(self) -> int:
        """Reads exports saved since the run began, records which requested queries they answer and how many
        results are new. Returns the number of new rows."""
        from ..claude_director.live import read_bookmarklet
        from ..util import normalize_url
        added = 0
        if not self.folder.is_dir():
            return 0
        for p in sorted(self.folder.glob("*-results-*.csv")):
            try:
                st = p.stat()
                if not p.is_file() or st.st_mtime < self.since or self._files.get(p.name) == (st.st_mtime, st.st_size):
                    continue
                found = read_bookmarklet(p)
            except (OSError, ValueError):
                continue                      # half-written or not an export: read again at the next poll
            self._files[p.name] = (st.st_mtime, st.st_size)
            known = self.known() if self.known else set()
            file_new = 0
            for (provider, query), rows in found.items():
                if provider != SCHOLAR:
                    continue
                for r in rows:
                    key = normalize_url(r.url) or r.url
                    if key in self._urls:
                        continue
                    self._urls.add(key)
                    fresh = key not in known
                    self.rows.append({"title": r.title, "url": r.url, "info": r.snippet, "query": query,
                                      "new": fresh})
                    file_new += fresh
                    added += 1
                    self._credit(query, fresh)
            self.log("imported", file=p.name, rows=sum(len(v) for k, v in found.items() if k[0] == SCHOLAR),
                     new_to_run=file_new)
        self._settle()
        return added

    def _credit(self, query: str, fresh: bool) -> None:
        q = norm_query(query)
        for req in self.requests:
            hit = next((a for a in req["queries"] if norm_query(a) == q), None)
            if hit is not None:
                req["answered"][hit] = req["answered"].get(hit, 0) + 1
                req["results"] += 1
                req["new_results"] += fresh
                return

    def _settle(self) -> None:
        for req in self.requests:
            n = len(req["answered"])
            state = "fulfilled" if n == len(req["queries"]) else "partial" if n else "open"
            if state != req["state"] and req["state"] != "expired":
                req["state"] = state
                self._write(req)
                self.log("fulfilment", id=req["id"], state=state, answered=len(req["answered"]),
                         of=len(req["queries"]), results=req["results"], new_results=req["new_results"])

    def finalize(self) -> dict:
        """Last poll, after the late imports of the reading phase. Unanswered requests are marked expired."""
        self.poll()
        for req in self.requests:
            if req["state"] in ("open", "partial"):
                req["state"] = "expired" if req["state"] == "open" else "partial"
                self._write(req)
        out = {"requests": [{k: r[k] for k in ("id", "state", "queries", "results", "new_results")}
                            for r in self.requests], "rows": len(self.rows),
               "new_rows": sum(1 for r in self.rows if r["new"])}
        self.log("final", **out)
        (self.dir / "summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), "utf-8")
        self._write_open()
        return out

    # ------------------------------------------------------------------ what the director sees
    def status(self, since: int = 0) -> dict:
        self.poll()
        t = self.now()
        return {"requests": [{k: r[k] for k in ("id", "state", "queries", "results", "new_results", "reason")}
                             for r in self.requests],
                "rows": self.rows[since:since + 100], "total_rows": len(self.rows),
                **self._limits(t)}

    def line(self) -> str:
        """One short string for every director turn."""
        self.poll()
        t = self.now()
        parts = []
        for r in self.requests:
            parts.append(f"request {r['id']} {r['state']} ({len(r['answered'])}/{len(r['queries'])} queries, "
                         f"{r['new_results']} new results)")
        if t <= self.closes_at and len(self.requests) < self.max_requests:
            head = (f"You can ask the person for manual Google Scholar searches with sdk.scholar_request(queries, reason) "
                    f"({self.max_requests - len(self.requests)} left, open until {self._clock(self.closes_at)}); "
                    "they answer when free, so never wait for them.")
        else:
            head = "No more Scholar requests can be made."
        return "Scholar: " + head + (" " + "; ".join(parts) + "." if parts else "")

    # ------------------------------------------------------------------ files and console
    def _console(self, req: dict) -> str:
        qs = " | ".join(f'[{i}] {q}' for i, q in enumerate(req["queries"], 1))
        return (f"NEEDS YOU: Scholar request {req['id']}/{self.max_requests}: run these in Google Scholar with the "
                f"bookmarklet and export the CSV to {self.folder}, by {self._clock(self.end)} at the latest "
                f"(not blocking the run): {qs} | reason: {req['reason']}")

    def _write(self, req: dict) -> None:
        lines = [f"# Scholar request {req['id']} ({req['state']})", "",
                 f"Asked {time.strftime('%H:%M', time.localtime(req['t']))}. Export the CSV to {self.folder} by "
                 f"{self._clock(self.end)} at the latest. The run does not wait for it.", "",
                 f"Reason: {req['reason']}", "", "Queries (paste each into Google Scholar):"]
        lines += [f"{i}. {q}" + (f"  [done, {req['answered'][q]} results]" if q in req["answered"] else "")
                  for i, q in enumerate(req["queries"], 1)]
        (self.dir / f"request-{req['id']:03d}.md").write_text("\n".join(lines) + "\n", "utf-8")
        self._write_open()

    def _write_open(self) -> None:
        open_ = [r for r in self.requests if r["state"] in ("open", "partial")]
        text = "# Open Scholar requests\n\n" + ("\n".join(
            f"- request {r['id']} ({r['state']}): " + "; ".join(q for q in r["queries"] if q not in r["answered"])
            for r in open_) if open_ else "None.") + "\n"
        (self.dir / "OPEN.md").write_text(text, "utf-8")
