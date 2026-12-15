"""Restore the pinned v2 code from the verified v1 reference and four patch parts."""
import argparse
import base64
import hashlib
import lzma
import shutil
import subprocess
import tempfile
from pathlib import Path

BASE = {
    'prototype.py': 'cdca22ef0f47ceb96d33575214bf0b1752518cc6b2064afb16b0e997ce4263a3',
    'test_prototype.py': '116f7573f14096d5f2c7bc04a094c69d3a4ace96298229e31587fff617248a3b',
    'demo.py': '1a67b550da2ad3939b0b69cdb615a5a575d2535b2b667b5bdff2a7145f3a94e6',
    'benchmark_retrieval.py': '6d786df2b1f2ff7574f9c8410d9efae0f91481a7c454012e83986667c2b32322',
    'import_bookmarklet.py': '2cd8ae256489bbcd3b2588047a064e5ceb5a07a7f91db1a514a1f44ec33f3da4',
    'test_tools.py': '1af66e8cda05caebdd89790a0f96a1c3ad3fe177b996b925d390a825de46c936',
}
FINAL = {**BASE,
    'prototype.py': '381f9e8bfe6119305ce057e1a851765e6f0caef7e0b523aac621464fd1678d08',
    'test_prototype.py': 'bf2abc9f9ebb1ee4a42a460a0df388d3aa5bfcca9f89fbac0bc75c2fa1a88995',
    'demo.py': '830aae3b2d55e6e3edc6e2339679e9a6e239b916aec5dd8c8880089362730847',
    'test_hardening.py': '39a262ad9c84c9067f2507001352675164d1cd12fda250da4acd30328a3309f6',
}
ENCODED_SHA = 'adc4cf468d8ca54541c52badde30d3ba37e1eb8fe738030a8f6f71091ceaca44'
COMPRESSED_SHA = '5e853b63e0f2e4d66fd917dd019f0291c5d35aefa9691b0191622d5583fffe42'
PATCH_SHA = 'a62c0aaeb4b265e4d2b1d07360f9e2445f76c43cf826aaf5fd7540844c1807db'


def verify(data, expected, label):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f'hash mismatch: {label}')
    return data


def restore(base, parts, dest):
    base, parts, dest = map(Path, (base, parts, dest))
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(dest)
    code = {name: verify((base/name).read_bytes(), sha, name) for name, sha in BASE.items()}
    encoded = b''.join((parts/f'patch.part0{i}.b64').read_bytes().strip() for i in range(4))
    verify(encoded, ENCODED_SHA, 'base64')
    packed = verify(base64.b64decode(encoded, validate=True), COMPRESSED_SHA, 'xz')
    patch = verify(lzma.decompress(packed), PATCH_SHA, 'patch')
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        work = root/'work'
        work.mkdir()
        for name, data in code.items():
            (work/name).write_bytes(data)
        patchfile = root/'hardening.patch'
        patchfile.write_bytes(patch)
        # Fixed commands and pinned patch; no remote input or source execution.
        for args in (['git','apply','--check',str(patchfile)], ['git','apply',str(patchfile)]):
            subprocess.run(args, cwd=work, check=True)
        if {p.name for p in work.iterdir()} != set(FINAL):
            raise ValueError('unexpected restored file set')
        for name, sha in FINAL.items():
            verify((work/name).read_bytes(), sha, name)
        shutil.copytree(work, dest)
    print('Restored and verified',len(FINAL),'v2 code files in',dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base')
    parser.add_argument('parts')
    parser.add_argument('dest')
    args = parser.parse_args()
    restore(args.base,args.parts,args.dest)
