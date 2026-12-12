"""Adaptoare de surse. Toate intorc liste de RawResult si raporteaza blocarile."""
from .base import RawResult, SearchOutcome, Source


def build_sources(cfg: dict, http, store=None, runner=None) -> dict[str, Source]:
    from .academic import ACADEMIC
    from .agentreach import AgentReach
    from .apis import Exa, Tavily
    from .searxng import SearxNG

    enabled = set(cfg["sources"].get("enabled", []))
    out: dict[str, Source] = {}
    if "searxng" in enabled:
        out["searxng"] = SearxNG(cfg, http, store)
        if cfg["sources"].get("searxng_videos", True):
            from .searxng import SearxNGVideos
            out["searxng:videos"] = SearxNGVideos(cfg, http, store)
    if "academic" in enabled:
        for name in cfg["sources"].get("academic", []):
            if name in ACADEMIC:
                out[name] = ACADEMIC[name](cfg, http, store)
    s = cfg["sources"]
    if s.get("searxng_exclude_duplicate_engines") and "searxng" in out:
        # motoarele SearXNG care dubleaza un API academic direct activ (acelasi index)
        twin = {"openalex": "openalex", "arxiv": "arxiv", "semanticscholar": "semantic scholar",
                "crossref": "crossref"}
        out["searxng"].exclude_engines = {e for p, e in twin.items() if p in out} - set(
            s.get("searxng_keep_engines", []))
    if "agentreach" in enabled:
        for ch in cfg["sources"].get("agentreach_channels", []):
            src = AgentReach(cfg, ch, runner=runner)
            if src.available():
                out[f"agentreach:{ch}"] = src
    for cls in (Exa, Tavily):
        src = cls(cfg, http)
        if src.name in enabled or src.available():
            if src.available():
                out[src.name] = src
    return out
