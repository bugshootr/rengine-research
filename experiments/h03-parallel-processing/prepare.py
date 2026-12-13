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
archives.append(("H03-Numbered-Progress-002.zip", b"".join((ROOT / "parts" / f"progress-002-{i:02d}.bin").read_bytes() for i in range(3)), 918077, "7a1d9258ff44046e96e0dfdf88da8a9482794712ad38d32c54f9d55a59cf4a21"))

def destination(name):
    return DEST / "H03-Numbered-Progress-002" if name == "H03-Numbered-Progress-002.zip" else DEST

for name, data, size, digest in archives:
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit(f"Integrity failure: {name}")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.testzip() is not None:
            raise SystemExit(f"Corrupt archive: {name}")
        for member in z.infolist():
            target = (destination(name) / member.filename).resolve()
            if not target.is_relative_to(destination(name)):
                raise SystemExit(f"Unsafe archive member: {member.filename}")
DEST.mkdir(parents=True)
for name, data, size, digest in archives:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        z.extractall(destination(name))
    print(f"Verified and extracted: {name}")
print(DEST)
