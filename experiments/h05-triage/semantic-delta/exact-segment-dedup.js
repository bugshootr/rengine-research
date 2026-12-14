function exactDedup(rawText,roots){
 let root="";const rec=[];
 for(const m of rawText.matchAll(/^=== THREAD [^\n]*?root=([^ \n=]+)[^\n]*===|^\[(R\d+)\s+([PC])\s+[^\]\n]*\]\s*\n([\s\S]*?)^\[END \2\]/gm)){if(m[1]){root=m[1];continue}if(roots.includes(root))rec.push({id:m[2],body:m[4]})}
 const segments=rec.flatMap(x=>[...x.body.matchAll(/\[(\d+)\]\s*([\s\S]*?)(?=\[\d+\]|$)/g)].map(v=>({record:x.id,p:+v[1],t:v[2].trim().replace(/\s+/g," ")})));
 const dictionary=new Map(), first=new Map(),encoded=[];
 for(const v of segments){if(!dictionary.has(v.t)){dictionary.set(v.t,v.p);first.set(v.p,v.t);encoded.push({record:v.record,p:v.p,t:v.t})}else encoded.push({record:v.record,p:v.p,alias:dictionary.get(v.t)})}
 const errors=encoded.filter((v,i)=>(v.t??first.get(v.alias))!==segments[i].t).length;
 const word=s=>s.trim()?s.trim().split(/\s+/).length:0;
 const sourceWords=segments.reduce((n,x)=>n+word(x.t),0),uniqueWords=[...dictionary.keys()].reduce((n,x)=>n+word(x),0);
 const original=segments.map(x=>`${x.record} [${x.p}] ${x.t}`).join("\n");
 const compact=encoded.map(x=>`${x.record} [${x.p}] ${x.t??"="+x.alias}`).join("\n");
 return {records:rec.length,segments:segments.length,uniqueSegments:dictionary.size,duplicateSegments:segments.length-dictionary.size,sourceWords,uniqueWords,wordReduction:1-uniqueWords/sourceWords,originalEncodedWords:word(original),compactEncodedWords:word(compact),encodedWordReduction:1-word(compact)/word(original),roundTripErrors:errors,aliasMap:encoded.filter(x=>x.alias!==undefined).map(x=>[x.p,x.alias])}
}
// exactDedup(rawText, roots) returns measured normalized-segment roundtrip and alias map.
