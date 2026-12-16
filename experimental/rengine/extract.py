"""Extragerea continutului integral disponibil: HTML (trafilatura, cu comentarii), PDF (pypdf),
subtitrari YouTube (Agent Reach sau yt-dlp), GitHub (Agent Reach). Fiecare document are
status: complete / partial / failed / skipped, cu motiv. Raspunsul original se pastreaza."""
from __future__ import annotations

import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from html import unescape
from urllib.parse import urljoin, urlsplit

from . import pubmed, ratelimit
from .ratelimit import Cooldowns
from .util import base_domain, domain_matches, norm_ws, now_iso, parse_date, scrub, sha256_text

PAYWALL = re.compile(r"(subscribe to (continue|read)|to continue reading|create a free account"
                     r"|sign in to read|aboneaza-te pentru|continua lectura|articol premium)", re.I)
HREF = re.compile(r"""href\s*=\s*["']([^"'#>\s]+)""", re.I)
YT = re.compile(r"(youtube\.com/(watch|shorts/|live/)|youtu\.be/)", re.I)


def _words(t: str) -> int:
    return len((t or "").split())


def parse_vtt(text: str) -> str:
    lines, last = [], ""
    for line in text.splitlines():
        line = line.strip()
        if (not line or line == "WEBVTT" or "-->" in line or line.isdigit()
                or line.startswith(("Kind:", "Language:", "NOTE"))):
            continue
        line = re.sub(r"<[^>]+>", "", unescape(line)).strip()
        if line and line != last:
            lines.append(line)
            last = line
    return " ".join(lines)


def extract_links(html: str, base_url: str, limit: int = 300) -> list[str]:
    out, seen = [], set()
    for m in HREF.finditer(html):
        href = unescape(m.group(1))
        if href.startswith(("javascript:", "mailto:", "tel:")):
            continue
        u = urljoin(base_url, href)
        if not u.startswith(("http://", "https://")) or u in seen:
            continue
        seen.add(u)
        out.append(u)
        if len(out) >= limit:
            break
    return out


def extract_pdf(data: bytes) -> tuple[str, dict, str]:
    try:
        from pypdf import PdfReader
    except ImportError:
        return "", {}, "pypdf_lipsa"
    try:
        reader = PdfReader(io.BytesIO(data))
    except Exception as e:
        return "", {}, f"pdf_invalid: {str(e)[:120]}"
    parts, bad = [], 0
    try:
        if reader.is_encrypted:
            reader.decrypt("")          # multe PDF-uri sunt "criptate" doar cu parola goala
        pages = list(reader.pages)
    except Exception as e:              # criptare nesuportata etc.: sursa esueaza, rularea nu
        return "", {}, f"pdf_criptat: {str(e)[:120]}"
    for page in pages:
        try:
            parts.append(page.extract_text() or "")
        except Exception:
            bad += 1
    meta = {"pages": len(pages), "pages_failed": bad}
    try:
        info = reader.metadata or {}
        meta["title"] = str(info.get("/Title") or "")
        meta["author"] = str(info.get("/Author") or "")
    except Exception:
        pass
    return "\n".join(parts), meta, ""


def extract_html(html: str, url: str, include_comments: bool) -> tuple[str, dict]:
    try:
        import trafilatura
    except ImportError:
        text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        return norm_ws(unescape(text)), {"extractor": "regex"}
    res = trafilatura.bare_extraction(html, url=url, include_comments=include_comments,
                                      include_tables=True, with_metadata=True)
    if res is None:
        return "", {"extractor": "trafilatura"}
    if hasattr(res, "as_dict"):
        res = res.as_dict()
    text = res.get("text") or ""
    comments = res.get("comments") or ""
    meta = {"extractor": "trafilatura", "title": res.get("title") or "",
            "author": res.get("author") or "", "date": res.get("date") or "",
            "sitename": res.get("sitename") or "", "language": res.get("language") or "",
            "has_comments": bool(comments)}
    if comments:
        text = f"{text}\n\n[Comentarii]\n{comments}"
    return text, meta


BLOCK_PAGE = re.compile(r"cookies must be enabled|enable (javascript and )?cookies|checking your browser|"
                        r"just a moment\.\.\.|verify(ing)? (that )?you are (a )?human|are you a robot", re.I)


def is_block_page(text: str) -> bool:
    """Pagina scurta care doar cere cookie-uri/JavaScript/verificare. Nu o ocolim: ramane fragmentul
    de la cautare, iar sursa nu intra in comparatiile de duplicate."""
    return len(text.split()) < 150 and bool(BLOCK_PAGE.search(text))


