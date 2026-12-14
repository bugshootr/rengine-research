// Deterministic candidate shortlist, not a semantic deduplicator.
function candidateIndex(rows,routing){
 const themes=new Map(routing.groups.flatMap(g=>g.ids.map(id=>[id,g.theme])));
 const stop=new Set(("a an and are as at be been being but by can could did do does for from had has have he her here him his how i if in into is it its may me might more most my no not of on one or other our out per report reports said says she so some than that the their them then there these they this those through to too under up use used user users using very was we were what when where which who will with would you your commenter another also separate suggested suggestion advice claim claims opinion opinions unverified unknown unresolved report reported firsthand case own").split(" "));
 function tokens(s){return String(s??"").normalize("NFKC").toLowerCase().replace(/\bwin(?:dows)?\s*(10|11)\b/g,"windows$1").replace(/\bwin(?:dows)?\b/g,"windows").replace(/\bdual[\s-]*boot\b/g,"dualboot").replace(/\banti[\s-]*cheat\b/g,"anticheat").replace(/\bvirtual machines?\b/g,"vm").replace(/\bvirtualization\b/g,"virtualization").replace(/\bsolid\s*works\b/g,"solidworks").replace(/\bms\s*office\b/g,"msoffice").replace(/\bfast[\s-]*startup\b/g,"faststartup").replace(/\bhyper[\s-]*v\b/g,"hyperv").match(/[\p{L}\p{N}]+/gu)?.filter(x=>x.length>1&&!stop.has(x))||[];}
 const feats=rows.map(r=>{const m=new Map();const add=(s,w)=>{const a=tokens(s);for(let i=0;i<a.length;i++){m.set(a[i],(m.get(a[i])||0)+w);if(i+1<a.length){const b=a[i]+"~"+a[i+1];m.set(b,(m.get(b)||0)+w*.75);}}};add(r.subject,2.4);add(r.claim,1);add(r.qualifier,.7);add(r.topic,.65);return m;});
 const df=new Map();for(const m of feats)for(const k of m.keys())df.set(k,(df.get(k)||0)+1);
 const postings=new Map(),vecs=feats.map((m,i)=>{const a=[];let n=0;for(const [k,v] of m){if(df.get(k)<2||df.get(k)>rows.length*.45)continue;const w=(1+Math.log(v))* (1+Math.log((1+rows.length)/(1+df.get(k))));a.push([k,w]);n+=w*w;}n=Math.sqrt(n)||1;for(const v of a){v[1]/=n;(postings.has(v[0])?postings.get(v[0]):postings.set(v[0],[]).get(v[0])).push([i,v[1]]);}return a;});
 const byRecord=new Map();for(let i=0;i<rows.length;i++)for(const r of rows[i].targets||[]){if(!byRecord.has(r))byRecord.set(r,[]);byRecord.get(r).push(i);}
 const rank=(a,b)=>b[1]-a[1]||a[0]-b[0];const shortlist=rows.map((r,i)=>{
  const sums=new Map();for(const [k,w] of vecs[i])for(const [j,z] of postings.get(k)||[])if(j!==i)sums.set(j,(sums.get(j)||0)+w*z);
  const hits=[...sums.entries()].filter(x=>x[1]>.075).sort(rank);
  const theme=themes.get(r.id),local=hits.filter(([j])=>themes.get(rows[j].id)===theme).slice(0,6),cross=hits.filter(([j])=>themes.get(rows[j].id)!==theme).slice(0,4);
  const shared=new Set((r.targets||[]).flatMap(x=>byRecord.get(x)||[]).filter(j=>j!==i));
  const encode=a=>a.map(([j,v])=>[rows[j].id,Math.round(v*1000)]);
  return {id:r.id,local:encode(local),cross:encode(cross),shared:[...shared].map(j=>rows[j].id).sort()};
 });
 return {shortlist,stats:{rows:rows.length,features:df.size,postings:postings.size,localLinks:shortlist.reduce((n,x)=>n+x.local.length,0),crossLinks:shortlist.reduce((n,x)=>n+x.cross.length,0),sharedRecordLinks:shortlist.reduce((n,x)=>n+x.shared.length,0)}};
}
module.exports={candidateIndex};
