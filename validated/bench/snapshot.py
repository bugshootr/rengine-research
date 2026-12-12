"""Arhiva etichetata si hash-uita a codului validat (fara .env, baze, modele, medii, iesiri brute)."""
import hashlib, re, sys, zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".venv", ".models", "__pycache__", "models", "out", "node_modules", ".git", "arhiva", "dist", "oss"}
files = []
for f in sorted(ROOT.rglob("*")):
    rel = f.relative_to(ROOT)
    if not f.is_file() or SKIP_DIRS & set(rel.parts):
        continue
    if rel.name.startswith(".env") and rel.name != ".env.example":
        continue
    if re.search(r"\.(db|db-wal|db-shm|sqlite|pem|log|zip|pyc|jsonl)$", rel.name):
        continue
    if rel.parts[0] == "bench" and len(rel.parts) > 1 and rel.parts[1].startswith("out"):
        if f.suffix != ".md" or "llm" in rel.parts or len(rel.parts) > 4:
            continue
    files.append((f, rel))
h = hashlib.sha256()
for f, rel in files:
    h.update(rel.as_posix().encode() + b"\0" + f.read_bytes())
label = sys.argv[1] if len(sys.argv) > 1 else "validare"
out = ROOT / "dist" / f"research-pipeline-v2-{label}-{date.today():%Y.%m.%d}-{h.hexdigest()[:12]}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f, rel in files:
        z.write(f, "research-pipeline/" + rel.as_posix())
print(out, len(files), "fisiere", round(out.stat().st_size / 1e6, 2), "MB")
