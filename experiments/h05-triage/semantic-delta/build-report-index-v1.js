// Deterministic corrected-ledger index; no semantic decisions or source mutation.
function expandPointer(s){
 const out=new Set();
 for(const x of s.split(",")){const m=x.trim().match(/^(\d+)(?:-(\d+))?$/);if(!m)throw Error("Bad pointer: "+x);const a=Number(m[1]),b=Number(m[2]||m[1]);if(a<1||b<a||b-a>36150)throw Error("Bad range: "+x);for(let n=a;n<=b;n++)out.add(n);}
 return [...out].sort((a,b)=>a-b);
}
function indexPack(h,c,meta){
 const errors=[],rows=[],exclusions=[],covered=new Set(),used=new Set(),targets=new Set(h.targetIds),context=new Set(h.contextIds||[]);let section="",end=false;
 if(h.id!==c.id)errors.push("pack id mismatch");
 if(c.sourceBlobSha!==meta.sourceBlobSha||c.candidateBlobSha!==meta.candidateBlobSha||c.auditBlobSha!==meta.auditBlobSha)errors.push("provenance mismatch");
 if(JSON.stringify(h.targetIds)!==JSON.stringify(c.targetIds))errors.push("target order mismatch");
 if(targets.size!==h.targetIds.length||[...targets].some(x=>context.has(x)))errors.push("invalid target manifest");
 for(const [i,l0] of c.ledger.split("\n").entries()){
 const l=l0.trim();if(!l)continue;
 if(l.startsWith("# ")){if(end)errors.push("heading after exclusions");section=l.slice(2);if(section==="UNLINKED")end=true;continue;}
 if(!section){errors.push("missing heading "+(i+1));continue;}
 const f=l.split("|");
 if(end){if(f.length!==2||!targets.has(f[0])||!f[1]?.trim()||exclusions.some(e=>e.id===f[0]))errors.push("bad exclusion "+(i+1));else exclusions.push({id:f[0],reason:f[1]});continue;}
 if(f.length!==4||f.some(x=>!x.trim())){errors.push("bad row "+(i+1));continue;}
 let ptr;try{ptr=expandPointer(f[3])}catch(e){errors.push(String(e));continue;}
 const t=new Set(),ctx=new Set();
 for(const n of ptr){const id=h.pointerMap[n];if(!id||(!targets.has(id)&&!context.has(id))){errors.push("foreign pointer "+n);continue;}used.add(n);if(targets.has(id)){t.add(id);covered.add(id);}else ctx.add(id);}
 if(!t.size)errors.push("row without target "+(i+1));
 const ordinal=rows.length+1;
 rows.push({id:c.id+":"+ordinal,pack:c.id,ordinal,topic:section,subject:f[0],claim:f[1],qualifier:f[2],pointerExpression:f[3],pointers:ptr,targetIds:[...t],contextIds:[...ctx],originalRows:(Array.isArray(c.rowMap)?c.rowMap:[]).filter(m=>Array.isArray(m.corrected)?m.corrected.includes(ordinal):m.corrected===ordinal).map(m=>m.original),sourceBlobSha:meta.sourceBlobSha,correctedBlobSha:meta.correctedBlobSha});
 }
 if(!end)errors.push("missing UNLINKED");
 for(const id of targets){const ex=exclusions.some(e=>e.id===id);if(ex===covered.has(id))errors.push((ex?"cited+excluded ":"unaccounted ")+id);}
 const validation={valid:errors.length===0,errors,rows:rows.length,uniqueEvidence:used.size,coveredTargets:covered.size,excludedTargets:exclusions.length,totalTargets:targets.size,contextCount:context.size};
 for(const [key,value] of Object.entries(validation))if(JSON.stringify(value)!==JSON.stringify(c.validation?.[key]))errors.push("stored validation differs: "+key);
 return {id:c.id,validation:{...validation,valid:errors.length===0},rows,exclusions,contextualEvidence:c.contextualEvidence??[],mediaDependencies:c.mediaDependencies??[],repairLog:c.repairLog??[],rowMap:c.rowMap??[],limitations:c.limitations??[],meta};
}
function parseReport(s){
 const lines=s.split(/\r?\n/),entries=[];let current=null,heading="",major="",start=-1;
 function finish(end){if(current){current.text=lines.slice(start,end).join("\n").trim();current.endLine=end;current.recordIds=[...new Set(current.text.match(/\bR\d{4}\b/g)||[])];current.urls=[...new Set([...current.text.matchAll(/\]\((https?:\/\/[^)\s]+)\)/g)].map(m=>m[1]))];entries.push(current);current=null;}}
 for(let i=0;i<lines.length;i++){const l=lines[i];if(/^#{1,6}\s/.test(l)){finish(i);heading=l.replace(/^#+\s*/,"");if(l.startsWith("# "))major=heading;continue;}
 const m=l.match(/^\*\*([CWGXT]\d+)\s+\[([^\]]+)\]/);if(m){finish(i);start=i;current={id:m[1],evidenceType:m[2],major,topic:heading,startLine:i+1};}}
 finish(lines.length);
 if(new Set(entries.map(x=>x.id)).size!==entries.length)throw Error("duplicate report IDs");
 return entries;
}
function buildIndex(packs,report){
 const valid=packs.filter(x=>x.validation.valid),rows=valid.flatMap(x=>x.rows);
 const byRecord={},byTopic={},exact=new Map(),reportByRecord={};
 for(const e of report)for(const id of e.recordIds)(reportByRecord[id]??=[]).push(e.id);
 for(const r of rows){
 for(const id of r.targetIds)(byRecord[id]??=[]).push(r.id);
 (byTopic[r.topic]??=[]).push(r.id);
 const key=[r.subject,r.claim,r.qualifier].join("|").normalize("NFC").replace(/\s+/g," ").trim();
 if(!exact.has(key))exact.set(key,[]);exact.get(key).push(r.id);
 r.reportSourceOverlap=[...new Set(r.targetIds.flatMap(id=>reportByRecord[id]||[]))];
 r.reportContextOverlap=[...new Set(r.contextIds.flatMap(id=>reportByRecord[id]||[]))];
 }
 return {rows,byRecord,byTopic,reportByRecord,exactDuplicateGroups:[...exact.values()].filter(x=>x.length>1),reportEntries:report,invalidPacks:packs.filter(x=>!x.validation.valid).map(x=>({id:x.id,errors:x.validation.errors})),coverage:{packs:valid.length,rows:rows.length,reportEntries:report.length,rowsWithReportSourceOverlap:rows.filter(r=>r.reportSourceOverlap.length).length,complete:valid.length===58},limitations:["Source overlap is not semantic equivalence, absence of overlap is not novelty.","Exact normalized row groups are candidates; nothing is deleted. Topic names are original headings, not global semantic categories.","Only structurally valid corrected packs enter index; semantic audit decisions and media status are retained separately."]};
}
module.exports={expandPointer,indexPack,parseReport,buildIndex};
if(require.main===module){
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=process.argv[2],reportPath=process.argv[3],out=process.argv[4];if(!root||!reportPath||!out){console.error('Usage: node build-report-index-v1.js <semantic-delta-dir> <report.md> <output-dir>');process.exit(2);}
const read=(p)=>fs.readFileSync(path.join(root,p));const blob=(b)=>crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const hash=(b)=>crypto.createHash('sha256').update(b).digest('hex');const dir=path.join(root,'corrected-results-v1');const ids=fs.readdirSync(dir).filter(n=>/^[PE]\d{3}\.json$/.test(n)).map(n=>n.slice(0,-5)).sort();const packs=[];
for(const id of ids){try{const e=id.startsWith('E'),h=read((e?'prepacked-external-v1/':'prepacked-v2/')+id+'.jsonl'),c=read('corrected-results-v1/'+id+'.json'),o=read((e?'candidate-external-text-v1/':'candidate-results-v2/')+id+'.json'),a=read(id==='P035'?'audit-v1/semantic-P035-prior-v1.json':id==='P028'||id==='E002'?'audit-v1/semantic-pilot-v1.json':'audit-v1/semantic-reviews/'+id+'.json');packs.push(indexPack(JSON.parse(h.toString('utf8').split('\n')[0]),JSON.parse(c),{sourceBlobSha:blob(h),correctedBlobSha:blob(c),candidateBlobSha:blob(o),auditBlobSha:blob(a)}));}catch(e){packs.push({id,validation:{valid:false,errors:[String(e)]}});}}
const r=fs.readFileSync(reportPath),entries=parseReport(r.toString('utf8')),index=buildIndex(packs,entries);index.baselineSha256=hash(r);index.missingPacks=[...Array.from({length:50},(_,i)=>'P'+String(i+1).padStart(3,'0')),...Array.from({length:8},(_,i)=>'E'+String(i+1).padStart(3,'0'))].filter(id=>!ids.includes(id));fs.mkdirSync(out,{recursive:true});const write=(n,v)=>fs.writeFileSync(path.join(out,n),JSON.stringify(v,null,2)+'\n');write('index.json',index);write('pack-metadata.json',packs.map(({rows,...rest})=>rest));fs.writeFileSync(path.join(out,'rows.jsonl'),index.rows.map(r=>JSON.stringify(r)).join('\n')+'\n');write('report-entries.json',entries);console.log(JSON.stringify({coverage:index.coverage,invalidPacks:index.invalidPacks,missingPacks:index.missingPacks,baselineSha256:index.baselineSha256},null,2));if(index.invalidPacks.length)process.exitCode=1;
}
