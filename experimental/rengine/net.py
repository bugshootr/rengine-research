"""Client HTTP politicos: User-Agent onest, robots.txt, ritm per domeniu, Retry-After,
verificarea certificatelor prin magazinul Windows (truststore). Nu dezactiveaza
niciodata verificarea TLS si nu ocoleste filtrele/proxy-ul sistemului."""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from urllib import robotparser
from urllib.parse import urlsplit

import requests

from . import credentials, ratelimit
from .util import base_domain

_TRUSTSTORE_DONE = False


def enable_truststore() -> bool:
    global _TRUSTSTORE_DONE
    if _TRUSTSTORE_DONE:
        return True
    try:
        import truststore
        truststore.inject_into_ssl()
        _TRUSTSTORE_DONE = True
    except Exception:
        return False
    return True


@dataclass
class Fetched:
    url: str
    final_url: str = ""
    status: int = 0
    headers: dict = field(default_factory=dict)
    content: bytes = b""
    error: str = ""          # cod scurt: robots_disallowed, timeout, ssl_error, network_error,
                             # http_403, http_429, too_large, blocked_network ...
    detail: str = ""
    elapsed: float = 0.0

    @property
    def ok(self) -> bool:
        return not self.error and 200 <= self.status < 300

    @property
    def content_type(self) -> str:
        return (self.headers.get("content-type") or self.headers.get("Content-Type") or "").lower()

    def text(self) -> str:
        enc = "utf-8"
        ct = self.content_type
        if "charset=" in ct:
            enc = ct.split("charset=")[-1].split(";")[0].strip() or "utf-8"
        try:
            return self.content.decode(enc, errors="replace")
        except LookupError:
            return self.content.decode("utf-8", errors="replace")


class RequestsTransport:
    """Transportul real. Testele il inlocuiesc cu unul simulat."""

    def __init__(self, user_agent: str):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = user_agent

    def request(self, method: str, url: str, *, params=None, json_body=None, headers=None,
                timeout: float = 20, max_bytes: int = 15_000_000) -> Fetched:
        t0 = time.time()
        try:
            r = self.session.request(method, url, params=params, json=json_body,
                                     headers=headers, timeout=timeout, stream=True,
                                     allow_redirects=True)
            chunks, size = [], 0
            for chunk in r.iter_content(65536):
                size += len(chunk)
                if size > max_bytes:
                    r.close()
                    return Fetched(url, r.url, r.status_code, dict(r.headers), b"",
                                   "too_large", f">{max_bytes} bytes", time.time() - t0)
                chunks.append(chunk)
            return Fetched(url, r.url, r.status_code, {k.lower(): v for k, v in r.headers.items()},
                           b"".join(chunks), "", "", time.time() - t0)
        except requests.exceptions.SSLError as e:
            return Fetched(url, error="ssl_error", detail=str(e)[:300], elapsed=time.time() - t0)
        except requests.exceptions.ProxyError as e:
            return Fetched(url, error="blocked_network", detail=str(e)[:300],
                           elapsed=time.time() - t0)
        except requests.exceptions.Timeout as e:
            return Fetched(url, error="timeout", detail=str(e)[:300], elapsed=time.time() - t0)
        except requests.exceptions.ConnectionError as e:
            msg = str(e)
            code = "blocked_network" if ("reset" in msg.lower() or "refused" in msg.lower()) \
                else "network_error"
            return Fetched(url, error=code, detail=msg[:300], elapsed=time.time() - t0)
        except requests.RequestException as e:
            return Fetched(url, error="network_error", detail=str(e)[:300],
                           elapsed=time.time() - t0)


