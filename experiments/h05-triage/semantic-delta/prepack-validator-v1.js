// Validate ledger syntax, canonical evidence membership and complete target accounting.
// No claim of semantic correctness; context-only citations never advance progress.
function validate(pack,ledger){
 const targets=new Set(pack.targetIds),context=new Set(pack.contextIds||[]),map=pack.pointerMap;
 const errs=[],used=new Set(),covered=new Set(),unlinked=new Map();
 let section="",rows=0,unlinkedSeen=false;
 if(targets.size!==pack.targetIds.length||[...targets].some(x=>context.has(x)))errs.push("invalid target manifest");
 for(const [i,line] of ledger.split("\n").entries()){
  const l=line.trim();if(!l)continue;
  if(l.startsWith("# ")){
   if(unlinkedSeen)errs.push("header after UNLINKED "+(i+1));
   section=l.slice(2);if(section==="UNLINKED")unlinkedSeen=true;continue;
  }
  if(!section){errs.push("missing topic "+(i+1));continue;}
  const fields=l.split("|");
  if(section==="UNLINKED"){
   const [id,reason]=fields;
   if(fields.length!==2||!targets.has(id)||!reason?.trim()||unlinked.has(id))errs.push("invalid exclusion "+(i+1));
   else unlinked.set(id,reason);
   continue;
  }
  if(fields.length!==4||fields.some(x=>!x.trim())){errs.push("invalid row "+(i+1));continue;}
  rows++;let hasTarget=false;
  for(const atom of fields[3].split(",")){
   const m=atom.trim().match(/^(\d+)(?:-(\d+))?$/);
   if(!m){errs.push("invalid pointer syntax "+(i+1));continue;}
   const a=Number(m[1]),b=Number(m[2]||m[1]);if(a<1||b<a||b-a>36150){errs.push("invalid range "+(i+1));continue;}
   for(let p=a;p<=b;p++){
    const id=map[p];
    if(!id||(!targets.has(id)&&!context.has(id))){errs.push("foreign pointer "+p);continue;}
    used.add(p);if(targets.has(id)){covered.add(id);hasTarget=true;}
   }
  }
  if(!hasTarget)errs.push("row without target "+(i+1));
 }
 if(!unlinkedSeen)errs.push("missing UNLINKED section");
 for(const id of targets){if(covered.has(id)&&unlinked.has(id))errs.push("cited and excluded "+id);if(!covered.has(id)&&!unlinked.has(id))errs.push("unaccounted "+id);}
 return {valid:errs.length===0,errors:errs,rows,uniqueEvidence:used.size,coveredTargets:covered.size,excludedTargets:unlinked.size,totalTargets:targets.size,contextCount:context.size};
}
module.exports={validate};