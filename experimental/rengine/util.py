"""Utilitare comune: normalizare text si URL, hash, timp."""
from __future__ import annotations

import hashlib
import math
import re
import sys
import unicodedata
from datetime import datetime, timezone
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TRACKING_PARAMS = re.compile(r"^(srsltid|utm_|fbclid|gclid|mc_|ref$|ref_src|igshid|si$|spm$)", re.I)

STOPWORDS = set("""
a an the and or of in on for to with by from at is are was be as it this that these those
how what why when which who vs about into over under can do does best top your you i my we our
not no yes will would should could more most less very just than then there their them they
si sau de la in pe cu din pentru ce cum care este sunt un o al ale cel cea mai fi nu da
""".split())


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def fold(text: str) -> str:
    """lowercase + fara diacritice."""
    text = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def tokens(text: str) -> list[str]:
    return re.findall(r"\w+", fold(text))


def keywords(text: str) -> list[str]:
    return [t for t in dict.fromkeys(tokens(text)) if len(t) >= 3 and t not in STOPWORDS]


def base_domain(host: str) -> str:
    host = host.lower().split("@")[-1]
    if host.startswith("["):
        return host
    host = host.split(":")[0]
    for pre in ("www.", "m.", "old.", "new.", "mobile.", "amp."):
        if host.startswith(pre):
            host = host[len(pre):]
    return host


def registrable(host: str) -> str:
    """Aproximare pentru domeniul inregistrabil (fara lista PSL): ultimele 2 etichete,
    3 pentru sufixe de tip co.uk / com.ro."""
    parts = base_domain(host).split(".")
    if len(parts) >= 3 and parts[-2] in {"co", "com", "org", "net", "ac", "gov", "edu"} \
            and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def domain_matches(host: str, domains) -> bool:
    return any(host == d or host.endswith("." + d) for d in domains)


DOI_RESOLVERS = {"doi.org", "dx.doi.org", "oadoi.org"}


def normalize_url(url: str) -> str | None:
    """Cheia de deduplicare: https, fara www, fara tracking, fara / final, fara #."""
    try:
        p = urlsplit((url or "").strip())
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    host = base_domain(p.netloc)
    try:                        # link stricat din textul unei pagini, ex. localhost:11434`.
        port = p.port if p.port and p.port not in (80, 443) else None
    except ValueError:
        return None
    if port:
        host = f"{host}:{port}"
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                             if not TRACKING_PARAMS.match(k)))
    path = re.sub(r"/+$", "", p.path) or "/"
    # acelasi DOI pe resolvere diferite = aceeasi lucrare
    if host in DOI_RESOLVERS and path.lower().startswith("/10."):
        return "https://doi.org" + path.lower()
    return urlunsplit(("https", host, path, query, ""))


def clean_url(url: str) -> str:
    """URL-ul original, fara parametri de tracking si fara #fragment."""
    try:
        p = urlsplit(url.strip())
    except ValueError:
        return url
    query = urlencode([(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                       if not TRACKING_PARAMS.match(k)])
    return urlunsplit((p.scheme, p.netloc, p.path, query, ""))


def host_of(url: str) -> str:
    try:
        return base_domain(urlsplit(url).netloc)
    except ValueError:
        return ""


def slugify(text: str, n: int = 40) -> str:
    s = re.sub(r"[^\w]+", "_", fold(text)).strip("_")
    return s[:n] or "run"


def est_tokens(text: str) -> int:
    return math.ceil(len(text or "") / 3.5)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def scrub(t: str) -> str:
    """Textul din PDF-uri poate contine surogate singure, pe care nici SQLite, nici UTF-8 nu le
    primesc."""
    return (t or "").encode("utf-8", "replace").decode("utf-8")


def sha256_text(t: str) -> str:
    return sha256_bytes((t or "").encode("utf-8"))


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def parse_date(value) -> datetime | None:
    """Accepta ISO, YYYY-MM-DD, YYYY sau timestamp unix."""
    if value in (None, ""):
        return None
    if isinstance(value, (int, float)) or (isinstance(value, str) and value.isdigit()
                                           and len(value) >= 9):
        try:
            return datetime.fromtimestamp(float(value), tz=timezone.utc)
        except (OverflowError, OSError, ValueError):
            return None
    s = str(value).strip().replace("Z", "+00:00")
    for cand in (s, s[:19], s[:10]):
        try:
            d = datetime.fromisoformat(cand)
            return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    m = re.match(r"^(\d{4})$", s)
    if m:
        return datetime(int(m.group(1)), 7, 1, tzinfo=timezone.utc)
    return None


def log(msg: str) -> None:
    try:
        print(msg, flush=True)
    except UnicodeEncodeError:
        enc = sys.stdout.encoding or "ascii"
        print(msg.encode(enc, "replace").decode(enc), flush=True)


_ARXIV_ID = r"(?:[a-z\-]+(?:\.[a-z]{2})?/\d{7}|\d{4}\.\d{4,5})"
_ARXIV_RES = [re.compile(rf"^https://doi\.org/10\.48550/arxiv\.({_ARXIV_ID})(?:v\d+)?$"),
              re.compile(rf"^https://arxiv\.org/(?:abs|pdf)/({_ARXIV_ID})(?:v\d+)?(?:\.pdf)?$")]


def canonical_arxiv(norm: str) -> str:
    """Aceeasi lucrare arXiv apare ca https://arxiv.org/abs/ID (arXiv), ca DOI-ul
    10.48550/arXiv.ID (OpenAlex, Crossref, Semantic Scholar) sau ca /pdf/IDvN. Intoarce forma
    https://arxiv.org/abs/ID; orice alt URL ramane neschimbat (`norm` e deja normalizat)."""
    for rx in _ARXIV_RES:
        m = rx.match(norm.lower() if "doi.org" in norm else norm)
        if m:
            return f"https://arxiv.org/abs/{m.group(1).lower()}"
    return norm
