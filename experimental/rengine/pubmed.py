"""EXPERIMENTAL: rezumate PubMed prin API-ul oficial NCBI (E-utilities, efetch).

Pagina PubMed cere cookie-uri si nu o ocolim; API-ul este calea oferita de NCBI pentru programe.
Reguli NCBI respectate: cel mult 3 cereri/secunda fara cheie (aici: loturi de PMID, o cerere la
0.4 s), peste ~200 ID-uri s-ar cere POST (lotul e plafonat la 200). `tool` se trimite mereu;
`email` doar daca utilizatorul il pune in config (implicit gol). Rezumatele pot fi protejate de
drepturi de autor: se folosesc pentru cercetare personala, cu trimitere la sursa.

Ce se intoarce este DOAR REZUMATUL, niciodata textul integral."""
from __future__ import annotations

import json
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
from contextlib import contextmanager

from . import ratelimit
from .ratelimit import Cooldowns, state_path

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
MAX_BATCH = 200
_URL = re.compile(r"^https?://(?:pubmed\.ncbi\.nlm\.nih\.gov/|(?:www\.)?ncbi\.nlm\.nih\.gov/"
                  r"(?:m/)?pubmed/)([1-9]\d{0,8})/?(?:[?#]|$)", re.I)
_MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}

ABSTRACT_REASON = "doar_rezumat"
# esecuri dupa care merita cerut din nou (lipsa rezumatului sau a articolului nu se repeta)
RETRY_REASONS = ("text_scurt", "fara_text", "pagina_blocaj", "rate_limited_ncbi",
                 "pubmed_eroare", "pubmed_raspuns_invalid")


def pmid_of(url: str) -> str | None:
    m = _URL.match(url or "")
    return m.group(1) if m else None


class BadResponse(ValueError):
    pass


def _text(el) -> str:
    return " ".join("".join(el.itertext()).split()) if el is not None else ""


def _date(node) -> str:
    if node is None:
        return ""
    year = _text(node.find("Year"))
    if not year:
        m = re.search(r"(19|20)\d\d", _text(node.find("MedlineDate")))
        return f"{m.group(0)}-01-01" if m else ""
    mo = _text(node.find("Month"))
    month = int(mo) if mo.isdigit() else _MONTHS.get(mo[:3].lower(), 1)
    day = _text(node.find("Day"))
    return f"{year}-{month:02d}-{int(day) if day.isdigit() else 1:02d}"


def _record(art) -> dict | None:
    """Un articol sau un capitol de carte. PMID-ul se ia numai din locul propriu: listele de
    referinte si corectiile contin PMID-urile ALTOR articole."""
    book = art.tag == "PubmedBookArticle"
    root = art.find("BookDocument" if book else "MedlineCitation")
    if root is None:
        return None
    pmid = _text(root.find("PMID"))
    body = root if book else root.find("Article")
    if not pmid or body is None:
        return None
    sections = []
    for t in body.findall("Abstract/AbstractText"):
        s = _text(t)
        if s:
            sections.append({"label": t.get("Label") or "", "category": t.get("NlmCategory") or "",
                             "text": s})
    authors = []
    for a in body.findall("AuthorList/Author"):
        name = _text(a.find("CollectiveName")) or \
            f"{_text(a.find('LastName'))} {_text(a.find('ForeName'))}".strip()
        if name:
            authors.append(name)
    ids = {}
    for i in art.findall(("PubmedBookData" if book else "PubmedData") + "/ArticleIdList/ArticleId"):
        ids[i.get("IdType")] = _text(i)
    types = [_text(p) for p in body.findall("PublicationTypeList/PublicationType")]
    notices = sorted({c.get("RefType") for c in root.findall("CommentsCorrectionsList/CommentsCorrections")
                      if c.get("RefType") in ("RetractionIn", "ExpressionOfConcernIn", "ErratumIn")})
    journal = body.find("Journal")
    issue = journal.find("JournalIssue") if journal is not None else None
    return {
        "pmid": pmid,
        "title": _text(body.find("ArticleTitle")) or _text(body.find("Book/BookTitle")),
        "sections": sections, "authors": authors,
        "journal": _text(journal.find("Title")) if journal is not None else "",
        "volume": _text(issue.find("Volume")) if issue is not None else "",
        "issue": _text(issue.find("Issue")) if issue is not None else "",
        "pages": _text(body.find("Pagination/MedlinePgn")),
        "date": _date(issue.find("PubDate") if issue is not None else body.find("Book/PubDate")),
        "doi": ids.get("doi", ""), "pmcid": ids.get("pmc", ""),
        "publication_types": types, "language": _text(body.find("Language")),
        "notices": notices,
        "retracted": "RetractionIn" in notices or "Retracted Publication" in types,
        "xml": ET.tostring(art, encoding="unicode"),
    }


def parse(data: bytes) -> dict[str, dict]:
    try:
        root = ET.fromstring(data)
    except ET.ParseError as e:
        raise BadResponse(f"XML invalid: {e}") from e
    if root.tag != "PubmedArticleSet":
        raise BadResponse(f"raspuns neasteptat: <{root.tag}>")
    out = {}
    for art in root:
        if art.tag in ("PubmedArticle", "PubmedBookArticle"):
            r = _record(art)
            if r:
                out[r["pmid"]] = r
    return out


