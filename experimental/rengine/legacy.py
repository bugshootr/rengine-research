#!/usr/bin/env python3
"""
research.py: strange minimum N surse web distincte printr-un SearXNG local
si le imparte automat in segmente gata de lipit in ChatGPT.

Comenzi:
  run             cauta, filtreaza, ordoneaza si genereaza segmentele
  queries-prompt  afiseaza un prompt pentru ChatGPT care iti genereaza query-uri
  copy            copiaza segmentele in clipboard, unul cate unul

Exemple:
  python research.py run "local LLM inference on consumer GPUs" --min 500
  python research.py run "credit ipotecar Romania 2026" --min 300 --lang ro
  python research.py run "tema" --min 500 --queries-file queries.txt --fetch-text
  python research.py copy out/2026-12-11_1630_tema
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import requests

# --------------------------------------------------------------------------
# Configurare implicita
# --------------------------------------------------------------------------

MODIFIERS = {
    "en": ["", "reddit", "forum discussion", "review", "guide", "comparison", "vs",
           "pros and cons", "experience", "study", "research paper", "statistics",
           "best", "problems", "alternatives", "case study", "explained", "tips",
           "mistakes", "faq", "benchmark", "analysis"],
    "ro": ["", "reddit", "forum", "pareri", "review", "ghid", "comparatie",
           "pro si contra", "experienta", "studiu", "statistici", "cel mai bun",
           "probleme", "alternative", "sfaturi", "greseli", "analiza", "intrebari"],
}

SITE_OPERATORS = [
    "site:reddit.com", "site:news.ycombinator.com", "site:stackexchange.com",
    "site:github.com", "site:substack.com", "site:medium.com",
    "site:wikipedia.org", "filetype:pdf",
]

BLOCKED_DOMAINS = {
    "pinterest.com", "facebook.com", "instagram.com", "tiktok.com",
    "accounts.google.com", "translate.google.com",
}
BLOCKED_URL_PATTERNS = re.compile(
    r"(/search\?|/tag/|/tags/|/login|/signin|/signup|/register|/cart|/checkout)", re.I)

# Site-uri al caror continut nu il descarcam (login obligatoriu sau termeni care interzic).
NO_FETCH_DOMAINS = {"reddit.com", "x.com", "twitter.com", "facebook.com",
                    "instagram.com", "linkedin.com", "tiktok.com"}

TRACKING_PARAMS = re.compile(r"^(utm_|fbclid|gclid|mc_|ref$|ref_src|igshid|si$|spm$)", re.I)

STOPWORDS = set("""
a an the and or of in on for to with by from at is are was be as it this that these those
how what why when which who vs about into over under can do does best top
si sau de la in pe cu din pentru ce cum care este sunt un o al ale cel cea mai fi
""".split())

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


# --------------------------------------------------------------------------
# Utilitare
# --------------------------------------------------------------------------

def fold(text: str) -> str:
    """lowercase + fara diacritice."""
    text = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def keywords(topic: str) -> list[str]:
    toks = re.findall(r"\w+", fold(topic))
    return [t for t in dict.fromkeys(toks) if len(t) >= 3 and t not in STOPWORDS]


def base_domain(host: str) -> str:
    host = host.lower().split(":")[0]
    for pre in ("www.", "m.", "old.", "new.", "mobile.", "amp."):
        if host.startswith(pre):
            host = host[len(pre):]
    return host


def domain_matches(host: str, domains: set[str]) -> bool:
    return any(host == d or host.endswith("." + d) for d in domains)


def normalize_url(url: str) -> str | None:
    try:
        p = urlsplit(url.strip())
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    host = base_domain(p.netloc)
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                             if not TRACKING_PARAMS.match(k)))
    path = re.sub(r"/+$", "", p.path) or "/"
    return urlunsplit(("https", host, path, query, ""))


def clean_url(url: str) -> str:
    """URL-ul original, fara parametri de tracking si fara #fragment (pentru afisare)."""
    try:
        p = urlsplit(url.strip())
    except ValueError:
        return url
    query = urlencode([(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                       if not TRACKING_PARAMS.match(k)])
    return urlunsplit((p.scheme, p.netloc, p.path, query, ""))


def slugify(text: str, n: int = 40) -> str:
    s = re.sub(r"[^\w]+", "_", fold(text)).strip("_")
    return s[:n] or "run"


def est_tokens(text: str) -> int:
    # aproximare conservatoare pentru text mixt (engleza, romana, URL-uri)
    return math.ceil(len(text) / 3.5)


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------
# Client SearXNG cu cache si backoff
# --------------------------------------------------------------------------

class Searx:
    def __init__(self, base_url: str, delay: float, cache_dir: Path | None,
                 cache_ttl_h: float, language: str):
        self.base = base_url.rstrip("/")
        self.delay = delay
        self.cache_dir = cache_dir
        self.cache_ttl = cache_ttl_h * 3600
        self.language = language
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "research-pipeline/1.0"
        self._last = 0.0
        self.live_requests = 0
        if cache_dir:
            cache_dir.mkdir(parents=True, exist_ok=True)

    def check(self) -> None:
        try:
            r = self.session.get(f"{self.base}/search",
                                 params={"q": "test", "format": "json"}, timeout=20)
        except requests.RequestException as e:
            sys.exit(f"Nu ma pot conecta la SearXNG la {self.base} ({e}).\n"
                     "Porneste containerul: docker compose up -d")
        if r.status_code == 403:
            sys.exit("SearXNG raspunde 403 la format=json. Verifica searxng/settings.yml "
                     "(search.formats trebuie sa contina json) si reporneste containerul.")
        r.raise_for_status()

    def _cache_path(self, params: dict) -> Path | None:
        if not self.cache_dir:
            return None
        key = hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()
        return self.cache_dir / f"{key}.json"

    def search(self, q: str, category: str, pageno: int) -> dict:
        params = {"q": q, "format": "json", "categories": category,
                  "pageno": pageno, "language": self.language, "safesearch": 0}
        cp = self._cache_path(params)
        if cp and cp.exists() and time.time() - cp.stat().st_mtime < self.cache_ttl:
            try:
                return json.loads(cp.read_text(encoding="utf-8")) | {"_cached": True}
            except (OSError, json.JSONDecodeError):
                pass

        wait = self.delay * random.uniform(0.8, 1.3) - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        self._last = time.time()
        self.live_requests += 1
        try:
            r = self.session.get(f"{self.base}/search", params=params, timeout=40)
            r.raise_for_status()
            data = r.json()
        except (requests.RequestException, ValueError) as e:
            return {"results": [], "suggestions": [], "unresponsive_engines": [],
                    "_error": str(e)}
        if cp and data.get("results"):
            cp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return data


# --------------------------------------------------------------------------
# Planificarea query-urilor
# --------------------------------------------------------------------------

class QueryPlanner:
    """Coada de query-uri: intai cele din fisier, apoi variatii automate,
    apoi sugestiile descoperite de SearXNG pe parcurs."""

    def __init__(self, topic: str, lang: str, categories: list[str],
                 extra: list[str], use_sites: bool, max_pages: int):
        self.queue: deque[tuple[str, str, int]] = deque()
        self.seen: set[tuple[str, str, int]] = set()
        self.max_pages = max_pages
        self.categories = categories

        for q in extra:
            self.add(q, "general", 1)
        for cat in categories:
            self.add(topic, cat, 1)
        for mod in MODIFIERS.get(lang, MODIFIERS["en"]):
            if mod:
                self.add(f"{topic} {mod}", "general", 1)
        if use_sites:
            for op in SITE_OPERATORS:
                self.add(f"{topic} {op}", "general", 1)
        for cat in categories:
            for page in range(2, max_pages + 1):
                self.add(topic, cat, page)

    def add(self, q: str, cat: str, page: int, front: bool = False) -> None:
        q = " ".join(q.split())
        key = (fold(q), cat, page)
        if not q or key in self.seen:
            return
        self.seen.add(key)
        (self.queue.appendleft if front else self.queue.append)((q, cat, page))

    def productive(self, q: str, cat: str, page: int, new_count: int) -> None:
        """Un query care a adus multe rezultate noi primeste si pagina urmatoare."""
        if new_count >= 8 and page < self.max_pages:
            self.add(q, cat, page + 1, front=True)

    def __bool__(self) -> bool:
        return bool(self.queue)

    def pop(self) -> tuple[str, str, int]:
        return self.queue.popleft()


# --------------------------------------------------------------------------
# Colectare, filtrare, scor
# --------------------------------------------------------------------------

class Collector:
    def __init__(self, topic: str, min_kw_hits: int, block: set[str],
                 max_per_domain: int):
        self.kw = keywords(topic)
        self.min_kw_hits = min(min_kw_hits, len(self.kw)) if self.kw else 0
        self.block = BLOCKED_DOMAINS | block
        self.max_per_domain = max_per_domain
        self.items: dict[str, dict] = {}
        self.title_keys: dict[str, str] = {}

    def _relevant(self, title: str, content: str, url: str) -> bool:
        if not self.min_kw_hits:
            return True
        text = fold(f"{title} {content} {url}")
        return sum(1 for k in self.kw if k in text) >= self.min_kw_hits

    def add(self, r: dict, query: str) -> bool:
        url = normalize_url(r.get("url", ""))
        if not url:
            return False
        host = urlsplit(url).netloc
        if domain_matches(host, self.block) or BLOCKED_URL_PATTERNS.search(url):
            return False
        title = (r.get("title") or "").strip()
        content = re.sub(r"\s+", " ", r.get("content") or "").strip()
        if not self._relevant(title, content, url):
            return False

        tkey = f"{host}|{fold(title)[:80]}"
        if url not in self.items and title and tkey in self.title_keys:
            url = self.title_keys[tkey]          # acelasi articol, alt URL

        it = self.items.get(url)
        if it is None:
            self.items[url] = {
                "url": clean_url(r.get("url", url)), "norm": url, "domain": host,
                "title": title or url, "snippet": content,
                "engines": set(r.get("engines") or [r.get("engine", "?")]),
                "searx_score": float(r.get("score") or 0),
                "queries": {query}, "published": r.get("publishedDate") or "",
            }
            if title:
                self.title_keys[tkey] = url
            return True
        it["engines"] |= set(r.get("engines") or [])
        it["queries"].add(query)
        it["searx_score"] = max(it["searx_score"], float(r.get("score") or 0))
        if len(content) > len(it["snippet"]):
            it["snippet"] = content
        return False

    def ranked(self) -> list[dict]:
        def score(it: dict) -> float:
            return (it["searx_score"]
                    + 0.6 * (len(it["queries"]) - 1)
                    + 0.25 * len(it["engines"])
                    + (0.3 if len(it["snippet"]) > 120 else 0))

        out, per_dom = [], {}
        for it in sorted(self.items.values(), key=score, reverse=True):
            d = it["domain"]
            if per_dom.get(d, 0) >= self.max_per_domain:
                continue
            per_dom[d] = per_dom.get(d, 0) + 1
            it["score"] = round(score(it), 3)
            out.append(it)
        return out


# --------------------------------------------------------------------------
# Extragere optionala de text din pagini
# --------------------------------------------------------------------------

def fetch_excerpts(items: list[dict], chars: int, workers: int) -> None:
    try:
        import trafilatura
    except ImportError:
        sys.exit("Pentru --fetch-text instaleaza: pip install trafilatura")

    sess = requests.Session()
    sess.headers["User-Agent"] = UA

    def one(it: dict) -> None:
        if domain_matches(it["domain"], NO_FETCH_DOMAINS):
            return
        try:
            r = sess.get(it["url"], timeout=15)
            if r.status_code != 200 or "html" not in r.headers.get("content-type", ""):
                return
            text = trafilatura.extract(r.text, include_comments=False,
                                       include_tables=False) or ""
            text = re.sub(r"\s+", " ", text).strip()
            if len(text) > 200:
                it["excerpt"] = text[:chars].rsplit(" ", 1)[0] + " ..."
        except Exception:
            pass

    todo = [it for it in items if not domain_matches(it["domain"], NO_FETCH_DOMAINS)]
    log(f"Descarc text din {len(todo)} pagini ({workers} in paralel)...")
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for _ in ex.map(one, todo):
            done += 1
            if done % 50 == 0:
                log(f"  {done}/{len(todo)}")
    log(f"  extrase reusite: {sum(1 for it in items if it.get('excerpt'))}")


# --------------------------------------------------------------------------
# Segmentare pentru ChatGPT
# --------------------------------------------------------------------------

def entry_text(i: int, it: dict, snippet_chars: int) -> str:
    snip = it["snippet"][:snippet_chars]
    lines = [f"[{i}] {it['title']}", f"URL: {it['url']}",
             f"Domeniu: {it['domain']}" + (f" | Data: {it['published'][:10]}"
                                            if it.get("published") else "")]
    if snip:
        lines.append(f"Fragment: {snip}")
    if it.get("excerpt"):
        lines.append(f"Extras din pagina: {it['excerpt']}")
    return "\n".join(lines)


def build_parts(items: list[dict], topic: str, question: str, mode: str,
                chunk_tokens: int, chunk_max_sources: int, snippet_chars: int) -> list[str]:
    total = len(items)
    if not total:
        return []
    entries = [entry_text(i, it, snippet_chars) for i, it in enumerate(items, 1)]

    # rezervam ~600 de tokeni pentru instructiuni
    budget = max(1500, chunk_tokens - 600)
    sizes = [est_tokens(e) + 2 for e in entries]

    def pack(tok_limit: int, src_limit: int) -> list[list[str]]:
        groups, cur, cur_tok = [], [], 0
        for e, t in zip(entries, sizes):
            if cur and (cur_tok + t > tok_limit or len(cur) >= src_limit):
                groups.append(cur)
                cur, cur_tok = [], 0
            cur.append(e)
            cur_tok += t
        if cur:
            groups.append(cur)
        return groups

    # primul pas afla numarul minim de parti; al doilea le echilibreaza,
    # ca ultima parte sa nu ramana cu 2 surse
    n_min = len(pack(budget, chunk_max_sources))
    groups = pack(min(budget, math.ceil(sum(sizes) / n_min) + max(sizes)),
                  min(chunk_max_sources, math.ceil(len(entries) / n_min)))
    if len(groups) > n_min:
        groups = pack(budget, chunk_max_sources)

    n = len(groups)
    parts = []
    first_id = 1
    for idx, g in enumerate(groups, 1):
        last_id = first_id + len(g) - 1
        rng = f"sursele [{first_id}]-[{last_id}] din {total}"
        body = "\n\n".join(g)

        if mode == "collect":
            if n == 1:
                head = (f"Mai jos ai {total} surse web despre: \"{topic}\".")
                tail = (f"Folosind sursele de mai sus, raspunde la: {question}\n"
                        "Citeaza sursele cu numarul lor, de exemplu [12]. "
                        "Daca sursele se contrazic, spune explicit unde.")
            elif idx == 1:
                head = (f"PARTEA 1/{n}. Iti trimit {total} surse web despre: \"{topic}\", "
                        f"in {n} parti. Aceasta parte contine {rng}.\n"
                        f"Pana la partea {n}/{n}, raspunde doar cu: "
                        "\"OK, am primit partea X\". Nu analiza inca.")
                tail = f"Sfarsitul partii 1/{n}. Raspunde doar cu \"OK, am primit partea 1\"."
            elif idx < n:
                head = f"PARTEA {idx}/{n} ({rng})."
                tail = (f"Sfarsitul partii {idx}/{n}. "
                        f"Raspunde doar cu \"OK, am primit partea {idx}\".")
            else:
                head = f"PARTEA {n}/{n}, ULTIMA ({rng})."
                tail = (f"Aceasta a fost ultima parte. Folosind toate cele {total} surse din "
                        f"cele {n} parti, raspunde la: {question}\n"
                        "Citeaza sursele cu numarul lor, de exemplu [12]. "
                        "Daca sursele se contrazic, spune explicit unde.")
        else:  # summarize: fiecare parte e rezumata, la final se combina
            if n == 1:
                head = f"Mai jos ai {total} surse web despre: \"{topic}\"."
                tail = (f"Folosind sursele de mai sus, raspunde la: {question}\n"
                        "Citeaza sursele cu numarul lor, de exemplu [12]. "
                        "Daca sursele se contrazic, spune explicit unde.")
            else:
                intro = ""
                if idx == 1:
                    intro = (f"Fac o cercetare despre: \"{topic}\". Iti trimit {total} surse "
                             f"in {n} parti. Intrebarea finala va fi: {question}\n\n")
                head = f"{intro}PARTEA {idx}/{n} ({rng})."
                tail = ("Pentru aceasta parte: extrage informatiile relevante pentru "
                        "intrebarea finala, ca lista de puncte scurte, fiecare cu sursa "
                        "citata ca [numar]. Noteaza contradictiile dintre surse. "
                        "Ignora sursele irelevante. Maxim 350 de cuvinte.")
                if idx == n:
                    tail += ("\n\nApoi, fiind ultima parte, combina punctele extrase din "
                             f"TOATE cele {n} parti si raspunde complet la: {question}\n"
                             "Pastreaza citarile [numar].")

        parts.append(f"{head}\n\n{body}\n\n{tail}\n")
        first_id = last_id + 1
    return parts


# --------------------------------------------------------------------------
# Comenzi
# --------------------------------------------------------------------------

def cmd_run(a: argparse.Namespace) -> None:
    extra = []
    if a.queries_file:
        extra = [l.strip() for l in Path(a.queries_file).read_text(encoding="utf-8")
                 .splitlines() if l.strip() and not l.strip().startswith("#")]
        log(f"Query-uri din fisier: {len(extra)}")

    cats = [c.strip() for c in a.categories.split(",") if c.strip()]
    sx = Searx(a.searx, a.delay, None if a.no_cache else Path(a.cache_dir),
               a.cache_ttl, a.search_lang)
    sx.check()

    planner = QueryPlanner(a.topic, a.lang, cats, extra, not a.no_sites, a.max_pages)
    col = Collector(a.topic, a.min_keyword_hits,
                    {d.strip().lower() for d in a.block.split(",") if d.strip()},
                    a.max_per_domain)
    target = math.ceil(a.min * a.overshoot)

    log(f"Tinta: minimum {a.min} surse (colectez ~{target} candidati ca sa pot alege "
        f"cele mai bune). Maxim {a.max_queries} query-uri.")
    queries_done, empty_streak, backoffs = 0, 0, 0
    t0 = time.time()

    while planner and queries_done < a.max_queries:
        q, cat, page = planner.pop()
        data = sx.search(q, cat, page)
        queries_done += 1
        results = data.get("results") or []
        new = sum(col.add(r, q) for r in results)
        planner.productive(q, cat, page, new)
        for s in (data.get("suggestions") or [])[:a.suggestions_per_query]:
            planner.add(s, "general", 1)

        bad = [e[0] if isinstance(e, list) else str(e)
               for e in data.get("unresponsive_engines") or []]
        tag = "cache" if data.get("_cached") else "live"
        ranked_n = len(col.ranked())
        log(f"[{queries_done:3}] {tag:5} {cat:8} p{page} +{new:3} nou | "
            f"selectabile {ranked_n:4}/{a.min} | {q[:60]}"
            + (f" | motoare cu probleme: {', '.join(bad)}" if bad else "")
            + (f" | eroare: {data['_error'][:60]}" if data.get("_error") else ""))

        if ranked_n >= target:
            break
        if not results and not data.get("_cached"):
            empty_streak += 1
            if empty_streak >= 3:
                backoffs += 1
                if backoffs > 3:
                    log("Prea multe raspunsuri goale la rand. Probabil esti blocat pe "
                        "majoritatea motoarelor. Ma opresc cu ce am strans.")
                    break
                pause = 90 * backoffs
                log(f"3 raspunsuri goale la rand. Pauza {pause}s...")
                time.sleep(pause)
                empty_streak = 0
        else:
            empty_streak = 0

    ranked = col.ranked()
    selected = ranked[:max(a.min, min(len(ranked), a.max_sources or a.min))]
    log(f"\nGata in {time.time() - t0:.0f}s: {queries_done} query-uri "
        f"({sx.live_requests} live), {len(col.items)} URL-uri unice, "
        f"{len(selected)} surse selectate.")
    if len(selected) < a.min:
        log(f"ATENTIE: am gasit doar {len(selected)} din minimum {a.min}. "
            "Variante: --max-queries mai mare, --queries-file cu query-uri de la ChatGPT, "
            "--min-keyword-hits 0, --max-per-domain mai mare.")

    if a.fetch_text and selected:
        fetch_excerpts(selected, a.excerpt_chars, a.fetch_workers)

    out = Path(a.out) / f"{datetime.now():%Y-%m-%d_%H%M%S}_{slugify(a.topic)}"
    (out / "chatgpt").mkdir(parents=True, exist_ok=True)
    for old in (out / "chatgpt").glob("part_*.md"):
        old.unlink()

    with open(out / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "score", "title", "url", "domain", "engines", "hits",
                    "published", "snippet", "excerpt"])
        for i, it in enumerate(selected, 1):
            w.writerow([i, it["score"], it["title"], it["url"], it["domain"],
                        ";".join(sorted(it["engines"])), len(it["queries"]),
                        it["published"], it["snippet"], it.get("excerpt", "")])
    with open(out / "results.json", "w", encoding="utf-8") as f:
        json.dump([{**{k: v for k, v in it.items() if k not in ("engines", "queries")},
                    "engines": sorted(it["engines"]), "queries": sorted(it["queries"]),
                    "id": i} for i, it in enumerate(selected, 1)],
                  f, ensure_ascii=False, indent=1)

    parts = build_parts(selected, a.topic, a.question or a.topic, a.mode,
                        a.chunk_tokens, a.chunk_max_sources, a.snippet_chars)
    for i, p in enumerate(parts, 1):
        (out / "chatgpt" / f"part_{i:02d}.md").write_text(p, encoding="utf-8")

    log(f"Fisiere in: {out}\n  results.csv, results.json\n"
        f"  chatgpt/part_01.md ... part_{len(parts):02d}.md "
        f"(~{a.chunk_tokens} tokeni per parte, mod: {a.mode})\n"
        f"Pentru lipit in ChatGPT: python {Path(sys.argv[0]).name} copy \"{out}\"")


