// Reversible bounded-display materializer. Frozen source and canonical pointer map required.
function chunks(text,limit=14000){
 const out=[];let start=0;
 while(start<text.length){
  let end=Math.min(start+limit,text.length);
  if(end<text.length){
   // Prefer complete record boundaries, otherwise line boundary, finally exact character split.
   const window=text.slice(start,end),recordEnd=window.lastIndexOf("\n~E\n");
   const lineEnd=window.lastIndexOf("\n");
   if(recordEnd>limit*0.55)end=start+recordEnd+4;
   else if(lineEnd>limit*0.55)end=start+lineEnd+1;
   else if(/[\uD800-\uDBFF]/.test(text[end-1]))end--;
  }
  out.push(text.slice(start,end));start=end;
 }
 if(out.join("")!==text||out.some(x=>x.length>limit))throw Error("chunk failure");
 return out;
}
function materialize(pack,sourceFiles,codec,map,source,checkpoint){
 const originals=pack.threads.map(t=>{
  const s=sourceFiles[t.file].slice(t.start-1,t.end).join("\n");
  if(s.length!==t.chars)throw Error("Source length mismatch "+t.file+":"+t.ord);
  return s;
 });
 const text=originals.join("\n"),enc=codec.encode(text,2);
 if(codec.decode(enc)!==text)throw Error("Codec round trip failure");
 const targetIds=pack.threads.flatMap(t=>t.targets),contextIds=pack.threads.flatMap(t=>t.context);
 const records=[...enc.matchAll(/^~(R\d+) [CP] /gm)].map(x=>x[1]),expected=pack.threads.flatMap(t=>t.ids);
 if(JSON.stringify(records)!==JSON.stringify(expected))throw Error("Record order mismatch");
 const allowed=new Set(expected),owners=new Set(Object.values(map));
 if(allowed.size!==expected.length||owners.size!==allowed.size||[...owners].some(id=>!allowed.has(id)))throw Error("Pointer ownership mismatch");
 const actual=new Set([...enc.matchAll(/\[(\d+)\]/g)].map(x=>Number(x[1])));
 if(Object.keys(map).some(p=>!actual.has(+p)))throw Error("Missing canonical pointer");
 const slices=chunks(enc),header={id:pack.id,source,checkpoint,targetIds,contextIds,pointerMap:map,words:pack.words,sourceChars:text.length,encodedChars:enc.length,chunkLengths:slices.map(s=>s.length),chunkCount:slices.length,format:"jsonl-v2"};
 const jsonl=[JSON.stringify(header),...slices.map((s,i)=>JSON.stringify({part:i+1,of:slices.length,text:s}))].join("\n");
 return {header,jsonl};
}
module.exports={chunks,materialize};