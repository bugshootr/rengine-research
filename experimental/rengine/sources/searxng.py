from __future__ import annotations

import hashlib
import json

from .. import ratelimit
from ..ratelimit import Cooldowns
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
        self.only_engines = ""      # daca e setat, inlocuieste categoriile
        self.exclude_engines: set[str] = set()   # motoare care dubleaza un API academic direct
        self._engine_names: list[str] | None = None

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

    def _allowed_engines(self) -> str:
        """Motoarele active din categoriile cerute, fara cele care dubleaza un API academic
        direct (din /config, o data pe rulare). Gol = nu se poate decide: se pastreaza categoriile."""
        if self._engine_names is None:
            self._engine_names = []
            data, _ = self.http.get_json(f"{self.base}/config", interval=0, timeout=15)
            cats = {c.strip() for c in self.categories.split(",")}
            drop = {e.lower() for e in self.exclude_engines}
            for e in (data or {}).get("engines", []):
                if e.get("enabled", True) and cats & set(e.get("categories") or []) \
                        and str(e.get("name", "")).lower() not in drop:
                    self._engine_names.append(e["name"])
        return ",".join(self._engine_names)

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        params = {"q": query, "format": "json", "categories": self.categories,
                  "pageno": page, "language": self.lang, "safesearch": 0}
        if not self.only_engines and self.exclude_engines:
            engines = self._allowed_engines()
            if engines:
                del params["categories"]
                params["engines"] = engines
        if self.only_engines:
            del params["categories"]
            params["engines"] = self.only_engines
        key = "searx:" + hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()
        data, cached = None, False
        if self.store is not None:
            data = self.store.cache_get(key, self.ttl)
            cached = data is not None
        if data is None:
            data, f = self.http.get_json(f"{self.base}/search", params=params,
                                         interval=self.delay, timeout=40)
            if data is None:
                msg = f"{f.error or 'eroare'} {f.detail or ''}".strip()
                return SearchOutcome(error=msg, blocked=[], kind=ratelimit.classify(msg),
                                     retry_after=ratelimit.retry_after_seconds(
                                         (f.headers or {}).get("retry-after")))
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


class SearxNGVideos(SearxNG):
    """EXPERIMENTAL: categoria `videos`, al doilea drum de descoperire pe langa Agent Reach.
    Motoarele care raspund cu CAPTCHA sau refuz raman refuzate (sunt doar raportate)."""
    name = "searxng:videos"
    supports_pages = False

    def __init__(self, cfg: dict, http, store=None):
        super().__init__(cfg, http, store)
        self.categories = "videos"
        self.excluded = set(cfg["sources"].get("searxng_video_exclude", []))
        self.engine_list = cfg["sources"].get("searxng_video_engines", [])
        self.cooldowns = Cooldowns(cfg)

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        # cat timp YouTube e in pauza, nici SearXNG nu il intreaba
        self.only_engines = (",".join(e for e in self.engine_list if e != "youtube")
                             if self.cooldowns.remaining("youtube") else "")
        out = super().search(query, page)
        # rezultatele aduse DOAR de un motor exclus nu trec (masurat: fara legatura cu subiectul)
        out.results = [r for r in out.results
                       if not r.engines or set(r.engines) - self.excluded]
        return out
