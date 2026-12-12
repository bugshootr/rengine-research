"""Baza de dovezi persistenta (SQLite, stdlib).

Pastreaza: rezultate brute (cu payload-ul original), continutul extras si raspunsul original
comprimat, evaluarile pe criterii, deciziile de filtrare, relatiile dintre surse, claim-urile
cu citatul exact, concluziile si legaturile lor catre dovezi."""
from __future__ import annotations

import json
import sqlite3
import zlib
from pathlib import Path

from .util import now_iso, sha256_bytes

SCHEMA_VERSION = 1

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS projects(id INTEGER PRIMARY KEY, name TEXT UNIQUE, created TEXT);
CREATE TABLE IF NOT EXISTS runs(
  id INTEGER PRIMARY KEY, project_id INTEGER, topic TEXT, objective TEXT, config TEXT,
  status TEXT, phase TEXT, iteration INTEGER DEFAULT 0, started TEXT, updated TEXT,
  finished TEXT, stop_reason TEXT, stop_detail TEXT, complete INTEGER DEFAULT 0,
  elapsed REAL DEFAULT 0);
CREATE TABLE IF NOT EXISTS subdirections(
  id INTEGER PRIMARY KEY, run_id INTEGER, label TEXT, description TEXT, origin TEXT,
  UNIQUE(run_id, label));
CREATE TABLE IF NOT EXISTS queries(
  id INTEGER PRIMARY KEY, run_id INTEGER, provider TEXT, text TEXT, page INTEGER DEFAULT 1,
  subdirection_id INTEGER, intent TEXT, purpose TEXT, priority INTEGER DEFAULT 5,
  status TEXT DEFAULT 'pending', iteration INTEGER, n_results INTEGER, n_new INTEGER,
  novelty REAL, cached INTEGER DEFAULT 0, error TEXT, blocked TEXT, created TEXT, executed TEXT,
  UNIQUE(run_id, provider, text, page));
CREATE TABLE IF NOT EXISTS sources(
  id INTEGER PRIMARY KEY, norm_url TEXT UNIQUE, url TEXT, domain TEXT, title TEXT,
  source_type TEXT, first_seen TEXT);
CREATE TABLE IF NOT EXISTS raw_results(
  id INTEGER PRIMARY KEY, run_id INTEGER, query_id INTEGER, source_id INTEGER, provider TEXT,
  rank INTEGER, title TEXT, snippet TEXT, published TEXT, payload TEXT, fetched_at TEXT);
CREATE INDEX IF NOT EXISTS ix_raw_run ON raw_results(run_id);
CREATE INDEX IF NOT EXISTS ix_raw_src ON raw_results(source_id);
CREATE TABLE IF NOT EXISTS blobs(sha256 TEXT PRIMARY KEY, size INTEGER, content_type TEXT,
  data BLOB);
CREATE TABLE IF NOT EXISTS documents(
  source_id INTEGER PRIMARY KEY, status TEXT, reason TEXT, method TEXT, text TEXT,
  text_sha TEXT, words INTEGER, title TEXT, author TEXT, published TEXT, language TEXT,
  raw_sha TEXT, http_status INTEGER, final_url TEXT, links TEXT, meta TEXT, extracted_at TEXT);
CREATE TABLE IF NOT EXISTS run_sources(
  run_id INTEGER, source_id INTEGER, origin TEXT, first_iteration INTEGER,
  subdirection_id INTEGER, intent TEXT, hits INTEGER DEFAULT 1, providers TEXT,
  relevance_raw REAL, phase TEXT, rerank REAL,
  PRIMARY KEY(run_id, source_id));
CREATE TABLE IF NOT EXISTS screening(
  run_id INTEGER, source_id INTEGER, stage TEXT, decision TEXT, reason TEXT, value REAL,
  created TEXT, override TEXT, PRIMARY KEY(run_id, source_id, stage));