def cmd_copy(a: argparse.Namespace) -> None:
    d = Path(a.folder)
    d = d / "chatgpt" if (d / "chatgpt").is_dir() else d
    parts = sorted(d.glob("part_*.md"))
    if not parts:
        sys.exit(f"Nu am gasit part_*.md in {d}")
    if shutil.which("termux-clipboard-set"):
        # Android (Termux): cere aplicatia Termux:API si pkg install termux-api
        def copy_text(text: str) -> None:
            subprocess.run(["termux-clipboard-set"], input=text.encode("utf-8"), check=True)
    else:
        try:
            import pyperclip
        except ImportError:
            sys.exit("Instaleaza: pip install pyperclip (pe Linux ai nevoie si de xclip sau wl-clipboard)")
        copy_text = pyperclip.copy
    start = max(1, a.start)
    for i, p in enumerate(parts, 1):
        if i < start:
            continue
        text = p.read_text(encoding="utf-8")
        copy_text(text)
        print(f"Partea {i}/{len(parts)} e in clipboard ({len(text):,} caractere, "
              f"~{est_tokens(text):,} tokeni). Lipeste in ChatGPT.")
        if i < len(parts):
            try:
                input("Enter pentru partea urmatoare (Ctrl+C ca sa opresti)... ")
            except (KeyboardInterrupt, EOFError):
                print(f"\nOprit. Reiei cu: --start {i + 1}")
                return
    print("Toate partile au fost copiate.")


