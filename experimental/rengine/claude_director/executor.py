"""Run state for director-driven collection. Based on the offline reference v2 (restored from
experiments/director-offline-hardening-v2, hashes verified, 42/42 tests on the PC). No network or
model calls here: live.py acquires documents and hands them in through `fixtures`.
Changes against v2: a pending snippet-only member is upgraded when better text arrives, and
search_corpus has a `terms` mode (any word, BM25). The mailbox is unused by the local director.
"""
import argparse
import hashlib
import json
import os
import tempfile
import random
import re
import sqlite3
import time
from pathlib import Path


def dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys() <= set(required) | set(optional), 'invalid fields')


def identifier(s):
    require(isinstance(s, str) and re.fullmatch(r'[A-Za-z0-9_-]{1,80}', s) is not None, 'invalid ID')
    return s


def integer(x, lo=0, hi=1000000):
    require(type(x) is int and lo <= x <= hi, 'invalid integer')
    return x


SCHEMA = '''
CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, brief TEXT NOT NULL, target INTEGER NOT NULL,
 targets TEXT NOT NULL, scope TEXT NOT NULL, watermark INTEGER NOT NULL, revision INTEGER NOT NULL DEFAULT 0,
 paused INTEGER NOT NULL DEFAULT 0, audit_revision INTEGER, observation_watermark INTEGER NOT NULL,
 allowed_tiers TEXT NOT NULL, index_epoch INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS docs(seq INTEGER PRIMARY KEY, id TEXT NOT NULL, version TEXT NOT NULL,
 title TEXT NOT NULL, body TEXT NOT NULL, url TEXT NOT NULL, tier TEXT NOT NULL, tags TEXT NOT NULL,
 UNIQUE(id,version));
CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(title,body,content='docs',content_rowid='seq');
CREATE TRIGGER IF NOT EXISTS docs_ai AFTER INSERT ON docs BEGIN
 INSERT INTO fts(rowid,title,body) VALUES(new.seq,new.title,new.body); END;
CREATE TABLE IF NOT EXISTS members(run TEXT, id TEXT, version TEXT, origin TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'pending', reason TEXT, priority INTEGER DEFAULT 5, tags TEXT NOT NULL DEFAULT '[]',
 PRIMARY KEY(run,id), FOREIGN KEY(run) REFERENCES runs(id), FOREIGN KEY(id,version) REFERENCES docs(id,version));
CREATE TABLE IF NOT EXISTS archive_snapshot(run TEXT,seq INTEGER,origin TEXT NOT NULL,tags TEXT NOT NULL,PRIMARY KEY(run,seq));
CREATE TABLE IF NOT EXISTS observations(run TEXT,id TEXT,version TEXT,provider TEXT,query TEXT,rank INTEGER,origin TEXT NOT NULL,tags TEXT NOT NULL,
 PRIMARY KEY(run,id,version,provider,query,rank));
CREATE TABLE IF NOT EXISTS reviews(seq INTEGER PRIMARY KEY,run TEXT,id TEXT,version TEXT,status TEXT,reason TEXT,locator TEXT);
CREATE TABLE IF NOT EXISTS commands(id TEXT PRIMARY KEY,hash TEXT NOT NULL,response TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tasks(run TEXT,id TEXT,source_ids TEXT,status TEXT,worker TEXT,lease INTEGER,epoch INTEGER DEFAULT 0,
 output TEXT, fingerprint TEXT,PRIMARY KEY(run,id));
CREATE TABLE IF NOT EXISTS audits(run TEXT,id TEXT,revision INTEGER,sample TEXT,verdict TEXT,PRIMARY KEY(run,id));
'''


