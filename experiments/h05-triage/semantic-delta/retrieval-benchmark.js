function bench(ledger,records) {
const stop=new Set("a an and are as at be been being but by can could did do does for from had has have he her here him his how i if in into is it its just like me more my not of on one or our out really said she so some than that the their them then there these they this to too up us use was we were what when where which who will with would you your linux windows user using utilizator utilizatorul utilizatori cu de din pe in si sa se la ca care este un o unui unei pentru prin dupa mai nu au a al ale el ea lor dar sau despre sunt fost fi fara spune raportat relatare relatarea conform potrivit acelasi".split(" "));
const toks=s=>s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").match(/[\p{L}\p{N}][\p{L}\p{N}._+-]*/gu)?.map(w=>w.replace(/^[._+-]+|[._+-]+$/g,"")).filter(w=>w.length>1&&!stop.has(w))||[];
const tf=t=>{let m=new Map();for(const w of t)m.set(w,(m.get(w)||0)+1);return m};
const docs=ledger.map(c=>({id:c.id,claim:tf(toks(c.claim)),cl:toks(c.claim).length,ev:c.ev.map(e=>({id:e.id,words:toks(e.t)})),wordCount:c.claim.split(/\s+/).length}));
const queries=new Map();
for(let i=0;i<docs.length;i++){const d=docs[i],ids=[...new Set(d.ev.map(e=>e.id))];if(ids.length<2)continue;for(const id of ids){if(!queries.has(id))queries.set(id,{target:new Set(),terms:[]});const q=queries.get(id);q.target.add(i);q.terms.push(...d.ev.filter(e=>e.id===id).flatMap(e=>e.words))}}
function index(maps,lens){const N=maps.length,avg=lens.reduce((a,b)=>a+b,0)/N||1;const posting=new Map();for(let i=0;i<N;i++){for(const [w,f] of maps[i]){if(!posting.has(w))posting.set(w,[]);posting.get(w).push([i,f]);}}return {posting,lens,avg,N}}
function rank(idx,terms){let score=new Float64Array(idx.N);for(const w of new Set(terms)){const postings=idx.posting.get(w);if(!postings)continue;const idf=Math.log(1+(idx.N-postings.length+0.5)/(postings.length+0.5));for(const [i,f] of postings){score[i]+=idf*f*2.2/(f+1.2*(.25+.75*idx.lens[i]/idx.avg));}}return [...score.keys()].sort((a,b)=>score[b]-score[a]||a-b);}
const ci=index(docs.map(x=>x.claim),docs.map(x=>x.cl));const fullWords=docs.reduce((a,b)=>a+b.wordCount,0);
const klist=[5,10,20,40,80,160,320];const rows=[];
for(const [qid,q] of queries){
const evTokens=docs.map(d=>d.ev.filter(e=>e.id!==qid).flatMap(e=>e.words));const ei=index(evTokens.map(tf),evTokens.map(x=>x.length));
const variants=records.has(qid)?[["full-record",toks(records.get(qid))],["evidence-fragment",q.terms]]:[["evidence-fragment",q.terms]];
for(const [mode,terms] of variants){if(!terms.length)continue;
const cr=rank(ci,terms),er=rank(ei,terms),cpos=[],epos=[];cr.forEach((v,i)=>cpos[v]=i+1);er.forEach((v,i)=>epos[v]=i+1);
const rrf=[...cr].sort((a,b)=>(1/(60+cpos[b])+1/(60+epos[b]))-(1/(60+cpos[a])+1/(60+epos[a]))||a-b);
for(const [method,ranked] of [["claim-BM25",cr],["other-evidence-BM25",er],["RRF",rrf]]){
let positions=[...q.target].map(x=>ranked.indexOf(x)+1);
for(const k of klist) {const selected=ranked.slice(0,k);rows.push({qid,mode,method,k,targets:positions.length,hit:positions.filter(x=>x<=k).length,all:positions.every(x=>x<=k)?1:0,words:selected.reduce((a,b)=>a+docs[b].wordCount,0),minRank:Math.min(...positions)})}
}
}}
const summaries=[];for(const mode of ["full-record","evidence-fragment"])for(const method of ["claim-BM25","other-evidence-BM25","RRF"])for(const k of klist){let x=rows.filter(r=>r.mode===mode&&r.method===method&&r.k===k);if(!x.length)continue;const sum=key=>x.reduce((s,r)=>s+r[key],0);summaries.push({mode,method,k,queries:x.length,targetPairs:sum("targets"),hitPairs:sum("hit"),recall:sum("hit")/sum("targets"),allTargets:sum("all")/x.length,meanWords:sum("words")/x.length,meanContextFraction:sum("words")/x.length/fullWords});}
return {fullWords,uniqueQueries:queries.size,rows,summaries};
}
// Input: historical claim ledger [{id,claim,ev:[{id,t}]}], raw record Map. Call bench(ledger,records).
