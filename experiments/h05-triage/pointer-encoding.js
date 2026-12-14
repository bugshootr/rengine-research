function compare(datasets){
 const bytes=s=>{let n=0;for(const c of s){const v=c.codePointAt(0);n+=v<128?1:v<2048?2:v<65536?3:4}return n};
 function enc(a){const out=[];for(let i=0;i<a.length;){let j=i+1;while(j<a.length&&a[j]===a[j-1]+1)j++;out.push(j-i>1?`${a[i]}-${a[j-1]}`:String(a[i]));i=j}return out.join(",")}
 function dec(s){if(!s)return [];return s.split(",").flatMap(t=>{if(!/^\d+(?:-\d+)?$/.test(t))throw Error("bad token");const [a,b]=t.split("-").map(Number);if(b===undefined)return [a];if(b<a||b-a>36150)throw Error("invalid range");return Array.from({length:b-a+1},(_,i)=>a+i)})}
 const rows=[];
 for(const {name,data} of datasets){
  const c=data.claims; if(!c.every(x=>Array.isArray(x)&&x.length===2&&x[1].every(v=>Number.isInteger(v)&&v>0&&v<=36150)))throw Error("schema");
  const compact={...data,claims:c.map(([s,a])=>[s,enc(a)])};
  const restored={...compact,claims:compact.claims.map(([s,a])=>[s,dec(a)])};
  if(JSON.stringify(restored)!==JSON.stringify(data))throw Error("roundtrip");
  rows.push({name,claims:c.length,pointers:c.reduce((n,x)=>n+x[1].length,0),minified:bytes(JSON.stringify(data)),pretty:bytes(JSON.stringify(data,null,2)),ranges:bytes(JSON.stringify(compact)),pointerArrays:bytes(JSON.stringify(c.map(x=>x[1]))),pointerRanges:bytes(JSON.stringify(compact.claims.map(x=>x[1]))),roundtrip:true});
 }
 return rows
}
// Input: [{name, data: parsed extraction JSON}, ...]; call compare(datasets).
