"""Surse academice gratuite, fara cheie si fara email (OpenAlex, arXiv, Semantic Scholar,
Crossref). Numarul de citari ramane doar in payload: nu intra in scorul de calitate."""
from __future__ import annotations

import contextlib
import dataclasses
import re
import time
import xml.etree.ElementTree as ET

from .. import credentials, ratelimit
from ..apistate import ApiState, query_key
from .base import RawResult, SearchOutcome, Source, failure_outcome
from ..util import keywords


class _Academic(Source):
    kind = "academic"
    supports_pages = True

    def __init__(self, cfg: dict, http, store=None, state: ApiState | None = None):
        s = cfg["sources"]
        self.http, self.store = http, store
        self.n = int(s.get("academic_per_query", 25))
        self.delay = float(s.get("academic_delay", 3.0))
        self.cfg = s
        self.state = state or ApiState(cfg)
        self.cache_on = bool(s.get("academic_cache", False))      # cache persistent intre rulari
        self.ttl = float(s.get("academic_cache_days", 14)) * 86400
        self.guard = bool(s.get("api_budget_guard", False))       # nu cere cand bugetul zilnic e 0
        self.reserve = float(s.get("api_budget_reserve", 0.0))
        self.stale_ok = bool(s.get("academic_stale_on_rate_limit", True))   # cache expirat > nimic
        self.use_limiter = bool(s.get("provider_limiter", True))
        self._limiter = None
        self.last_failure: SearchOutcome | None = None

    @property
    def page_size(self) -> int:
        return self.n

    def _headers(self) -> dict | None:
        return None

    def _slot(self, interval: float):
        """Ritmul minim si o singura cerere in zbor, comune tuturor proceselor (arXiv: o cerere
        la 3 s, o conexiune). Nu face nimic daca `provider_limiter = false`."""
        if not self.use_limiter:
            return contextlib.nullcontext()
        if self._limiter is None:
            self._limiter = ratelimit.ProviderLimiter(
                {"sources": self.cfg}, clock=getattr(self.http, "clock", time.time),
                sleep=getattr(self.http, "sleep", time.sleep))
        return self._limiter.slot(self.name, interval)

    def _get_json(self, url: str, params: dict, interval: float, op: str = "search"):
        with self._slot(interval):
            data, f = self.http.get_json(url, params=params, interval=interval,
                                         headers=self._headers(), retry_rate_limited=False)
        self.state.record(self.name, "live", f.status, f.headers, op)
        return data, f

    def _get(self, url: str, params: dict, interval: float, op: str = "search"):
        with self._slot(interval):
            f = self.http.get(url, params=params, interval=interval, headers=self._headers(),
                              retry_rate_limited=False)
        self.state.record(self.name, "live", f.status, f.headers, op)
        return f

    def _stale(self, key: str, out: SearchOutcome) -> SearchOutcome:
        """Furnizor limitat sau cu buget epuizat: un raspuns vechi din cache e mai bun decat
        nimic. `error`/`kind` raman pe rezultat, ca motorul sa porneasca totusi pauza."""
        if not (self.cache_on and self.stale_ok and out.kind == ratelimit.RATE_LIMITED):
            return out
        hit = self.state.cache_get(key, None)
        if hit is None:
            return out
        self.state.record(self.name, "cache")
        out.results = [RawResult(**r) for r in hit["results"]]
        out.cached = True
        return out

    def cost(self, op: str) -> float:
        """Creditele pe care le costa o cerere de felul `op` (0 = furnizor fara credite)."""
        return 0.0

    def _guard(self, op: str = "search") -> float:
        """Secunde pana la resetul bugetului zilnic, daca creditele ramase nu mai ajung pentru
        cererea urmatoare (nu se trimite o cerere care ar primi 429). 0 = putem cere."""
        wait = (self.state.exhausted_for(self.name, self.reserve, self.cost(op))
                if self.guard else 0.0)
        if wait:
            self.state.record(self.name, "guard")
        return wait

    def search(self, query: str, page: int = 1) -> SearchOutcome:
        key = query_key(self.name, query, page, size=self.page_size)
        if self.cache_on:
            hit = self.state.cache_get(key, self.ttl)
            if hit is not None:
                self.state.record(self.name, "cache")
                return SearchOutcome(results=[RawResult(**r) for r in hit["results"]], cached=True)
        wait = self._guard()
        if wait:
            return self._stale(key, SearchOutcome(error="daily_budget_exhausted",
                                                  kind=ratelimit.RATE_LIMITED, retry_after=wait))
        out = self._search(query, page)
        if out.error:
            return self._stale(key, out)
        if self.cache_on and not out.error:
            self.state.cache_put(key, self.name, {"results": [dataclasses.asdict(r)
                                                              for r in out.results]})
        return out

    def _search(self, query: str, page: int) -> SearchOutcome:  # pragma: no cover
        raise NotImplementedError


