"""Verify/restore the Q2/Q3 v1 archive. Python 3 standard library only."""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path
import tarfile


def verify_bytes(data, entry):
    if len(data) != entry['bytes']:
        raise ValueError(f"Size mismatch: {entry['path']}")
    if 'sha256' in entry and hashlib.sha256(data).hexdigest() != entry['sha256']:
        raise ValueError(f"SHA256 mismatch: {entry['path']}")
    blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
    if 'git_blob_sha1' in entry and blob != entry['git_blob_sha1']:
        raise ValueError(f"Git blob mismatch: {entry['path']}")


def load_archive(root):
    manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
    archive = manifest['archive']
    direct = root / archive['path']
    data = direct.read_bytes() if direct.is_file() else None
    present = [(root / p['path']).is_file() for p in manifest['parts']]
    if all(present):
        parts = []
        for p in manifest['parts']:
            part = (root / p['path']).read_bytes()
            verify_bytes(part, p)
            parts.append(part)
        decoded = base64.b64decode(b''.join(parts), validate=True)
        if data is not None and decoded != data:
            raise ValueError('Binary and encoded copies differ')
        data = decoded
    elif any(present):
        raise ValueError('Incomplete base64 part set')
    if data is None:
        raise ValueError('No archive or complete part set')
    verify_bytes(data, archive)
    expected = {p['path']: p for p in manifest['files']}
    if len(expected) != len(manifest['files']):
        raise ValueError('Duplicate manifest entry')
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:xz') as tar:
        for member in tar:
            name = member.name
            if name not in expected or name in files or not member.isfile():
                raise ValueError(f'Unexpected archive member: {name}')
            if member.size != expected[name]['bytes']:
                raise ValueError(f'Unexpected member size: {name}')
            if Path(name).is_absolute() or '..' in Path(name).parts or '\\' in name:
                raise ValueError(f'Unsafe archive name: {name}')
            payload = tar.extractfile(member).read()
            verify_bytes(payload, expected[name])
            files[name] = payload
    if files.keys() != expected.keys():
        raise ValueError('Missing archive member')
    return manifest, files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive_directory', type=Path)
    parser.add_argument('--restore', type=Path, help='New, nonexistent output directory')
    args = parser.parse_args()
    manifest, files = load_archive(args.archive_directory)
    if args.restore:
        args.restore.mkdir(parents=False, exist_ok=False)
        for name, data in files.items():
            target = args.restore / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as f:
                f.write(data)
    print(f"Verified {len(files)}/{manifest['expected_primary_responses']} original responses ({sum(map(len, files.values()))} bytes).")
    for item in manifest['missing']:
        print('Missing:', item['path'])


if __name__ == '__main__':
    main()
