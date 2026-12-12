"""Tipul sursei (determina criteriile si ponderile folosite la evaluare)."""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from .util import base_domain, domain_matches

TYPES = ["academic", "forum", "qa", "video", "code", "docs", "reference", "news",
         "commercial", "report", "social", "article"]

ACADEMIC = {"arxiv.org", "doi.org", "ncbi.nlm.nih.gov", "pubmed.ncbi.nlm.nih.gov",
            "sciencedirect.com", "springer.com", "link.springer.com", "nature.com",
            "onlinelibrary.wiley.com", "ieeexplore.ieee.org", "dl.acm.org", "researchgate.net",
            "semanticscholar.org", "openalex.org", "jstor.org", "plos.org", "frontiersin.org",
            "mdpi.com", "biorxiv.org", "medrxiv.org", "ssrn.com", "tandfonline.com",
            "sagepub.com", "cell.com", "thelancet.com", "bmj.com", "nejm.org", "jamanetwork.com",
            "academic.oup.com", "cambridge.org", "scholar.archive.org", "europepmc.org",
            "aclanthology.org", "openreview.net", "proceedings.mlr.press", "papers.nips.cc"}
FORUM = {"reddit.com", "news.ycombinator.com", "quora.com", "lemmy.world", "discourse.org",
         "lobste.rs", "v2ex.com", "forums.tomshardware.com", "community.", "forum."}
QA = {"stackexchange.com", "stackoverflow.com", "superuser.com", "serverfault.com",
      "askubuntu.com", "mathoverflow.net"}
VIDEO = {"youtube.com", "youtu.be", "vimeo.com", "dailymotion.com", "twitch.tv"}
CODE = {"github.com", "gitlab.com", "bitbucket.org", "huggingface.co", "codeberg.org",
        "sourceforge.net", "pypi.org", "npmjs.com"}
REFERENCE = {"wikipedia.org", "britannica.com", "wiktionary.org"}
NEWS = {"reuters.com", "apnews.com", "bbc.co.uk", "bbc.com", "nytimes.com",
        "theguardian.com", "washingtonpost.com", "ft.com", "bloomberg.com", "wsj.com",
        "economist.com", "arstechnica.com", "theverge.com", "wired.com", "techcrunch.com",
        "cnn.com", "npr.org", "digi24.ro", "hotnews.ro", "g4media.ro", "libertatea.ro",
        "adevarul.ro", "zf.ro", "biziday.ro", "europalibera.org", "spiegel.de", "lemonde.fr"}
SOCIAL = {"x.com", "twitter.com", "facebook.com", "instagram.com", "linkedin.com",
          "tiktok.com", "threads.net", "bsky.app", "mastodon.social"}
COMMERCE_PATH = re.compile(r"/(product|products|shop|store|buy|pricing|cart|deals?|offer)s?(/|$)",
                           re.I)


def _in(host: str, group: set[str]) -> bool:
    for d in group:
        if d.endswith("."):
            if host.startswith(d) or f".{d}" in f".{host}":
                return True
        elif domain_matches(host, {d}):
            return True
    return False


def classify(url: str, hint: str = "", content_type: str = "", title: str = "") -> str:
    if hint in TYPES:
        return hint
    try:
        p = urlsplit(url)
    except ValueError:
        return "article"
    host, path = base_domain(p.netloc), p.path.lower()
    if "pdf" in content_type or path.endswith(".pdf"):
        return "academic" if _in(host, ACADEMIC) else "report"
    if _in(host, ACADEMIC):
        return "academic"
    if _in(host, QA):
        return "qa"
    if _in(host, FORUM) or "/forum" in path or "/threads/" in path or "/topic/" in path:
        return "forum"
    if _in(host, VIDEO):
        return "video"
    if _in(host, CODE):
        return "code"
    if _in(host, SOCIAL):
        return "social"
    if _in(host, REFERENCE):
        return "reference"
    if host.endswith((".gov", ".edu", ".int", ".gov.ro", ".edu.ro", ".europa.eu")) \
            or host.startswith(("docs.", "developer.", "learn.")) or "/docs/" in path:
        return "docs"
    if _in(host, NEWS) or "/news/" in path:
        return "news"
    if COMMERCE_PATH.search(path):
        return "commercial"
    return "article"
