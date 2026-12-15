#!/usr/bin/env python3
"""Build the frozen nested source-budget test files from this archive."""
import argparse, hashlib, json, re, zipfile
from pathlib import Path
from collections import defaultdict

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path)
    ap.add_argument("--out", type=Path, default=Path("source-budget-tests"))
    args = ap.parse_args()
    with zipfile.ZipFile(args.archive) as z:
        if z.testzip() is not None:
            raise ValueError("ZIP CRC failed")
        names = [x for x in z.namelist() if not x.endswith("/")]
        if len(set(names)) != len(names):
            raise ValueError("Duplicate archive paths")
        matches = [x for x in names if x.endswith("/budget-manifest.json") or x == "budget-manifest.json"]
        if len(matches) != 1:
            raise ValueError("Expected exactly one budget-manifest.json")
        prefix = matches[0][:-len("budget-manifest.json")]
        def load(name):
            return json.loads(z.read(prefix + name))
        catalog = load("source-catalog.json")
        manifest = load("budget-manifest.json")
        records = catalog["records"]
        ids = {r[0] for r in records}
        assert len(records) == len(ids) == 8398
        files = []
        for name, sha in catalog["files"]:
            content = z.read(prefix + "raw/" + name)
            files.append(content.decode("utf-8").splitlines(keepends=True))
        by_root = defaultdict(set)
        for rid, fi, root, start, end, *_ in records:
            lines = files[fi]
            assert 1 <= start <= end <= len(lines), rid
            assert lines[start-1].startswith("[" + rid + " "), rid
            assert lines[end-1].strip() == "[END " + rid + "]", rid
            by_root[root].add(rid)
        # Each thread header may have multiple physical segments.
        headers = defaultdict(list)
        for root, fi, tid, title, start in catalog["threads"]:
            line = files[fi][start-1]
            assert line.startswith("=== THREAD ") and tid in line, (root, fi, start)
            headers[fi].append((start, root, tid))
        for fi in headers:
            headers[fi].sort()
        args.out.mkdir(parents=True, exist_ok=True)
        results = []
        previous = set()
        for arm in manifest["arms"]:
            selected = set(arm["recordIds"])
            roots = set(arm["roots"])
            assert previous <= selected <= ids
            assert selected == set().union(*(by_root[r] for r in roots))
            assert len(selected) == arm["actual"] <= arm["budget"]
            by_file = defaultdict(list)
            for rec in records:
                if rec[0] in selected:
                    by_file[rec[1]].append(rec)
            chunks = []
            emitted = set()
            for fi, (name, sha) in enumerate(catalog["files"]):
                if fi not in by_file:
                    continue
                chunks.append("\n===== ORIGINAL FILE: " + name + " =====\n")
                current = None
                for rid, _, root, start, end, *_ in sorted(by_file[fi], key=lambda r:r[3]):
                    eligible = [h for h in headers[fi] if h[0] <= start and h[1] == root]
                    assert eligible, (rid, root)
                    header = eligible[-1]
                    if header != current:
                        chunks.append("\n" + files[fi][header[0]-1].rstrip("\r\n") + "\n\n")
                        current = header
                    chunks.extend(files[fi][start-1:end])
                    chunks.append("\n" if chunks[-1].endswith(("\n", "\r")) else "\n\n")
                    assert rid not in emitted
                    emitted.add(rid)
            assert emitted == selected
            payload = "".join(chunks).encode("utf-8")
            found = re.findall(rb"(?m)^\[(R\d{4,5}) [PC] ", payload)
            assert len(found) == len(selected) and {x.decode() for x in found} == selected
            out = args.out / ("corpus_%04d.txt" % arm["budget"])
            out.write_bytes(payload)
            results.append({"file":out.name,"budget":arm["budget"],"records":len(selected),"threads":len(roots),"bytes":len(payload),"sha256":hashlib.sha256(payload).hexdigest()})
            previous = selected
        assert previous == ids
        (args.out / "build-audit.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
        for r in results:
            print(r["file"], r["records"], "records;", r["threads"], "threads;", r["bytes"], "bytes")
        print("Done. Attach only the selected corpus TXT, never the source archive, manifest, or build audit.")
if __name__ == "__main__":
    main()
