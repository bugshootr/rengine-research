from __future__ import annotations

from dataclasses import dataclass, field

from .. import ratelimit


@dataclass
class RawResult:
    url: str
    title: str = ""
    snippet: str = ""
    published: str = ""
    author: str = ""
    rank: int = 0
    engines: list[str] = field(default_factory=list)
    source_type: str = ""          # sugestie de la adaptor (academic, forum, video, code...)
    payload: dict = field(default_factory=dict)   # raspunsul original al sursei
    full_text: str = ""            # cand sursa da deja continut complet (import, Agent Reach)
    refs: list[str] = field(default_factory=list)  # referinte (snowballing): URL-uri/DOI


@dataclass
class SearchOutcome:
    results: list[RawResult] = field(default_factory=list)
    error: str = ""                # eroare globala a cererii
    blocked: list[str] = field(default_factory=list)   # motoare/canale care au refuzat
    cached: bool = False
    suggestions: list[str] = field(default_factory=list)
    kind: str = ""                 # "" | rate_limited | temporary | permanent
    retry_after: float | None = None


class Source:
    name = "base"
    kind = "web"                   # web | academic | social | api
    supports_pages = False

    def available(self) -> bool:
        return True

    def search(self, query: str, page: int = 1) -> SearchOutcome:  # pragma: no cover
        raise NotImplementedError

    def references(self, raw: dict) -> list[str]:
        """Pentru snowballing: referintele unui rezultat (daca sursa le stie)."""
        return []


def failure_outcome(f, blocked_codes=("http_429", "http_403", "blocked_network"),
                    now: float | None = None) -> SearchOutcome:
    """SearchOutcome pentru o cerere HTTP esuata. Un 429 (sau 503 cu Retry-After) devine
    `rate_limited` cu asteptarea ceruta de serviciu, ca motorul sa porneasca pauza comuna a
    furnizorului in loc sa-l numere ca pe o eroare oarecare (5 erori la rand il opresc)."""
    headers = f.headers or {}
    wait = ratelimit.wait_from_headers(headers, now)
    if f.status == 429 or (f.status == 503 and wait is not None):
        return SearchOutcome(error=f.error or f"http_{f.status}", kind=ratelimit.RATE_LIMITED,
                             retry_after=wait)
    return SearchOutcome(error=f.error, blocked=[f.error] if f.error in blocked_codes else [])