def cmd_queries_prompt(a: argparse.Namespace) -> None:
    print(f"""Lipeste textul de mai jos in ChatGPT, apoi salveaza raspunsul in queries.txt
si ruleaza: python {Path(sys.argv[0]).name} run "{a.topic}" --queries-file queries.txt
------------------------------------------------------------------------
Genereaza {a.n} query-uri de cautare web diverse pentru a gasi cat mai multe surse
distincte si valoroase despre: "{a.topic}".
Reguli:
- un query pe linie, fara numerotare, fara ghilimele, fara alt text
- acopera subteme, unghiuri diferite, termeni tehnici, sinonime, intrebari concrete
- include si query-uri in engleza, chiar daca tema e in romana
- aproximativ 20% sa contina site:reddit.com, site:news.ycombinator.com sau site:stackexchange.com
- cateva cu filetype:pdf pentru studii si rapoarte
- fara query-uri aproape identice
------------------------------------------------------------------------""")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="cauta si genereaza segmentele")
    r.add_argument("topic", help="tema cercetarii (folosita si ca query de baza)")
    r.add_argument("--min", type=int, default=500, help="numar minim de surse (implicit 500)")
    r.add_argument("--max-sources", type=int, default=0,
                   help="limita superioara de surse in output (implicit = --min)")
    r.add_argument("--question", default="", help="intrebarea finala pentru ChatGPT "
                   "(implicit = tema)")
    r.add_argument("--queries-file", help="fisier cu query-uri suplimentare, unul pe linie")
    r.add_argument("--lang", choices=sorted(MODIFIERS), default="en",
                   help="limba variatiilor automate de query (implicit en)")
    r.add_argument("--search-lang", default="all",
                   help="limba rezultatelor in SearXNG: all, en, ro... (implicit all)")
    r.add_argument("--categories", default="general,science,news",
                   help="categorii SearXNG (implicit general,science,news)")
    r.add_argument("--no-sites", action="store_true",
                   help="fara query-uri cu site: (reddit, HN, stackexchange etc.)")
    r.add_argument("--max-queries", type=int, default=120)
    r.add_argument("--max-pages", type=int, default=3)
    r.add_argument("--suggestions-per-query", type=int, default=3)
    r.add_argument("--overshoot", type=float, default=1.4,
                   help="colecteaza min*overshoot candidati inainte de selectie (implicit 1.4)")
    r.add_argument("--min-keyword-hits", type=int, default=1,
                   help="cate cuvinte-cheie din tema trebuie sa apara in rezultat (0 = oprit)")
    r.add_argument("--max-per-domain", type=int, default=8)
    r.add_argument("--block", default="", help="domenii suplimentare de exclus, separate prin virgula")
    r.add_argument("--fetch-text", action="store_true",
                   help="descarca si extrage text din pagini (pip install trafilatura)")
    r.add_argument("--excerpt-chars", type=int, default=800)
    r.add_argument("--fetch-workers", type=int, default=8)
    r.add_argument("--mode", choices=["summarize", "collect"], default="summarize",
                   help="summarize: ChatGPT rezuma fiecare parte, apoi combina (recomandat); "
                        "collect: ChatGPT doar confirma partile si raspunde la final")
    r.add_argument("--chunk-tokens", type=int, default=8000,
                   help="marimea maxima a unei parti, in tokeni estimati (implicit 8000)")
    r.add_argument("--chunk-max-sources", type=int, default=100,
                   help="maxim surse per parte (implicit 100)")
    r.add_argument("--snippet-chars", type=int, default=300)
    r.add_argument("--delay", type=float, default=4.0,
                   help="secunde intre query-uri live (implicit 4)")
    r.add_argument("--searx", default="http://localhost:8888")
    r.add_argument("--cache-dir", default=".cache/searx")
    r.add_argument("--cache-ttl", type=float, default=72, help="ore (implicit 72)")
    r.add_argument("--no-cache", action="store_true")
    r.add_argument("--out", default="out")
    r.set_defaults(func=cmd_run)

    c = sub.add_parser("copy", help="copiaza partile in clipboard, pe rand")
    c.add_argument("folder", help="folderul rulării (out/...) sau subfolderul chatgpt")
    c.add_argument("--start", type=int, default=1, help="de la ce parte incepi")
    c.set_defaults(func=cmd_copy)

    q = sub.add_parser("queries-prompt", help="prompt pentru ChatGPT care genereaza query-uri")
    q.add_argument("topic")
    q.add_argument("-n", type=int, default=40)
    q.set_defaults(func=cmd_queries_prompt)

    a = p.parse_args()
    if getattr(a, "min", 1) < 1:
        sys.exit("--min trebuie sa fie cel putin 1")
    a.func(a)


if __name__ == "__main__":
    main()
