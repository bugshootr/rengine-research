"""Restore the pinned offline reference bundle; never executes its contents."""
import argparse
import base64
import hashlib
import io
import json
import tarfile
from pathlib import Path

ARCHIVE_SHA256 = '9296acae0b25e291d2397a77079f84ed19c2ea9c2ca6a77f5480c4b0670aec09'
B64_SHA256 = 'ffae976fbc72ad65230e6ba60100c35bbd9a7a1369a75a2684a043239bd3d4d8'
EXPECTED = {'README.md','prototype.py','test_prototype.py','import_bookmarklet.py','benchmark_retrieval.py','test_tools.py','demo.py','demo-result.json','test-log.txt','MANIFEST.json'}

def restore(source, dest):
    source=Path(source);dest=Path(dest)
    s=''.join((source/f'bundle.part0{i}.b64').read_text(encoding='ascii').strip() for i in range(5))
    if hashlib.sha256(s.encode('ascii')).hexdigest()!=B64_SHA256: raise ValueError('encoded bundle hash mismatch')
    raw=base64.b64decode(s,validate=True)
    if hashlib.sha256(raw).hexdigest()!=ARCHIVE_SHA256: raise ValueError('archive hash mismatch')
    with tarfile.open(fileobj=io.BytesIO(raw),mode='r:xz') as t:
        members=t.getmembers()
        if {m.name for m in members}!=EXPECTED or len(members)!=len(EXPECTED) or any(not m.isfile() or m.size>100000 for m in members): raise ValueError('unexpected archive members')
        data={m.name:t.extractfile(m).read() for m in members}
    manifest=json.loads(data['MANIFEST.json'])
    if set(manifest)!=EXPECTED-{'MANIFEST.json'}: raise ValueError('invalid manifest')
    for name,v in manifest.items():
        if len(data[name])!=v['bytes'] or hashlib.sha256(data[name]).hexdigest()!=v['sha256']: raise ValueError('file hash mismatch: '+name)
    dest.mkdir(parents=True,exist_ok=False)
    for name,body in data.items(): (dest/name).write_bytes(body)
    print('Verified and restored',len(data),'files to',dest)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('dest');a=p.parse_args();restore(a.source,a.dest)
