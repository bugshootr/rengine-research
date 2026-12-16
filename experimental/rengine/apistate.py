"""EXPERIMENTAL: stare comuna tuturor rularilor pentru API-urile academice: cache persistent
al cautarilor si consumul (cereri, credite, bugetul zilnic ramas).

Traieste langa pauzele comune (`cooldowns.db`), in `api_state.db`. Nu contine chei API:
cheia nu intra nici in cheia de cache, nici in vreun rand de utilizare."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timezone

from .ratelimit import state_path, _header


def _num(v):
    try:
        return float(str(v).strip())
    except (TypeError, ValueError):
        return None


def query_key(provider: str, query: str, page: int, **extra) -> str:
    q = " ".join((query or "").lower().split())
    return hashlib.sha1(json.dumps([provider, q, page, sorted(extra.items())],
                                   ensure_ascii=False).encode()).hexdigest()


class ApiState:
    def __init__(self, cfg: dict, clock=time.time):
        s = cfg.get("sources", {})
        self.clock = clock
        self.context = str(s.get("access_context", "default"))
        self.path = state_path(cfg).with_name("api_state.db")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.track = bool(s.get("api_usage_tracking", True))
        with self._db() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS academic_cache(key TEXT PRIMARY KEY, provider TEXT,
                    created REAL, payload TEXT);
                CREATE TABLE IF NOT EXISTS api_usage(id INTEGER PRIMARY KEY, ts REAL, day TEXT,
                    context TEXT, provider TEXT, kind TEXT, status INTEGER, credits REAL,
                    remaining REAL, daily_limit REAL, reset_s REAL, op TEXT, cost_usd REAL);
                CREATE INDEX IF NOT EXISTS ix_usage_day ON api_usage(day, provider);
                CREATE TABLE IF NOT EXISTS api_budget(context TEXT, provider TEXT, remaining REAL,
                    daily_limit REAL, resets_at REAL, updated REAL, remaining_usd REAL,
                    PRIMARY KEY(context, provider));
            """)
            for table, col in (("api_usage", "op TEXT"), ("api_usage", "cost_usd REAL"),
                               ("api_budget", "remaining_usd REAL")):      # baze mai vechi
                if col.split()[0] not in [r[1] for r in db.execute(f"PRAGMA table_info({table})")]:
                    db.execute(f"ALTER TABLE {table} ADD COLUMN {col}")

    @contextmanager
    def _db(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            yield db
        finally:
            db.close()

    # ---- cache -----------------------------------------------------------------------
    def cache_get(self, key: str, ttl_s: float | None):
        """ttl_s=None: intrarea chiar si expirata (servita cand furnizorul e limitat)."""
        with self._db() as db:
            row = db.execute("SELECT created, payload FROM academic_cache WHERE key=?",
                             (key,)).fetchone()
        if row and (ttl_s is None or self.clock() - row[0] < ttl_s):
            return json.loads(row[1])
        return None

    def cache_put(self, key: str, provider: str, payload) -> None:
        with self._db() as db:
            db.execute("INSERT OR REPLACE INTO academic_cache VALUES(?,?,?,?)",
                       (key, provider, self.clock(), json.dumps(payload, ensure_ascii=False,
                                                                default=str)))

    # ---- consum ----------------------------------------------------------------------
    def record(self, provider: str, kind: str, status: int = 0, headers=None, op: str = "") -> None:
        """kind: live (cerere reala) | cache (servit din cache) | guard (oprit de buget).
        op: felul cererii (`search`, `list`), pentru ca fiecare costa altfel.
        Din antetele X-RateLimit-* (OpenAlex) se retin creditele (limit/remaining/credits-used
        sunt in CREDITE, nu in dolari; dolarii vin in *-usd) si secundele pana la resetul de la
        miezul noptii UTC."""
        if not self.track:
            return
        now = self.clock()
        remaining = _num(_header(headers, "x-ratelimit-remaining"))
        limit = _num(_header(headers, "x-ratelimit-limit"))
        reset = _num(_header(headers, "x-ratelimit-reset"))
        usd_left = _num(_header(headers, "x-ratelimit-remaining-usd"))
        with self._db() as db:
            db.execute("INSERT INTO api_usage(ts, day, context, provider, kind, status, credits, "
                       "remaining, daily_limit, reset_s, op, cost_usd) "
                       "VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                       (now, datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%d"),
                        self.context, provider, kind, status,
                        _num(_header(headers, "x-ratelimit-credits-used")), remaining, limit, reset,
                        op, _num(_header(headers, "x-ratelimit-cost-usd"))))
            if remaining is not None:
                db.execute("INSERT OR REPLACE INTO api_budget VALUES(?,?,?,?,?,?,?)",
                           (self.context, provider, remaining, limit,
                            now + reset if reset is not None else None, now, usd_left))

    def last_cost(self, provider: str, op: str) -> float | None:
        """Costul in credite al ultimei cereri reusite de felul `op` (None daca nu se stie)."""
        with self._db() as db:
            row = db.execute("SELECT credits FROM api_usage WHERE context=? AND provider=? AND op=? "
                             "AND kind='live' AND status BETWEEN 200 AND 299 AND credits>0 "
                             "ORDER BY id DESC LIMIT 1", (self.context, provider, op)).fetchone()
        return row[0] if row else None

    def exhausted_for(self, provider: str, reserve: float = 0.0, need: float = 0.0) -> float:
        """Secunde pana la resetul bugetului, daca creditele ramase nu mai ajung pentru o cerere
        de `need` credite plus rezerva `reserve` (credite); altfel 0. Se bazeaza pe ultimul
        raspuns real: dupa momentul resetului bugetul nu mai e considerat epuizat."""
        with self._db() as db:
            row = db.execute("SELECT remaining, resets_at FROM api_budget WHERE context=? AND "
                             "provider=?", (self.context, provider)).fetchone()
        if not row or row[0] is None or row[1] is None:
            return 0.0
        return max(0.0, row[1] - self.clock()) if row[0] < max(need, 1e-9) + reserve else 0.0

    def summary(self, days: int = 7) -> list[dict]:
        """Pe zi si furnizor: cereri reale, servite din cache, oprite de buget, 429, credite."""
        with self._db() as db:
            rows = db.execute(
                "SELECT day, provider, SUM(kind='live'), SUM(kind='cache'), SUM(kind='guard'), "
                "SUM(status=429), SUM(COALESCE(credits,0)), MIN(remaining) FROM api_usage "
                "WHERE context=? GROUP BY day, provider ORDER BY day DESC, provider LIMIT ?",
                (self.context, days * 8)).fetchall()
        keys = ("day", "provider", "live", "cache", "guard", "http_429", "credits",
                "min_remaining")
        return [dict(zip(keys, r)) for r in rows]


