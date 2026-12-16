"""Local bridge to the Firefox extension (experiments/claude-director/firefox-extension).

The director queues searches, the extension opens them in the person's Firefox and posts each result
page back. Rows are written as a bookmarklet-format CSV, so they are imported like a manual export.
Only the extension may talk to the bridge (web pages cannot fake a moz-extension Origin). A CAPTCHA
or block is never solved: that site is paused and its remaining searches are dropped.
"""
from __future__ import annotations

import csv
import json
import time
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PLATFORMS = {"scholar": "Google Scholar", "google": "Google", "books": "Google Books",
             "github": "GitHub", "patents": "Google Patents", "ieee": "IEEE Xplore",
             "acm": "ACM Digital Library", "ssrn": "SSRN", "researchgate": "ResearchGate",
             "youtube": "YouTube", "x": "X"}
BLOCK_PAUSE = 6 * 3600
FIELDS = ["title", "url", "pdf_url", "info", "first_seen", "origins"]


def cooldown_key(site: str) -> str:
    return "browser:" + site


class Bridge:
    def __init__(self, jobs: list[dict], csv_path: Path, cooldowns, *, delay: float = 20,
                 connect_timeout: float = 60, page_timeout: float = 180, log=print,
                 clock=time.monotonic):
        self.queue = [dict(j, id=uuid.uuid4().hex, delay_s=delay) for j in jobs]
        self.csv_path, self.cooldowns, self.log, self.clock = csv_path, cooldowns, log, clock
        self.delay, self.connect_timeout, self.page_timeout = delay, connect_timeout, page_timeout
        self.current: dict | None = None
        self.connected = False
        self.started = self.activity = clock()
        self.ready_at = 0.0                      # pauza si intre cautari, nu doar intre pagini
        self.rows: dict[str, dict] = {}
        self.pages: list[dict] = []
        self.blocked: list[str] = []
        self.filtered: list[str] = []
        self.filtered_limit, self.filtered_run = 1, {}   # filtered pages in a row that stop a site
        self.errors: list[str] = []

    # ------------------------------------------------------------------ protocol
    def handle(self, path: str, body: dict) -> tuple[int, dict | None]:
        self.connected = True
        if path == "/job":
            if self.current or not self.queue or self.clock() < self.ready_at:
                return 204, None
            self.current, self.activity = self.queue.pop(0), self.clock()
            return 200, self.current
        if path == "/result" and self.current and body.get("id") == self.current["id"]:
            self._page(body)
            return 200, {"stop": False}
        return 404, None

    def _page(self, body: dict) -> None:
        job, now = self.current, self.clock()
        site, page = job["site"], int(body.get("page") or 0)
        self.activity = now
        new = 0
        for row in (body.get("rows") or [])[:200]:
            url = str(row.get("url") or "")
            if not url.startswith(("http://", "https://")):
                continue
            origin = {"platform": PLATFORMS[site], "query": job["query"], "page_start": str(page)}
            old = self.rows.get(url)
            if old:
                if origin not in old["origins"]:
                    old["origins"].append(origin)
                continue
            new += 1
            self.rows[url] = {"title": str(row.get("title") or "")[:500], "url": url,
                              "pdf_url": str(row.get("pdf_url") or ""),
                              "info": str(row.get("info") or "")[:1000],
                              "first_seen": datetime.now(timezone.utc).isoformat(),
                              "origins": [origin]}
        entry = {"elapsed_s": round(now - self.started), "site": site, "query": job["query"],
                 "page": page + 1, "rows": len(body.get("rows") or []), "new": new,
                 "blocked": bool(body.get("blocked")), "error": str(body.get("error") or "")[:300],
                 "note": str(body.get("note") or "")[:200], "filtered": bool(body.get("filtered"))}
        self.pages.append(entry)
        self.log(f"{entry['elapsed_s']}s {site} p{entry['page']} | {job['query'][:60]} | "
                 f"{entry['rows']} rezultate, {new} noi"
                 + (" | BLOCAT" if entry["blocked"] else "")
                 + (f" | {entry['error']}" if entry["error"] else "")
                 + (f" | pagina: {entry['note']}" if entry["note"] else ""))
        if entry["error"]:
            self.errors.append(f"{site}: {entry['error']}")
        if entry["blocked"]:
            self.cooldowns.hit(cooldown_key(site), retry_after=BLOCK_PAUSE)
            self.blocked.append(site)
            self.queue = [j for j in self.queue if j["site"] != site]
        run = self.filtered_run[site] = self.filtered_run.get(site, 0) + 1 if entry["filtered"] else 0
        if run >= self.filtered_limit:
            self.filtered.append(site)
            self.queue = [j for j in self.queue if j["site"] != site]
        self._save()
        if body.get("done") or entry["blocked"] or entry["filtered"]:
            self.current, self.ready_at = None, now + self.delay

    def _save(self) -> None:
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.csv_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            w.writeheader()
            for row in self.rows.values():
                w.writerow(dict(row, origins=json.dumps(row["origins"], ensure_ascii=False)))
        with open(self.csv_path.with_suffix(".pages.jsonl"), "w", encoding="utf-8") as f:
            f.writelines(json.dumps(p, ensure_ascii=False) + "\n" for p in self.pages)

    def tick(self) -> bool:
        """False when there is nothing left to wait for."""
        now = self.clock()
        if not self.connected and now - self.started > self.connect_timeout:
            self.errors.append("extensia Firefox nu s-a conectat")
            return False
        if self.current and now - self.activity > self.page_timeout:
            self.errors.append(f"{self.current['site']}: fara raspuns de la extensie")
            self.current, self.ready_at = None, now + self.delay
        return bool(self.current or self.queue)

    # ------------------------------------------------------------------ server
    def server(self, port: int) -> HTTPServer:
        bridge = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                origin = self.headers.get("Origin") or ""
                length = int(self.headers.get("Content-Length") or 0)
                if not origin.startswith("moz-extension://") or not 0 <= length <= 2_000_000:
                    return self.reply(403, None)
                try:
                    body = json.loads(self.rfile.read(length) or b"{}")
                    status, out = bridge.handle(self.path, body)
                except (ValueError, TypeError, AttributeError):
                    status, out = 400, None
                self.reply(status, out)

            def reply(self, status, out):
                data = json.dumps(out).encode() if out is not None else b""
                self.send_response(status)
                self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin") or "null")
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *args):
                pass

        class Server(HTTPServer):
            allow_reuse_address = False      # pe Windows ar lasa doi directori pe acelasi port

        return Server(("127.0.0.1", port), Handler)

    def run(self, port: int) -> None:
        with self.server(port) as server:
            server.timeout = 1
            while self.tick():
                server.handle_request()


def paused_sites(sites: list[str], cooldowns) -> dict[str, float]:
    out = {s: cooldowns.remaining(cooldown_key(s)) for s in sites}
    return {s: w for s, w in out.items() if w}
