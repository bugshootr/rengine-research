// Source-only deterministic planner. Does not mark any record as semantically processed.
function scan(file,src,done){
 const lines=src.split("\n"), starts=[];
 for(let i=0;i<lines.length;i++)if(/^=== THREAD \S+ \| root=\S+ ===$/.test(lines[i]))starts.push(i);
 if(!starts.length)throw Error("No threads "+file);
 return starts.map((a,k)=>{
  const b=starts[k+1]??lines.length,s=lines.slice(a,b).join("\n");
  const header=lines[a].match(/^=== THREAD (\S+) \| root=(\S+) ===$/);
  const rec=[...s.matchAll(/^\[(R\d+) [CP] .*?\][\s\S]*?^\[END \1\]$/gm)];
  const ids=rec.map(m=>m[1]);const headerIds=[...s.matchAll(/^\[(R\d+) [CP] /gm)].map(m=>m[1]);
  if(JSON.stringify(ids)!==JSON.stringify(headerIds)||!ids.length)throw Error("Record parse "+file+":"+(a+1));
  const targets=ids.filter(id=>!done.has(id)),context=ids.filter(id=>done.has(id));
  const externalIds=rec.filter(m=>/^EXTERNAL: /m.test(m[0])).map(m=>m[1]);
  return {file,ord:k+1,thread:header[1],root:header[2],start:a+1,end:b,words:s.trim().split(/\s+/).length,chars:s.length,ids,targets,context,externalIds};
 });
}
function plan(threads,{maxTargets=140,maxWords=8000}={}){
 const eligible=[],review=[],doneOnly=[];
 for(const t of threads){
  if(!t.targets.length)doneOnly.push(t);
  else if(t.externalIds.length||t.targets.length>maxTargets||t.words>maxWords)review.push({...t,reasons:[...(t.externalIds.length?["external_context"]:[]),...(t.targets.length>maxTargets?["target_limit"]:[]),...(t.words>maxWords?["word_limit"]:[])]});
  else eligible.push(t);
 }
 // Best fit among packs in the same source file, then combine residuals in original file order.
 const packs=[];
 const newPack=t=>({threads:[t],targets:t.targets.length,context:t.context.length,words:t.words});
 const fits=(p,t)=>p.targets+t.targets.length<=maxTargets&&p.words+t.words<=maxWords;
 const add=(p,t)=>{p.threads.push(t);p.targets+=t.targets.length;p.context+=t.context.length;p.words+=t.words;};
 for(const t of eligible){
  const best=packs.filter(p=>p.threads[0].file===t.file&&fits(p,t)).sort((a,b)=>b.targets-a.targets||b.words-a.words)[0];
  if(best)add(best,t);else packs.push(newPack(t));
 }
 for(let i=0;i<packs.length;i++){
  for(let j=i+1;j<packs.length;j++){
   const a=packs[i],b=packs[j];
   if(a.targets+b.targets<=maxTargets&&a.words+b.words<=maxWords){
    for(const t of b.threads)add(a,t);packs.splice(j--,1);
   }
  }
 }
 packs.forEach((p,i)=>{p.id="P"+String(i+1).padStart(3,"0");});
 const all=threads.flatMap(t=>t.targets),assigned=[...packs.flatMap(p=>p.threads.flatMap(t=>t.targets)),...review.flatMap(t=>t.targets)];
 if(new Set(all).size!==all.length||new Set(assigned).size!==assigned.length||all.length!==assigned.length||all.some(id=>!new Set(assigned).has(id)))throw Error("Target accounting mismatch");
 return {maxTargets,maxWords,packs,review,doneOnly:doneOnly.map(t=>({file:t.file,ord:t.ord,n:t.ids.length}))};
}
module.exports={scan,plan};