"""Free, legal full-text copies for bookmarklet (Scholar) results already in a run's corpus.

For each result without full text: ask OpenAlex (all open locations, which include arXiv, SSRN and OSF copies),
Unpaywall (by DOI) and Semantic Scholar for an open copy; fetch it with the normal extractor; otherwise keep the
OpenAlex or Crossref abstract instead of the one-line snippet. No model calls. No shadow libraries, no Scholar
pages, no bot-check workarounds. UNPAYWALL_EMAIL and OPENALEX_API_KEY come from RENGINE_ENV_FILE and are sent
only to their own service; request URLs are never printed or stored."""
from __future__ import annotations

import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from .full import DOC_CHARS

OPENALEX, UNPAYWALL = "https://api.openalex.org/works", "https://api.unpaywall.org/v2/"
S2, CROSSREF = "https://api.semanticscholar.org/graph/v1/paper/search/match", "https://api.crossref.org/works/"


def words(title: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", title.lower())


def same_title(a: str, b: str) -> bool:
    """Equal, or one is a long prefix of the other (Scholar cuts titles; publishers append subtitles)."""
    x, y = words(a), words(b)
    n = min(len(x), len(y))
    return bool(n) and (x == y or (n >= 6 and x[:n] == y[:n]))


def is_the_paper(title: str, text: str) -> bool:
    head = set(words(text[:6000]))
    want = [w for w in words(title) if len(w) > 3]
    return bool(want) and sum(w in head for w in want) >= 0.8 * len(want)


def get_json(url: str) -> dict:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "rengine-research", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                return {}
            time.sleep(3 * (attempt + 1))
        except (OSError, ValueError):
            return {}
    return {}


def abstract_of(inverted: dict | None) -> str:
    at = sorted((i, w) for w, places in (inverted or {}).items() for i in places)
    return " ".join(w for _, w in at)


def lookup(title: str, url: str, env: dict, fetch=get_json) -> dict:
    """-> {"urls": [(url, service)], "abstract": str, "doi": str}"""
    out = {"urls": [], "abstract": "", "doi": ""}
    m = re.search(r"10\.\d{4,9}/[^\s?#]+", urllib.parse.unquote(url))
    doi = re.sub(r"(/full|/pdf|\.pdf)$", "", m.group(0)) if m else ""
    key = {"api_key": env["OPENALEX_API_KEY"]} if env.get("OPENALEX_API_KEY") else {}
    query = " ".join(words(title))
    found = fetch(f"{OPENALEX}?{urllib.parse.urlencode({'filter': 'title.search:' + query, 'per-page': 5, **key})}")
    for w in found.get("results") or []:
        if not same_title(title, w.get("title") or ""):
            continue
        out["abstract"] = out["abstract"] or abstract_of(w.get("abstract_inverted_index"))
        out["doi"] = out["doi"] or (w.get("doi") or "").replace("https://doi.org/", "")
        for loc in [w.get("best_oa_location")] + (w.get("locations") or []):
            if loc and loc.get("is_oa"):
                u = loc.get("pdf_url") or loc.get("landing_page_url")
                if u:
                    out["urls"].append((u, "openalex"))
    doi = out["doi"] = out["doi"] or doi
    if doi and env.get("UNPAYWALL_EMAIL"):
        u = fetch(UNPAYWALL + urllib.parse.quote(doi) + "?" + urllib.parse.urlencode({"email": env["UNPAYWALL_EMAIL"]}))
        for loc in u.get("oa_locations") or []:
            if loc.get("url_for_pdf") or loc.get("url"):
                out["urls"].append((loc.get("url_for_pdf") or loc["url"], "unpaywall"))
    s = fetch(f"{S2}?{urllib.parse.urlencode({'query': query, 'fields': 'title,openAccessPdf,abstract'})}")
    for p in s.get("data") or []:
        if same_title(title, p.get("title") or ""):
            out["abstract"] = out["abstract"] or (p.get("abstract") or "")
            if (p.get("openAccessPdf") or {}).get("url"):
                out["urls"].append((p["openAccessPdf"]["url"], "semanticscholar"))
    if not out["abstract"] and doi:
        a = (fetch(CROSSREF + urllib.parse.quote(doi)).get("message") or {}).get("abstract") or ""
        out["abstract"] = " ".join(re.sub(r"<[^>]+>", " ", a).split())
    seen: set = set()
    out["urls"] = [(u, s_) for u, s_ in out["urls"] if not (u in seen or seen.add(u))]
    return out


def replace_in_corpus(corpus: Path, url: str, title: str, tier: str, body: str) -> None:
    """Upgrade one entry: its old index line (and file) is replaced by the better text."""
    index = (corpus / "index.md").read_text("utf-8").split("\n")
    mine = [ln for ln in index if f"| {url} |" in ln or ln.endswith(f"| {url}")]
    n = None
    for ln in mine:
        m = re.match(r"- (\d+)\.md ", ln)
        n = n or (int(m.group(1)) if m else None)
        index.remove(ln)
    n = n or max((int(p.stem) for p in corpus.glob("[0-9]*.md")), default=0) + 1
    title = " ".join(title.split())[:150]
    (corpus / f"{n:03d}.md").write_text(f"{title}\n{url}\n({tier})\n\n{body[:DOC_CHARS]}", "utf-8")
    index = [ln for ln in index if ln] + [f"- {n:03d}.md ({tier}) {title} | {url}"]
    (corpus / "index.md").write_text(index[0] + "\n\n" + "\n".join(index[1:]) + "\n", "utf-8")


def level(corpus: Path, url: str) -> str:
    for ln in (corpus / "index.md").read_text("utf-8").split("\n"):
        if f"| {url} |" in ln or ln.endswith(f"| {url}"):
            m = re.match(r"- \d+\.md \((\w+)\)", ln)
            return m.group(1) if m else "snippet"
    return "absent"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m rengine.bench.oa", description=__doc__.split("\n")[0])
    ap.add_argument("--work", required=True, help="full-run work dir")
    ap.add_argument("--exports", required=True, help="folder with scholar-results-*.csv")
    ap.add_argument("--wait-hours", type=float, default=0, help="wait this long for collection.json")
    a = ap.parse_args(argv)
    work, end = Path(a.work), time.time() + a.wait_hours * 3600
    while not (work / "collection.json").exists():
        if time.time() > end:
            raise SystemExit("no collection.json")
        time.sleep(30)
    import truststore
    truststore.inject_into_ssl()

    from ..claude_director.live import Collector, read_bookmarklet
    from ..util import clean_url, host_of
    env = dict(os.environ)
    if env.get("RENGINE_ENV_FILE"):
        for ln in Path(env["RENGINE_ENV_FILE"]).read_text("utf-8-sig").splitlines():
            if "=" in ln and not ln.startswith("#"):
                k, v = ln.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"'))
    rows: dict = {}
    for p in sorted(Path(a.exports).glob("scholar-results-*.csv")):
        for found in read_bookmarklet(p).values():
            for r in found:
                rows.setdefault(r.url, r)
    corpus = work / "corpus"
    collector = Collector(f"r0-oa-{int(time.time())}", "r0", max_results=20)
    before = {u: level(corpus, clean_url(u)) for u in rows}
    stats = {"results": len(rows), "full_before": sum(v == "full" for v in before.values()),
             "found_by": {}, "abstract_added": 0, "no_free_copy": 0}
    try:
        for u, r in rows.items():
            if before[u] == "full":
                continue
            url = clean_url(u)
            print(f"{time.strftime('%H:%M:%S')} {r.title[:70]}", flush=True)
            hit = lookup(r.title, u, env)
            done = False
            for free, service in hit["urls"][:4]:
                try:
                    got = collector.extractor.fetch_one(
                        {"id": 0, "url": free, "domain": host_of(free), "source_type": "academic"})
                except Exception:
                    continue
                text = got.get("text") or ""
                if got.get("status") in ("complete", "partial") and len(text.split()) >= 1500 \
                        and is_the_paper(r.title, text):          # a landing page is not the paper
                    replace_in_corpus(corpus, url, r.title, "full", f"Open copy: {free}\n\n{text}")
                    stats["found_by"][service] = stats["found_by"].get(service, 0) + 1
                    done = True
                    break
            if not done:
                stats["no_free_copy"] += 1
                if before[u] != "abstract" and len(hit["abstract"].split()) >= 40:
                    replace_in_corpus(corpus, url, r.title, "abstract", hit["abstract"])
                    stats["abstract_added"] += 1
            time.sleep(1)
    finally:
        collector.close()
    after = [level(corpus, clean_url(u)) for u in rows]
    stats.update(full_after=after.count("full"), abstract_after=after.count("abstract"),
                 snippet_after=after.count("snippet"), absent=after.count("absent"))
    (work / "scholar-fulltext.json").write_text(json.dumps(stats, indent=1), "utf-8")
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
