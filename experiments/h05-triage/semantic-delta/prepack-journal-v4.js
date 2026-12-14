// Candidate files are the authoritative append-only journal; state is derived, never separately committed.
function derive(plan,files){
 const known=new Map(plan.packs.map(p=>[p.id,p]));
 const seen=new Set(),ids=new Set();
 for(const f of files){
  if(f.type!=="file"||!/^P\d{3}\.json$/.test(f.name)||!f.sha)throw Error("Unexpected journal entry "+f.name);
  const id=f.name.slice(0,-5),p=known.get(id);
  if(!p||seen.has(id))throw Error("Unknown or duplicate pack "+id);
  for(const t of p.threads.flatMap(t=>t.targets)){if(ids.has(t))throw Error("Duplicate target "+t);ids.add(t)}
  seen.add(id);
 }
 return {source:plan.source,checkpoint:plan.checkpoint,candidatePacks:[...seen].sort(),candidateTargets:ids.size,remainingTextPacks:plan.packs.filter(p=>!seen.has(p.id)).map(p=>p.id),remainingTextTargets:plan.summary.readyTargets-ids.size,externalReviewTargets:plan.summary.reviewTargets,productionAcceptedTargets:0};
}
module.exports={derive};