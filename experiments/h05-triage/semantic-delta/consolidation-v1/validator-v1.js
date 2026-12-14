// Structural coverage and provenance, NOT semantic equivalence or recall.
function validateConsolidation(header,result,packetBlobSha){
 const errors=[],primary=new Set(header.primaryIds),secondary=new Set(header.secondaryIds||[]),allowed=new Set([...primary,...secondary]),used=new Set(),ids=new Set(),crossOnly=[];
 if(result.theme!==header.theme)errors.push("theme mismatch");
 if(result.packetBlobSha!==packetBlobSha)errors.push("packet blob mismatch");
 if(result.status!=="candidate"&&!(header.theme==="media"&&result.status==="deferred_media"))errors.push("invalid status");
 if(JSON.stringify(result.primaryIds)!==JSON.stringify(header.primaryIds)||JSON.stringify(result.secondaryIds??[])!==JSON.stringify(header.secondaryIds??[]))errors.push("ownership manifest mismatch");
 if(primary.size!==header.primaryIds.length||[...primary].some(id=>secondary.has(id)))errors.push("invalid header ownership");
 if(!Array.isArray(result.units)||!result.units.length)errors.push("missing units");
 for(const u of result.units||[]){
 if(typeof u.id!=="string"||!u.id.trim()||ids.has(u.id))errors.push("invalid/duplicate unit id "+u.id);else ids.add(u.id);
 if(typeof u.topic!=="string"||!u.topic.trim()||typeof u.claim!=="string"||!u.claim.trim())errors.push("blank topic or claim "+u.id);
 if(!Array.isArray(u.rows)||!u.rows.length||new Set(u.rows).size!==u.rows.length){errors.push("invalid row refs "+u.id);continue;}
 for(const r of u.rows){if(!allowed.has(r))errors.push("foreign row "+r+" in "+u.id);else used.add(r);}
 if(!u.rows.some(r=>primary.has(r)))crossOnly.push(u.id);
 }
 const missingPrimary=[...primary].filter(r=>!used.has(r));if(missingPrimary.length)errors.push("missing primary rows "+missingPrimary.join(","));
 return{valid:errors.length===0,errors,primaryCovered:[...primary].filter(r=>used.has(r)).length,secondaryReferenced:[...secondary].filter(r=>used.has(r)).length,unitCount:ids.size,missingPrimary,crossOnly,foreignRows:[...new Set(errors.filter(e=>e.startsWith("foreign row ")).map(e=>e.split(" ")[2]))]};
}
module.exports={validateConsolidation};
