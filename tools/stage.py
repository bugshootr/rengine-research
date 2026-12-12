"""Aduna fisierele proiectului intr-un folder pentru GitHub si le scaneaza de secrete.
Se poate rula din nou: reface doar copiile pe care le-a facut."""
import collections
import gzip
import re
import shutil
import sqlite3
import zlib
import zipfile
from pathlib import Path

HOME = Path("C:/Users/DailyUser")
BASE = Path("C:/research-pipeline")
OUT = BASE / "github-upload"
SKIP_DIRS = {".venv", "__pycache__", ".git", "node_modules", ".models", "models"}
SKIP_EXT = re.compile(r"\.(db|db-wal|db-shm|db-journal|sqlite|pem|key|pyc|log|jsonl|onnx|gz|bin)$", re.I)
skipped = collections.Counter()


def copy_tree(src, dst):
    for f in sorted(src.rglob("*")):
        rel = f.relative_to(src)
        if not f.is_file() or rel.parts[0] == "dist":          # arhivele merg in builds/
            continue
        if SKIP_DIRS & set(rel.parts) or rel.parts[:2] in (("experiments", "oss"), ("bench", "oss")):
            skipped["mediu/descarcari terte"] += 1
        elif SKIP_EXT.search(f.name) or f.name.startswith(".env"):
            skipped["baze de date/loguri/binare"] += 1
        elif f.stat().st_size > 20_000_000:
            skipped["peste 20 MB"] += 1
        else:
            (dst / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst / rel)


for name in ("validated", "experimental", "builds", "conversation", "review", "data", "searxng-setup", "tools"):
    if (OUT / name).exists():
        shutil.rmtree(OUT / name)
copy_tree(BASE / "research-pipeline", OUT / "validated")
copy_tree(BASE / "research-pipeline-keepall", OUT / "experimental")
(OUT / "builds").mkdir(parents=True, exist_ok=True)
for z in [*(BASE / "research-pipeline/dist").glob("*.zip"), *(BASE / "research-pipeline-keepall/dist").glob("*.zip"),
          *(HOME / "Desktop").glob("research-pipeline*.zip"), *(HOME / "Desktop/arhiva-research-pipeline").glob("*.zip")]:
    shutil.copy2(z, OUT / "builds" / z.name)
(OUT / "conversation").mkdir()
for f in [HOME / "Documents/Codex/conversation-2026-12-12.md", *(HOME / "Desktop").glob("Conversatie*.md")]:
    if f.exists():
        shutil.copy2(f, OUT / "conversation" / f.name)
(OUT / "review").mkdir()
shutil.copy2(HOME / "Documents/Codex/research/blind-review-2026-12-12/blind-review.html", OUT / "review")
# baze de date: copie consistenta (API-ul de backup), apoi gzip
MAIN = BASE / "research-pipeline"
(OUT / "data").mkdir()
DBS = [("bench", MAIN / "bench/v4_hold.db"), ("bench", MAIN / "bench/v4_smoke.db"),
       *[("ranking", f) for f in sorted((MAIN / "experiments/2026-12-12-ranking/work").glob("*.db"))]]
for prefix, src in DBS:
    tmp = OUT / "data" / src.name
    a, b = sqlite3.connect(f"file:{src.as_posix()}?mode=ro", uri=True), sqlite3.connect(tmp)
    a.backup(b)
    a.close()
    b.close()
    with open(tmp, "rb") as f, gzip.open(OUT / "data" / f"{prefix}__{src.name}.gz", "wb", compresslevel=9) as g:
        shutil.copyfileobj(f, g)
    tmp.unlink()
shutil.copytree(BASE / "github-tools/searxng-setup", OUT / "searxng-setup")
(OUT / "tools").mkdir()
for f in (BASE / "github-tools").glob("*.py"):
    shutil.copy2(f, OUT / "tools" / f.name)
shutil.copy2(BASE / "research-pipeline-keepall/docs/HANDOFF.md", OUT / "HANDOFF.md")
if not (OUT / "README.md").exists():      # README-ul din depozit poate fi editat de altii
    (OUT / "README.md").write_text(
        "# rengine research (private)\n\n**Start with [HANDOFF.md](HANDOFF.md).**\n\n"
        "- `validated/` - validated engine (unchanged by the current experiments)\n"
        "- `experimental/` - keep-all, shared cooldowns, PubMed abstracts, benchmarks\n"
        "- `builds/` - labelled zip builds\n- `conversation/` - exported conversation\n"
        "- `review/` - blind labelling page\n- `data/` - stored runs (gzipped; fetched page text, keep private)\n"
        "- `searxng-setup/`, `tools/`\n\n"
        "Not included: virtual environments, downloaded models and datasets, other databases.\n",
        encoding="utf-8")

# scanare: secrete si adresa utilizatorului, inclusiv in arhive
SECRET = re.compile(rb"((?<![A-Za-z0-9-])sk-[A-Za-z0-9_-]{32,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|"
                    rb"AIza[A-Za-z0-9_-]{35}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|"
                    rb"secret_key\s*[:=]\s*[\"'][^\"'\n]{16,}|xox[abp]-[A-Za-z0-9-]{20,})")
# ce nu trebuie urcat (ex. adresa proprie): un fisier local, care nu se copiaza in depozit
MINE = re.compile((BASE / "github-tools/private-patterns.txt").read_bytes().strip(), re.I)
hits = collections.defaultdict(set)


def scan(label, data, third_party=False):
    for m in SECRET.findall(data):
        if third_party:                      # chei publice din paginile altora, nu ale noastre
            hits["TERTI"].add((label, m[:4].decode("utf-8", "replace")))
            continue
        hits["SECRET"].add((label, m[:14].decode("utf-8", "replace") + "..."))
    if MINE.search(data):
        hits["EMAIL"].add((label, "adresa utilizatorului"))


files = [f for f in OUT.rglob("*") if f.is_file() and ".git" not in f.parts]
for f in files:
    rel = f.relative_to(OUT).as_posix()
    if f.suffix == ".zip":
        with zipfile.ZipFile(f) as z:
            for n in z.namelist():
                scan(f"{rel}!{n}", z.read(n))
    elif f.parent.name == "data":
        tmp = OUT.parent / "github-tools" / "scan.db"
        with gzip.open(f) as g, open(tmp, "wb") as o:
            shutil.copyfileobj(g, o)
        db = sqlite3.connect(tmp)
        for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE '%VIRTUAL%'"):
            for row in db.execute(f'SELECT * FROM "{table}"'):
                for v in row:
                    if isinstance(v, str):
                        scan(f"{rel}:{table}", v.encode("utf-8", "replace"), third_party=True)
                    elif table == "blobs" and isinstance(v, bytes):
                        scan(f"{rel}:{table}", zlib.decompress(v), third_party=True)
        db.close()
        tmp.unlink()
    else:
        scan(rel, f.read_bytes())
print(len(files), "fisiere,", round(sum(f.stat().st_size for f in files) / 1e6, 1), "MB | omise:", dict(skipped))
print("cel mai mare:", max((f.stat().st_size, f.name) for f in files))
for k, v in sorted(hits.items()):
    print(k, len(v), sorted(v)[:10])
if not hits:
    print("scanare: nimic gasit")
