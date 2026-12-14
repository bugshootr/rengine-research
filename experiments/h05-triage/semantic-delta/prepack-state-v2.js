// Immutable candidate checkpoint. This does not update the production H03 checkpoint.
function candidate(header,ledger,validator,meta={}){
 const validation=validator.validate(header,ledger);
 if(!validation.valid)throw Error(JSON.stringify(validation.errors));
 if(!meta.packBlobSha||!header.source||!header.checkpoint)throw Error("Missing provenance");
 return {id:header.id,source:header.source,checkpoint:header.checkpoint,packBlobSha:meta.packBlobSha,status:"candidate",targetIds:header.targetIds,validation,elapsedMs:meta.elapsedMs??null,origin:meta.origin??null,ledger};
}
function reconcile(plan,results){
 const known=new Map(plan.packs.map(p=>[p.id,p]));
 const seen=new Set(),targets=new Set();
 for(const r of results){
  const p=known.get(r.id);
  if(!p||seen.has(r.id)||r.source!==plan.source||r.checkpoint!==plan.checkpoint||r.status!=="candidate"||!r.validation?.valid||!r.packBlobSha)throw Error("Invalid candidate "+r.id);
  const expected=p.threads.flatMap(t=>t.targets);
  if(JSON.stringify(expected)!==JSON.stringify(r.targetIds)||r.validation.totalTargets!==expected.length)throw Error("Target mismatch "+r.id);
  for(const id of expected){if(targets.has(id))throw Error("Duplicate target "+id);targets.add(id);}
  seen.add(r.id);
 }
 return {source:plan.source,checkpoint:plan.checkpoint,candidatePacks:[...seen].sort(),candidateTargets:targets.size,remainingTextPacks:plan.packs.filter(p=>!seen.has(p.id)).map(p=>p.id),remainingTextTargets:plan.summary.readyTargets-targets.size,externalReviewTargets:plan.summary.reviewTargets,productionAcceptedTargets:0};
}
module.exports={candidate,reconcile};