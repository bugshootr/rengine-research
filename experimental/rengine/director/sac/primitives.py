"""The primitives a director program can call. The sandbox only ever talks to this interface,
so tests and offline A/B rehearsals use `StaticPrimitives` and a live run uses
`EnginePrimitives`, which wraps REngine's own sources, HTTP client and cooldowns. No new
provider is added: a program can only name providers the engine already has."""
from __future__ import annotations

import ipaddress
import socket
from urllib.parse import urlsplit


class PrimitiveError(Exception):
    """Refusal that the program sees as SDKError(code, message)."""

    def __init__(self, code: str, message: str = ""):
        super().__init__(message or code)
        self.code = code


class Primitives:
    def providers(self) -> list[dict]:                                    # pragma: no cover
        raise NotImplementedError

    def search(self, provider: str, query: str, page: int = 1) -> dict:  # pragma: no cover
        raise NotImplementedError

    def fetch(self, url: str, max_chars: int) -> dict:                    # pragma: no cover
        raise NotImplementedError

    def collect(self, site: str, query: str, pages: int = 1) -> dict:    # pragma: no cover
        raise NotImplementedError

    def collected(self, since: int = 0) -> dict:                          # pragma: no cover
        raise NotImplementedError

    # Manual Scholar requests: `scholar` is a desk (bench.scholar_desk.ScholarDesk or a test double) with
    # `request(queries, reason)` and `status(since)`. Not metered: the desk has its own caps and never blocks.
    scholar = None

    def scholar_request(self, queries, reason: str = "") -> dict:
        if self.scholar is None:
            raise PrimitiveError("no_scholar", "manual Scholar requests are not enabled for this run")
        return self.scholar.request(queries, reason)

    def scholar_status(self, since: int = 0) -> dict:
        if self.scholar is None:
            raise PrimitiveError("no_scholar", "manual Scholar requests are not enabled for this run")
        return self.scholar.status(since)


def search_result(r) -> dict:
    """A RawResult as a plain dict. The heavy `payload` is dropped on purpose."""
    return {"url": r.url, "title": r.title, "snippet": r.snippet, "published": r.published,
            "author": r.author, "rank": r.rank, "source_type": r.source_type,
            "has_full_text": bool(r.full_text)}


def _private_host(host: str, resolver) -> bool:
    if host in ("localhost", "") or host.endswith((".local", ".internal", ".localhost")):
        return True
    try:
        addrs = [ipaddress.ip_address(host)]
    except ValueError:
        try:
            addrs = [ipaddress.ip_address(a) for a in resolver(host)]
        except Exception:                      # unresolved: the fetch itself will fail
            return False
    return any(a.is_private or a.is_loopback or a.is_link_local or a.is_reserved
               or a.is_multicast or a.is_unspecified for a in addrs)


def _resolve(host: str) -> list[str]:
    return [i[4][0] for i in socket.getaddrinfo(host, None)]