CREATE TABLE IF NOT EXISTS assessments(
  run_id INTEGER, source_id INTEGER, method TEXT, rubric TEXT, source_type TEXT,
  relevance REAL, credibility REAL, information REAL, total REAL, criteria TEXT, reasons TEXT,
  subdirection_id INTEGER, created TEXT, PRIMARY KEY(run_id, source_id, method));
CREATE TABLE IF NOT EXISTS selection(
  run_id INTEGER, source_id INTEGER, rank INTEGER, final_total REAL, unique_score REAL,
  domain_penalty REAL, below_threshold INTEGER DEFAULT 0, PRIMARY KEY(run_id, source_id));
CREATE TABLE IF NOT EXISTS relations(
  run_id INTEGER, a INTEGER, b INTEGER, kind TEXT, weight REAL, detail TEXT,
  PRIMARY KEY(run_id, a, b, kind));
CREATE TABLE IF NOT EXISTS claims(
  id INTEGER PRIMARY KEY, run_id INTEGER, source_id INTEGER, kind TEXT, text TEXT, quote TEXT,
  quote_verified INTEGER, subdirection TEXT, created TEXT);
CREATE TABLE IF NOT EXISTS conclusions(
  id INTEGER PRIMARY KEY, run_id INTEGER, subdirection TEXT, text TEXT, confidence TEXT,
  created TEXT);
CREATE TABLE IF NOT EXISTS conclusion_support(
  conclusion_id INTEGER, claim_id INTEGER, role TEXT, PRIMARY KEY(conclusion_id, claim_id));
CREATE TABLE IF NOT EXISTS audit(
  id INTEGER PRIMARY KEY, run_id INTEGER, source_id INTEGER, stage TEXT, reason TEXT,
  verdict TEXT, note TEXT, sampled_at TEXT, reviewed_at TEXT, UNIQUE(run_id, source_id, stage));
CREATE TABLE IF NOT EXISTS coverage(
  run_id INTEGER, iteration INTEGER, subdirection_id INTEGER, intent TEXT, n_sources INTEGER,
  n_independent INTEGER, n_concepts INTEGER, info REAL, status TEXT,
  PRIMARY KEY(run_id, iteration, subdirection_id, intent));
CREATE TABLE IF NOT EXISTS coverage_evidence(
  run_id INTEGER, iteration INTEGER, subdirection_id INTEGER, intent TEXT, source_id INTEGER,
  how TEXT, passage TEXT);
CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, run_id INTEGER, ts TEXT, kind TEXT,
  detail TEXT);
CREATE TABLE IF NOT EXISTS imports(id INTEGER PRIMARY KEY, path TEXT, sha256 TEXT, rows INTEGER,
  format TEXT, label TEXT, created TEXT);
CREATE TABLE IF NOT EXISTS embeddings(source_id INTEGER, model TEXT, kind TEXT, sha TEXT,
  vec BLOB, PRIMARY KEY(source_id, model, kind));
CREATE TABLE IF NOT EXISTS cache(key TEXT PRIMARY KEY, created REAL, value TEXT);
CREATE TABLE IF NOT EXISTS director_calls(
  id INTEGER PRIMARY KEY, run_id INTEGER, checkpoint INTEGER, kind TEXT, trigger TEXT,
  director TEXT, report_sha TEXT, report_tokens INTEGER, prompt_blob TEXT, response_blob TEXT,
  input_tokens INTEGER DEFAULT 0, cached_input_tokens INTEGER DEFAULT 0,
  output_tokens INTEGER DEFAULT 0, reasoning_tokens INTEGER DEFAULT 0, seconds REAL DEFAULT 0,
  status TEXT, error TEXT, last_query_id INTEGER, last_raw_id INTEGER, last_event_id INTEGER,
  created TEXT);
CREATE INDEX IF NOT EXISTS ix_dcalls_run ON director_calls(run_id, checkpoint);
CREATE TABLE IF NOT EXISTS director_directives(
  id INTEGER PRIMARY KEY, call_id INTEGER, run_id INTEGER, parsed TEXT, valid INTEGER,
  errors TEXT, accepted TEXT, dropped TEXT, n_enqueued INTEGER, created TEXT);
