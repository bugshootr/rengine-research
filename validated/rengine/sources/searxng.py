from __future__ import annotations

import hashlib
import json

from .base import RawResult, SearchOutcome, Source


class SearxNG(Source):
    name = "searxng"
    supports_pages = True

    def __init__(self, cfg: dict, http, store=None):
        s = cfg["sources"]
        self.base = s.get("searxng_url", "http://localhost:8888").rstrip("/")
        self.delay = float(s.get("searxng_delay", 4.0))
        self.categories = ",".join(s.get("searxng_categories", ["general"]))
        self.http, self.store = http, store
        self.lang = s.get("searxng_language", "all")
        self.ttl = float(s.get("cache_hours", 72)) * 3600

    def available(self) -> bool:
        f = self.http.get(f"{self.base}/search", params={"q": "test", "format": "json"},
                          interval=0, timeout=15)
        return f.ok

    def check(self) -> str:
        f = self.http.get(f"{self.base}/search", params={"q": "test", "format": "json"},
                          interval=0, timeout=15)
        if f.error and f.status == 0:
            return f"nu ma pot conecta la SearXNG ({self.base}): {f.error}"
        if f.status == 403:
            return "SearXNG raspunde 403 la format=json: activeaza json in searxng/settings.yml"
        return "" if f.ok else f"SearXNG: {f.error}"

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        params = {"q": query, "format": "json", "categories": self.categories,
                  "pageno": page, "language": self.lang, "safesearch": 0}
        key = "searx:" + hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()
        data, cached = None, False
        if self.store is not None:
            data = self.store.cache_get(key, self.ttl)
            cached = data is not None
        if data is None:
            data, f = self.http.get_json(f"{self.base}/search", params=params,
                                         interval=self.delay, timeout=40)
            if data is None:
                return SearchOutcome(error=f.error or "eroare", blocked=[])
            if self.store is not None and data.get("results"):
                self.store.cache_put(key, data)
        out = SearchOutcome(cached=cached, suggestions=list(data.get("suggestions") or []))
        out.blocked = [e[0] if isinstance(e, list) else str(e)
                       for e in data.get("unresponsive_engines") or []]
        for i, r in enumerate(data.get("results") or [], 1):
            if not r.get("url"):
                continue
            out.results.append(RawResult(
                url=r["url"], title=(r.get("title") or "").strip(),
                snippet=(r.get("content") or "").strip(),
                published=r.get("publishedDate") or "", rank=i + (page - 1) * 20,
                engines=list(r.get("engines") or [r.get("engine", "?")]),
                source_type="academic" if r.get("category") == "science" else "",
                payload=r))
        return out
