#!/usr/bin/env python3
"""Offline dispatch/reconciliation of existing numbered batches. No network or LLM calls."""
import argparse, hashlib, importlib.util, json, pathlib, tempfile, collections
P = pathlib.Path

def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    t=p.with_name(p.name+'.tmp');t.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8');t.replace(p)

def inventory(pack):
    manifest=read(pack/'manifest.json'); jobs=[]; seen=set()
    for b in manifest['batches']:
        ids=b['ids']; assert len(ids)==len(set(ids)) and not seen.intersection(ids),'overlapping records'
        seen.update(ids); f=pack/'batches'/b['batch']; assert sha(f)==b['numbered_sha256'],'numbered hash mismatch'
        assert sha(pack/'originals'/b['batch'])==b['original_sha256'],'original hash mismatch'
        jobs.append({'batch':b['batch'],'ids':ids,'chars':len(f.read_bytes().decode('utf-8')),'sha256':b['numbered_sha256']})
    assert len(seen)==manifest['records']
    return jobs,seen

def plan(pack,done,workers,method='lpt'):
    assert isinstance(done,list) and all(isinstance(x,str) for x in done) and len(done)==len(set(done))
    assert workers>=1
    jobs,all_ids=inventory(pack); done=set(done); assert done<=all_ids,'unknown completed ID'
    jobs=[{**j,'new_ids':[x for x in j['ids'] if x not in done]} for j in jobs if set(j['ids'])-done]
    buckets=[{'worker':f'worker-{i+1:02d}','chars':0,'new_records':0,'jobs':[]} for i in range(workers)]
    order=sorted(jobs,key=lambda x:(-x['chars'],x['batch'])) if method=='lpt' else jobs
    for i,j in enumerate(order):
        b=min(buckets,key=lambda x:(x['chars'],x['worker'])) if method=='lpt' else buckets[i%workers]
        b['jobs'].append(j);b['chars']+=j['chars'];b['new_records']+=len(j['new_ids'])
    assigned=[x for w in buckets for j in w['jobs'] for x in j['new_ids']]
    assert len(assigned)==len(set(assigned)) and set(assigned)==all_ids-done
    total=sum(b['chars'] for b in buckets);peak=max(b['chars'] for b in buckets)
    return {'version':1,'scope':'offline plan, not LLM execution','manifest_sha256':sha(pack/'manifest.json'),'confirmed_prior_ids':sorted(done),'method':method,'total_chars':total,'max_worker_chars':peak,'ideal_char_load_speedup':total/peak if peak else 0,'workers':buckets}

def merge(pack,dispatch,root):
    assert sha(pack/'manifest.json')==dispatch['manifest_sha256'],'different pack'
    jobs,all_ids=inventory(pack); known={j['batch']:j for j in jobs}; prior=set(dispatch['confirmed_prior_ids']); assert prior<=all_ids
    # Verify plan covers all unfinished records exactly once, in original batches.
    assignment={}; assigned=[]
    for w in dispatch['workers']:
        for j in w['jobs']:
            name=j['batch']; assert name in known and name not in assignment,'duplicate/unknown batch assignment'
            assert j['ids']==known[name]['ids'] and j['sha256']==known[name]['sha256'],'job mismatch'
            assert set(j['new_ids'])==set(j['ids'])-prior and len(j['new_ids'])==len(set(j['new_ids'])),'wrong new IDs'
            f=root/w['worker']/(P(name).stem+'.json'); assignment[name]=f; assigned.extend(j['new_ids'])
    assert len(assigned)==len(set(assigned)) and set(assigned)==all_ids-prior
    expected_files=set(assignment.values()); unexpected=sorted(str(f) for f in root.glob('worker-*/*.json') if f not in expected_files)
    if unexpected: raise ValueError('Unexpected or duplicate worker outputs: '+str(unexpected))
    spec=importlib.util.spec_from_file_location('numbered_resolver',pack/'resolve.py'); module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    reports=[]; accepted=set(); explicit_pending=set(); missing_batches=[]; errors=[]
    with tempfile.TemporaryDirectory() as td:
        d=P(td);donefile=d/'prior.json';write(donefile,sorted(prior))
        for name,f in assignment.items():
            if not f.exists(): missing_batches.append(name);continue
            try:
                assert read(f)['batch']==name,'response batch differs from assignment'
                report=module.resolve(pack,f,d/'resolved.json',donefile)
                if report['errors'] or report['missing']:
                    errors.append({'batch':name,'errors':report['errors'],'missing':report['missing']});continue
                new=set(report['new_cited_records'])|set(report['new_reported_no_findings']); pending=set(report['pending'])
                assert not new&accepted and not new&prior and not new&pending
                accepted.update(new);explicit_pending.update(pending);reports.append(report)
            except Exception as e: errors.append({'batch':name,'errors':[str(e)]})
    done=prior|accepted
    return {'scope':'mechanical reconciliation only; semantic completeness unverified','prior_count':len(prior),'new_mechanically_accounted':len(accepted),'confirmed_ids_for_resume':sorted(done),'explicit_pending_ids':sorted(explicit_pending-done),'remaining_ids':sorted(all_ids-done),'missing_batches':missing_batches,'invalid_batches':errors,'accepted_reports':reports}

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    a=sub.add_parser('plan');a.add_argument('pack',type=P);a.add_argument('--done',type=P,required=True,help='JSON list of real confirmed R IDs; [] for fresh corpus');a.add_argument('--workers',type=int,default=3);a.add_argument('--output',type=P,required=True)
    b=sub.add_parser('merge');b.add_argument('pack',type=P);b.add_argument('plan',type=P);b.add_argument('results_dir',type=P);b.add_argument('--output',type=P,required=True)
    x=p.parse_args()
    if x.command=='plan':out=plan(x.pack,read(x.done),x.workers);print([(w['worker'],w['new_records'],w['chars']) for w in out['workers']])
    else:out=merge(x.pack,read(x.plan),x.results_dir);print({k:v for k,v in out.items() if k in ('prior_count','new_mechanically_accounted','missing_batches','invalid_batches')});
    write(x.output,out)
if __name__=='__main__':main()
