import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import json
import tempfile
import unittest
from pathlib import Path
from rengine.claude_director.executor import Engine, dump, process_mailbox


def doc(id, origin='web', body='Linux audio latency measured at 64 samples.', tier='full', tags=None):
    return dict(id=id,title='Fixture '+id,url='https://example.invalid/'+id,body=body,tier=tier,tags=tags or ['audio'],origin=origin)

FIXTURES={'web|q1':[doc('s1'),doc('s2',body='Irrelevant gardening story.'),doc('s3',tier='snippet')],
          'web|q2':[doc('s1'),doc('s4',body='Backup restore tested on Linux.',tags=['storage'])],
          'academic|q3':[doc('s5',origin='academic',body='Audio scheduling study, measured results.'),doc('s1',origin='academic')],
          'web|new':[doc('s6',body='Unique futureword')],
          'web|unicode':[doc('u1',body='Înregistrare 🎵 cu latență redusă.')],}

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.e=Engine(self.root/'state.db',FIXTURES);self.i=0
    def tearDown(self):
        self.e.db.close();self.tmp.cleanup()
    def command(self,op,p=None,r='r1',rev=None,cid=None):
        self.i+=1
        return dict(schema=1,command_id=cid or 'c'+str(self.i),run_id=r,revision=(self.e.run(r)['revision'] if op!='create_run' else 0) if rev is None else rev,op=op,payload=p or {})
    def go(self,op,p=None,r='r1',**kw): return self.e.execute(self.command(op,p,r,**kw))['result']
    def create(self,r='r1',scope='fresh_only',target=2,targets=None):
        self.go('create_run',dict(brief='Exact original prompt: audio and storage',target=target,targets=targets or {'web':target},scope=scope),r)
    def acquire(self,q='q1',provider='web',r='r1'):return self.go('search_batch',dict(provider=provider,query=q),r)
    def decision(self,sid,status='accepted',r='r1'):
        m=self.e.member(r,sid);return dict(id=sid,version=m['version'],status=status,reason='Fixture judgement',start=0,end=len(m['body']))
    def review(self,*ids,r='r1',status='accepted'):return self.go('review',{'decisions':[self.decision(s,status,r) for s in ids]},r)
    def audit(self,r='r1'):
        sample=self.go('audit_sample',dict(id='audit1',size=100,seed=12),r)
        self.go('audit_verdict',dict(id='audit1',decisions=[dict(id=sid,version=self.e.member(r,sid)['version'],verdict='agree',reason='Fixture audit',start=0,end=len(self.e.member(r,sid)['body'])) for sid in sum(sample.values(),[])]),r)
    def test_end_to_end(self):
        self.create(targets={'web':1,'academic':1});self.acquire();self.review('s1','s2');self.review('s2',status='excluded')
        self.assertEqual(self.go('status')['deficit'],1);self.acquire('q3','academic');self.review('s5')
        self.assertEqual(self.go('status')['counts']['accepted'],2)
        with self.assertRaises(ValueError):self.go('export')
        self.audit();self.assertEqual([x['id'] for x in self.go('export')['sources']],['s1','s5'])
        self.assertEqual(self.e.member('r1','s2')['body'],'Irrelevant gardening story.')
    def test_duplicate_provenance(self):
        self.create();self.acquire();self.acquire('q2');self.assertEqual(self.go('status')['counts']['pending'],4)
        rows=self.go('results',dict(limit=100,after=0))['rows'];self.assertEqual(len([s for s in rows if s['id']=='s1'][0]['observations']),2)
    def test_atomic_review(self):
        self.create();self.acquire();rev=self.e.run('r1')['revision']
        with self.assertRaises(ValueError):self.review('s1','s3')
        self.assertEqual(self.e.run('r1')['revision'],rev);self.assertEqual(self.e.member('r1','s1')['status'],'pending')
    def test_replay_and_collision(self):
        self.create();cmd=self.command('search_batch',dict(provider='web',query='q1'));a=self.e.execute(cmd)
        self.e.db.close();self.e=Engine(self.root/'state.db',FIXTURES);self.assertEqual(a,self.e.execute(cmd));cmd['payload']['query']='q2'
        with self.assertRaises(ValueError):self.e.execute(cmd)
    def test_stale(self):
        self.create();cmd=self.command('search_batch',dict(provider='web',query='q1'));self.acquire('q2')
        with self.assertRaises(ValueError):self.e.execute(cmd)
    def test_scope_and_snapshot(self):
        self.create();self.acquire();self.review('s1');self.create('r2','fresh_plus_archive');self.create('r3');self.acquire('new',r='r3')
        q=dict(query='Linux',mode='lexical',limit=100,after=0)
        self.assertTrue(self.go('search_corpus',q,'r2')['rows']);self.assertFalse(self.go('search_corpus',q,'r3')['rows'])
        q['query']='futureword';self.assertFalse(self.go('search_corpus',q,'r2')['rows']);self.assertTrue(self.go('search_corpus',q,'r3')['rows'])
        m=self.e.member('r1','s1');self.go('reuse',dict(id='s1',version=m['version'],origin='web'),'r2');self.assertEqual(self.go('status',r='r2')['counts']['pending'],1)
    def test_category_global(self):
        self.create();self.acquire();self.acquire('q2');q=dict(query='Linux',mode='lexical',limit=100,after=0)
        self.assertIn('s4',[d['id'] for d in self.go('search_corpus',q)['rows']]);q['category']='audio';self.assertNotIn('s4',[d['id'] for d in self.go('search_corpus',q)['rows']])
    def test_index_vs_scan(self):
        self.create();self.acquire();self.acquire('q2');q=dict(query='Linux',mode='lexical',limit=100,after=0)
        a=self.go('search_corpus',q)['rows'];q['mode']='scan';b=self.go('search_corpus',q)['rows'];self.assertEqual({x['id'] for x in a},{x['id'] for x in b})
    def test_unicode_read(self):
        self.create();self.acquire('unicode');m=self.e.member('r1','u1');p=dict(id='u1',version=m['version'],start=12,length=4);self.assertEqual(self.go('read_source',p)['text'],m['body'][12:16])
    def test_pagination(self):
        self.create();self.acquire();a=self.go('results',dict(limit=2,after=0));b=self.go('results',dict(limit=2,after=a['next'],cursor_revision=a['cursor_revision'],cursor_key=a['cursor_key']));self.assertEqual(len(a['rows'])+len(b['rows']),3);self.assertIsNone(b['next'])
    def test_pause_resume(self):
        self.create();self.go('pause');self.assertTrue(self.go('status')['paused']);
        with self.assertRaises(ValueError):self.acquire()
        self.go('resume');self.acquire();self.assertFalse(self.go('status')['paused'])
    def test_invalid_quota_and_unknown(self):
        self.create();
        with self.assertRaises(ValueError):self.go('set_targets',{'targets':{'web':3}})
        with self.assertRaises(ValueError):self.go('shell',{'cmd':'echo no'})
    def test_audit_invalidated(self):
        self.create();self.acquire();self.acquire('q2');self.review('s1','s4');self.audit();self.go('export');self.review('s4',status='excluded')
        with self.assertRaises(ValueError):self.go('export')
    def test_parallel_tasks(self):
        self.create();self.acquire();self.go('create_task',dict(id='t1',source_ids=['s1']));self.go('create_task',dict(id='t2',source_ids=['s2']))
        with self.assertRaises(ValueError):self.go('create_task',dict(id='t3',source_ids=['s1']))
        task=self.go('claim_task',dict(id='t1',worker='w1',seconds=60));self.go('claim_task',dict(id='t2',worker='w2',seconds=60))
        p=dict(id='t1',worker='w2',epoch=task['epoch'],decisions=[self.decision('s1')]);
        with self.assertRaises(ValueError):self.go('submit_task',p)
        p['worker']='w1';self.go('submit_task',p);self.assertEqual(self.e.member('r1','s1')['status'],'pending')
    def test_excluded_archive_hidden(self):
        self.create();self.acquire();self.review('s2',status='excluded');self.review('s1');self.create('r2','fresh_plus_archive')
        q=dict(query='gardening',mode='lexical',limit=10,after=0);self.assertEqual(self.go('search_corpus',q,'r2')['rows'],[])
    def test_rank_isolation(self):
        self.create();self.acquire();q=dict(query='Linux',mode='lexical',limit=100,after=0);a=self.go('search_corpus',q);self.create('r2');self.acquire('q2',r='r2');self.assertEqual(a,self.go('search_corpus',q))
    def test_mailbox_replay(self):
        self.create();box=self.root/'mail';(box/'commands').mkdir(parents=True);cmd=self.command('search_batch',dict(provider='web',query='q1'),cid='job1');(box/'commands/job1.json').write_text(dump(cmd),encoding='utf-8');process_mailbox(self.e,box);a=(box/'results/job1.json').read_text();process_mailbox(self.e,box);self.assertEqual(a,(box/'results/job1.json').read_text());self.assertEqual(self.go('status')['counts']['pending'],3)

if __name__=='__main__':unittest.main(verbosity=2)
