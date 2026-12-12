"""Import generic de dataseturi externe (JSON / JSONL / CSV), inclusiv postari si comentarii
Reddit obtinute prin mijloace autorizate (export oficial, API cu acces aprobat, arhive cu
licenta). Fisierul original se pastreaza integral (blob), iar fiecare document retine
randul din care provine."""
from __future__ import annotations

import csv
import io
import json
from pathlib import Path

from .util import base_domain, clean_url, normalize_url, now_iso, norm_ws, parse_date, sha256_bytes

FIELD_CANDIDATES = {
    "url": ["url", "permalink", "link", "source_url", "href", "full_link"],
    "title": ["title", "headline", "name_title", "link_title", "subject"],
    "text": ["selftext", "body", "text", "content", "full_text", "description", "abstract",
             "transcript", "message"],
    "author": ["author", "user", "username", "by", "author_name"],
    "date": ["created_utc", "created", "date", "published", "published_at", "timestamp",
             "time", "pubdate"],
    "id": ["id", "post_id", "comment_id", "uid", "name"],
    "parent": ["parent_id", "link_id", "parent", "thread_id", "submission_id"],
    "kind": ["kind", "type", "item_type"],
    "source_type": ["source_type"],
}
REDDIT_BASE = "https://www.reddit.com"


def _flatten_reddit(obj) -> list[dict]:
    """Listing Reddit (kind/data/children) cu arbore de raspunsuri -> randuri plate."""
    rows = []

    def walk(node):
        if isinstance(node, list):
            for n in node:
                walk(n)
            return
        if not isinstance(node, dict):
            return
        if node.get("kind") == "Listing":
            walk((node.get("data") or {}).get("children") or [])
            return
        if node.get("kind") in ("t1", "t3") and isinstance(node.get("data"), dict):
            d = dict(node["data"])
            d["kind"] = node["kind"]
            replies = d.pop("replies", None)
            rows.append(d)
            if replies:
                walk(replies)
            return
        rows.append(node)
    walk(obj)
    return rows


def read_rows(path: Path, fmt: str = "auto") -> tuple[list[dict], str, bytes]:
    raw = path.read_bytes()
    text = raw.decode("utf-8-sig", errors="replace")
    if fmt == "auto":
        suf = path.suffix.lower()
        fmt = {".jsonl": "jsonl", ".ndjson": "jsonl", ".csv": "csv", ".tsv": "csv"}.get(suf, "json")
    if fmt == "jsonl":
        rows = []
        for line in text.splitlines():
            line = line.strip()
            if line:
                rows += _flatten_reddit(json.loads(line))
    elif fmt == "csv":
        dialect = "excel-tab" if path.suffix.lower() == ".tsv" else "excel"
        rows = list(csv.DictReader(io.StringIO(text), dialect=dialect))
    else:
        data = json.loads(text)
        if isinstance(data, dict):
            for k in ("data", "items", "results", "posts", "rows"):
                if isinstance(data.get(k), list):
                    data = data[k]
                    break
        rows = _flatten_reddit(data)
    return rows, fmt, raw


def _pick(row: dict, field: str, mapping: dict) -> str:
    if field in mapping:
        v = row.get(mapping[field])
        return "" if v is None else str(v)
    for c in FIELD_CANDIDATES[field]:
        if c in row and row[c] not in (None, ""):
            return str(row[c])
    return ""


def _abs_url(url: str) -> str:
    if url.startswith("/r/") or url.startswith("/user/"):
        return REDDIT_BASE + url
    return url


def import_file(store, path: str | Path, *, label: str = "", fmt: str = "auto",
                mapping: dict | None = None, run_id: int | None = None,
                iteration: int = 0) -> dict:
    path = Path(path)
    mapping = mapping or {}
    rows, fmt, raw = read_rows(path, fmt)
    file_sha = store.put_blob(raw, f"import/{fmt}")
    label = label or path.stem
    cur = store.x("INSERT INTO imports(path, sha256, rows, format, label, created) "
                  "VALUES(?,?,?,?,?,?)", (str(path), file_sha, len(rows), fmt, label, now_iso()))
    import_id = cur.lastrowid

    by_id: dict[str, int] = {}        # id original -> source_id (pentru comentarii)
    url_by_id: dict[str, str] = {}
    pending_parents: list[tuple[int, str]] = []
    stats = {"rows": len(rows), "imported": 0, "skipped": 0, "comments": 0, "errors": []}

    # prima trecere: postarile (ca sa stim URL-ul firului pentru comentarii)
    order = sorted(range(len(rows)), key=lambda i: 0 if _pick(rows[i], "kind", mapping)
                   in ("t3", "post", "submission", "") else 1)
    for i in order:
        row = rows[i]
        rid = _pick(row, "id", mapping)
        kind = _pick(row, "kind", mapping)
        parent = _pick(row, "parent", mapping)
        url = _abs_url(_pick(row, "url", mapping))
        is_comment = kind in ("t1", "comment") or (not row.get("title") and parent
                                                   and "body" in row)
        if not url and is_comment:
            link = str(row.get("link_id") or parent)
            thread = (url_by_id.get(link.split("_", 1)[-1])
                      or url_by_id.get(parent.split("_", 1)[-1]))
            if thread and rid:
                url = thread.rstrip("/") + f"/{rid.split('_', 1)[-1]}/"
        if not url:
            url = f"import://{label}/{rid or i}"
        norm = normalize_url(url) or url
        text = norm_ws(_pick(row, "text", mapping))
        title = norm_ws(_pick(row, "title", mapping)) or (text[:90] + "..." if text else url)
        if not text and not title:
            stats["skipped"] += 1
            continue
        stype = _pick(row, "source_type", mapping) or (
            "forum" if ("reddit.com" in url or kind in ("t1", "t3", "comment")) else "")
        host = base_domain(url.split("/")[2]) if "://" in url else label
        sid, _ = store.upsert_source(norm, clean_url(url), host, title, stype)
        d = parse_date(_pick(row, "date", mapping))
        meta = {"import_id": import_id, "row": i, "label": label, "kind": kind,
                "original_id": rid, "parent": parent,
                "extra": {k: row.get(k) for k in ("subreddit", "score", "num_comments")
                          if k in row}}
        store.x("INSERT OR REPLACE INTO documents(source_id, status, reason, method, text, "
                "text_sha, words, title, author, published, language, raw_sha, http_status, "
                "final_url, links, meta, extracted_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (sid, "complete" if len(text.split()) >= 5 else "partial",
                 "" if len(text.split()) >= 5 else "text_scurt", "import",
                 (title + "\n\n" + text) if text else title, sha256_bytes(text.encode()),
                 len(text.split()), title, _pick(row, "author", mapping),
                 d.isoformat() if d else "", "", file_sha, None, url, "[]",
                 json.dumps(meta, ensure_ascii=False, default=str), now_iso()))
        if rid:
            key = rid.split("_", 1)[-1]
            by_id[key] = sid
            url_by_id[key] = url
        if is_comment and parent:
            pending_parents.append((sid, parent.split("_", 1)[-1]))
            stats["comments"] += 1
        if run_id is not None:
            store.link_run_source(run_id, sid, "import", iteration, provider=f"import:{label}")
        stats["imported"] += 1

    for sid, pkey in pending_parents:
        psid = by_id.get(pkey)
        if psid and run_id is not None:
            store.relation(run_id, sid, psid, "comment_of", 1.0, label)
        elif psid:
            store.relation(0, sid, psid, "comment_of", 1.0, label)
    store.commit()
    stats["import_id"] = import_id
    stats["sha256"] = file_sha
    return stats
