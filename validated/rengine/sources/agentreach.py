"""Agent Reach ca sursa: apeleaza CLI-ul (iesire JSON), cate o comanda o data (canalele
care folosesc browserul se blocheaza reciproc). Doar backend-uri publice; nu ocoleste
nimic (Cold Turkey, logari)."""
from __future__ import annotations

import json
import shutil
import subprocess
import threading

from .base import RawResult, SearchOutcome, Source

_LOCK = threading.Lock()   # o singura comanda agent-reach la un moment dat
TYPE_BY_CHANNEL = {"reddit": "forum", "youtube": "video", "github": "code", "v2ex": "forum",
                   "twitter": "social"}


def run_cli(cmd: list[str], timeout: int) -> tuple[dict | None, str]:
    with _LOCK:
        try:
            p = subprocess.run(cmd, capture_output=True, timeout=timeout)
        except FileNotFoundError:
            return None, "agent-reach lipseste"
        except subprocess.TimeoutExpired:
            return None, "timeout"
    out = p.stdout.decode("utf-8", errors="replace").lstrip("﻿").strip()
    try:
        data = json.loads(out) if out else None
    except ValueError:
        return None, f"iesire ne-JSON: {out[:200]}"
    if data is None:
        return None, p.stderr.decode("utf-8", errors="replace")[:300] or f"exit {p.returncode}"
    return data, ""


class AgentReach(Source):
    kind = "social"

    def __init__(self, cfg: dict, channel: str, runner=None):
        s = cfg["sources"]
        self.channel = channel
        self.name = f"agentreach:{channel}"
        self.cmd = s.get("agentreach_command", "agent-reach")
        self.limit = int(s.get("agentreach_limit", 10))
        self.timeout = int(s.get("agentreach_timeout", 120))
        self.runner = runner or run_cli
        self.cooldown_until = 0.0

    def available(self) -> bool:
        return self.runner is not run_cli or shutil.which(self.cmd) is not None

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        import re
        import time
        if time.time() < self.cooldown_until:
            return SearchOutcome(error="cooldown", blocked=[self.name])
        q = re.sub(r"\b(site|filetype):\S+", "", query).strip()
        data, err = self.runner([self.cmd, self.channel, "search", q, "--limit",
                                 str(self.limit)], self.timeout)
        if data is None or not data.get("ok", False):
            msg = err or json.dumps((data or {}).get("error", data), ensure_ascii=False)[:300]
            blocked = []
            if any(s in msg for s in ("429", "403", "blocked", "BUSY", "cooldown")):
                blocked = [self.name]
                if "429" in msg:
                    self.cooldown_until = time.time() + 3600   # YouTube: o ora de pauza
            return SearchOutcome(error=msg or "eroare", blocked=blocked)
        out = SearchOutcome()
        for i, it in enumerate(data.get("items") or [], 1):
            if not it.get("url"):
                continue
            raw = it.get("raw") or {}
            out.results.append(RawResult(
                url=it["url"], title=it.get("title") or "", snippet=(it.get("text") or "")[:1500],
                published=it.get("published_at") or "", author=it.get("author") or "",
                rank=i, engines=[self.name], source_type=TYPE_BY_CHANNEL.get(self.channel, ""),
                payload={"backend": data.get("backend"), "item": it,
                         "completeness": raw.get("completeness")},
                full_text=""))
        return out

    def read(self, url: str, lang: str | None = None) -> tuple[str, dict, str]:
        """Continut prin Agent Reach (ex. subtitrari YouTube, README GitHub)."""
        if self.channel == "youtube":
            cmd = [self.cmd, "youtube", "subtitle", url, "--lang", lang or "en,en-orig"]
        elif self.channel == "github":
            cmd = [self.cmd, "github", "read", url]
        else:
            cmd = [self.cmd, "read", url]
        data, err = self.runner(cmd, self.timeout)
        if data is None or not data.get("ok", False):
            return "", {}, err or json.dumps((data or {}).get("error"), ensure_ascii=False)[:300]
        items = data.get("items") or []
        text = data.get("text") or "\n\n".join((i.get("text") or "") for i in items)
        meta = {k: data.get(k) for k in ("backend", "channel", "action")}
        if items:
            meta["title"] = items[0].get("title")
            meta["published"] = items[0].get("published_at")
            meta["author"] = items[0].get("author")
        return text, meta, ""