class Extractor:
    def __init__(self, cfg: dict, store, http, agentreach: dict | None = None):
        self.cfg, self.store, self.http = cfg, store, http
        self.net = cfg["network"]
        self.min_words = int(cfg["screen"].get("min_words_full", 120))
        self.no_fetch = set(self.net.get("no_fetch_domains", []))
        self.ttl = timedelta(days=float(self.net.get("document_ttl_days", 30)))
        self.ar = agentreach or {}
        self.cooldowns = Cooldowns(cfg)
        self.caption_delay = float(cfg["sources"].get("youtube_caption_delay", 5.0))
        self.caption_retry_after = 0.0      # > 0 dupa o limitare: nu mai cerem nimic
        self._last_caption = 0.0
        self.pubmed = pubmed.PubMed(cfg, http) if cfg["sources"].get("pubmed_api", True) else None
        self._pubmed_batch: tuple[dict, dict] = ({}, {})

    # ---------------------------------------------------------------------------------
    def fresh_document(self, source_id: int):
        row = self.store.one("SELECT * FROM documents WHERE source_id=?", (source_id,))
        if not row:
            return None
        if row["method"] == "import":
            return row
        when = parse_date(row["extracted_at"])
        if not when:
            return None
        if row["reason"] == "rate_limited_ncbi":
            return row if self.cooldowns.remaining("ncbi") else None
        if self.pubmed and row["method"] != "pubmed-efetch" and row["reason"] in pubmed.RETRY_REASONS:
            src = self.store.one("SELECT url FROM sources WHERE id=?", (source_id,))
            if src and pubmed.pmid_of(src["url"]) and row["reason"] in ("text_scurt", "fara_text",
                                                                        "pagina_blocaj"):
                return None      # pagina cu cookie-uri, extrasa inainte de API
        age = datetime.now(timezone.utc) - when
        if row["status"] in ("complete", "partial"):
            return row if age < self.ttl else None
        if row["reason"] in ("rate_limited", "http_429", "cooldown"):
            return row if self.cooldowns.remaining("captions:youtube") else None
        # esecurile nu se reincearca imediat (nu insistam la site-uri care refuza)
        retry = timedelta(hours=float(self.net.get("failure_retry_hours", 24)))
        return row if age < retry else None

    def best_snippet(self, source_id: int) -> str:
        rows = self.store.q("SELECT snippet FROM raw_results WHERE source_id=? ORDER BY "
                            "length(snippet) DESC LIMIT 1", (source_id,))
        return rows[0]["snippet"] if rows else ""

    # ---------------------------------------------------------------------------------
    @property
    def caption_wait(self) -> float:
        """> 0: nu cerem subtitrari (pauza comuna sau limitare in aceasta rulare)."""
        return max(self.cooldowns.remaining("captions:youtube"),
                   1.0 if self.caption_retry_after else 0.0)

    def _caption_limited(self, message: str) -> dict:
        floor = (float(self.cfg["sources"].get("agentreach_pause_seconds", 3600))
                 if "agentreach:youtube" in self.ar else 0.0)
        # se scrie imediat: ramane si daca rularea e intrerupta si o vad celelalte rulari
        self.caption_retry_after = self.cooldowns.hit(
            "captions:youtube", ratelimit.retry_after_seconds(message), floor=floor) or 1.0
        return {"error": "rate_limited", "detail": message[:200]}

    def _youtube(self, url: str) -> dict:
        if self.caption_wait:
            return {"error": "rate_limited", "detail": "pauza dupa o limitare de ritm"}
        pause = self._last_caption + self.caption_delay - time.time()
        if pause > 0:
            time.sleep(pause)
        self._last_caption = time.time()
        ar = self.ar.get("agentreach:youtube")
        if ar is not None:
            text, meta, err = ar.read(url, lang="en,en-orig")
            if text:
                return {"text": text, "meta": meta, "method": "agentreach-subtitle"}
            kind = ratelimit.classify(err)
            if kind == ratelimit.RATE_LIMITED:      # nu ocolim limita prin alt client
                return self._caption_limited(err)
            if kind == ratelimit.PERMANENT and re.search("captcha|not a bot|403", err, re.I):
                return {"error": "youtube_refuz", "detail": err[:200]}
        try:
            import yt_dlp
        except ImportError:
            return {"error": "yt_dlp_lipsa"}
        opts = {"skip_download": True, "quiet": True, "no_warnings": True,
                "writesubtitles": True, "writeautomaticsub": True,
                "subtitleslangs": ["en", "en-orig", "ro"]}
        try:
            with yt_dlp.YoutubeDL(opts) as y:
                info = y.extract_info(url, download=False)
        except Exception as e:
            msg = str(e)
            if ratelimit.classify(msg) == ratelimit.RATE_LIMITED:
                return self._caption_limited(msg)
            return {"error": "youtube_eroare", "detail": msg[:200]}
        meta = {"title": info.get("title"), "author": info.get("uploader"),
                "date": info.get("upload_date"), "duration": info.get("duration")}
        for pool in (info.get("subtitles") or {}, info.get("automatic_captions") or {}):
            for lang in ("en", "en-orig", "ro"):
                for fmt in pool.get(lang) or []:
                    if fmt.get("ext") == "vtt" and fmt.get("url"):
                        f = self.http.get(fmt["url"], interval=1.0)
                        if f.ok:
                            meta["subtitle_lang"] = lang
                            return {"text": parse_vtt(f.text()), "meta": meta,
                                    "method": "yt-dlp-subtitle", "raw": f.content}
                        if f.status == 429:
                            return self._caption_limited(
                                f"429 retry-after: {(f.headers or {}).get('retry-after', '')}")
        desc = info.get("description") or ""
        return {"text": desc, "meta": meta, "method": "yt-dlp-description",
                "partial_reason": "fara_subtitrari"}

    def _github(self, url: str) -> dict | None:
        ar = self.ar.get("agentreach:github")
        if ar is None:
            return None
        text, meta, err = ar.read(url)
        if text:
            return {"text": text, "meta": meta, "method": "agentreach-github"}
        return None

    def _pubmed(self, src: dict, pmid: str) -> dict:
        records, errors = self._pubmed_batch
        if pmid not in records and pmid not in errors:
            records, errors = self.pubmed.fetch([pmid])
        return pubmed.document(src, records.get(pmid), errors.get(pmid, ""))

    def fetch_one(self, src: dict) -> dict:
        """Ruleaza in thread: NU scrie in DB. Pentru articolele academice incearca intai
        versiunea open-access (depozit institutional, arXiv), apoi linkul editurii."""
        oa = src.get("oa_url") or ""
        if oa and oa != src["url"]:
            from .util import host_of
            r = self._fetch({**src, "url": oa, "domain": host_of(oa)})
            if r["status"] in ("complete", "partial"):
                r["url"] = src["url"]
                r.setdefault("meta", {})["open_access_url"] = oa
                r["method"] = f"{r.get('method', '')}+open_access"
                return r
            first = self._fetch(src)
            if first["status"] in ("complete", "partial"):
                return first
            first["detail"] = f"open-access: {r.get('reason')}; editura: {first.get('detail', '')}"
            return first
        return self._fetch(src)

    def _fetch(self, src: dict) -> dict:
        url, host = src["url"], src["domain"]
        res = {"source_id": src["id"], "url": url}
        if domain_matches(host, self.no_fetch):
            return {**res, "status": "skipped", "reason": "politica_platformei", "method": "snippet"}
        if self.pubmed and (pmid := pubmed.pmid_of(url)):
            return self._pubmed(src, pmid)
        if YT.search(url):
            r = self._youtube(url)
        elif host == "github.com" and (g := self._github(url)):
            r = g
        else:
            f = self.http.get(url, check_robots=True)
            if not f.ok:
                return {**res, "status": "failed", "reason": f.error, "detail": f.detail,
                        "http_status": f.status, "method": "snippet"}
            raw = f.content
            r = {"raw": raw, "content_type": f.content_type, "final_url": f.final_url,
                 "http_status": f.status}
            if "pdf" in f.content_type or raw[:5] == b"%PDF-":
                text, meta, err = extract_pdf(raw)
                if err:
                    return {**res, **r, "status": "failed", "reason": err, "method": "snippet"}
                r.update(text=text, meta=meta, method="pypdf")
                if meta.get("pages_failed"):
                    r["partial_reason"] = f"{meta['pages_failed']}_pagini_nereusite"
            elif "html" in f.content_type or "xml" in f.content_type or not f.content_type:
                html = f.text()
                stype = src.get("source_type") or ""
                text, meta = extract_html(html, f.final_url or url,
                                          include_comments=stype in ("forum", "qa", "article",
                                                                      "news", ""))
                r.update(text=text, meta=meta, method=meta.get("extractor", "html"),
                         links=extract_links(html, f.final_url or url))
                if PAYWALL.search(html[:200000]) and _words(text) < 400:
                    r["partial_reason"] = "paywall_probabil"
            elif "text/plain" in f.content_type:
                r.update(text=f.text(), meta={}, method="text")
            else:
                return {**res, **r, "status": "failed",
                        "reason": f"tip_nesuportat:{f.content_type[:40]}", "method": "snippet"}
        if r.get("error"):
            return {**res, "status": "failed", "reason": r["error"], "detail": r.get("detail", ""),
                    "method": "snippet"}
        text = (r.get("text") or "").strip()
        if not text:
            return {**res, **r, "status": "failed", "reason": "fara_text", "method": "snippet"}
        if is_block_page(text):    # zid de cookie-uri/verificare: nu e continutul sursei
            return {**res, **r, "status": "failed", "reason": "pagina_blocaj", "method": "snippet"}
        status, reason = "complete", ""
        if r.get("partial_reason"):
            status, reason = "partial", r["partial_reason"]
        elif _words(text) < self.min_words:
            status, reason = "partial", "text_scurt"
        return {**res, **r, "status": status, "reason": reason}

    # ---------------------------------------------------------------------------------
    def save(self, r: dict) -> None:
        sid = r["source_id"]
        text = r.get("text") or ""
        method = r.get("method", "")
        if method == "snippet" or not text:
            text = self.best_snippet(sid)
            method = "snippet"
        text = scrub(text)
        raw_sha = ""
        if r.get("raw") and self.net.get("keep_raw", True):
            raw_sha = self.store.put_blob(r["raw"], r.get("content_type", ""))
        meta = dict(r.get("meta") or {})
        if r.get("detail"):
            meta["error_detail"] = r["detail"]
        d = parse_date(meta.get("date") or meta.get("published"))
        self.store.x(
            "INSERT OR REPLACE INTO documents(source_id, status, reason, method, text, text_sha, "
            "words, title, author, published, language, raw_sha, http_status, final_url, links, "
            "meta, extracted_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (sid, r["status"], r.get("reason", ""), method, text, sha256_text(text),
             _words(text), scrub(meta.get("title")), scrub(meta.get("author")),
             d.isoformat() if d else "", meta.get("language") or "", raw_sha,
             r.get("http_status"), r.get("final_url") or r["url"],
             json.dumps((r.get("links") or [])[:300]), scrub(json.dumps(meta, ensure_ascii=False,
                                                                   default=str)), now_iso()))

    def run(self, sources: list[dict], workers: int = 8, progress=None) -> dict:
        """Extrage lista (dict-uri cu id, url, domain, source_type). Reutilizeaza documentele
        proaspete. Intoarce statistici pe status si motive."""
        stats = {"reused": 0, "complete": 0, "partial": 0, "failed": 0, "skipped": 0,
                 "reasons": {}}
        todo = []
        for s in sources:
            if self.fresh_document(s["id"]) is not None:
                stats["reused"] += 1
            else:
                todo.append(s)
        done = 0

        def record(r):
            nonlocal done
            self.save(r)                  # scrierea in DB doar din firul principal
            stats[r["status"]] += 1
            if r.get("reason"):
                stats["reasons"][r["reason"]] = stats["reasons"].get(r["reason"], 0) + 1
            done += 1
            if done % 25 == 0:
                self.store.commit()       # progres salvat: o intrerupere nu pierde tot
            if progress and done % 50 == 0:
                progress(done, len(todo))

        if self.pubmed:        # toate PMID-urile intr-o singura cerere (loturi de cel mult 200)
            ids = [p for s in todo if (p := pubmed.pmid_of(s["url"]))
                   and not domain_matches(s["domain"], self.no_fetch)]
            if ids:
                self._pubmed_batch = self.pubmed.fetch(ids)
        # YouTube/GitHub prin Agent Reach trebuie seriale; restul in paralel
        serial = [s for s in todo if YT.search(s["url"]) or s["domain"] == "github.com"]
        parallel = [s for s in todo if s not in serial]
        ex = ThreadPoolExecutor(max_workers=workers)
        try:
            futures = [ex.submit(self.fetch_one, s) for s in parallel]
            for fut in as_completed(futures):
                record(fut.result())
            for s in serial:
                record(self.fetch_one(s))
        except KeyboardInterrupt:
            ex.shutdown(wait=False, cancel_futures=True)
            self.store.commit()
            raise
        ex.shutdown(wait=True)
        if self.caption_retry_after:
            stats["captions_wait_seconds"] = round(self.caption_retry_after)
        elif any(YT.search(s["url"]) for s in todo) and not self.caption_wait:
            self.cooldowns.ok("captions:youtube")
        self.store.commit()
        return stats