class Http:
    def __init__(self, net_cfg: dict, transport=None, sleep=time.sleep, clock=time.time):
        self.cfg = net_cfg
        self.ua = net_cfg.get("user_agent", "research-pipeline/2.0")
        if transport is None:
            if net_cfg.get("use_truststore", True):
                enable_truststore()
            transport = RequestsTransport(self.ua)
        self.transport = transport
        self.sleep, self.clock = sleep, clock
        self._last: dict[str, float] = {}
        self._robots: dict[str, robotparser.RobotFileParser | None] = {}
        self._lock = threading.Lock()
        self.stats = {"requests": 0, "robots_blocked": 0, "retries": 0}

    # ---- politete --------------------------------------------------------
    def _wait_domain(self, host: str, interval: float) -> None:
        with self._lock:
            now = self.clock()
            start = max(now, self._last.get(host, 0.0))
            self._last[host] = start + interval      # urmatorul moment permis
            wait = start - now
        if wait > 0:
            self.sleep(wait)

    def robots_allowed(self, url: str) -> bool:
        if not self.cfg.get("respect_robots", True):
            return True
        p = urlsplit(url)
        root = f"{p.scheme}://{p.netloc}"
        if root not in self._robots:
            rp = robotparser.RobotFileParser()
            f = self.transport.request("GET", root + "/robots.txt",
                                       timeout=min(10, self.cfg.get("timeout", 20)),
                                       max_bytes=500_000)
            if f.error or f.status >= 500:
                self._robots[root] = None          # nu stim: permitem, dar notam
            elif f.status in (401, 403):
                rp.disallow_all = True
                self._robots[root] = rp
            elif f.status >= 400:
                rp.allow_all = True
                self._robots[root] = rp
            else:
                rp.parse(f.text().splitlines())
                self._robots[root] = rp
        rp = self._robots[root]
        if rp is None:
            return True
        return rp.can_fetch(self.ua, url)

    # ---- cereri ------------------------------------------------------------
    def request(self, *args, **kw) -> Fetched:
        """Orice raspuns trece prin redactare: o cheie API nu ramane in URL-uri sau erori."""
        f = self._request(*args, **kw)
        for attr in ("url", "final_url", "detail"):
            setattr(f, attr, credentials.redact(getattr(f, attr)))
        return f

    def _request(self, method: str, url: str, *, params=None, json_body=None, headers=None,
                check_robots: bool = False, interval: float | None = None,
                timeout: float | None = None, retry_rate_limited: bool = True) -> Fetched:
        """`retry_rate_limited=False`: un 429/503 se intoarce imediat, fara a re-cere aici.
        Il folosesc API-urile cu cota (academice, cu cheie): pauza o decide motorul, prin
        pauza comuna a furnizorului, nu un ciclu de reincercari ascuns in clientul HTTP."""
        if check_robots and not self.robots_allowed(url):
            self.stats["robots_blocked"] += 1
            return Fetched(url, error="robots_disallowed", detail="robots.txt nu permite")
        host = base_domain(urlsplit(url).netloc)
        interval = self.cfg.get("per_domain_interval", 2.0) if interval is None else interval
        timeout = timeout or self.cfg.get("timeout", 20)
        retries = int(self.cfg.get("max_retries", 2))
        cap = float(self.cfg.get("max_retry_after", 120))
        f = Fetched(url)
        for attempt in range(retries + 1):
            self._wait_domain(host, interval)
            self.stats["requests"] += 1
            f = self.transport.request(method, url, params=params, json_body=json_body,
                                       headers=headers, timeout=timeout,
                                       max_bytes=int(self.cfg.get("max_bytes", 15_000_000)))
            if f.error:
                if f.error in ("timeout",) and attempt < retries:
                    self.stats["retries"] += 1
                    continue
                return f
            if f.status in (429, 503) and attempt < retries and retry_rate_limited:
                delay = ratelimit.retry_after_seconds(f.headers.get("retry-after"), self.clock())
                if delay is None:
                    delay = 10.0 * (attempt + 1)
                if delay > cap:
                    break
                self.stats["retries"] += 1
                self.sleep(delay)
                continue
            break
        if f.status >= 400 and not f.error:
            f.error = f"http_{f.status}"
        return f

    def get(self, url: str, **kw) -> Fetched:
        return self.request("GET", url, **kw)

    def get_json(self, url: str, **kw):
        f = self.get(url, **kw)
        if not f.ok:
            return None, f
        import json
        try:
            return json.loads(f.content.decode("utf-8", errors="replace")), f
        except ValueError:
            f.error, f.detail = "bad_json", f.content[:200].decode("utf-8", "replace")
            return None, f
