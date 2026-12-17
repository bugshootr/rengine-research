"""Deterministic citation check for a finished report. No model call, no network.

Checks one report against the frozen corpus folder it was written from (index.md, numbered documents,
notes.md):
  - every URL in the report must be a URL that appears in the corpus (a URL the writer could not have
    read is flagged as `foreign_urls`);
  - every long quoted passage in the report must occur verbatim (whitespace and case normalized) in
    the corpus documents or the notes (`unmatched_quotes`);
  - long paragraphs that carry no citation at all are listed (`uncited_paragraphs`).
It reports; it never edits the report. A flagged item is a lead for the claim audit, not a verdict."""
from __future__ import annotations

import json
import re
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")
QUOTE_RE = re.compile(r"[\"\u201c]([^\"\u201d\n]{20,600})[\"\u201d]")
MIN_QUOTE_WORDS = 6
MIN_PARA_WORDS = 25


def norm_url(url: str) -> str:
    url = url.strip().rstrip(".,;:!?)")
    url = url.split("#", 1)[0]
    return re.sub(r"^https?://(www\.)?", "", url).rstrip("/").lower()


def norm_text(text: str) -> str:
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return " ".join(re.sub(r"[*_`]", "", text).lower().split())


def corpus_files(corpus: Path) -> list[Path]:
    return [p for p in sorted(corpus.glob("*.md")) if p.name != "draft.md"]


def corpus_urls(corpus: Path) -> set[str]:
    urls: set[str] = set()
    for p in corpus_files(corpus):
        text = p.read_text("utf-8", errors="replace")
        head = text if p.name in ("index.md", "notes.md") else text[:600]
        urls.update(norm_url(u) for u in URL_RE.findall(head))
    return urls


def report_urls(report: str) -> list[str]:
    seen: dict[str, str] = {}
    for u in URL_RE.findall(report):
        seen.setdefault(norm_url(u), u.rstrip(".,;:!?)"))
    return list(seen.values())


def _paragraphs(report: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", report) if p.strip()]


def is_cited(par: str) -> bool:
    return bool(URL_RE.search(par) or re.search(r"\[\d+\]|\[[^\]]+\]\(", par))


def check(report: str, corpus: Path) -> dict:
    known = corpus_urls(corpus)
    urls = report_urls(report)
    foreign = [u for u in urls if norm_url(u) not in known]
    quotes = [q for q in QUOTE_RE.findall(report) if len(q.split()) >= MIN_QUOTE_WORDS]
    wanted = {norm_text(q): q for q in quotes}
    for p in corpus_files(corpus):
        if not wanted:
            break
        body = norm_text(p.read_text("utf-8", errors="replace"))
        for key in [k for k in wanted if k in body]:
            del wanted[key]
    uncited = []
    for par in _paragraphs(report):
        if par.startswith("#") or par.startswith("|") or len(par.split()) < MIN_PARA_WORDS:
            continue
        if not is_cited(par):
            uncited.append(par[:160])
    body_pars = [p for p in _paragraphs(report) if not p.startswith("#") and len(p.split()) >= MIN_PARA_WORDS]
    return {"urls": len(urls), "foreign_urls": foreign, "quotes": len(quotes),
            "unmatched_quotes": list(wanted.values()), "paragraphs": len(body_pars),
            "uncited_paragraphs": uncited,
            "uncited_share": round(len(uncited) / len(body_pars), 3) if body_pars else 0.0}


def flags_text(result: dict, limit: int = 15) -> str:
    """The deterministic findings as text for the audit agent."""
    lines = [f"URL not found in the collected material: {u}" for u in result["foreign_urls"][:limit]]
    lines += [f'Quoted passage not found verbatim in any collected document: "{q[:200]}"'
              for q in result["unmatched_quotes"][:limit]]
    return "\n".join(lines)


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="python -m rengine.bench.citecheck", description=__doc__.split("\n")[0])
    ap.add_argument("--report", required=True)
    ap.add_argument("--corpus", required=True, help="the corpus folder (index.md, numbered files, notes.md)")
    a = ap.parse_args(argv)
    print(json.dumps(check(Path(a.report).read_text("utf-8"), Path(a.corpus)), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