def main(argv=None) -> None:
    """python -m rengine.apistate [profil]: consumul API pe zile si bugetul ramas."""
    import sys
    from . import config as C
    cfg = C.load_profile((argv or sys.argv[1:] or ["default"])[0])
    st = ApiState(cfg)
    print("credits are API credits (OpenAlex: search 10, list 1), not dollars")
    print(f"{'day':10} {'provider':16} {'live':>5} {'cache':>5} {'guard':>5} {'429':>4} "
          f"{'credits':>8} {'min_remaining':>13}")
    for r in st.summary(30):
        print(f"{r['day']:10} {r['provider']:16} {r['live']:5.0f} {r['cache']:5.0f} "
              f"{r['guard']:5.0f} {r['http_429']:4.0f} {r['credits']:8.0f} "
              f"{'-' if r['min_remaining'] is None else format(r['min_remaining'], '.0f'):>13}")
    with st._db() as db:
        for prov, rem, lim, at, usd in db.execute(
                "SELECT provider, remaining, daily_limit, resets_at, remaining_usd FROM api_budget "
                "WHERE context=?", (st.context,)):
            left = max(0, (at or 0) - st.clock())
            dollars = "" if usd is None else f" (${usd:.4f})"
            print(f"budget {prov}: {rem:.0f} of {lim:.0f} credits left{dollars}, "
                  f"resets in {left / 3600:.1f}h")


if __name__ == "__main__":
    main()
