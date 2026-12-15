"""Synthetic offline index diagnostic. No real corpus, network, or model calls."""
import json, random, sqlite3, statistics, tempfile, time
from pathlib import Path

SEED = 20261215
SIZES = (10_000, 100_000)
TERMS = ('probealpha', 'probebeta', 'probegamma')
VOCAB = ('audio storage linux windows thermal driver battery memory thread latency controller '
         'signal buffer source backup file hardware power network display input output test '
         'configuration observation report user experience system workload profile').split()

def timed(fn):
    start = time.perf_counter()
    v = fn()
    return v, (time.perf_counter()-start)*1000

def probe(n, root):
    rng = random.Random(SEED)
    p = root / f'{n}.sqlite'
    db = sqlite3.connect(p)
    db.execute('CREATE TABLE docs(id INTEGER PRIMARY KEY, body TEXT NOT NULL)')
    def rows():
        for i in range(1,n+1):
            tokens = rng.choices(VOCAB,k=85)
            if i % 101 == 0: tokens.append(TERMS[0])
            if i % 1009 == 0: tokens.append(TERMS[1])
            if i % 17 == 0: tokens.append(TERMS[2])
            yield i, ' '.join(tokens)
    _, load_ms = timed(lambda: (db.executemany('INSERT INTO docs VALUES(?,?)',rows()),db.commit()))
    raw_bytes=p.stat().st_size
    def build():
        db.execute("CREATE VIRTUAL TABLE idx USING fts5(body, content='docs', content_rowid='id')")
        db.execute("INSERT INTO idx(idx) VALUES('rebuild')")
        db.commit()
    _, build_ms=timed(build)
    indexed_bytes=p.stat().st_size
    queries=[]
    for term in TERMS:
        def scan(): return db.execute('SELECT id FROM docs WHERE body LIKE ? ORDER BY id',('%'+term+'%',)).fetchall()
        def fts(): return db.execute('SELECT rowid FROM idx WHERE idx MATCH ? ORDER BY rowid',(term,)).fetchall()
        assert scan()==fts()
        times={'scan':[],'fts':[]}
        for j in range(12):
            for k,fn in ([('scan',scan),('fts',fts)] if j%2==0 else [('fts',fts),('scan',scan)]):
                _, ms=timed(fn);times[k].append(ms)
        queries.append({'term':term,'hits':len(fts()),'scan_median_ms':round(statistics.median(times['scan']),3),'fts_median_ms':round(statistics.median(times['fts']),3),'equal_ids':True})
    db.close()
    return dict(records=n,raw_db_bytes=raw_bytes,indexed_db_bytes=indexed_bytes,index_build_ms=round(build_ms,1),raw_load_ms=round(load_ms,1),queries=queries)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        report={'synthetic':True,'sqlite':sqlite3.sqlite_version,'seed':SEED,'repetitions_per_query':12,'results':[probe(n,Path(d)) for n in SIZES]}
    print(json.dumps(report,indent=2))
