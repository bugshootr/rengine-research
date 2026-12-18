"""EXPERIMENTAL: esecuri temporare si permanente ale surselor, Retry-After si pauza persistenta.

Regula: nu cerem mai devreme decat cere serviciul si nu incercam alt drum ca sa trecem de o
limita sau de o verificare (CAPTCHA, login, filtre): acelea opresc sursa."""
from __future__ import annotations

import os
import re
import sqlite3
import time
from contextlib import contextmanager
from email.utils import parsedate_to_datetime
from pathlib import Path

RATE_LIMITED, TEMPORARY, PERMANENT = "rate_limited", "temporary", "permanent"

# Pauze implicite per furnizor cand serviciul nu trimite Retry-After. Semantic Scholar: grup
# anonim comun, 429 trecator; o pauza de o ora ar costa toata rularea.
DEFAULT_BACKOFF = {"semanticscholar": {"base": 30, "max": 300}}

_RATE = re.compile(r"\b429\b|rate.?limit|too many requests|\bBUSY\b|cooldown", re.I)
_PERM = re.compile(r"\b(401|403|404|410)\b|captcha|forbidden|access denied|unauthori[sz]ed|"
                   r"login required|not found|lipseste|unsupported|not supported", re.I)


def classify(message: str) -> str:
    """O verificare anti-bot sau un refuz castiga in fata unei limite de ritm."""
    if not message:
        return ""
    if re.search(r"captcha|confirm you.re not a bot", message, re.I):
        return PERMANENT
    if _RATE.search(message):
        return RATE_LIMITED
    if _PERM.search(message):
        return PERMANENT
    return TEMPORARY


def retry_after_seconds(value, now: float | None = None) -> float | None:
    """Antet Retry-After (secunde sau data HTTP) ori un indiciu 'Wait N seconds'."""
    if value is None:
        return None
    s = str(value).strip()
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return float(s)
    m = re.search(r"(?:wait|retry[- ]after:?|try again in)\s+(\d+(?:\.\d+)?)\s*(s|sec|seconds|m|min|minutes)?",
                  s, re.I)
    if m:
        n = float(m.group(1))
        return n * 60 if (m.group(2) or "").lower().startswith("m") else n
    try:
        return max(0.0, parsedate_to_datetime(s).timestamp()
                   - (time.time() if now is None else now))
    except (TypeError, ValueError):
        return None


def _header(headers, name: str):
    """Valoarea unui antet, fara sa conteze majusculele (transportul le scrie cu litere mici,
    dar nu toate caile o fac)."""
    for k, v in (headers or {}).items():
        if str(k).lower() == name:
            return v
    return None


def wait_from_headers(headers, now: float | None = None) -> float | None:
    """Cat cere serviciul sa asteptam, dupa un 429. `Retry-After` (secunde sau data HTTP)
    castiga. Fara el: OpenAlex nu trimite `Retry-After`, dar trimite `X-RateLimit-Remaining` si
    `X-RateLimit-Reset` (secunde pana la miezul noptii UTC); cand ramasul e 0, limita zilnica
    e epuizata si asteptarea e restul zilei. Altfel None (se aplica backoff-ul exponential)."""
    after = retry_after_seconds(_header(headers, "retry-after"), now)
    if after is not None:
        return after
    remaining = _header(headers, "x-ratelimit-remaining")
    reset = _header(headers, "x-ratelimit-reset")
    try:
        if remaining is not None and reset is not None and float(str(remaining).strip()) <= 0:
            return max(0.0, float(str(reset).strip()))
    except ValueError:
        pass
    return None


def platform_key(provider: str) -> str:
    """Un serviciu = o singura pauza. Cautarea si subtitrarile YouTube ies prin acelasi canal
    Agent Reach, care le opreste impreuna."""
    if provider == "captions:youtube":
        return "youtube"
    return provider.split(":", 1)[1] if provider.startswith("agentreach:") else provider


def state_path(cfg: dict) -> Path:
    base = (cfg.get("sources", {}).get("shared_state_dir") or os.environ.get("RENGINE_STATE_DIR")
            or Path.home() / ".rengine")
    return Path(base) / "cooldowns.db"


