"""API-uri optionale cu free tier (Exa, Tavily). Active DOAR daca exista cheia in variabila
de mediu din profil. Nu sunt necesare pentru functionare."""
from __future__ import annotations

from .. import credentials
from .base import RawResult, SearchOutcome, Source, failure_outcome


class _KeyAPI(Source):
    env_key = ""
    kind = "api"

    def __init__(self, cfg: dict, http):
        self.http = http
        self.key = credentials.get(cfg["sources"].get(self.env_key, ""))

    def available(self) -> bool:
        return bool(self.key)


class Exa(_KeyAPI):
    name = "exa"
    env_key = "exa_key_env"

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        f = self.http.request("POST", "https://api.exa.ai/search",
                              json_body={"query": query, "numResults": 25,
                                         "contents": {"text": {"maxCharacters": 1500}}},
                              headers={"x-api-key": self.key}, interval=1.0,
                              retry_rate_limited=False)
        if not f.ok:
            return failure_outcome(f)
        import json
        data = json.loads(f.content)
        return SearchOutcome(results=[RawResult(
            url=r["url"], title=r.get("title") or "", snippet=(r.get("text") or "")[:1500],
            published=r.get("publishedDate") or "", author=r.get("author") or "", rank=i,
            engines=["exa"], payload=r) for i, r in enumerate(data.get("results") or [], 1)
            if r.get("url")])


class Tavily(_KeyAPI):
    name = "tavily"
    env_key = "tavily_key_env"

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        f = self.http.request("POST", "https://api.tavily.com/search",
                              json_body={"query": query, "max_results": 20},
                              headers={"Authorization": f"Bearer {self.key}"}, interval=1.0,
                              retry_rate_limited=False)
        if not f.ok:
            return failure_outcome(f)
        import json
        data = json.loads(f.content)
        return SearchOutcome(results=[RawResult(
            url=r["url"], title=r.get("title") or "", snippet=(r.get("content") or "")[:1500],
            published=r.get("published_date") or "", rank=i, engines=["tavily"], payload=r)
            for i, r in enumerate(data.get("results") or [], 1) if r.get("url")])