class Engine:
    def __init__(self, path, fixtures=None):
        self.db = sqlite3.connect(path, isolation_level=None, timeout=10)
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA foreign_keys=ON')
        required={'runs':{'allowed_tiers','index_epoch'},'tasks':{'fingerprint'},'members':{'tags'},'archive_snapshot':{'origin','tags'},'observations':{'origin','tags'}}
        existing={r[0] for r in self.db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for table,columns in required.items():
            if table in existing and not columns <= {r[1] for r in self.db.execute(f'PRAGMA table_info({table})')}:
                self.db.close(); raise ValueError('legacy prototype database: use a new database; migration not implemented')
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.executescript(SCHEMA)
        self.fixtures = fixtures or {}
        self.scope_key = None

    def rows(self, sql, args=()):
        return [dict(x) for x in self.db.execute(sql, args)]

    def one(self, sql, args=()):
        x = self.db.execute(sql, args).fetchone()
        return dict(x) if x else None

    def run(self, rid):
        row = self.one('SELECT * FROM runs WHERE id=?', (rid,))
        require(row is not None, 'unknown run')
        return row

    def status(self, rid):
        r = self.run(rid)
        counts = {s: 0 for s in ('pending','accepted','excluded','uncertain')}
        origins = {}
        for x in self.rows('SELECT status,origin,count(*) n FROM members WHERE run=? GROUP BY status,origin',(rid,)):
            counts[x['status']] += x['n']
            if x['status']=='accepted': origins[x['origin']]=x['n']
        targets=json.loads(r['targets'])
        return dict(revision=r['revision'],target=r['target'],counts=counts,origins=origins,
                    deficit=max(0,r['target']-counts['accepted']), origin_deficits={k:max(0,v-origins.get(k,0)) for k,v in targets.items()},
                    paused=bool(r['paused']),audit_current=r['audit_revision']==r['revision'])

    def execute(self, cmd):
        """One atomic command. The local fixture trust boundary is NOT remote authentication."""
        fields(cmd, ('schema','command_id','run_id','revision','op','payload'))
        require(type(cmd['schema']) is int and cmd['schema']==1, 'unsupported schema')
        cid,rid=identifier(cmd['command_id']),identifier(cmd['run_id'])
        rev=integer(cmd['revision']); op=cmd['op']; p=cmd['payload']; require(isinstance(op,str),'invalid operation')
        encoded=dump(cmd); require(len(encoded.encode('utf-8'))<=500000,'command too large'); h=digest(encoded)
        self.db.execute('BEGIN IMMEDIATE')
        try:
            prior=self.one('SELECT * FROM commands WHERE id=?',(cid,))
            if prior:
                require(prior['hash']==h,'command ID collision')
                self.db.execute('COMMIT'); return json.loads(prior['response'])
            if op=='create_run':
                require(rev==0,'create revision must be 0'); result=self.create(rid,p)
            else:
                r=self.run(rid); require(r['revision']==rev,'stale revision')
                read_ops={'status','results','search_corpus','read_source','export','task_status'}
                require(not r['paused'] or op in read_ops|{'resume'},'run paused')
                result=self.dispatch(rid,r,op,p)
                if op not in read_ops:
                    self.db.execute('UPDATE runs SET revision=revision+1,index_epoch=index_epoch+? WHERE id=?',(int(op in {'search_batch','review','reuse'}),rid))
                    if op=='audit_verdict' and result['passed']:
                        self.db.execute('UPDATE runs SET audit_revision=revision WHERE id=?',(rid,))
            response=dict(schema=1,command_id=cid,run_id=rid,request_hash=h,revision=self.run(rid)['revision'],result=result)
            self.db.execute('INSERT INTO commands VALUES(?,?,?)',(cid,h,dump(response)))
            self.db.execute('COMMIT'); return response
        except BaseException:
            self.db.execute('ROLLBACK'); self.scope_key=None; raise

    def create(self,rid,p):
        fields(p,('brief','target','targets','scope'),('allowed_tiers',))
        tiers=p.get('allowed_tiers',['full']);require(isinstance(tiers,list) and tiers and all(t in ('full','abstract') for t in tiers),'invalid access tiers')
        require(isinstance(p['brief'],str) and p['brief'].strip() and len(p['brief'].encode('utf-8'))<=16000,'invalid brief')
        n=integer(p['target'],1); self.check_targets(p['targets'],n)
        require(p['scope'] in ('fresh_only','fresh_plus_archive','archive_only'),'invalid scope')
        w=self.one('SELECT coalesce(max(seq),0) n FROM docs')['n']
        ow=self.one('SELECT coalesce(max(rowid),0) n FROM observations')['n']
        self.db.execute('INSERT INTO runs(id,brief,target,targets,scope,watermark,observation_watermark,allowed_tiers) VALUES(?,?,?,?,?,?,?,?)',(rid,p['brief'],n,dump(p['targets']),p['scope'],w,ow,dump(tiers)))
        if p['scope']!='fresh_only':
            # Freeze one latest accepted version per canonical ID, with its earliest accepted member's credited origin and tags.
            self.db.execute("""INSERT INTO archive_snapshot(run,seq,origin,tags)
                SELECT ?,seq,origin,tags FROM (
                    SELECT d.seq,m.origin,m.tags,row_number() OVER(PARTITION BY d.id ORDER BY d.seq DESC,m.rowid) rn
                    FROM docs d JOIN members m USING(id,version) WHERE m.status='accepted' AND d.seq<=?
                ) WHERE rn=1""",(rid,w))
        return self.status(rid)

    @staticmethod
    def check_targets(t,n):
        require(isinstance(t,dict) and t and all(isinstance(k,str) and k for k in t),'invalid targets')
        require(sum(integer(v) for v in t.values())==n,'quota sum differs from target')

    def acquire(self,rid,r,p):
        fields(p,('provider','query'))
        require(r['scope']!='archive_only','archive-only run')
        require(all(isinstance(p[k],str) and 0<len(p[k])<=4000 for k in ('provider','query')),'invalid query/provider'); key=p['provider']+'|'+p['query']; require(key in self.fixtures,'fixture query not registered')
        new=0
        for rank,d in enumerate(self.fixtures[key],1):
            fields(d,('id','title','body','url','tier','tags','origin'))
            sid=identifier(d['id']); require(d['origin'] in json.loads(r['targets']),'origin not enabled')
            require(d['tier'] in ('full','abstract','snippet'),'invalid tier')
            require(all(isinstance(d[k],str) for k in ('title','body','url','origin')) and isinstance(d['tags'],list) and all(isinstance(t,str) for t in d['tags']),'invalid fixture')
            version=digest(dump({k:d[k] for k in ('title','body','url','tier')}))
            self.db.execute('INSERT OR IGNORE INTO docs(id,version,title,body,url,tier,tags) VALUES(?,?,?,?,?,?,?)',(sid,version,d['title'],d['body'],d['url'],d['tier'],dump(d['tags'])))
            new+=self.db.execute('INSERT OR IGNORE INTO members(run,id,version,origin,tags) VALUES(?,?,?,?,?)',(rid,sid,version,d['origin'],dump(d['tags']))).rowcount
            self.db.execute('INSERT OR IGNORE INTO observations VALUES(?,?,?,?,?,?,?,?)',(rid,sid,version,p['provider'],p['query'],rank,d['origin'],dump(d['tags'])))
            m=self.member(rid,sid)
            if m['version']!=version and m['status']=='pending' and m['tier']=='snippet' and d['tier']!='snippet':
                self.db.execute('UPDATE members SET version=? WHERE run=? AND id=?',(version,rid,sid));m=self.member(rid,sid)
            if m['version']==version:
                tags=sorted(set(json.loads(m['tags']))|set(d['tags']))
                self.db.execute('UPDATE members SET tags=? WHERE run=? AND id=?',(dump(tags),rid,sid))
        return dict(new=new,returned=len(self.fixtures[key]))

    def member(self,rid,sid):
        x=self.one('SELECT m.*,d.body,d.tier FROM members m JOIN docs d USING(id,version) WHERE m.run=? AND m.id=?',(rid,sid))
        require(x is not None,'source not in run'); return x

    def review(self,rid,p,apply=True):
        fields(p,('decisions',)); require(isinstance(p['decisions'],list) and 0<len(p['decisions'])<=100,'bad batch')
        seen=set()
        for d in p['decisions']:
            fields(d,('id','version','status','reason','start','end'))
            sid=identifier(d['id']); require(sid not in seen,'duplicate decision'); seen.add(sid)
            m=self.member(rid,sid); require(m['version']==d['version'],'stale source version')
            require(d['status'] in ('accepted','excluded','uncertain','pending') and isinstance(d['reason'],str) and d['reason'].strip(),'bad decision')
            start=integer(d['start'],0,len(m['body'])); end=integer(d['end'],start,len(m['body']))
            if d['status']=='accepted': require(m['tier'] in json.loads(self.run(rid)['allowed_tiers']) and end>start and m['body'][start:end].strip(),'no eligible evidence')
            if not apply: continue
            self.db.execute('UPDATE members SET status=?,reason=? WHERE run=? AND id=?',(d['status'],d['reason'],rid,sid))
            self.db.execute('INSERT INTO reviews(run,id,version,status,reason,locator) VALUES(?,?,?,?,?,?)',(rid,sid,d['version'],d['status'],d['reason'],dump([start,end])))
        return dict(reviewed=len(seen))

    def visible(self,rid,r,view='research'):
        require(view in ('research','accepted','audit'),'invalid view')
        # Membership (even excluded) overrides any historical version of the same identity.
        statuses={'research':" AND m.status!='excluded'",'accepted':" AND m.status='accepted'",'audit':''}
        member='EXISTS(SELECT 1 FROM members m WHERE m.run=? AND m.id=d.id AND m.version=d.version'+statuses[view]+')'
        clauses=[member];args=[rid]
        if r['scope']!='fresh_only' and view!='accepted':
            clauses.append('EXISTS(SELECT 1 FROM archive_snapshot a WHERE a.run=? AND a.seq=d.seq) AND NOT EXISTS(SELECT 1 FROM members m WHERE m.run=? AND m.id=d.id)');args.extend([rid,rid])
        return '('+' OR '.join('('+c+')' for c in clauses)+')',args

    @staticmethod
    def page_revision(r,p):
        key=digest(dump([r['id'],{k:v for k,v in p.items() if k not in ('after','cursor_revision','cursor_key','limit')}]))
        if p['after']>0:
            require(type(p.get('cursor_revision')) is int and p['cursor_revision']==r['revision'] and p.get('cursor_key')==key,'stale or mismatched cursor')
        return key

    @staticmethod
    def page(rows,limit,after,revision,**extra):
        # Bound returned pages; never silently omit a row. Large single-row metadata requires separate lookup in production.
        result=dict(rows=[],next=None,cursor_revision=revision,**extra)
        for row in rows[:limit]:
            candidate={**result,'rows':result['rows']+[row],'next':after+len(result['rows'])+1}
            if len(dump(candidate).encode('utf-8'))>128000:
                require(result['rows'],'single result exceeds page byte cap');break
            result['rows'].append(row)
        if len(rows)>len(result['rows']):result['next']=after+len(result['rows'])
        return result

    def search(self,rid,r,p):
        fields(p,('query','mode','limit','after'),('category','view','cursor_revision','cursor_key'))
        q=p['query']; require(isinstance(q,str) and q.strip() and len(q)<=200,'invalid query')
        limit=integer(p['limit'],1,100); after=integer(p['after']); cursor_key=self.page_revision(r,p); view=p.get('view','research'); vis,args=self.visible(rid,r,view)
        cat=p.get('category'); require(cat is None or isinstance(cat,str),'invalid category')
        # Categories belong to the run membership or frozen historical snapshot, not global text rows.
        extra=" AND EXISTS(SELECT 1 FROM json_each(coalesce((SELECT m.tags FROM members m WHERE m.run=? AND m.id=d.id AND m.version=d.version),(SELECT a.tags FROM archive_snapshot a WHERE a.run=? AND a.seq=d.seq),'[]')) WHERE value=?)" if cat else ""
        extra_args=[rid,rid,cat] if cat else []
        # Exact lexical term/phrase: quote input; no user-supplied SQL or FTS operators.
        if p['mode'] in ('lexical','terms'):
            # Scope-specific FTS statistics avoid earlier archive affecting fresh-only rankings.
            # Rebuild on own run revision; this is a correctness reference, not a scalable cache.
            key=(rid,r['index_epoch'],view)
            if self.scope_key!=key:
                self.db.execute('DROP TABLE IF EXISTS temp.scope_fts')
                self.db.execute('CREATE VIRTUAL TABLE temp.scope_fts USING fts5(title,body)')
                self.db.execute('INSERT INTO temp.scope_fts(rowid,title,body) SELECT d.seq,d.title,d.body FROM docs d WHERE '+vis,args)
                self.scope_key=key
            sql='SELECT d.seq,d.id,d.version,d.title,d.url,d.tier,snippet(scope_fts,1,\'[\',\']\',\' … \',24) excerpt FROM temp.scope_fts JOIN docs d ON d.seq=scope_fts.rowid WHERE scope_fts MATCH ? AND '+vis+extra+' ORDER BY bm25(scope_fts),d.id,d.version LIMIT ? OFFSET ?'
            words=re.findall(r'\w+',q) if p['mode']=='terms' else [q]
            require(words,'invalid query')
            args=[' OR '.join('"'+w.replace('"','""')+'"' for w in words)]+args+extra_args+[limit+1,after]
        else:
            require(p['mode']=='scan','invalid mode')
            sql='SELECT d.seq,d.id,d.version,d.title,d.url,d.tier,substr(d.body,1,500) excerpt FROM docs d WHERE instr(lower(d.body),lower(?))>0 AND '+vis+extra+' ORDER BY d.id,d.version LIMIT ? OFFSET ?'
            args=[q]+args+extra_args+[limit+1,after]
        found=self.rows(sql,args)
        for row in found:
            member=self.one('SELECT status FROM members WHERE run=? AND id=? AND version=?',(rid,row['id'],row['version']))
            row['membership_status']=member['status'] if member else 'archive_candidate'
        return self.page(found,limit,after,r['revision'],cursor_key=cursor_key)

    def task_fingerprint(self,rid,ids):
        rows=[]
        for sid in ids:
            m=self.member(rid,sid)
            review=self.one('SELECT coalesce(max(seq),0) n FROM reviews WHERE run=? AND id=?',(rid,sid))
            rows.append([sid,m['version'],m['status'],review['n']])
        return digest(dump(rows))

    def dispatch(self,rid,r,op,p):
        if op=='status': fields(p,()); return self.status(rid)
        if op=='search_batch': return self.acquire(rid,r,p)
        if op=='review': return self.review(rid,p)
        if op=='set_targets':
            fields(p,('targets',));self.check_targets(p['targets'],r['target'])
            self.db.execute('UPDATE runs SET targets=? WHERE id=?',(dump(p['targets']),rid));return {'ok':True}
        if op in ('pause','resume'):
            fields(p,());self.db.execute('UPDATE runs SET paused=? WHERE id=?',(int(op=='pause'),rid));return {'paused':op=='pause'}
        if op=='results':
            fields(p,('limit','after'),('cursor_revision','cursor_key')); limit=integer(p['limit'],1,100); after=integer(p['after']);cursor_key=self.page_revision(r,p)
            rows=self.rows('SELECT m.id,m.version,m.origin,m.status,m.tags,d.title,d.url,d.tier,substr(d.body,1,1000) excerpt FROM members m JOIN docs d USING(id,version) WHERE m.run=? ORDER BY m.id LIMIT ? OFFSET ?',(rid,limit+1,after))
            for x in rows:
                x['observations']=self.rows('SELECT o.run,o.provider,o.query,o.rank,o.version,o.origin,o.tags FROM observations o JOIN docs d USING(id,version) WHERE o.id=? AND (o.run=? OR (o.version=? AND o.rowid<=? AND EXISTS(SELECT 1 FROM archive_snapshot a WHERE a.run=? AND a.seq=d.seq))) ORDER BY o.run,o.provider,o.query,o.rank',(x['id'],rid,x['version'],r['observation_watermark'],rid))
            return self.page(rows,limit,after,r['revision'],brief=r['brief'],cursor_key=cursor_key)
        if op=='search_corpus': return self.search(rid,r,p)
        if op=='read_source':
            fields(p,('id','version','start','length'),('view',));vis,args=self.visible(rid,r,p.get('view','research'))
            d=self.one('SELECT d.* FROM docs d WHERE d.id=? AND d.version=? AND '+vis,[p['id'],p['version']]+args);require(d is not None,'out of scope')
            start=integer(p['start'],0,len(d['body']));length=integer(p['length'],1,20000)
            return dict(id=d['id'],version=d['version'],start=start,text=d['body'][start:start+length],total=len(d['body']))
        if op=='reuse':
            fields(p,('id','version'),('origin',));require(r['scope']!='fresh_only','archive disabled')
            d=self.one('SELECT d.*,a.origin AS credited_origin,a.tags AS snapshot_tags FROM docs d JOIN archive_snapshot a ON a.seq=d.seq WHERE d.id=? AND d.version=? AND a.run=?',(p['id'],p['version'],rid));require(d is not None,'outside frozen snapshot')
            origin=d['credited_origin'];require(origin in json.loads(r['targets']),'origin not enabled')
            require(p.get('origin',origin)==origin,'origin differs from frozen provenance')
            existing=self.one('SELECT version,origin FROM members WHERE run=? AND id=?',(rid,p['id']))
            require(existing is None or existing['version']==p['version'],'another version already selected')
            self.db.execute('INSERT OR IGNORE INTO members(run,id,version,origin,tags) VALUES(?,?,?,?,?)',(rid,p['id'],p['version'],origin,d['snapshot_tags']));return {'ok':True}
        if op=='audit_sample':
            fields(p,('id','size','seed'));aid=identifier(p['id']);n=integer(p['size'],1,1000);seed=integer(p['seed'],0,2**32-1)
            rng=random.Random(seed);sample={}
            for s in ('accepted','excluded'):
                ids=[x['id'] for x in self.rows('SELECT id FROM members WHERE run=? AND status=? ORDER BY id',(rid,s))];sample[s]=rng.sample(ids,min(n,len(ids)))
            self.db.execute('INSERT INTO audits VALUES(?,?,?,?,NULL)',(rid,aid,r['revision']+1,dump(sample)))
            return sample
        if op=='audit_verdict':
            fields(p,('id','decisions'));a=self.one('SELECT * FROM audits WHERE run=? AND id=?',(rid,p['id']));require(a and a['revision']==r['revision'] and a['verdict'] is None,'stale audit')
            sample=json.loads(a['sample']); expected={sid:status for status,ids in sample.items() for sid in ids}
            require(isinstance(p['decisions'],list) and len(p['decisions'])==len(expected),'incomplete audit')
            seen=set();passed=bool(sample['accepted'])
            for d in p['decisions']:
                fields(d,('id','version','verdict','reason','start','end'));sid=identifier(d['id'])
                require(sid in expected and sid not in seen,'unexpected audit ID');seen.add(sid)
                m=self.member(rid,sid);require(m['status']==expected[sid] and m['version']==d['version'],'stale audit source')
                require(d['verdict'] in ('agree','disagree','uncertain') and isinstance(d['reason'],str) and d['reason'].strip(),'invalid audit verdict')
                start=integer(d['start'],0,len(m['body']));end=integer(d['end'],start,len(m['body']))
                if d['verdict']=='agree': require(end>start and m['body'][start:end].strip(),'missing audit evidence')
                passed=passed and d['verdict']=='agree'
            self.db.execute('UPDATE audits SET verdict=? WHERE run=? AND id=?',(dump(p),rid,p['id']));return {'passed':passed}
        if op=='export':
            fields(p,());s=self.status(rid);require(s['deficit']==0 and s['counts']['accepted']==r['target'] and not any(s['origin_deficits'].values()) and s['audit_current'],'target or audit not satisfied')
            rows=self.rows("SELECT d.seq,d.id,d.version,d.title,d.body,d.url,d.tier,m.tags,m.origin FROM members m JOIN docs d USING(id,version) WHERE m.run=? AND m.status='accepted' ORDER BY d.id",(rid,))
            for d in rows:
                d['provenance']=self.rows('SELECT o.run,r.brief,o.provider,o.query,o.rank,o.origin,o.tags FROM observations o JOIN runs r ON r.id=o.run WHERE o.id=? AND o.version=? AND (o.run=? OR (o.rowid<=? AND EXISTS(SELECT 1 FROM archive_snapshot a WHERE a.run=? AND a.seq=?))) ORDER BY o.run,o.provider,o.query,o.rank',(d['id'],d['version'],rid,r['observation_watermark'],rid,d['seq']))
            return {'sources':rows,'brief':r['brief'],'status':s}
        if op=='create_task':
            fields(p,('id','source_ids'));tid=identifier(p['id']);ids=p['source_ids'];require(isinstance(ids,list) and 0<len(ids)<=100 and all(isinstance(sid,str) for sid in ids) and len(ids)==len(set(ids)),'bad task')
            for sid in ids:identifier(sid);self.member(rid,sid)
            for t in self.rows("SELECT source_ids FROM tasks WHERE run=? AND status!='done'",(rid,)):require(not set(ids)&set(json.loads(t['source_ids'])),'overlapping task')
            self.db.execute("INSERT INTO tasks(run,id,source_ids,status) VALUES(?,?,?,'queued')",(rid,tid,dump(ids)));return {'id':tid}
        if op=='claim_task':
            fields(p,('id','worker','seconds'));worker=identifier(p['worker']);sec=integer(p['seconds'],1,3600);now=int(time.time());t=self.one('SELECT * FROM tasks WHERE run=? AND id=?',(rid,p['id']));require(t and (t['status']=='queued' or (t['status']=='leased' and t['lease']<=now)),'task unavailable')
            self.db.execute("UPDATE tasks SET status='leased',worker=?,lease=?,epoch=epoch+1,fingerprint=? WHERE run=? AND id=?",(worker,now+sec,self.task_fingerprint(rid,json.loads(t['source_ids'])),rid,p['id']));return {'id':p['id'],'epoch':t['epoch']+1,'source_ids':json.loads(t['source_ids']),'brief':r['brief']}
        if op=='submit_task':
            fields(p,('id','worker','epoch','decisions'));t=self.one('SELECT * FROM tasks WHERE run=? AND id=?',(rid,p['id']));require(t and t['status']=='leased' and t['worker']==p['worker'] and t['epoch']==p['epoch'] and t['lease']>int(time.time()),'invalid lease')
            require(t['fingerprint']==self.task_fingerprint(rid,json.loads(t['source_ids'])),'task source state changed')
            self.review(rid,{'decisions':p['decisions']},apply=False)
            require(sorted(d['id'] for d in p['decisions'])==sorted(json.loads(t['source_ids'])),'incomplete task')
            # Worker proposals are stored, not automatically applied to global selection.
            self.db.execute("UPDATE tasks SET status='done',output=? WHERE run=? AND id=?",(dump(p['decisions']),rid,p['id']));return {'submitted':True}
        if op=='requeue_task':
            fields(p,('id',)); t=self.one('SELECT status FROM tasks WHERE run=? AND id=?',(rid,p['id']));require(t and t['status']=='leased','task not leased')
            self.db.execute("UPDATE tasks SET status='queued',worker=NULL,lease=NULL,epoch=epoch+1,fingerprint=NULL WHERE run=? AND id=?",(rid,p['id']));return {'queued':True}
        if op=='task_status': fields(p,());return self.rows('SELECT * FROM tasks WHERE run=? ORDER BY id',(rid,))
        raise ValueError('unsupported operation')


def process_mailbox(engine, directory):
    """One trusted local single-writer pass. Remote authentication is NOT implemented."""
    root=Path(directory); inbox=root/'commands';out=root/'results';inbox.mkdir(parents=True,exist_ok=True);out.mkdir(exist_ok=True)
    require(not inbox.is_symlink() and not out.is_symlink(),'symlink mailbox directory')
    events=[]
    for path in sorted(inbox.glob('*.json')):
        target=out/path.name
        try:
            identifier(path.stem)
            require(not path.is_symlink() and not target.is_symlink() and path.is_file(),'unsafe mailbox path')
            require(path.stat().st_size<=500000,'oversize command')
            raw=path.read_bytes();raw_hash=hashlib.sha256(raw).hexdigest()
            if target.exists():
                require(json.loads(target.read_text(encoding='utf-8'))['file_hash']==raw_hash,'immutable request conflict')
                events.append({'file':path.name,'status':'replayed'});continue
            try:
                cmd=json.loads(raw.decode('utf-8'));require(path.stem==cmd['command_id'],'filename mismatch')
                response=engine.execute(cmd)
            except (ValueError,TypeError,KeyError,sqlite3.IntegrityError) as exc:
                response={'status':'rejected','error':str(exc)}
            response['file_hash']=raw_hash
            with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=out,suffix='.tmp',delete=False) as tmp:
                tmp_path=Path(tmp.name)
                try:
                    tmp.write(dump(response)+'\n');tmp.flush();os.fsync(tmp.fileno())
                except BaseException:
                    tmp_path.unlink(missing_ok=True);raise
            try: tmp_path.replace(target)
            finally: tmp_path.unlink(missing_ok=True)
            events.append({'file':path.name,'status':response.get('status','completed')})
        except (ValueError,TypeError,KeyError,OSError) as exc:
            events.append({'file':path.name,'status':'blocked','error':str(exc)})
    return events


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--db',required=True);p.add_argument('--fixtures',required=True);p.add_argument('--mailbox',required=True);a=p.parse_args()
    e=Engine(a.db,json.loads(Path(a.fixtures).read_text(encoding='utf-8')));process_mailbox(e,a.mailbox)
