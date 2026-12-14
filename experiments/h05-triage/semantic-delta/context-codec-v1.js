// Compact reversible numbered-source context. No source deletion.
function encode(src,mode=2){
let prevDate="",curId="",urls=[],out=[];
for(const l of src.split("\n")){
let m;
if((m=l.match(/^=== THREAD (\S+) \| root=(\S+) ===$/))){prevDate="";out.push(`~T ${m[1]} ${m[2]}`);}
else if((m=l.match(/^\[(R\d+) ([CP]) (\S+) parent=(\S+) speaker=(\S+)\]$/))){let d=mode>=2&&m[3]===prevDate?"=":m[3];prevDate=m[3];curId=m[1];urls=[];let p=m[4]==="UNSPECIFIED"?"?":m[4].startsWith("MISSING:")?"!"+m[4].slice(8):m[4];out.push(`~${curId} ${m[2]} ${d} ${p} ${m[5]}`);}
else if(curId&&l===`[END ${curId}]`){out.push("~E");curId="";urls=[];}
else if(curId&&l==="BODY:")out.push("~B");
else if(curId&&l.startsWith("TITLE: "))out.push("~t "+l.slice(7));
else if(curId&&l.startsWith("EXTERNAL: "))out.push("~x "+l.slice(10));
else if(mode>=3&&curId&&/^https?:\/\/\S+$/.test(l)&&urls.includes(l))out.push("~u "+(urls.indexOf(l)+1));
else out.push(l.startsWith("~")?"~"+l:l);
if(curId&&!l.startsWith("[END "))for(const u of l.match(/https?:\/\/[^\s]+/g)||[])if(!urls.includes(u))urls.push(u);
}
return out.join("\n");
}
function decode(src){
let prevDate="",curId="",urls=[],out=[];
for(const l of src.split("\n")){
let m,v;
if((m=l.match(/^~T (\S+) (\S+)$/))){prevDate="";v=`=== THREAD ${m[1]} | root=${m[2]} ===`;}
else if((m=l.match(/^~(R\d+) ([CP]) (\S+) (\S+) (\S+)$/))){let d=m[3]==="="?prevDate:m[3];prevDate=d;curId=m[1];urls=[];let p=m[4]==="?"?"UNSPECIFIED":m[4].startsWith("!")?"MISSING:"+m[4].slice(1):m[4];v=`[${curId} ${m[2]} ${d} parent=${p} speaker=${m[5]}]`;}
else if(l==="~E"){if(!curId)throw Error("end without record");v=`[END ${curId}]`;curId="";urls=[];}
else if(l==="~B")v="BODY:";
else if(l.startsWith("~t "))v="TITLE: "+l.slice(3);
else if(l.startsWith("~x "))v="EXTERNAL: "+l.slice(3);
else if((m=l.match(/^~u (\d+)$/))){v=urls[Number(m[1])-1];if(v===undefined)throw Error("missing URL alias");}
else v=l.startsWith("~~")?l.slice(1):l;
out.push(v);
if(curId&&!v.startsWith("[END "))for(const u of v.match(/https?:\/\/[^\s]+/g)||[])if(!urls.includes(u))urls.push(u);
}
return out.join("\n");
}
function measure(s,encode,decode){
const bytes=s=>[...s].reduce((n,c)=>n+(c.codePointAt(0)<128?1:c.codePointAt(0)<2048?2:c.codePointAt(0)<65536?3:4),0);
const wc=s=>s.trim().split(/\s+/).length;
const ids=[...s.matchAll(/^\[(R\d+) [CP] /gm)].map(x=>x[1]),ends=[...s.matchAll(/^\[END (R\d+)\]$/gm)].map(x=>x[1]),refs=[...s.matchAll(/\[(\d+)\]/g)].map(x=>x[1]);
return {records:ids.length,endsMatch:JSON.stringify(ids)===JSON.stringify(ends),threads:[...s.matchAll(/^=== THREAD /gm)].length,bytes:bytes(s),words:wc(s),refs:refs.length,variants:[1,2,3].map(mode=>{let v=encode(s,mode);return {mode,bytes:bytes(v),words:wc(v),roundTrip:decode(v)===s,refsUnchanged:JSON.stringify([...v.matchAll(/\[(\d+)\]/g)].map(x=>x[1]))===JSON.stringify(refs),urlAliases:[...v.matchAll(/^~u /gm)].length}})};
}
module.exports={encode,decode,measure};
