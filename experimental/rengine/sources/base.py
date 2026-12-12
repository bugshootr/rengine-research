from __future__ import annotations

from dataclasses import dataclass, field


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
