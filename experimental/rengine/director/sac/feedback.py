"""Feed what director programs found back into the engine's corpus.

Rule (project: never trade discovery for top-K): every result a program's searches returned is
ingested, not only the URLs it marked with `sdk.keep`. Keep marks are recorded as a run event
(reason and title) so the writer side and the A/B analysis can see what the director cared about,
but they do not remove anything. The engine's own keep-all, screening and review path then
treats these sources like any other (origin "sac", provider "sac:<provider>"). Pages the
program fetched are not injected as full text: the engine fetches through its own path."""
from __future__ import annotations

from ...sources.base import RawResult


def _raw(entry: dict) -> RawResult:
    return RawResult(url=entry["url"], title=entry.get("title", ""),
                     snippet=entry.get("snippet", ""), published=entry.get("published", ""),
                     author=entry.get("author", ""), rank=int(entry.get("rank", 0) or 0),
                     source_type=entry.get("source_type", ""),
                     payload={"sac": True, "query": entry.get("query", "")})


def feed_engine(engine, run_id: int, box, iteration: int, include: str = "all") -> dict:
    """`box`: the Sandbox. `include`: "all" (default, keep-all) or "kept" (ablation only)."""
    if include not in ("all", "kept"):
        raise ValueError("include must be 'all' or 'kept'")
    from .urlnorm import norm_url
    by_provider: dict[str, list] = {}
    for key, entry in box.seen.items():
        if include == "kept" and key not in box.kept:
            continue
        by_provider.setdefault(entry["provider"], []).append(_raw(entry))
    # kept URLs that were never in a search result (e.g. from a collector row or a fetch)
    extra = [RawResult(url=k["url"], title=k.get("title", ""), source_type="",
                       payload={"sac": True, "kept_only": True})
             for key, k in box.kept.items() if key not in box.seen]
    if extra:
        by_provider.setdefault("kept", []).extend(extra)
    fed = new = 0
    for prov, results in sorted(by_provider.items()):
        fed += len(results)
        new += engine.ingest(run_id, None, f"sac:{prov}", results, iteration, origin="sac")
    summary = {"fed": fed, "new_sources": new, "kept": len(box.kept), "include": include,
               "seen": len(box.seen)}
    engine.store.event(run_id, "sac_feedback", {**summary, "kept_detail": [
        {"url": v["url"], "reason": v["reason"], "title": v["title"]}
        for v in list(box.kept.values())[:200]]})
    engine.store.commit()
    return summary
