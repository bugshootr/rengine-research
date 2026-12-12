"""EXPERIMENTAL: ce a gasit fiecare sursa, ce a esuat si, pentru video, cele trei etape
separate: descoperire, obtinerea subtitrarilor, extragerea unui transcript utilizabil."""
from __future__ import annotations

import collections
import json

from .keepall import origin_of

CAPTION_METHODS = ("agentreach-subtitle", "yt-dlp-subtitle")
MIN_TRANSCRIPT_WORDS = 100
DEFERRED_REASONS = ("rate_limited", "http_429", "cooldown")


def video_stage(doc) -> str:
    if doc is None or doc["method"] is None:
        return "not_attempted"
    if doc["reason"] in DEFERRED_REASONS:
        return "rate_limited_pending"
    if doc["method"] in CAPTION_METHODS:
        return "transcript" if (doc["words"] or 0) >= MIN_TRANSCRIPT_WORDS else "captions_unusable"
    if doc["reason"] == "fara_subtitrari":
        return "no_captions"
    return "failed"


def report(store, run_id: int) -> dict:
    providers: dict[str, dict] = collections.defaultdict(collections.Counter)
    for r in store.q("SELECT provider, status, COUNT(*) n, SUM(COALESCE(n_results,0)) res "
                     "FROM queries WHERE run_id=? GROUP BY provider, status", (run_id,)):
        providers[r["provider"]][f"queries_{r['status']}"] += r["n"]
        providers[r["provider"]]["results"] += r["res"] or 0
    for r in store.q("SELECT provider, COUNT(DISTINCT source_id) n FROM raw_results WHERE "
                     "run_id=? GROUP BY provider", (run_id,)):
        providers[r["provider"]]["unique_sources"] = r["n"]
    refusals = collections.Counter()
    for r in store.q("SELECT kind, detail FROM events WHERE run_id=? AND kind IN "
                     "('blocked','rate_limited','provider_disabled','temporary_error')", (run_id,)):
        d = json.loads(r["detail"])
        if r["kind"] == "blocked":
            refusals.update(d.get("engines", []))
        else:
            providers[d["provider"]][r["kind"]] += 1

    origins: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    video = collections.Counter()
    for r in store.q("SELECT s.url, s.source_type, d.method, d.reason, d.words, d.status FROM "
                     "run_sources rs JOIN sources s ON s.id=rs.source_id LEFT JOIN documents d "
                     "ON d.source_id=s.id WHERE rs.run_id=?", (run_id,)):
        o = origin_of(r["url"], r["source_type"])
        origins[o]["discovered"] += 1
        if r["method"] is None:
            origins[o]["not_fetched"] += 1
        elif r["status"] in ("complete", "partial"):
            origins[o]["content"] += 1
        else:
            origins[o][f"{r['status']}:{r['reason']}"] += 1
        if o == "youtube" or r["source_type"] == "video":
            video["discovered"] += 1
            video[video_stage(r)] += 1
    if video["discovered"]:
        video["captions_attempted"] = video["discovered"] - video["not_attempted"]
        video["captions_acquired"] = video["transcript"] + video["captions_unusable"]
    return {"providers": {k: dict(v) for k, v in sorted(providers.items())},
            "engine_refusals": dict(refusals),
            "origins": {k: dict(v) for k, v in sorted(origins.items())},
            "video": dict(video)}


def report_lines(store, run_id: int) -> list[str]:
    r = report(store, run_id)
    out = ["Descoperire pe surse: " + ("; ".join(
        f"{p}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items()))
        for p, c in r["providers"].items()) or "-")]
    out.append("Motoare care au refuzat: " + (", ".join(
        f"{k} ({v}x)" for k, v in sorted(r["engine_refusals"].items())) or "-"))
    v = r["video"]
    if v:
        out.append("Video: " + ", ".join(f"{k}={v.get(k, 0)}" for k in
                   ("discovered", "captions_attempted", "captions_acquired", "transcript",
                    "no_captions", "rate_limited_pending", "failed", "not_attempted")))
    return out
