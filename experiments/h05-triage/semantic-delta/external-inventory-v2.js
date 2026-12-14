// Preserve media references, including those not tagged EXTERNAL by the source packer.
function inventory(file,src,targetSet){
 const rows=[],threads=[];let thread=null,root=null;
 for(const line of src.split("\n")){const m=line.match(/^=== THREAD (\S+) \| root=(\S+) ===$/);if(m){thread=m[1];root=m[2];}}
 const sections=src.split(/(?=^=== THREAD \S+ \| root=\S+ ===$)/m).filter(s=>s.trim());
 for(const s of sections){const h=s.match(/^=== THREAD (\S+) \| root=(\S+) ===$/m);if(!h)throw Error("Missing thread header");
 const rec=[...s.matchAll(/^\[(R\d+) [CP] .*?\][\s\S]*?^\[END \1\]$/gm)];
 const ids=rec.map(m=>m[1]);const media=[];
 for(const m of rec){const id=m[1],raw=m[0],links=new Map();
  for(const l of raw.split("\n")){const external=l.match(/^EXTERNAL: (\S+)/);if(external)links.set(external[1],"external_marker");
   for(const u of l.match(/https?:\/\/[^\s<>"\]]+/g)||[]){const url=u.replace(/[),.;]+$/,"");if(/https?:\/\/(?:i\.redd\.it|preview\.redd\.it|v\.redd\.it|youtu\.be|(?:www\.)?youtube\.com|(?:i\.)?imgur\.com)\//i.test(url)&&!links.has(url))links.set(url,"embedded_media");}
  }
  if(links.size){media.push(id);rows.push({file,thread:h[1],root:h[2],id,target:targetSet.has(id),links:[...links].map(([url,kind])=>({url,kind})),title:raw.match(/^TITLE: (.*)$/m)?.[1]||null,bodyChars:(raw.split(/^BODY:\s*$/m)[1]||"").replace(/^\[END .*\]$/m,"").trim().length});}
 }
 if(media.length)threads.push({file,thread:h[1],root:h[2],mediaIds:media,targets:ids.filter(id=>targetSet.has(id))});
 }
 return {rows,threads};
}
module.exports={inventory};