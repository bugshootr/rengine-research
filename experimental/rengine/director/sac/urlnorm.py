"""URL normalisation shared by the worker (stdlib only, imported by plain name there) and the parent."""
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TRACKING = ("utm_", "fbclid", "gclid", "mc_cid", "mc_eid", "ref_src", "igshid")


def norm_url(url):
    try:
        p = urlsplit(str(url).strip())
    except ValueError:
        return str(url)
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if p.port and p.port not in (80, 443):
        host = f"{host}:{p.port}"
    q = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
         if not k.lower().startswith(TRACKING)]
    path = p.path.rstrip("/") or ""
    return urlunsplit(("https" if p.scheme in ("http", "https") else p.scheme, host, path,
                       urlencode(sorted(q)), ""))