class OpenAlex(_Academic):
    name = "openalex"
    FIELDS = ("id,doi,display_name,publication_date,abstract_inverted_index,primary_location,"
              "authorships,referenced_works,cited_by_count,type,open_access,best_oa_location")

    @property
    def base(self):
        return self.cfg.get("openalex_url", "https://api.openalex.org").rstrip("/")

    @property
    def page_size(self) -> int:
        return int(self.cfg.get("openalex_per_page", 0) or self.n)       # maxim 100

    def cost(self, op: str) -> float:
        """Credite OpenAlex (masurat pe cheie gratuita: cautare 10, lista/filtru 1; per_page 100
        costa cat 25). Se foloseste costul observat la ultima cerere reusita, apoi valoarea din
        configuratie."""
        seen = self.state.last_cost(self.name, op)
        if seen:
            return seen
        return float(self.cfg.get("openalex_list_cost" if op == "list" else "openalex_search_cost",
                                  1 if op == "list" else 10))

    def _headers(self):
        """Cheia merge in antetul Authorization, niciodata in URL (ca sa nu ajunga in loguri)."""
        if not self.cfg.get("openalex_use_key", True):
            return None
        key = credentials.get(self.cfg.get("openalex_key_env", "OPENALEX_API_KEY"))
        return {"Authorization": f"Bearer {key}"} if key else None

    @staticmethod
    def abstract(inv: dict | None) -> str:
        if not inv:
            return ""
        pos = []
        for word, idxs in inv.items():
            for i in idxs:
                pos.append((i, word))
        return " ".join(w for _, w in sorted(pos))

    def _to_result(self, w: dict, rank: int) -> RawResult | None:
        loc = w.get("primary_location") or {}
        url = w.get("doi") or loc.get("landing_page_url") or w.get("id")
        if not url:
            return None
        authors = ", ".join((a.get("author") or {}).get("display_name", "")
                            for a in (w.get("authorships") or [])[:6])
        src = (loc.get("source") or {}).get("display_name", "")
        oa = w.get("best_oa_location") or {}
        oa_url = oa.get("pdf_url") or oa.get("landing_page_url") or \
            (w.get("open_access") or {}).get("oa_url") or ""
        return RawResult(url=url, title=w.get("display_name") or "",
                         snippet=self.abstract(w.get("abstract_inverted_index"))[:1500],
                         published=w.get("publication_date") or "", author=authors,
                         rank=rank, engines=["openalex"], source_type="academic",
                         payload={"openalex_id": w.get("id"), "venue": src,
                                  "type": w.get("type"), "cited_by_count": w.get("cited_by_count"),
                                  "doi": w.get("doi"), "oa_url": oa_url},
                         refs=list(w.get("referenced_works") or [])[:60])

    def _search(self, query: str, page: int = 1) -> SearchOutcome:
        data, f = self._get_json(f"{self.base}/works", {
            "search": query, "per-page": self.page_size, "page": page, "select": self.FIELDS},
            self.delay)
        if data is None:
            return failure_outcome(f)
        res = [self._to_result(w, i) for i, w in enumerate(data.get("results") or [], 1)]
        return SearchOutcome(results=[r for r in res if r])

    def resolve(self, ids: list[str]) -> list[RawResult]:
        """Snowballing: transforma ID-uri OpenAlex (W...) in rezultate."""
        out, self.last_failure = [], None
        ids = [i.rsplit("/", 1)[-1] for i in ids if i]
        for k in range(0, len(ids), 100):   # filtrul OR accepta pana la 100 de valori
            wait = self._guard("list")
            if wait:
                self.last_failure = SearchOutcome(error="daily_budget_exhausted",
                                                  kind=ratelimit.RATE_LIMITED, retry_after=wait)
                break
            chunk = ids[k:k + 100]
            data, f = self._get_json(f"{self.base}/works", {
                "filter": "openalex_id:" + "|".join(chunk), "per-page": 100,
                "select": self.FIELDS}, self.delay, op="list")
            if data is None:
                self.last_failure = failure_outcome(f)
                break
            out += [r for r in (self._to_result(w, i) for i, w in
                                enumerate(data.get("results") or [], 1)) if r]
        return out


