"""Commands the director runs. Output is compact on purpose: it goes into the director's context.

Typical loop:  new -> search -> list/show -> review -> status -> ... -> audit -> export
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import sys
from pathlib import Path

from .executor import Engine
from .live import (Collector, commit_docs, execute, home, origin_of, read_bookmarklet,
                   read_reddrix, run_target_origins)

LETTERS = {"a": "accepted", "x": "excluded", "u": "uncertain", "p": "pending"}


def open_engine() -> Engine:
    home().mkdir(parents=True, exist_ok=True)
    return Engine(home() / "library.db")


def parse_targets(text: str) -> dict[str, int]:
    out = {}
    for part in text.split(","):
        k, _, v = part.partition("=")
        out[k.strip()] = int(v)
    return out


def squash(text: str, n: int) -> str:
    return re.sub(r"\s+", " ", text or "").strip()[:n]


def members(engine: Engine, run: str, status: str | None = None, since_rowid: int = 0,
            limit: int = 1000000, offset: int = 0) -> list[dict]:
    sql = ("SELECT m.rowid AS row, m.id, m.version, m.status, m.origin, d.title, d.url, d.tier, "
           "d.body FROM members m JOIN docs d USING(id,version) WHERE m.run=? AND m.rowid>?")
    args: list = [run, since_rowid]
    if status:
        sql += " AND m.status=?"
        args.append(status)
    return engine.rows(sql + " ORDER BY m.rowid LIMIT ? OFFSET ?", args + [limit, offset])


def row_line(m: dict, preview: int) -> str:
    host = re.sub(r"^www\.", "", m["url"].split("/")[2] if "//" in m["url"] else m["url"])
    line = (f"{m['id'][:8]} {m['status'][:3]} {m['tier'][:4]} {m['origin'][:4]} "
            f"{len(m['body'].split())}w {host} | {squash(m['title'], 110)}")
    if preview:
        line += "\n    " + squash(m["body"], preview)
    return line


def resolve(engine: Engine, run: str, prefix: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{6,64}", prefix):
        raise ValueError(f"ID invalid: {prefix}")
    found = engine.rows("SELECT m.id, m.version, m.status, d.title, d.url, d.tier, d.body "
                        "FROM members m JOIN docs d USING(id,version) WHERE m.run=? AND "
                        "m.id LIKE ? LIMIT 2", (run, prefix + "%"))
    if len(found) != 1:
        raise ValueError(f"ID necunoscut sau ambiguu: {prefix}")
    return found[0]


def locator(body: str, quote: str) -> tuple[int, int]:
    """Offsets of the evidence quote; without a quote, the opening passage shown by list/show."""
    if not quote:
        return 0, min(len(body), 500)
    start = body.find(quote)
    if start < 0:          # aceleasi cuvinte, alte spatii
        pattern = r"\s+".join(re.escape(w) for w in quote.split())
        found = re.search(pattern, body, re.I)
        if not found:
            raise ValueError(f"citatul nu apare in sursa: {quote[:60]}")
        return found.start(), found.end()
    return start, start + len(quote)


def read_decisions(path: str) -> list[list[str]]:
    rows = []
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|", 3)]
        if len(parts) < 3:
            raise ValueError(f"linie incompleta (id|verdict|motiv[|citat]): {line[:80]}")
        rows.append(parts + [""] * (4 - len(parts)))
    return rows


def print_status(engine: Engine, run: str) -> None:
    s = execute_read(engine, run, "status", {})
    print(json.dumps(s, ensure_ascii=False))


def execute_read(engine: Engine, run: str, op: str, payload: dict):
    return execute(engine, run, op, payload)


# ------------------------------------------------------------------ commands
def cmd_new(engine, a):
    brief = Path(a.brief_file).read_text(encoding="utf-8-sig").strip()
    targets = parse_targets(a.origins)
    payload = {"brief": brief, "target": a.target, "targets": targets, "scope": a.scope,
               "allowed_tiers": ["full", "abstract"] if a.allow_abstract else ["full"]}
    print(json.dumps(execute(engine, a.run, "create_run", payload), ensure_ascii=False))


def add_and_report(engine, run, batches, preview):
    """batches = [(provider, query, docs)]. Prints only what is new to the run."""
    before = engine.one("SELECT coalesce(max(rowid),0) n FROM members")["n"]
    enabled = run_target_origins(engine, run)
    skipped = 0
    for provider, query, docs in batches:
        keep = [d for d in docs if d["origin"] in enabled]
        skipped += len(docs) - len(keep)
        res = commit_docs(engine, run, provider, query, keep)
        print(f"{provider} | {query[:80]} | gasite {res['returned']} noi {res['new']}")
    new = members(engine, run, since_rowid=before)
    for m in new:
        print(row_line(m, preview))
    print(f"total noi: {len(new)}" + (f" | in afara originilor cerute: {skipped}" if skipped else ""))


def cmd_search(engine, a):
    enabled = run_target_origins(engine, a.run)
    providers = [p.strip() for p in a.providers.split(",") if p.strip()]
    bad = [p for p in providers if origin_of(p) not in enabled]
    if bad:
        raise ValueError(f"originile acestor provideri nu sunt in tinta: {bad}")
    if engine.run(a.run)["paused"]:
        raise ValueError("run paused")
    collector = Collector(a.run, a.profile, max_results=a.max)
    try:
        batches = []
        for query in a.query:
            for provider in providers:
                results, info = collector.search(provider, query, a.max)
                if set(info) - {"provider", "query"}:
                    print("! " + json.dumps(info, ensure_ascii=False))
                docs = collector.documents(results, origin_of(provider), fetch=not a.no_fetch)
                batches.append((provider, query, docs))
    finally:
        collector.close()
    add_and_report(engine, a.run, batches, a.preview)


def cmd_import(engine, a):
    batches = []
    if a.reddit:
        for query, docs in read_reddrix(a.reddit).items():
            batches.append(("reddrix", query, docs))
    else:
        collector = Collector(a.run, a.profile)
        try:
            for (provider, query), results in read_bookmarklet(a.csv).items():
                docs = collector.documents(results, origin_of(provider), fetch=not a.no_fetch)
                batches.append((provider, query, docs))
        finally:
            collector.close()
    add_and_report(engine, a.run, batches, a.preview)


def cmd_list(engine, a):
    engine.run(a.run)
    rows = members(engine, a.run, a.status, limit=a.limit, offset=a.offset)
    for m in rows:
        print(row_line(m, a.preview))
    print(f"afisate: {len(rows)} (offset {a.offset})")


def cmd_show(engine, a):
    m = resolve(engine, a.run, a.id)
    print(f"{m['id'][:8]} {m['status']} {m['tier']} | {m['title']}\n{m['url']}\n"
          f"[{a.start}:{a.start + a.length} din {len(m['body'])}]")
    print(m["body"][a.start:a.start + a.length])


def cmd_review(engine, a):
    decisions = []
    for sid, verdict, reason, quote in read_decisions(a.file):
        m = resolve(engine, a.run, sid)
        start, end = locator(m["body"], quote)
        decisions.append(dict(id=m["id"], version=m["version"], status=LETTERS[verdict],
                              reason=reason, start=start, end=end))
    for i in range(0, len(decisions), 100):
        execute(engine, a.run, "review", {"decisions": decisions[i:i + 100]})
    print(f"revizuite: {len(decisions)}")
    print_status(engine, a.run)


def cmd_find(engine, a):
    res = execute_read(engine, a.run, "search_corpus",
                       {"query": a.query, "mode": a.mode, "limit": a.limit, "after": 0})
    for r in res["rows"]:
        print(f"{r['id'][:8]} {r['membership_status'][:7]} {squash(r['title'], 100)}\n"
              f"    {squash(r['excerpt'], 240)}")
    print(f"potriviri afisate: {len(res['rows'])}" + (" (mai sunt)" if res["next"] else ""))


def cmd_status(engine, a):
    print_status(engine, a.run)


def cmd_resume(engine, a):
    """Packet for a fresh director session: brief, state, what was searched, cooldowns."""
    from .. import config
    from ..ratelimit import Cooldowns

    r = engine.run(a.run)
    print(f"RUN {a.run} | scope {r['scope']} | tinta {r['target']} {r['targets']}\nBRIEF:\n"
          f"{r['brief']}\n\nSTARE:")
    print_status(engine, a.run)
    print("\nCAUTARI (provider | query | surse aduse):")
    for q in engine.rows("SELECT provider, query, count(*) n FROM observations WHERE run=? "
                         "GROUP BY provider, query ORDER BY min(rowid)", (a.run,)):
        print(f"{q['provider']} | {q['query'][:100]} | {q['n']}")
    active = Cooldowns(config.load_profile(a.profile)).active()
    print("\nPAUZE ACTIVE: " + (json.dumps(active) if active else "niciuna"))
    pending = engine.one("SELECT count(*) n FROM members WHERE run=? AND status='pending'",
                         (a.run,))["n"]
    print(f"DE REVIZUIT: {pending} (list {a.run} --status pending --preview 240)")


def cmd_audit(engine, a):
    """Sample for an independent auditor (a context that did not do the review)."""
    sample = execute(engine, a.run, "audit_sample",
                     {"id": a.audit_id, "size": a.size, "seed": a.seed})
    print(f"BRIEF:\n{engine.run(a.run)['brief']}\n")
    for status, ids in sample.items():
        for sid in ids:
            m = resolve(engine, a.run, sid)
            print(f"{sid[:8]} revizuit={status} {m['tier']} | {squash(m['title'], 110)}\n"
                  f"    {squash(m['body'], a.preview)}")
    print("\nVerdict per linie: id|agree|disagree|uncertain apoi |motiv|citat (vezi audit-verdict)")


def cmd_audit_verdict(engine, a):
    decisions = []
    for sid, verdict, reason, quote in read_decisions(a.file):
        m = resolve(engine, a.run, sid)
        start, end = locator(m["body"], quote)
        decisions.append(dict(id=m["id"], version=m["version"], verdict=verdict, reason=reason,
                              start=start, end=end))
    print(json.dumps(execute(engine, a.run, "audit_verdict",
                             {"id": a.audit_id, "decisions": decisions})))


def cmd_export(engine, a):
    r = engine.run(a.run)
    s = execute_read(engine, a.run, "status", {})
    complete = True
    if a.allow_shortfall:
        rows = engine.rows(
            "SELECT d.id, d.version, d.title, d.body, d.url, d.tier, m.origin FROM members m "
            "JOIN docs d USING(id,version) WHERE m.run=? AND m.status='accepted' ORDER BY d.id",
            (a.run,))
        for d in rows:
            d["provenance"] = engine.rows(
                "SELECT provider, query, rank FROM observations WHERE run=? AND id=? "
                "ORDER BY provider, query", (a.run, d["id"]))
        complete = s["deficit"] == 0 and s["audit_current"]
    else:
        rows = execute_read(engine, a.run, "export", {})["sources"]
    out = home() / "exports" / a.run
    out.mkdir(parents=True, exist_ok=True)
    data = "".join(json.dumps(d, ensure_ascii=False, sort_keys=True) + "\n" for d in rows)
    (out / "sources.jsonl").write_bytes(data.encode("utf-8"))
    manifest = {"run": a.run, "brief": r["brief"], "scope": r["scope"], "complete": complete,
                "status": s, "sources": len(rows), "bytes": len(data.encode("utf-8")),
                "sha256": hashlib.sha256(data.encode("utf-8")).hexdigest()}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                       encoding="utf-8")
    print(json.dumps({k: manifest[k] for k in ("complete", "sources", "bytes", "sha256")}))
    print(out)


def cmd_op(engine, a):
    """Any other executor operation: set_targets, pause, resume, tasks."""
    payload = json.loads(Path(a.payload_file).read_text(encoding="utf-8-sig")) \
        if a.payload_file else {}
    print(json.dumps(execute(engine, a.run, a.name, payload), ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="claude_director", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, func, help_):
        c = sub.add_parser(name, help=help_)
        c.add_argument("run")
        c.add_argument("--profile", default="default")
        c.set_defaults(func=func)
        return c

    c = add("new", cmd_new, "creeaza o rulare")
    c.add_argument("--brief-file", required=True)
    c.add_argument("--target", type=int, required=True)
    c.add_argument("--origins", required=True, help="ex. web=60,academic=30,community=10")
    c.add_argument("--scope", default="fresh_only",
                   choices=["fresh_only", "fresh_plus_archive", "archive_only"])
    c.add_argument("--allow-abstract", action="store_true")
    c = add("search", cmd_search, "cauta, extrage si adauga sursele noi")
    c.add_argument("--providers", required=True,
                   help="searxng,openalex,arxiv,semanticscholar,crossref,agentreach:github,...")
    c.add_argument("--query", action="append", required=True)
    c.add_argument("--max", type=int, default=20)
    c.add_argument("--no-fetch", action="store_true")
    c.add_argument("--preview", type=int, default=200)
    c = add("import", cmd_import, "importa CSV din bookmarklet sau JSONL din Reddrix")
    g = c.add_mutually_exclusive_group(required=True)
    g.add_argument("--csv")
    g.add_argument("--reddit")
    c.add_argument("--no-fetch", action="store_true")
    c.add_argument("--preview", type=int, default=160)
    c = add("list", cmd_list, "sursele rularii")
    c.add_argument("--status", choices=list(LETTERS.values()))
    c.add_argument("--limit", type=int, default=40)
    c.add_argument("--offset", type=int, default=0)
    c.add_argument("--preview", type=int, default=0)
    c = add("show", cmd_show, "textul original al unei surse")
    c.add_argument("id")
    c.add_argument("--start", type=int, default=0)
    c.add_argument("--length", type=int, default=3000)
    c = add("review", cmd_review, "decizii: id|a|x|u|p|motiv|citat")
    c.add_argument("--file", required=True)
    c = add("find", cmd_find, "cauta in textele rularii")
    c.add_argument("query")
    c.add_argument("--mode", default="terms", choices=["terms", "lexical", "scan"])
    c.add_argument("--limit", type=int, default=10)
    add("status", cmd_status, "tinta, acceptate, deficit")
    add("resume", cmd_resume, "pachet pentru o sesiune noua de director")
    c = add("audit", cmd_audit, "esantion pentru auditor")
    c.add_argument("--audit-id", required=True)
    c.add_argument("--size", type=int, default=10)
    c.add_argument("--seed", type=int, default=1)
    c.add_argument("--preview", type=int, default=600)
    c = add("audit-verdict", cmd_audit_verdict, "verdictele auditorului")
    c.add_argument("--audit-id", required=True)
    c.add_argument("--file", required=True)
    c = add("export", cmd_export, "scrie sursele acceptate si manifestul")
    c.add_argument("--allow-shortfall", action="store_true",
                   help="export onest cand tinta nu poate fi atinsa (complete=false)")
    c = add("op", cmd_op, "alta operatie a executorului")
    c.add_argument("name")
    c.add_argument("--payload-file")
    return p


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    for noisy in ("pypdf", "trafilatura"):       # avertismentele lor umplu contextul directorului
        logging.getLogger(noisy).setLevel(logging.CRITICAL)
    args = build_parser().parse_args(argv)
    engine = None
    try:
        engine = open_engine()
        args.func(engine, args)
    except (ValueError, KeyError, OSError) as exc:
        print(f"EROARE: {exc}", file=sys.stderr)
        return 1
    finally:
        if engine is not None:
            engine.db.close()
    return 0