def abstract_text(record: dict) -> str:
    """Sectiunile rezumatului, cu etichetele lor."""
    return "\n\n".join(f"{s['label']}: {s['text']}" if s["label"] else s["text"]
                       for s in record["sections"])


class PubMed:
    def __init__(self, cfg: dict, http, clock=time.time):
        s = cfg.get("sources", {})
        self.http, self.clock = http, clock
        self.batch = max(1, min(MAX_BATCH, int(s.get("pubmed_batch", MAX_BATCH))))
        self.tool = str(s.get("ncbi_tool", "rengine-research"))
        self.email = str(s.get("ncbi_email", ""))
        self.ttl = float(s.get("pubmed_cache_days", 30)) * 86400
        self.cooldowns = Cooldowns(cfg, clock)
        self.path = state_path(cfg).with_name("articles.db")      # comun tuturor bazelor
        with self._db() as db:
            db.execute("CREATE TABLE IF NOT EXISTS pubmed(pmid TEXT PRIMARY KEY, fetched REAL, "
                       "record TEXT)")
        self.requests = 0

    @contextmanager
    def _db(self):
        db = sqlite3.connect(self.path, timeout=30)
        try:
            with db:
                yield db
        finally:
            db.close()

    def _cached(self, pmids: list[str]) -> dict:
        out, now = {}, self.clock()
        with self._db() as db:
            for p in pmids:
                row = db.execute("SELECT fetched, record FROM pubmed WHERE pmid=?", (p,)).fetchone()
                if not row:
                    continue
                ttl = self.ttl if row[1] else min(self.ttl, 86400)   # "negasit": o zi
                if now - row[0] < ttl:
                    out[p] = (json.loads(row[1]) if row[1] else None, row[0])
        return out

    def fetch(self, pmids) -> tuple[dict, dict]:
        """(records, errors): records[pmid] = {..., retrieved, cached} sau None daca NCBI nu are
        articolul; errors[pmid] = motiv pentru cele care raman de cerut."""
        wanted = sorted(set(pmids))
        records, errors = {}, {}
        for p, (rec, when) in self._cached(wanted).items():
            records[p] = dict(rec, retrieved=when, cached=True) if rec else None
        missing = [p for p in wanted if p not in records]
        for i in range(0, len(missing), self.batch):
            chunk = missing[i:i + self.batch]
            if self.cooldowns.remaining("ncbi"):
                errors.update(dict.fromkeys(chunk, "rate_limited_ncbi"))
                continue
            params = {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml", "tool": self.tool}
            if self.email:
                params["email"] = self.email
            self.requests += 1
            f = self.http.request("GET", EFETCH, params=params, interval=0.4, timeout=40)
            after = (f.headers or {}).get("retry-after")
            if f.status == 429 or (f.status == 503 and after):
                self.cooldowns.hit("ncbi", ratelimit.retry_after_seconds(
                    after))
                errors.update(dict.fromkeys(chunk, "rate_limited_ncbi"))
                continue
            if not f.ok:
                errors.update(dict.fromkeys(chunk, "pubmed_eroare"))
                continue
            try:
                got = parse(f.content)
            except BadResponse:
                errors.update(dict.fromkeys(chunk, "pubmed_raspuns_invalid"))
                continue
            self.cooldowns.ok("ncbi")
            now = self.clock()
            with self._db() as db:
                for p in chunk:           # numai ID-urile cerute; altele se ignora
                    rec = got.get(p)
                    records[p] = dict(rec, retrieved=now, cached=False) if rec else None
                    db.execute("INSERT OR REPLACE INTO pubmed VALUES(?,?,?)",
                               (p, now, json.dumps(rec, ensure_ascii=False) if rec else None))
        return records, errors


def document(src: dict, record: dict | None, error: str = "") -> dict:
    """Rezultatul de extragere pentru o sursa PubMed, in forma asteptata de Extractor.save."""
    res = {"source_id": src["id"], "url": src["url"], "method": "snippet"}
    if error:
        return {**res, "status": "failed", "reason": error}
    if record is None:
        return {**res, "status": "failed", "reason": "pmid_negasit"}
    meta = {k: record[k] for k in ("pmid", "title", "journal", "volume", "issue", "pages", "date",
                                   "doi", "pmcid", "publication_types", "language", "notices",
                                   "retracted")}
    meta.update(author="; ".join(record["authors"]), authors=record["authors"],
                evidence_level="abstract",
                sections=record["sections"],
                provenance={"api": "ncbi-efetch", "pmid": record["pmid"], "original_url": src["url"],
                            "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                          time.gmtime(record["retrieved"])),
                            "from_cache": record["cached"]})
    text = abstract_text(record)
    if not text:
        return {**res, "status": "failed", "reason": "fara_rezumat", "meta": meta}
    return {**res, "status": "partial", "reason": ABSTRACT_REASON, "method": "pubmed-efetch",
            "text": text, "meta": meta, "raw": record["xml"].encode("utf-8"),
            "content_type": "application/xml",
            "final_url": f"https://pubmed.ncbi.nlm.nih.gov/{record['pmid']}/"}
