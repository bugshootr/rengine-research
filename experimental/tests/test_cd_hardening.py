import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
"""Regression and failure-recovery tests; no network, external credentials or model calls."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from test_cd_state import Tests as Base, doc
from rengine.claude_director.executor import Engine, dump, process_mailbox

class Hardening(unittest.TestCase):
    # Reuse test helpers without inheriting and rerunning the original tests.
    setUp=Base.setUp;tearDown=Base.tearDown;command=Base.command;go=Base.go
    create=Base.create;acquire=Base.acquire;decision=Base.decision;review=Base.review;audit=Base.audit

    def search(self,query='Linux',r='r1',**kw):
        return self.go('search_corpus',dict(query=query,mode='lexical',limit=100,after=0,**kw),r)['rows']
    def ids(self,*a,**kw):return [x['id'] for x in self.search(*a,**kw)]
    def test_exclusion_current_run_and_raw_audit(self):
        self.create();self.acquire();self.review('s2',status='excluded')
        self.assertEqual(self.ids('gardening'),[])
        self.assertEqual(self.ids('gardening',view='audit'),['s2'])
        m=self.e.member('r1','s2');p=dict(id='s2',version=m['version'],start=0,length=200)
        with self.assertRaises(ValueError):self.go('read_source',p)
        self.assertEqual(self.go('read_source',{**p,'view':'audit'})['text'],m['body'])
        self.review('s2',status='pending');self.assertEqual(self.ids('gardening'),['s2'])
    def test_accepted_view_not_pending_or_archive(self):
        self.create();self.acquire();self.review('s1');self.create('r2','fresh_plus_archive')
        self.assertEqual(self.search(r='r2')[0]['membership_status'],'archive_candidate')
        self.assertEqual(self.ids(r='r2',view='accepted'),[])
        self.assertEqual(self.ids(view='accepted'),['s1'])
    def test_fresh_metadata_isolation(self):
        self.create();self.acquire();m=self.e.member('r1','s1');self.review('s1')
        self.e.fixtures={**self.e.fixtures,'web|changed':[doc('s1',tags=['storage'])]}
        self.create('r2');self.acquire('changed',r='r2')
        self.assertEqual(self.e.member('r2','s1')['version'],m['version'])
        self.assertEqual(self.ids(r='r2',category='storage'),['s1']);self.assertEqual(self.ids(r='r2',category='audio'),[])
        self.assertEqual(self.go('results',dict(limit=10,after=0),'r2')['rows'][0]['observations'][0]['run'],'r2')
        self.create('r3','archive_only');self.assertEqual(self.ids(r='r3',category='audio'),['s1']);self.assertEqual(self.ids(r='r3',category='storage'),[])
    def test_reuse_origin_and_provenance(self):
        self.create();self.acquire();self.review('s1');v=self.e.member('r1','s1')['version']
        self.create('r2','fresh_plus_archive',target=1,targets={'academic':1})
        with self.assertRaises(ValueError):self.go('reuse',dict(id='s1',version=v,origin='academic'),'r2')
        self.go('set_targets',{'targets':{'web':1}},'r2');self.go('reuse',dict(id='s1',version=v),'r2')
        self.assertEqual(self.e.member('r2','s1')['origin'],'web')
        obs=self.go('results',dict(limit=10,after=0),'r2')['rows'][0]['observations'];self.assertEqual([(x['run'],x['query']) for x in obs],[('r1','q1')])
        self.review('s1',r='r2');self.audit('r2');self.assertEqual(self.go('export',r='r2')['sources'][0]['provenance'][0]['origin'],'web')
    def test_archive_only_reuse_then_exclude(self):
        self.create();self.acquire();self.review('s1');v=self.e.member('r1','s1')['version']
        self.create('r2','archive_only');self.go('reuse',dict(id='s1',version=v),'r2');self.review('s1',status='excluded',r='r2')
        self.assertEqual(self.ids(r='r2'),[]);self.assertEqual(self.ids(r='r2',view='audit'),['s1'])
    def test_one_version_per_archive_and_frozen_snapshot(self):
        self.create();self.acquire();self.review('s1');v1=self.e.member('r1','s1')['version'];self.create('early','archive_only')
        self.e.fixtures={**self.e.fixtures,'web|v2':[doc('s1',body='Linux changed version 2')]}
        self.create('r2');self.acquire('v2',r='r2');self.review('s1',r='r2');v2=self.e.member('r2','s1')['version']
        self.create('late','archive_only');self.assertNotEqual(v1,v2)
        self.assertEqual([x['version'] for x in self.search(r='early')],[v1]);self.assertEqual([x['version'] for x in self.search(r='late')],[v2])
    def test_archive_member_overrides_old_version(self):
        self.create();self.acquire();self.review('s1');self.create('r2','fresh_plus_archive')
        self.e.fixtures={**self.e.fixtures,'web|v2':[doc('s1',body='Linux current revision')]};self.acquire('v2',r='r2')
        self.assertEqual(self.ids(r='r2'),['s1']);self.assertEqual(self.search(r='r2')[0]['version'],self.e.member('r2','s1')['version'])
        self.review('s1',status='excluded',r='r2');self.assertEqual(self.ids(r='r2'),[])
    def test_abstract_explicit_opt_in(self):
        self.e.fixtures={**self.e.fixtures,'web|abstract':[doc('a1',tier='abstract')]}
        self.create();self.acquire('abstract')
        with self.assertRaises(ValueError):self.review('a1')
        self.go('create_run',dict(brief='Study',target=1,targets={'web':1},scope='fresh_only',allowed_tiers=['full','abstract']),'r2')
        self.acquire('abstract',r='r2');self.review('a1',r='r2');self.assertEqual(self.e.member('r2','a1')['status'],'accepted')
    def test_cursor_stale_and_query_bound(self):
        self.create();self.acquire();p=dict(query='Linux',mode='lexical',limit=1,after=0)
        first=self.go('search_corpus',p);self.assertEqual(first['next'],1)
        cursor={**p,'after':first['next'],'cursor_revision':first['cursor_revision'],'cursor_key':first['cursor_key']}
        self.assertTrue(self.go('search_corpus',cursor)['rows'])
        with self.assertRaises(ValueError):self.go('search_corpus',{**cursor,'query':'audio'})
        self.acquire('q2')
        with self.assertRaises(ValueError):self.go('search_corpus',cursor)
    def test_byte_capped_pages(self):
        self.e.fixtures={**self.e.fixtures,'web|large':[doc(f'x{i:03}',body='🎵'*1200) for i in range(100)]};self.create();self.acquire('large')
        p=dict(limit=100,after=0);ids=[]
        while True:
            a=self.go('results',p);self.assertLessEqual(len(dump(a).encode('utf-8')),128000);ids.extend(x['id'] for x in a['rows'])
            if a['next'] is None:break
            p=dict(limit=100,after=a['next'],cursor_revision=a['cursor_revision'],cursor_key=a['cursor_key'])
        self.assertEqual(len(ids),100);self.assertEqual(len(set(ids)),100)
    def test_index_cache_reuses_noncorpus_revision(self):
        self.create();self.acquire();self.ids();key=self.e.scope_key
        self.go('create_task',dict(id='t1',source_ids=['s1']));self.ids();self.assertEqual(key,self.e.scope_key)
        self.review('s1',status='excluded');self.ids();self.assertNotEqual(key,self.e.scope_key)
    def test_audit_item_validation_and_failed_gate(self):
        self.create(target=1);self.acquire();self.review('s1');sample=self.go('audit_sample',dict(id='a',size=10,seed=1))
        self.assertEqual(sample['accepted'],['s1'])
        with self.assertRaises(ValueError):self.go('audit_verdict',dict(id='a',decisions=[]))
        m=self.e.member('r1','s1');a=dict(id='s1',version=m['version'],verdict='disagree',reason='Fixture',start=0,end=len(m['body']))
        self.assertFalse(self.go('audit_verdict',dict(id='a',decisions=[a]))['passed'])
        with self.assertRaises(ValueError):self.go('export')
    def test_stale_worker_requeue_and_epoch(self):
        self.create();self.acquire();self.go('create_task',dict(id='t1',source_ids=['s1']));a=self.go('claim_task',dict(id='t1',worker='w1',seconds=60));self.review('s1',status='excluded')
        p=dict(id='t1',worker='w1',epoch=a['epoch'],decisions=[self.decision('s1')])
        with self.assertRaises(ValueError):self.go('submit_task',p)
        self.go('requeue_task',dict(id='t1'));b=self.go('claim_task',dict(id='t1',worker='w2',seconds=60))
        with self.assertRaises(ValueError):self.go('submit_task',{**p,'worker':'w2'})
        self.go('submit_task',{**p,'worker':'w2','epoch':b['epoch']});self.assertEqual(self.e.member('r1','s1')['status'],'excluded')
    def test_bad_worker_proposal(self):
        self.create();self.acquire();self.go('create_task',dict(id='t1',source_ids=['s1']));a=self.go('claim_task',dict(id='t1',worker='w1',seconds=60))
        d=self.decision('s1');d['version']='bad';p=dict(id='t1',worker='w1',epoch=a['epoch'],decisions=[d])
        with self.assertRaises(ValueError):self.go('submit_task',p)
        self.assertEqual(self.go('task_status')[0]['status'],'leased')
    def test_expired_lease(self):
        self.create();self.acquire();self.go('create_task',dict(id='t1',source_ids=['s1']))
        with patch('rengine.claude_director.executor.time.time',return_value=100):a=self.go('claim_task',dict(id='t1',worker='w1',seconds=1))
        with patch('rengine.claude_director.executor.time.time',return_value=101):b=self.go('claim_task',dict(id='t1',worker='w2',seconds=10))
        self.assertGreater(b['epoch'],a['epoch'])
    def test_two_connections_stale_revision(self):
        self.create();other=Engine(self.root/'state.db',self.e.fixtures)
        try:
            stale=self.command('search_batch',dict(provider='web',query='q1'));self.acquire('q2')
            with self.assertRaises(ValueError):other.execute(stale)
            self.assertEqual(other.status('r1')['counts']['pending'],2)
        finally:other.db.close()
    def test_committed_command_without_ack(self):
        self.create();cmd=self.command('search_batch',dict(provider='web',query='q1'),cid='job1');first=self.e.execute(cmd)
        self.e.db.close();self.e=Engine(self.root/'state.db',self.e.fixtures);box=self.root/'mail';(box/'commands').mkdir(parents=True);(box/'commands/job1.json').write_text(dump(cmd),encoding='utf-8');process_mailbox(self.e,box)
        result=json.loads((box/'results/job1.json').read_text());result.pop('file_hash');self.assertEqual(result,first);self.assertEqual(self.e.status('r1')['counts']['pending'],3)
    def test_bad_mailbox_does_not_block_good(self):
        self.create();box=self.root/'mail';(box/'commands').mkdir(parents=True);(box/'commands/a.json').write_text('{'*500001);(box/'commands/b.json').write_text('not json');cmd=self.command('search_batch',dict(provider='web',query='q1'),cid='c');(box/'commands/c.json').write_text(dump(cmd));events=process_mailbox(self.e,box)
        self.assertEqual([x['status'] for x in events],['blocked','rejected','completed']);self.assertEqual(self.e.status('r1')['counts']['pending'],3)
        (box/'commands/c.json').write_text('{}');events=process_mailbox(self.e,box);self.assertEqual(events[-1]['status'],'blocked');self.assertEqual(self.e.status('r1')['counts']['pending'],3)
    def test_boolean_schema_and_oversize_command(self):
        self.create();c=self.command('status');c['schema']=True
        with self.assertRaises(ValueError):self.e.execute(c)
        with self.assertRaises(ValueError):self.go('status',{'junk':'x'*500001})
    def test_legacy_db_rejected(self):
        path=self.root/'legacy.db';db=sqlite3.connect(path);db.execute('CREATE TABLE members(run TEXT,id TEXT,version TEXT)');db.close()
        before=path.read_bytes()
        with self.assertRaisesRegex(ValueError,'legacy prototype'):Engine(path)
        self.assertEqual(path.read_bytes(),before)

    def test_tie_order_independent_of_previous_discovery_order(self):
        self.e.fixtures={**self.e.fixtures,'web|reverse':[doc('z1'),doc('a1')],'web|forward':[doc('a1'),doc('z1')]}
        self.create();self.acquire('reverse');self.create('r2');self.acquire('forward',r='r2')
        self.assertEqual(self.ids(r='r2'),['a1','z1'])
        self.assertEqual(self.ids(),['a1','z1'])
    def test_cursor_run_bound(self):
        self.create();self.acquire();self.create('r2');self.acquire(r='r2')
        p=dict(query='Linux',mode='lexical',limit=1,after=0);a=self.go('search_corpus',p)
        with self.assertRaises(ValueError):self.go('search_corpus',{**p,'after':a['next'],'cursor_revision':a['cursor_revision'],'cursor_key':a['cursor_key']},'r2')

del Base
if __name__=='__main__':unittest.main(verbosity=2)