class EnginePrimitives(Primitives):
    """Adapter over an engine's parts. `sources`: name -> Source. `http`: rengine.net.Http.
    `cooldowns`: rengine.ratelimit.Cooldowns (optional). `collector`: object with
    `enqueue(site, query, pages) -> dict` and `results(since) -> dict` (see BridgeCollector).
    Fetching goes through Http with robots checks and the per-domain delay; private and
    loopback addresses are refused."""

    def __init__(self, sources: dict, http, cooldowns=None, disabled=(), deferred=(),
                 collector=None, max_items: int = 50, resolver=_resolve, no_fetch=()):
        self.sources, self.http, self.cooldowns = sources, http, cooldowns
        self.disabled, self.deferred = disabled, deferred
        self.collector, self.max_items, self.resolver = collector, max_items, resolver
        self.no_fetch = tuple(no_fetch)

    def _usable(self, name: str) -> bool:
        s = self.sources.get(name)
        return bool(s) and name not in self.disabled and name not in self.deferred \
            and s.available()

    def providers(self) -> list[dict]:
        out = []
        for name, s in self.sources.items():
            wait = self.cooldowns.remaining(name) if self.cooldowns else 0.0
            out.append({"name": name, "kind": s.kind, "usable": self._usable(name),
                        "cooling_seconds": round(wait)})
        return out

    def search(self, provider: str, query: str, page: int = 1) -> dict:
        if provider not in self.sources:
            raise PrimitiveError("unknown_provider", f"no provider '{provider}'")
        if not self._usable(provider):
            raise PrimitiveError("provider_unavailable", provider)
        if not str(query).strip() or len(query) > 500:
            raise PrimitiveError("bad_query", "empty or over 500 characters")
        wait = self.cooldowns.remaining(provider) if self.cooldowns else 0.0
        if wait > 0:
            return {"provider": provider, "query": query, "page": page, "results": [],
                    "error": "cooling_down", "kind": "rate_limited", "retry_after": round(wait)}
        out = self.sources[provider].search(query, max(1, min(int(page), 20)))
        if self.cooldowns:
            if out.kind == "rate_limited":
                self.cooldowns.hit(provider, out.retry_after)
            elif not out.error:
                self.cooldowns.ok(provider)
        return {"provider": provider, "query": query, "page": page,
                "results": [search_result(r) for r in out.results[:self.max_items]],
                "error": out.error, "kind": out.kind, "blocked": list(out.blocked),
                "retry_after": out.retry_after}

    def fetch(self, url: str, max_chars: int) -> dict:
        p = urlsplit(url)
        if p.scheme not in ("http", "https") or not p.hostname:
            raise PrimitiveError("bad_url", "only http(s) URLs")
        if _private_host(p.hostname.lower(), self.resolver):
            raise PrimitiveError("private_address", "private or local addresses are refused")
        from ...util import base_domain, domain_matches
        if domain_matches(base_domain(p.hostname.lower()), self.no_fetch):
            raise PrimitiveError("blocked_domain", "this site is not fetched by project rule")
        from ... import extract
        f = self.http.get(url, check_robots=True)
        base = {"url": url, "final_url": f.final_url or url, "status": f.status,
                "ok": f.ok, "error": f.error, "content_type": f.content_type, "title": "",
                "text": "", "chars": 0, "truncated": False, "blocked_page": False}
        if not f.ok:
            return base
        try:
            if "pdf" in f.content_type or url.lower().split("?")[0].endswith(".pdf"):
                text, meta, err = extract.extract_pdf(f.content)
                if err:
                    base["error"] = err
            else:
                text, meta = extract.extract_html(f.text(), url, False)
        except Exception as e:                  # an extractor bug must not end the program
            base["error"] = f"extract_failed:{type(e).__name__}"
            return base
        base["title"] = (meta or {}).get("title", "") or ""
        base["blocked_page"] = bool(extract.is_block_page(text))
        base["chars"] = len(text)
        base["truncated"] = len(text) > max_chars
        base["text"] = text[:max_chars]
        return base

    def collect(self, site: str, query: str, pages: int = 1) -> dict:
        if not self.collector:
            raise PrimitiveError("no_collector", "no browser collector in this run")
        return self.collector.enqueue(site, str(query)[:300], max(1, min(int(pages), 5)))

    def collected(self, since: int = 0) -> dict:
        if not self.collector:
            raise PrimitiveError("no_collector", "no browser collector in this run")
        return self.collector.results(int(since))


