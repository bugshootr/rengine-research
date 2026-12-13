"""Reassemble the exact supplied archives, verify integrity, and extract offline."""
from pathlib import Path
import hashlib
import zipfile
import sys
import io

ROOT = Path(__file__).resolve().parent
DEST = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "workspace"
archives = [
    ("H03-Numbered-Pack.zip", b"".join((ROOT / "parts" / f"numbered-{i:02d}.bin").read_bytes() for i in range(11)), 4164212, "973af59eb00a1fcb61e7ccd6b057d77111bc07414979242d0c348b4213ae1149"),
    ("H03-parallel-pilot.zip", (ROOT / "H03-parallel-pilot.zip").read_bytes(), 5972, "d01ba167f1708c239c8d406631befcf285d8de02f1cebd3bbde6c02dd07764f0"),
]
if DEST.exists():
    raise SystemExit("Destination already exists; choose a fresh directory.")
for name, data, size, digest in archives:
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit(f"Integrity failure: {name}")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.testzip() is not None:
            raise SystemExit(f"Corrupt archive: {name}")
        for member in z.infolist():
            target = (DEST / member.filename).resolve()
            if not target.is_relative_to(DEST):
                raise SystemExit(f"Unsafe archive member: {member.filename}")
DEST.mkdir(parents=True)
for name, data, size, digest in archives:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        z.extractall(DEST)
    print(f"Verified and extracted: {name}")
print(DEST)
