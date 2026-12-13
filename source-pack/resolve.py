#!/usr/bin/env python3
"""Offline resolver for numbered evidence; checks identity and offsets, not semantic recall."""
import argparse, collections, hashlib, json
from pathlib import Path

def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def lines(p):
    with p.open(encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def resolve(pack, response_file, output, processed_file=None):
    manifest=load(pack/'manifest.json'); response=load(response_file); name=response['batch']
    batch=next(b for b in manifest['batches'] if b['batch']==name)
    expected=set(batch['ids']); index={r['id']:r for r in lines(pack/'source-index.jsonl') if r['batch']==name}
    assert set(index)==expected
    orig=pack/'originals'/name; rendered=pack/'batches'/name
    assert sha(orig)==batch['original_sha256'] and sha(rendered)==batch['numbered_sha256'], 'Batch hash mismatch'
    text=orig.read_bytes().decode('utf-8')
    pointers={i:(rid,f,a,b) for i,rid,f,a,b in lines(pack/'pointer-index.jsonl') if rid in expected}
    processed=set()
    if processed_file:
        prior=load(processed_file)
        if not isinstance(prior,list) or any(not isinstance(i,str) for i in prior): raise ValueError('processed IDs must be a JSON list of R IDs')
        processed=set(prior)&expected
    errors=[]; cited=set(); resolved=[]
    for j,c in enumerate(response.get('claims',[]),1):
        if not isinstance(c,list) or len(c)!=2 or not isinstance(c[0],str) or not c[0].strip() or not isinstance(c[1],list) or not c[1]:
            errors.append(f'Claim {j}: malformed');continue
        claim,refs=c; ev=[]
        for i in refs:
            if type(i) is not int or i not in pointers:
                errors.append(f'Claim {j}: invalid pointer {i!r}');continue
            rid,f,a,b=pointers[i]; r=index[rid]; m=r['metadata']; prefix='body' if f=='b' else 'title'; start=r[prefix+'_start'];end=r[prefix+'_end']; assert start is not None and 0<=a<b<=end-start
            body=text[start:end]; quote=body[a:b]; assert quote.strip()
            cited.add(rid);ev.append({'pointer':i,'id':rid,'source_id':m['submissionIdPrefixed'],'url':m.get('submissionUrl'),'date':m.get('submittedAt'),'field':f,'start':a,'end':b,'text':quote,'context_only_previously_processed':rid in processed})
        if len(set(i for i in refs if type(i)is int))!=sum(type(i)is int for i in refs):errors.append(f'Claim {j}: duplicate pointer')
        resolved.append({'claim':claim,'evidence':ev})
    def states(key):
        a=response.get(key,[])
        if not isinstance(a,list) or any(not isinstance(i,str) for i in a):raise ValueError(f'{key} must be a list of IDs')
        for i,n in collections.Counter(a).items():
            if i not in expected:errors.append(f'{key}: ID outside batch {i}')
            if n>1:errors.append(f'{key}: duplicate {i}')
        return set(a)&expected
    none=states('none');pending=states('pending');conflicts=(none&pending)|(cited&(none|pending))|(processed&(none|pending))
    if conflicts:errors.append('conflicting states: '+', '.join(sorted(conflicts)))
    missing=expected-processed-cited-none-pending
    new_cited=cited-processed-conflicts
    new_none=none-processed-conflicts
    report={'batch':name,'expected_records':len(expected),'previously_processed':sorted(processed),'new_cited_records':sorted(new_cited),'new_reported_no_findings':sorted(new_none),'pending':sorted(pending|conflicts),'missing':sorted(missing),'errors':errors,'state':'mechanically_accounted' if not errors and not missing and not pending else 'incomplete_or_invalid','semantic_review_verified':False,'resolved_claims':resolved}
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:v if not isinstance(v,list) else len(v) for k,v in report.items() if k!='resolved_claims'},ensure_ascii=False,indent=2));return report
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pack',type=Path);p.add_argument('response',type=Path);p.add_argument('output',type=Path);p.add_argument('--processed-ids',type=Path);a=p.parse_args();r=resolve(a.pack,a.response,a.output,a.processed_ids);raise SystemExit(0 if not r['errors'] else 2)
