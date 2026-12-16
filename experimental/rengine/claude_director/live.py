"""Real acquisition for the executor.

Network and extraction happen outside the executor's transaction; the finished documents are then
committed by one `search_batch` command. Each run has its own search/document cache, so a fresh_only
run cannot see what another run fetched. Provider cooldowns stay shared (ratelimit.Cooldowns).
"""
from __future__ import annotations

import csv
import io
import json
import os
import uuid
from pathlib import Path

from .. import ratelimit
from ..classify import classify
from ..util import canonical_arxiv, clean_url, host_of, normalize_url, sha256_text
from .executor import Engine

ACADEMIC_PROVIDERS = ("openalex", "arxiv", "semanticscholar", "crossref")
TIER_RANK = {"snippet": 0, "abstract": 1, "full": 2}


def home() -> Path:
    return Path(os.environ.get("RENGINE_DIRECTOR_HOME") or r"C:\research-pipeline\director-runs")


def origin_of(provider: str) -> str:
    if provider in ACADEMIC_PROVIDERS:
        return "academic"
    return {"searxng": "web", "searxng:videos": "video", "agentreach:youtube": "video",
            "agentreach:github": "code", "agentreach:reddit": "community",
            "bookmarklet:google": "web", "bookmarklet:google scholar": "academic",
            "bookmarklet:github": "code", "reddrix": "community",
            "bookmarklet:google books": "academic", "bookmarklet:google patents": "academic",
            "bookmarklet:ieee xplore": "academic", "bookmarklet:acm digital library": "academic",
            "bookmarklet:ssrn": "academic", "bookmarklet:researchgate": "academic",
            "bookmarklet:youtube": "video", "bookmarklet:x": "community"}.get(provider, "web")


def source_id(url: str) -> str | None:
    norm = normalize_url(url)
    return sha256_text(canonical_arxiv(norm))[:32] if norm else None


def run_target_origins(engine: Engine, run_id: str) -> set[str]:
    return set(json.loads(engine.run(run_id)["targets"]))


def execute(engine: Engine, run_id: str, op: str, payload: dict):
    """One command at the current revision. The CLI is a single local writer."""
    revision = 0 if op == "create_run" else engine.run(run_id)["revision"]
    return engine.execute(dict(schema=1, command_id=uuid.uuid4().hex, run_id=run_id,
                               revision=revision, op=op, payload=payload))["result"]


def commit_docs(engine: Engine, run_id: str, provider: str, query: str, docs: list[dict]) -> dict:
    """Commit already acquired documents through the executor."""
    if not docs:
        return {"new": 0, "returned": 0}
    query = query[:4000] or "(fara query)"
    engine.fixtures[provider + "|" + query] = docs
    try:
        return execute(engine, run_id, "search_batch", {"provider": provider, "query": query})
    finally:
        engine.fixtures.pop(provider + "|" + query, None)


def access(found, source_type: str, snippet: str) -> tuple[str, str]:
    """(text, tier) from the extracted document row and the provider's own snippet. A very short
    page (error, consent or "access denied" text) is not evidence: it falls back to the snippet."""
    text = (snippet or "").strip()
    if (found and found["method"] != "snippet" and found["text"]
            and found["reason"] != "text_scurt"):
        complete = found["status"] == "complete" and not found["method"].startswith("pubmed")
        return found["text"], "full" if complete else "abstract"
    if source_type == "academic" and len(text.split()) >= 50:
        return text, "abstract"        # rezumatul dat de API, nu textul integral
    return text, "snippet"


