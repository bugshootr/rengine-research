"""E4b: the extractors on pages the engine could not read, from the stored bench databases.

Input: bench DBs (data/bench__*.db.gz, unpacked). Pages = documents with status failed/fara_text or
partial/text_scurt whose raw HTML blob was kept. For each page every extractor runs on the same raw
HTML; we count how many reach the engine's 120-word 'complete' threshold, and how many of those are not
a block/cookie page (is_block_page from the engine).

    python e4_failed_pages.py DB [DB ...]
"""
import sqlite3
import sys
import zlib
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "validated"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from e4_wcxb import extractor  # noqa: E402
from rengine.extract import is_block_page  # noqa: E402

MIN_WORDS = 120


def pages(dbs):
    for db in dbs:
        c = sqlite3.connect(db)
        q = ("SELECT d.source_id, d.status, d.reason, s.url, s.source_type, b.data, b.content_type "
             "FROM documents d JOIN sources s ON s.id=d.source_id JOIN blobs b ON b.sha256=d.raw_sha "
             "WHERE (d.status='failed' AND d.reason='fara_text') OR (d.status='partial' AND d.reason='text_scurt')")
        for sid, st, rs, url, stype, data, ct in c.execute(q):
            data = zlib.decompress(data)          # the engine stores blobs zlib-compressed
            if "html" not in (ct or "") and not data[:200].lower().lstrip().startswith((b"<!doctype", b"<html")):
                continue
            yield f"{Path(db).stem}:{sid}", st, rs, url, stype or "", data.decode("utf-8", errors="replace")


def main(dbs):
    items = list(pages(dbs))
    print(f"{len(items)} stored HTML pages that the engine marked failed/no text or partial/short text")
    names = ["ours", "traf_recall", "resiliparse", "resiliparse_page", "readability"]
    fns = {n: extractor(n) for n in names}
    words = {n: [] for n in names}
    for pid, st, rs, url, stype, html in items:
        t = "forum" if stype in ("forum", "qa") else "article"
        for n in names:
            try:
                text = fns[n](html, url, t) or ""
            except Exception:
                text = ""
            words[n].append((len(text.split()), is_block_page(text)))
    print("| extractor | pages with >=120 words | of those, block/cookie page | usable (>=120 words, not block page) | median words |")
    print("|---|---|---|---|---|")
    import statistics
    for n in names:
        w = words[n]
        ge = sum(x[0] >= MIN_WORDS for x in w)
        blk = sum(x[0] >= MIN_WORDS and x[1] for x in w)
        print(f"| {n} | {ge} | {blk} | {ge - blk} | {statistics.median(x[0] for x in w):.0f} |")
    rec = Counter()
    for i in range(len(items)):
        if words["ours"][i][0] < MIN_WORDS:
            for n in names[1:]:
                x = words[n][i]
                if x[0] >= MIN_WORDS and not x[1]:
                    rec[n] += 1
    print("\nRecovered (ours < 120 words, alternative usable):", dict(rec))
    any_ = sum(any(words[n][i][0] >= MIN_WORDS and not words[n][i][1] for n in names[1:]) and words["ours"][i][0] < MIN_WORDS
               for i in range(len(items)))
    print("Pages ours misses that at least one alternative recovers:", any_)


if __name__ == "__main__":
    main(sys.argv[1:])
