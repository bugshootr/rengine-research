function benchBatch(ledger,records) {
const stop=new Set("a an and are as at be been being but by can could did do does for from had has have he her here him his how i if in into is it its just like me more my not of on one or our out really said she so some than that the their them then there these they this to too up us use was we were what when where which who will with would you your linux windows user using utilizator utilizatorul utilizatori cu de din pe in si sa se la ca care este un o unui unei pentru prin dupa mai nu au a al ale el ea lor dar sau despre sunt fost fi fara spune raportat relatare relatarea conform potrivit acelasi".split(" "));
const toks=s=>s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").match(/[\p{L}\p{N}][\p{L}\p{N}._+-]*/gu)?.map(w=>w.replace(/^[._+-]+|[._+-]+$/g,"")).filter(w=>w.length>1&&!stop.has(w))||[];
const tf=t=>{let m=new Map();for(const w of t)m.set(w,(m.get(w)||0)+1);return m};
const docs=ledger.map(c=>({id:c.id,claim:tf(toks(c.claim)),cl:toks(c.claim).length,ev:c.ev.map(e=>({id:e.id,words:toks(e.t)})),wordCount:c.claim.split(/\s+/).length}));
function index(maps,lens){const N=maps.length,avg=lens.reduce((a,b)=>a+b,0)/N||1;const posting=new Map();for(let i=0;i<N;i++){for(const [w,f] of maps[i]){if(!posting.has(w))posting.set(w,[]);posting.get(w).push([i,f]);}}return {posting,lens,avg,N}}
function rank(idx,terms){let score=new Float64Array(idx.N);for(const w of new Set(terms)){const postings=idx.posting.get(w);if(!postings)continue;const idf=Math.log(1+(idx.N-postings.length+0.5)/(postings.length+0.5));for(const [i,f] of postings){score[i]+=idf*f*2.2/(f+1.2*(.25+.75*idx.lens[i]/idx.avg));}}return [...score.keys()].sort((a,b)=>score[b]-score[a]||a-b);}
const ci=index(docs.map(x=>x.claim),docs.map(x=>x.cl));const fullWords=docs.reduce((a,b)=>a+b.wordCount,0);
const rt=new Map([...records].map(([id,r])=>[id,toks(r.body)]));
const thread=new Map();for(const [id,r] of records){if(!thread.has(r.thread))thread.set(r.thread,[]);thread.get(r.thread).push(id)}
const ordered=[...records.keys()];const chunk=(a,n)=>Array.from({length:Math.ceil(a.length/n)},(_,i)=>a.slice(i*n,(i+1)*n));
const scenarios=[["thread", [...thread.values()]],... [10,30,100].map(n=>["chunks-"+n,chunk(ordered,n)])];
const ks=[80,160,320,640,1280];const rows=[];
for(const [scenario,batches] of scenarios)for(let b=0;b<batches.length;b++){
const ids=batches[b],mask=new Set(ids);
const targets=docs.map((d,i)=>({i,inside:d.ev.some(x=>mask.has(x.id)),outside:d.ev.some(x=>!mask.has(x.id))})).filter(x=>x.inside&&x.outside).map(x=>x.i);
const evTokens=docs.map(d=>d.ev.filter(e=>!mask.has(e.id)).flatMap(e=>e.words));const ei=index(evTokens.map(tf),evTokens.map(x=>x.length));
function fusion(terms){const cr=rank(ci,terms),er=rank(ei,terms),cpos=[],epos=[];cr.forEach((v,i)=>cpos[v]=i+1);er.forEach((v,i)=>epos[v]=i+1);return [...cr].sort((a,b)=>(1/(60+cpos[b])+1/(60+epos[b]))-(1/(60+cpos[a])+1/(60+epos[a]))||a-b)}
const aggregate=fusion(ids.flatMap(id=>rt.get(id)));
const per=ids.filter(id=>rt.get(id).length).map(id=>fusion(rt.get(id)));
let max=new Float64Array(docs.length),sum=new Float64Array(docs.length);
for(const r of per)for(let j=0;j<320;j++){const v=1/(60+j+1);max[r[j]]=Math.max(max[r[j]],v);sum[r[j]]+=v}
const maxRank=[...max.keys()].sort((a,b)=>max[b]-max[a]||sum[b]-sum[a]||a-b);
const sumRank=[...sum.keys()].sort((a,b)=>sum[b]-sum[a]||max[b]-max[a]||a-b);
const methods=[["aggregate",aggregate],["max-per-record",maxRank],["sum-per-record",sumRank]];
for(const [method,ranked] of methods)for(const k of ks){const s=ranked.slice(0,k),set=new Set(s),hit=targets.filter(x=>set.has(x)).length;rows.push({scenario,method,k,batch:b+1,records:ids.length,targets:targets.length,hit,words:s.reduce((a,i)=>a+docs[i].wordCount,0),all:targets.length?Number(hit===targets.length):null})}
for(const k of [10,20,40]){const s=[...new Set(per.flatMap(r=>r.slice(0,k)))];const set=new Set(s),hit=targets.filter(x=>set.has(x)).length;rows.push({scenario,method:"union-per-record",k,batch:b+1,records:ids.length,targets:targets.length,hit,words:s.reduce((a,i)=>a+docs[i].wordCount,0),all:targets.length?Number(hit===targets.length):null})}
}
const sums=[];for(const [scenario,batches] of scenarios){for(const method of ["aggregate","max-per-record","sum-per-record","union-per-record"]){for(const k of (method==="union-per-record"?[10,20,40]:ks)){const q=rows.filter(x=>x.scenario===scenario&&x.method===method&&x.k===k),sum=key=>q.reduce((s,r)=>s+r[key],0),eligible=q.filter(x=>x.targets>0);sums.push({scenario,method,k,batches:q.length,records:sum("records"),eligibleBatches:eligible.length,targetPairs:sum("targets"),hitPairs:sum("hit"),recall:sum("hit")/sum("targets"),allTargets:eligible.reduce((s,r)=>s+r.all,0)/eligible.length,meanWords:sum("words")/q.length,contextFraction:sum("words")/(q.length*fullWords)})}}}
return {fullWords,records:records.size,threadCount:thread.size,rows,sums}
}
// Input: historical claim ledger [{id,claim,ev:[{id,t}]}], raw record Map(id -> {body,thread}). Call benchBatch(ledger,records).
