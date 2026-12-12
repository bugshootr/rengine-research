"""Resource identity rules from research/benchmarks/e8/README.md, as code.

Strict match (counted): parsed-URL equality of host+path(+meaningful query) with an alias, or an exact
case-sensitive YouTube video ID, or a Reddit post ID. Never a substring match.
Candidate child (NOT counted until a human confirms it in the scoring log): same host, path below an alias
path at a segment boundary. Verified equivalents (mirrors) are read from a manual log, never inferred.
"""
from __future__ import annotations

import re
from urllib.parse import parse_qsl, urlsplit

TRACKING = {"fbclid", "gclid", "dclid", "msclkid", "mc_cid", "mc_eid", "igshid", "si", "feature", "pp", "ref",
            "ref_src", "source", "share", "context", "t", "ab_channel"}
SEMANTIC_QUERY = {"v", "id", "p", "page_id", "list"}   # keys that identify a page; everything else is dropped
YT_HOSTS = {"youtube.com", "m.youtube.com", "music.youtube.com", "youtube-nocookie.com", "youtu.be"}
YT_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def _host(h: str) -> str:
    h = h.lower().split(":")[0].rstrip(".")
    return h[4:] if h.startswith("www.") else h


def parse(url: str):
    u = (url or "").strip()
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", u):
        u = "https://" + u
    s = urlsplit(u)
    host = _host(s.hostname or "")
    path = re.sub(r"/{2,}", "/", s.path or "/")
    if len(path) > 1:
        path = path.rstrip("/")
    q = tuple(sorted((k, v) for k, v in parse_qsl(s.query, keep_blank_values=False)
                     if k.lower() in SEMANTIC_QUERY and k.lower() not in TRACKING))
    return host, path or "/", q


def youtube_id(url: str):
    host, path, q = parse(url)
    if host not in YT_HOSTS:
        return None
    vid = None
    if host == "youtu.be":
        vid = path.strip("/").split("/")[0]
    elif path == "/watch":
        vid = dict(q).get("v")
    else:
        m = re.match(r"^/(embed|shorts|live|v)/([^/?#]+)", path)
        vid = m.group(2) if m else None
    return vid if vid and YT_ID.match(vid) else None


def reddit_id(url: str):
    host, path, _ = parse(url)
    if host not in ("reddit.com", "old.reddit.com", "np.reddit.com", "new.reddit.com", "redd.it"):
        return None
    if host == "redd.it":
        return path.strip("/").split("/")[0] or None
    m = re.search(r"/comments/([a-z0-9]+)", path)
    return m.group(1) if m else None


def alias_key(alias: str):
    """('yt', id) | ('reddit', id) | ('url', host, path, query)"""
    if alias.startswith("youtube:"):
        return ("yt", alias.split(":", 1)[1])
    if alias.startswith("reddit:"):
        return ("reddit", alias.split(":", 1)[1])
    h, p, q = parse(alias if "://" in alias else "https://" + alias)
    return ("url", h, p, q)


def url_keys(url: str):
    keys = []
    y = youtube_id(url)
    if y:
        keys.append(("yt", y))
    r = reddit_id(url)
    if r:
        keys.append(("reddit", r))
    h, p, q = parse(url)
    keys.append(("url", h, p, q))
    return keys


def classify(url: str, aliases):
    """Return 'strict', 'child' or None for one URL against one resource's aliases."""
    uk = set(url_keys(url))
    child = False
    for a in aliases:
        ak = alias_key(a)
        if ak in uk:
            return "strict"
        if ak[0] == "url":
            for k in uk:
                if k[0] == "url" and k[1] == ak[1] and k[2] != ak[2]:
                    base = ak[2].rstrip("/")
                    if ak[2] == "/" or k[2].startswith(base + "/"):
                        child = True
    return "child" if child else None