class BridgeCollector:
    """Wraps a live `claude_director.browser.Bridge`: programs add jobs to its queue and read
    the rows it has collected. Pacing, delays, cooldowns and block handling stay inside the
    Bridge (human-like pace, no CAPTCHA handling, a block stops that site)."""

    def __init__(self, bridge, allowed_sites=None, max_jobs: int = 20):
        self.bridge, self.max_jobs = bridge, max_jobs
        from ...claude_director.browser import PLATFORMS
        self.allowed = set(allowed_sites or PLATFORMS)
        self.sent = 0

    def enqueue(self, site: str, query: str, pages: int) -> dict:
        import uuid
        if site not in self.allowed:
            raise PrimitiveError("unknown_site", f"allowed: {sorted(self.allowed)}")
        if self.sent >= self.max_jobs:
            raise PrimitiveError("collector_cap", f"{self.max_jobs} jobs per session")
        if site in self.bridge.blocked or site in self.bridge.filtered:
            return {"queued": False, "reason": "site_blocked"}
        self.sent += 1
        job = {"site": site, "query": query, "pages": pages, "id": uuid.uuid4().hex,
               "delay_s": self.bridge.delay}
        self.bridge.queue.append(job)
        return {"queued": True, "job": job["id"], "queue_length": len(self.bridge.queue)}

    def results(self, since: int) -> dict:
        rows = list(self.bridge.rows.values())
        return {"rows": [{k: r[k] for k in ("title", "url", "pdf_url", "info")}
                         for r in rows[since:since + 200]],
                "total_rows": len(rows), "pages_done": len(self.bridge.pages),
                "pending_jobs": len(self.bridge.queue) + (1 if self.bridge.current else 0),
                "blocked_sites": sorted(set(self.bridge.blocked))}


class StaticPrimitives(Primitives):
    """Deterministic in-memory primitives for tests and offline A/B rehearsal.
    `corpus`: {provider: {query: [result dicts]}}, `pages`: {url: text}. Unknown queries
    return no results. Counts every call in `.calls` so tests can compare with the budget."""

    def __init__(self, corpus: dict | None = None, pages: dict | None = None,
                 collector=None):
        self.corpus, self.pages, self.calls = corpus or {}, pages or {}, []
        self.collector = collector

    def providers(self):
        return [{"name": n, "kind": "web", "usable": True, "cooling_seconds": 0}
                for n in sorted(self.corpus)]

    def search(self, provider, query, page=1):
        self.calls.append(("search", provider, query, page))
        if provider not in self.corpus:
            raise PrimitiveError("unknown_provider", provider)
        res = self.corpus[provider].get(query, [])
        return {"provider": provider, "query": query, "page": page, "results": list(res),
                "error": "", "kind": "", "blocked": [], "retry_after": None}

    def fetch(self, url, max_chars):
        self.calls.append(("fetch", url))
        text = self.pages.get(url)
        if text is None:
            return {"url": url, "final_url": url, "status": 404, "ok": False,
                    "error": "http_404", "content_type": "", "title": "", "text": "",
                    "chars": 0, "truncated": False, "blocked_page": False}
        return {"url": url, "final_url": url, "status": 200, "ok": True, "error": "",
                "content_type": "text/html", "title": url.rsplit("/", 1)[-1],
                "text": text[:max_chars], "chars": len(text),
                "truncated": len(text) > max_chars, "blocked_page": False}

    def collect(self, site, query, pages=1):
        self.calls.append(("collect", site, query))
        if self.collector is None:
            raise PrimitiveError("no_collector", "none")
        return self.collector.enqueue(site, query, pages)

    def collected(self, since=0):
        self.calls.append(("collected", since))
        if self.collector is None:
            raise PrimitiveError("no_collector", "none")
        return self.collector.results(since)


class MemoryCollector:
    """Collector stand-in for tests: records jobs, returns pre-seeded rows."""

    def __init__(self, rows=None, allowed=("scholar", "google")):
        self.jobs, self.rows, self.allowed = [], list(rows or []), set(allowed)

    def enqueue(self, site, query, pages):
        if site not in self.allowed:
            raise PrimitiveError("unknown_site", site)
        self.jobs.append({"site": site, "query": query, "pages": pages})
        return {"queued": True, "job": f"job{len(self.jobs)}", "queue_length": len(self.jobs)}

    def results(self, since):
        return {"rows": self.rows[since:since + 200], "total_rows": len(self.rows),
                "pages_done": 0, "pending_jobs": len(self.jobs), "blocked_sites": []}