class Arxiv(_Academic):
    name = "arxiv"
    NS = {"a": "http://www.w3.org/2005/Atom"}

    ID_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arxiv[:.]|^)((?:[a-z\-]+(?:\.[a-z]{2})?/\d{7})"
                       r"|\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?$", re.I)

    def _entries(self, root, out: SearchOutcome) -> None:
        for i, e in enumerate(root.findall("a:entry", self.NS), 1):
            url = (e.findtext("a:id", "", self.NS) or "").strip()
            if not url or "/api/errors" in url:       # id_list invalid: arXiv intoarce o intrare-eroare
                continue
            pdf = next((l.get("href") for l in e.findall("a:link", self.NS)
                        if l.get("title") == "pdf"), "")
            out.results.append(RawResult(
                url=url, title=" ".join((e.findtext("a:title", "", self.NS) or "").split()),
                snippet=" ".join((e.findtext("a:summary", "", self.NS) or "").split())[:1500],
                published=e.findtext("a:published", "", self.NS) or "",
                author=", ".join(a.findtext("a:name", "", self.NS)
                                 for a in e.findall("a:author", self.NS)[:6]),
                rank=i, engines=["arxiv"], source_type="academic",
                payload={"arxiv_id": url, "oa_url": pdf}))

    def resolve(self, ids: list[str]) -> list[RawResult]:
        """Mai multe lucrari intr-o singura cerere (`id_list`), nu cate una. Accepta id-uri
        arXiv goale (2101.00001, cs/0101001), `arXiv:ID` sau URL-uri arxiv.org/abs/..;
        pana la 100 pe cerere."""
        out, self.last_failure = SearchOutcome(), None
        clean: list[str] = []
        for i in ids:
            m = self.ID_RE.search((i or "").strip())
            if m and m.group(1) not in clean:
                clean.append(m.group(1))
        for k in range(0, len(clean), 100):
            wait = self._guard()
            if wait:
                self.last_failure = SearchOutcome(error="daily_budget_exhausted",
                                                  kind=ratelimit.RATE_LIMITED, retry_after=wait)
                break
            chunk = clean[k:k + 100]
            f = self._get(self.cfg.get("arxiv_url", "https://export.arxiv.org/api/query"),
                          {"id_list": ",".join(chunk), "max_results": len(chunk)},
                          max(self.delay, 3.0), op="list")
            if not f.ok:
                self.last_failure = failure_outcome(f)
                break
            try:
                self._entries(ET.fromstring(f.content), out)
            except ET.ParseError:
                self.last_failure = SearchOutcome(error="bad_xml")
                break
        return out.results

    def _search(self, query: str, page: int = 1) -> SearchOutcome:
        # arXiv cere toti termenii (AND): prea multi => zero rezultate; pastram primii 4
        kws = keywords(re.sub(r"\b(site|filetype):\S+", "", query))[:4]
        if not kws:
            return SearchOutcome()
        sq = " AND ".join(f"all:{k}" for k in kws)
        f = self._get(self.cfg.get("arxiv_url", "https://export.arxiv.org/api/query"),
                      {"search_query": sq, "start": (page - 1) * self.n, "max_results": self.n},
                      max(self.delay, 3.0))
        if not f.ok:
            return failure_outcome(f)
        try:
            root = ET.fromstring(f.content)
        except ET.ParseError:
            return SearchOutcome(error="bad_xml")
        out = SearchOutcome()
        self._entries(root, out)
        return out