CREATE TABLE IF NOT EXISTS director_findings(
  id INTEGER PRIMARY KEY, call_id INTEGER, run_id INTEGER, kind TEXT, text TEXT, detail TEXT,
  outcome TEXT);
"""


class Store:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(self.path), timeout=30)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA foreign_keys=OFF")
        self.db.executescript(SCHEMA)
        for col in ("relevance_raw REAL", "phase TEXT", "rerank REAL"):   # migrare baze vechi
            try:
                self.db.execute(f"ALTER TABLE run_sources ADD COLUMN {col}")
            except sqlite3.OperationalError:
                pass
        self.db.execute("INSERT OR IGNORE INTO meta VALUES('schema_version', ?)",
                        (str(SCHEMA_VERSION),))
        self.db.commit()

    # ---- generic ------------------------------------------------------------
    def q(self, sql: str, args=()) -> list[sqlite3.Row]:
        return self.db.execute(sql, args).fetchall()

    def one(self, sql: str, args=()):
        return self.db.execute(sql, args).fetchone()

    def x(self, sql: str, args=()) -> sqlite3.Cursor:
        return self.db.execute(sql, args)

    def commit(self) -> None:
        self.db.commit()

    def close(self) -> None:
        self.db.commit()
        self.db.close()

    # ---- proiecte si rulari ----------------------------------------------------
    def project(self, name: str) -> int:
        self.x("INSERT OR IGNORE INTO projects(name, created) VALUES(?,?)", (name, now_iso()))
        return self.one("SELECT id FROM projects WHERE name=?", (name,))["id"]

    def create_run(self, project_id: int, topic: str, objective: str, config_json: str) -> int:
        cur = self.x("INSERT INTO runs(project_id, topic, objective, config, status, phase, "
                     "started, updated) VALUES(?,?,?,?, 'running', 'plan', ?, ?)",
                     (project_id, topic, objective, config_json, now_iso(), now_iso()))
        self.commit()
        return cur.lastrowid

    def run(self, run_id: int):
        return self.one("SELECT * FROM runs WHERE id=?", (run_id,))

    def set_run(self, run_id: int, **fields) -> None:
        fields["updated"] = now_iso()
        cols = ", ".join(f"{k}=?" for k in fields)
        self.x(f"UPDATE runs SET {cols} WHERE id=?", (*fields.values(), run_id))
        self.commit()

    def event(self, run_id: int, kind: str, detail) -> None:
        if not isinstance(detail, str):
            detail = json.dumps(detail, ensure_ascii=False)
        self.x("INSERT INTO events(run_id, ts, kind, detail) VALUES(?,?,?,?)",
               (run_id, now_iso(), kind, detail))

    # ---- subdirectii -------------------------------------------------------------
    def add_subdirection(self, run_id: int, label: str, description: str, origin: str) -> int:
        self.x("INSERT OR IGNORE INTO subdirections(run_id, label, description, origin) "
               "VALUES(?,?,?,?)", (run_id, label, description, origin))
        return self.one("SELECT id FROM subdirections WHERE run_id=? AND label=?",
                        (run_id, label))["id"]

    def subdirections(self, run_id: int) -> list[sqlite3.Row]:
        return self.q("SELECT * FROM subdirections WHERE run_id=? ORDER BY id", (run_id,))

    # ---- query-uri ------------------------------------------------------------------
    def add_query(self, run_id: int, provider: str, text: str, *, page: int = 1,
                  subdirection_id=None, intent=None, purpose="plan", priority=5,
                  iteration=0) -> bool:
        cur = self.x("INSERT OR IGNORE INTO queries(run_id, provider, text, page, "
                     "subdirection_id, intent, purpose, priority, iteration, created) "
                     "VALUES(?,?,?,?,?,?,?,?,?,?)",
                     (run_id, provider, " ".join(text.split()), page, subdirection_id, intent,
                      purpose, priority, iteration, now_iso()))
        return cur.rowcount > 0

    def pending_queries(self, run_id: int) -> list[sqlite3.Row]:
        return self.q("SELECT * FROM queries WHERE run_id=? AND status='pending' "
                      "ORDER BY priority, iteration, id", (run_id,))

    # ---- surse -------------------------------------------------------------------------
    def upsert_source(self, norm_url: str, url: str, domain: str, title: str,
                      source_type: str) -> tuple[int, bool]:
        row = self.one("SELECT id, title FROM sources WHERE norm_url=?", (norm_url,))
        if row:
            if title and not row["title"]:
                self.x("UPDATE sources SET title=? WHERE id=?", (title, row["id"]))
            return row["id"], False
        cur = self.x("INSERT INTO sources(norm_url, url, domain, title, source_type, first_seen) "
                     "VALUES(?,?,?,?,?,?)", (norm_url, url, domain, title, source_type, now_iso()))
        return cur.lastrowid, True

    def link_run_source(self, run_id: int, source_id: int, origin: str, iteration: int,
                        subdirection_id=None, intent=None, provider: str = "") -> bool:
        row = self.one("SELECT hits, providers FROM run_sources WHERE run_id=? AND source_id=?",
                       (run_id, source_id))
        if row:
            provs = set(filter(None, (row["providers"] or "").split(",")))
            provs.add(provider)
            self.x("UPDATE run_sources SET hits=hits+1, providers=? WHERE run_id=? AND "
                   "source_id=?", (",".join(sorted(provs)), run_id, source_id))
            return False
        self.x("INSERT INTO run_sources(run_id, source_id, origin, first_iteration, "
               "subdirection_id, intent, providers) VALUES(?,?,?,?,?,?,?)",
               (run_id, source_id, origin, iteration, subdirection_id, intent, provider))
        return True

    # ---- blobs (date originale) --------------------------------------------------------------
    def put_blob(self, data: bytes, content_type: str = "") -> str:
        sha = sha256_bytes(data)
        self.x("INSERT OR IGNORE INTO blobs(sha256, size, content_type, data) VALUES(?,?,?,?)",
               (sha, len(data), content_type, zlib.compress(data, 6)))
        return sha

    def get_blob(self, sha: str) -> bytes | None:
        row = self.one("SELECT data FROM blobs WHERE sha256=?", (sha,))
        return zlib.decompress(row["data"]) if row else None

    # ---- screening -----------------------------------------------------------------------
    def screen(self, run_id: int, source_id: int, stage: str, decision: str, reason: str,
               value: float | None = None) -> None:
        self.x("INSERT OR REPLACE INTO screening(run_id, source_id, stage, decision, reason, "
               "value, created, override) VALUES(?,?,?,?,?,?,?, (SELECT override FROM screening "
               "WHERE run_id=? AND source_id=? AND stage=?))",
               (run_id, source_id, stage, decision, reason, value, now_iso(),
                run_id, source_id, stage))

    def is_rejected(self, run_id: int, source_id: int) -> bool:
        row = self.one("SELECT 1 FROM screening WHERE run_id=? AND source_id=? AND "
                       "decision='reject' AND (override IS NULL OR override!='keep')",
                       (run_id, source_id))
        return row is not None

    def relation(self, run_id: int, a: int, b: int, kind: str, weight: float = 1.0,
                 detail: str = "") -> None:
        self.x("INSERT OR REPLACE INTO relations VALUES(?,?,?,?,?,?)",
               (run_id, a, b, kind, weight, detail))

    # ---- cache simplu (cautari) ----------------------------------------------------------
    def cache_get(self, key: str, ttl_s: float):
        import time
        row = self.one("SELECT created, value FROM cache WHERE key=?", (key,))
        if row and time.time() - row["created"] < ttl_s:
            return json.loads(row["value"])
        return None

    def cache_put(self, key: str, value) -> None:
        import time
        self.x("INSERT OR REPLACE INTO cache VALUES(?,?,?)",
               (key, time.time(), json.dumps(value, ensure_ascii=False)))
