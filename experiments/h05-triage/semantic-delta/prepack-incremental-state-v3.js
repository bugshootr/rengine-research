function advance(plan,state,r){
 const known=new Map(plan.packs.map(p=>[p.id,p]));
 const seen=new Set(state.candidatePacks);
 const ids=new Set();let count=0;
 for(const id of seen){const p=known.get(id);if(!p)throw Error("Unknown pack");for(const t of p.threads.flatMap(t=>t.targets)){if(ids.has(t))throw Error("Duplicate target");ids.add(t);count++}}
 if(seen.size!==state.candidatePacks.length||state.source!==plan.source||state.checkpoint!==plan.checkpoint||count!==state.candidateTargets||state.remainingTextTargets!==plan.summary.readyTargets-count||state.productionAcceptedTargets!==0||state.externalReviewTargets!==plan.summary.reviewTargets||JSON.stringify(state.remainingTextPacks)!==JSON.stringify(plan.packs.filter(p=>!seen.has(p.id)).map(p=>p.id)))throw Error("Invalid state");
 const p=known.get(r.id);if(!p||seen.has(r.id)||r.source!==plan.source||r.checkpoint!==plan.checkpoint||r.status!=="candidate"||!r.validation?.valid||!r.packBlobSha)throw Error("Invalid candidate");
 const expected=p.threads.flatMap(t=>t.targets);
 if(JSON.stringify(expected)!==JSON.stringify(r.targetIds)||r.validation.totalTargets!==expected.length)throw Error("Target mismatch");
 for(const id of expected){if(ids.has(id))throw Error("Duplicate target");ids.add(id)}
 seen.add(r.id);
 return {source:plan.source,checkpoint:plan.checkpoint,candidatePacks:[...seen].sort(),candidateTargets:ids.size,remainingTextPacks:plan.packs.filter(p=>!seen.has(p.id)).map(p=>p.id),remainingTextTargets:plan.summary.readyTargets-ids.size,externalReviewTargets:plan.summary.reviewTargets,productionAcceptedTargets:0};
}
module.exports={advance};