class SemanticScholar(_Academic):
    """Semantic Scholar Graph API. Fara cheie, toti utilizatorii anonimi impart un singur grup
    de cereri si 429 apare des, chiar la prima cerere; cu cheie gratuita limita personala e de
    1 cerere/secunda (documentatia S2). Cheia (`SEMANTIC_SCHOLAR_API_KEY`, din mediu sau .env)
    merge in antetul `x-api-key`, niciodata in URL. Un 429 se reia in client de cateva ori, cu
    pauze scurte exponentiale (sau `Retry-After` daca e mic); doar daca tot esueaza, motorul
    porneste pauza furnizorului (proportionala, vezi `ratelimit.DEFAULT_BACKOFF`)."""
    name = "semanticscholar"

    def _key(self) -> str:
        return credentials.get(self.cfg.get("semanticscholar_key_env", "SEMANTIC_SCHOLAR_API_KEY"))

    def _headers(self):
        key = self._key()
        return {"x-api-key": key} if key else None

    def _interval(self) -> float:
        """Cu cheie: 1 cerere/s (+marja). Fara cheie: grup comun, mai rar."""
        if self._key():
            return max(float(self.cfg.get("semanticscholar_keyed_interval", 1.1)), 1.1)
        return max(self.delay, float(self.cfg.get("semanticscholar_anon_interval", 3.0)))

    def _get_json(self, url: str, params: dict, interval: float, op: str = "search"):
        retries = int(self.cfg.get("semanticscholar_retries", 3))
        cap = float(self.cfg.get("semanticscholar_retry_cap", 20))
        sleep = getattr(self.http, "sleep", time.sleep)
        for attempt in range(retries + 1):
            data, f = super()._get_json(url, params, interval, op)
            if data is not None or f.status != 429 or attempt == retries:
                return data, f
            wait = ratelimit.wait_from_headers(f.headers)
            wait = min(2.0 ** (attempt + 1), cap) if wait is None else wait
            if wait > cap:          # serviciul cere o pauza lunga: o decide motorul, nu noi
                return data, f
            sleep(wait)
        return data, f

    def _search(self, query: str, page: int = 1) -> SearchOutcome:
        base = self.cfg.get("semanticscholar_url", "https://api.semanticscholar.org/graph/v1")
        data, f = self._get_json(base.rstrip("/") + "/paper/search", {
            "query": query, "limit": self.n, "offset": (page - 1) * self.n,
            "fields": "title,abstract,url,year,publicationDate,externalIds,venue,authors"},
            self._interval())
        if data is None:
            return failure_outcome(f)
        out = SearchOutcome()
        for i, p in enumerate(data.get("data") or [], 1):
            doi = (p.get("externalIds") or {}).get("DOI")
            url = f"https://doi.org/{doi}" if doi else p.get("url")
            if not url:
                continue
            out.results.append(RawResult(
                url=url, title=p.get("title") or "", snippet=(p.get("abstract") or "")[:1500],
                published=p.get("publicationDate") or str(p.get("year") or ""),
                author=", ".join(a.get("name", "") for a in (p.get("authors") or [])[:6]),
                rank=i, engines=["semanticscholar"], source_type="academic",
                payload={"paperId": p.get("paperId"), "venue": p.get("venue")}))
        return out


class Crossref(_Academic):
    name = "crossref"

    def _search(self, query: str, page: int = 1) -> SearchOutcome:
        base = self.cfg.get("crossref_url", "https://api.crossref.org").rstrip("/")
        data, f = self._get_json(base + "/works", {
            "query": query, "rows": self.n, "offset": (page - 1) * self.n,
            "select": "DOI,title,abstract,URL,issued,author,container-title,type,reference"},
            self.delay)
        if data is None:
            return failure_outcome(f)
        out = SearchOutcome()
        for i, w in enumerate((data.get("message") or {}).get("items") or [], 1):
            doi = w.get("DOI")
            url = f"https://doi.org/{doi}" if doi else w.get("URL")
            if not url:
                continue
            parts = ((w.get("issued") or {}).get("date-parts") or [[None]])[0]
            pub = "-".join(f"{p:02d}" if j else str(p) for j, p in enumerate(parts) if p)
            abstract = re.sub(r"<[^>]+>", " ", w.get("abstract") or "")
            refs = [f"https://doi.org/{r['DOI']}" for r in (w.get("reference") or [])
                    if r.get("DOI")][:60]
            out.results.append(RawResult(
                url=url, title=" ".join(w.get("title") or []),
                snippet=" ".join(abstract.split())[:1500], published=pub,
                author=", ".join(" ".join(filter(None, [a.get("given"), a.get("family")]))
                                 for a in (w.get("author") or [])[:6]),
                rank=i, engines=["crossref"], source_type="academic",
                payload={"doi": doi, "venue": " ".join(w.get("container-title") or []),
                         "type": w.get("type")}, refs=refs))
        return out


ACADEMIC = {c.name: c for c in (OpenAlex, Arxiv, SemanticScholar, Crossref)}
