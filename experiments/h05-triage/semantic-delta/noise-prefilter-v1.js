// Conservative deterministic noise filter, v1. No semantic classification or permanent deletion.
// CommonJS; classify() returns null for retain. A record with known children is protected.
function normalize(s) {
  return s.normalize("NFKC").replace(/[’‘]/g,"'").replace(/\s+/g," ").trim().toLowerCase();
}
function parse(raw) {
  let root="", rows=[];
  for(const m of raw.matchAll(/^=== THREAD [^\n]*?root=([^ \n=]+)[^\n]*===|^\[(R\d+)\s+([PC])\s+[^\]\n]*?parent=([^ \]\n]+)[^\]\n]*\]\s*\n([\s\S]*?)^\[END \2\]/gm)){
    if(m[1]){root=m[1];continue}
    const body=m[5].trim(), ids=[...body.matchAll(/\[(\d+)\]/g)].map(v=>+v[1]);
    const text=body.replace(/^BODY:\s*/,"").replace(/\[\d+\]\s*/g,"").trim();
    rows.push({id:m[2],kind:m[3],parent:m[4],root,text,ids});
  }
  return rows;
}
function classify(r, parents) {
  if(r.kind!=="C")return null;
  const t=normalize(r.text);
  // Only recognizable automatic moderation boilerplate, not arbitrary self-described bots.
  if(/\bi am a bot, and this action was performed automatically\b/.test(t) &&
    /(?:please contact the moderators|comments, questions or suggestions regarding this autoresponse)/.test(t) &&
    /(?:reddit\.com\/message\/compose|\/message\/compose\/\?to=\/r\/)/.test(t))
    return parents.has(r.id)?null:"moderation_bot";
  if(parents.has(r.id))return null;
  if(!t||/^(?:\[deleted\]|\[removed\])$/.test(t))return "empty_or_removed";
  if(/^(?:[\p{Extended_Pictographic}\p{Emoji_Presentation}\uFE0F\u200D\s!?.,]+|[:;=8][-^']?[)(dp/\\]+)$/u.test(t))return "emoji_or_emoticon";
  const core=t.replace(/[.!?,]+$/g,"").trim();
  if(/^(?:(?:thanks|thank you)(?: so much| very much| a lot| for sharing| for the info| for your help| for your advice| for the reply| for your response)?|many thanks|thx|ty|cheers|much appreciated|appreciate it|you're welcome|you are welcome|no problem|good luck|best of luck|happy cake day)$/.test(core))return "courtesy";
  if(/^(?:lol+|lmao+|lmfao+|rofl+|haha(?:ha)*|hehe(?:he)*|hahaha(?:ha)*|ah(?:ah)+|😂+|🤣+|nice|cool|awesome|amazing|brilliant|legend|wow|oof|ouch|based|this is the way|take my upvote)$/.test(core))return "reaction";
  // No generic profanity blacklist: require exact whole-message insults with no substantive clause.
  if(/^(?:fuck you|f[u*]ck off|go fuck yourself|shut up|you suck|you're an idiot|you are an idiot|idiot|moron|dumbass|asshole|what an idiot)$/.test(core))return "bare_insult";
  return null;
}
function run(rows) {
  const parents=new Set(rows.map(r=>r.parent).filter(p=>/^R\d+$/.test(p)));
  const excluded=[], retained=[];
  for(const r of rows){const reason=classify(r,parents);(reason?excluded:retained).push(reason?{...r,reason}:r)}
  return {excluded,retained};
}
if(typeof module!=="undefined")module.exports={parse,classify,run};