class Cooldowns:
    """Pauze comune tuturor rularilor, bazelor si copiilor motorului care folosesc acelasi
    "context de acces" (aceeasi retea/aceleasi conturi): `sources.access_context`."""

    def __init__(self, cfg: dict, clock=time.time):
        s = cfg.get("sources", {})
        self.base = float(s.get("backoff_base_seconds", 60))
        self.cap = float(s.get("backoff_max_seconds", 3600))
        self.per_provider = {**DEFAULT_BACKOFF, **(s.get("backoff", {}) or {})}  # {arxiv = {base = 120, max = 3600}}
        # dupa atata timp fara limitari noi, numaratoarea exponentiala o ia de la capat
        self.decay = float(s.get("backoff_decay_seconds", 900))
        self.context = str(s.get("access_context", "default"))
        self.clock, self.path = clock, state_path(cfg)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._db() as db:
            db.execute("CREATE TABLE IF NOT EXISTS cooldowns(context TEXT, key TEXT, until REAL, "
                       "hits INTEGER, PRIMARY KEY(context, key))")

    @contextmanager
    def _db(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            yield db
        finally:
            db.close()

    def _get(self, db, key: str) -> tuple[float, int]:
        row = db.execute("SELECT until, hits FROM cooldowns WHERE context=? AND key=?",
                         (self.context, key)).fetchone()
        return (row[0], row[1]) if row else (0.0, 0)

    def remaining(self, provider: str) -> float:
        with self._db() as db:
            return max(0.0, self._get(db, platform_key(provider))[0] - self.clock())

    def hits(self, provider: str) -> int:
        with self._db() as db:
            return self._get(db, platform_key(provider))[1]

    def hit(self, provider: str, retry_after: float | None = None, floor: float = 0.0) -> float:
        """Inregistreaza o limitare; intoarce cat se asteapta de acum. Retry-After se respecta
        intocmai; fara el: exponential plafonat, dar nu sub `floor`. Nu scurteaza o pauza."""
        key = platform_key(provider)
        with self._db() as db:
            db.execute("BEGIN IMMEDIATE")
            until, hits = self._get(db, key)
            if hits and self.clock() - until > self.decay:
                hits = 0            # limitari vechi nu mai urca pauza de acum spre plafon
            hits += 1
            own = self.per_provider.get(key, {}) or {}
            base, cap = float(own.get("base", self.base)), float(own.get("max", self.cap))
            delay = (retry_after if retry_after is not None
                     else max(floor, min(cap, base * 2 ** (hits - 1))))
            now = self.clock()
            until = max(until, now + delay)
            db.execute("INSERT OR REPLACE INTO cooldowns VALUES(?,?,?,?)",
                       (self.context, key, until, hits))
            db.execute("COMMIT")
        return until - now

    def ok(self, provider: str) -> None:
        """Un succes reseteaza numaratoarea, dar nu anuleaza o pauza inca activa."""
        with self._db() as db:
            db.execute("UPDATE cooldowns SET hits=0 WHERE context=? AND key=? AND until<=?",
                       (self.context, platform_key(provider), self.clock()))

    def active(self) -> dict[str, float]:
        with self._db() as db:
            rows = db.execute("SELECT key, until FROM cooldowns WHERE context=? AND until>?",
                              (self.context, self.clock())).fetchall()
        return {k: u - self.clock() for k, u in rows}


class ProviderLimiter:
    """Ritm minim si o singura cerere in zbor per furnizor, comune tuturor proceselor care
    folosesc acelasi `access_context` (acelasi `cooldowns.db`). arXiv cere cel mult o cerere la
    3 secunde pentru toate masinile aceluiasi operator si o singura conexiune; fiecare apel CLI
    e un proces nou, deci un ceas in memorie nu ajunge.

    acquire(): asteapta pana nu e nicio cerere in zbor si a trecut `interval` de la ultima, apoi
    marcheaza cererea in zbor (expira singura dupa `inflight_s`, ca un proces mort sa nu
    blocheze furnizorul). release(): inregistreaza sfarsitul cererii; urmatoarea poate porni
    abia dupa `interval` de la sfarsit (nu de la inceput, deci fara cereri suprapuse)."""

    def __init__(self, cfg: dict, clock=time.time, sleep=time.sleep):
        s = cfg.get("sources", {})
        self.context = str(s.get("access_context", "default"))
        self.clock, self.sleep = clock, sleep
        self.inflight_s = float(s.get("limiter_inflight_seconds", 45))
        self.path = state_path(cfg)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._db() as db:
            db.execute("CREATE TABLE IF NOT EXISTS slots(context TEXT, key TEXT, next_ok REAL, "
                       "inflight_until REAL, PRIMARY KEY(context, key))")

    @contextmanager
    def _db(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            yield db
        finally:
            db.close()

    def acquire(self, provider: str, interval: float) -> float:
        """Intoarce secundele asteptate."""
        key, waited = platform_key(provider), 0.0
        while True:
            with self._db() as db:
                db.execute("BEGIN IMMEDIATE")
                row = db.execute("SELECT next_ok, inflight_until FROM slots WHERE context=? "
                                 "AND key=?", (self.context, key)).fetchone()
                now = self.clock()
                next_ok, busy = (row or (0.0, 0.0))
                wait = max(next_ok - now, busy - now, 0.0)
                if wait <= 0:
                    db.execute("INSERT OR REPLACE INTO slots VALUES(?,?,?,?)",
                               (self.context, key, next_ok, now + self.inflight_s))
                    db.execute("COMMIT")
                    return waited
                db.execute("COMMIT")
            step = min(wait, 5.0)
            self.sleep(step)
            waited += step

    def release(self, provider: str, interval: float) -> None:
        with self._db() as db:
            db.execute("INSERT OR REPLACE INTO slots VALUES(?,?,?,0)",
                       (self.context, platform_key(provider), self.clock() + interval))

    @contextmanager
    def slot(self, provider: str, interval: float):
        self.acquire(provider, interval)
        try:
            yield
        finally:
            self.release(provider, interval)