class Collector:
    def __init__(self, run_id: str, profile: str = "default", *, overrides: dict | None = None,
                 sources: dict | None = None, http=None, max_results: int = 25):
        from .. import config
        from ..extract import Extractor
        from ..net import Http
        from ..ratelimit import Cooldowns
        from ..sources import build_sources
        from ..store import Store

        cfg = config.load_profile(profile)
        cfg = config.deep_merge(cfg, {"sources": {
            "enabled": ["searxng", "academic", "agentreach"],
            "agentreach_channels": ["youtube", "github", "reddit"],   # Reddit: cautarea publica Agent Reach si Reddrix
            "academic": list(ACADEMIC_PROVIDERS),
            "academic_per_query": max(1, min(100, max_results)),
            # cache persistent (cereri identice nu se mai trimit), pauza pana la resetul bugetului
            # zilnic, aceeasi lucrare arXiv/DOI o singura data; nu reduc acoperirea
            "academic_cache": True, "api_budget_guard": True, "canonical_arxiv": True,
            "agentreach_limit": max(1, min(50, max_results))}})
        cfg = config.deep_merge(cfg, overrides or {})
        self.cfg = cfg
        self.store = Store(home() / "cache" / f"{run_id}.db")
        self.http = http or Http(cfg["network"])
        self.sources = sources if sources is not None else build_sources(cfg, self.http, self.store)
        self.cooldowns = Cooldowns(cfg)
        self.extractor = Extractor(cfg, self.store, self.http, {
            k: v for k, v in self.sources.items() if k.startswith("agentreach:")})

    def close(self):
        self.store.close()

    # ------------------------------------------------------------------ search
    def search(self, provider: str, query: str, limit: int) -> tuple[list, dict]:
        info: dict = {"provider": provider, "query": query}
        source = self.sources.get(provider)
        if source is None:
            return [], {**info, "error": "provider indisponibil",
                        "available": sorted(self.sources)}
        wait = self.cooldowns.remaining(provider)
        if wait:
            return [], {**info, "error": "in pauza", "wait_seconds": round(wait)}
        out = source.search(query)
        if out.error and out.kind == ratelimit.RATE_LIMITED:
            floor = (float(self.cfg["sources"].get("agentreach_pause_seconds", 3600))
                     if provider.startswith("agentreach:") else 0.0)
            info["wait_seconds"] = round(self.cooldowns.hit(provider, out.retry_after, floor=floor))
        elif not out.error:
            self.cooldowns.ok(provider)
        if out.error:
            info["error"] = out.error[:200]
        if out.blocked:
            info["blocked"] = out.blocked
        return out.results[:limit], info

    # ------------------------------------------------------------------ fetch
    def documents(self, results: list, origin: str, *, fetch: bool = True) -> list[dict]:
        """RawResult -> executor documents (title, text, url, access tier)."""
        rows, seen = [], set()
        for r in results:
            sid = source_id(r.url)
            if not sid or sid in seen:
                continue
            seen.add(sid)
            norm = canonical_arxiv(normalize_url(r.url))
            host = host_of(r.url)
            stype = classify(r.url, r.source_type, title=r.title)
            row_id, _ = self.store.upsert_source(norm, clean_url(r.url), host, r.title, stype)
            self.store.x("INSERT INTO raw_results(run_id, query_id, source_id, provider, rank, "
                         "title, snippet, published, payload, fetched_at) "
                         "VALUES(0,NULL,?,?,?,?,?,?,'{}',datetime('now'))",
                         (row_id, origin, r.rank, r.title, r.snippet, r.published))
            rows.append((sid, r, {"id": row_id, "url": clean_url(r.url), "domain": host,
                                  "source_type": stype,
                                  "oa_url": (r.payload or {}).get("oa_url") or ""}))
        self.store.commit()
        if fetch and rows:
            self.extractor.run([x for _, _, x in rows])
            self.store.commit()
        docs = []
        for sid, r, src in rows:
            found = self.store.one("SELECT * FROM documents WHERE source_id=?", (src["id"],))
            text, tier = access(found, src["source_type"], r.snippet)
            docs.append(dict(id=sid, title=r.title or (found["title"] if found else "") or r.url,
                             body=text, url=src["url"], tier=tier, tags=[], origin=origin))
        return docs


# ---------------------------------------------------------------------- imports
def read_bookmarklet(path: str | Path) -> dict[tuple[str, str], list]:
    """CSV of the Firefox collector (v3, v4 or the extension bridge) ->
    {(provider, query): [RawResult]}. Leads only."""
    from ..sources.base import RawResult

    text = Path(path).read_bytes().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""))
    if not reader.fieldnames or "url" not in reader.fieldnames:
        raise ValueError("CSV-ul trebuie sa aiba coloana url")
    out: dict[tuple[str, str], list] = {}

    def cell(row, name):
        v = (row.get(name) or "").strip()
        # bookmarklet-ul prefixeaza cu ' celulele care ar parea formule
        return v[1:] if v.startswith("'") and v[1:2] in ("=", "+", "-", "@") else v

    for i, row in enumerate(reader, 1):
        url = cell(row, "url")
        if not normalize_url(url):
            continue
        try:
            origins = json.loads(cell(row, "origins") or "[]")
        except json.JSONDecodeError:
            origins = []
        for o in origins or [{}]:
            platform = str(o.get("platform") or "google").lower()
            key = ("bookmarklet:" + platform, str(o.get("query") or "(import)"))
            pdf = cell(row, "pdf_url")
            out.setdefault(key, []).append(RawResult(
                # textul cardului nu e rezumatul articolului: sub 50 de cuvinte ramane snippet
                url=url, title=cell(row, "title"),
                snippet=" ".join(cell(row, "info").split()[:45]), rank=i,
                source_type="academic" if "scholar" in platform else "",
                payload={"oa_url": pdf} if pdf else {}))
    return out


def read_reddrix(path: str | Path) -> dict[str, list[dict]]:
    """Reddrix JSONL -> {discovery_query: [thread documents]}. A post and its comments are ONE
    source. No network: the text is exactly what Reddrix saved."""
    posts, comments = {}, {}
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            if d.get("submissionType") == "post":
                posts.setdefault(d.get("submissionIdPrefixed") or d.get("submissionId"), d)
            else:
                key = str(d.get("parentPostId") or "")
                comments.setdefault(key, {})[d.get("submissionId")] = d
    out: dict[str, list[dict]] = {}
    for key, p in posts.items():
        url = p.get("submissionUrl") or ""
        sid = source_id(url)
        if not sid:
            continue
        thread = comments.get(str(key)) or comments.get(str(p.get("submissionId"))) or {}
        parts = [f"# {p.get('title') or ''}", f"r/{str(p.get('subreddit') or '').removeprefix('r/')} | u/{p.get('author')} | "
                 f"{p.get('submittedAt')} | score {p.get('score')}", p.get("bodyText") or ""]
        for c in sorted(thread.values(), key=lambda c: str(c.get("submittedAt"))):
            parts.append(f"--- comment {c.get('submissionIdPrefixed') or c.get('submissionId')} "
                         f"(parent {c.get('parentId')}) u/{c.get('author')} {c.get('submittedAt')} "
                         f"score {c.get('score')}\n{c.get('bodyText') or ''}")
        out.setdefault(str(p.get("discovery_query") or "(import)"), []).append(dict(
            id=sid, title=p.get("title") or url, body="\n\n".join(parts), url=url, tier="full",
            tags=[], origin="community"))
    return out
