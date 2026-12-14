// v2: use v1 only as candidate generator. Call once across all corpus records.
const {parse, classify} = require("./noise-prefilter-v1.js");
function filter(rows) {
  const parents = new Set(rows.map(r => r.parent));
  const canonical = new Map(), retained = [], skipped = [];
  for (const r of rows) {
    const reason = classify(r, parents);
    if (!reason || /^(?:no problem|nice|awesome|based|wow|cool|amazing|brilliant|legend|this is the way)[.!?,]*$/i.test(r.text.trim())) {
      retained.push(r); continue;
    }
    if (reason === "moderation_bot") {
      const key = r.text.replace(/\s+/g," ").trim();
      if (!canonical.has(key)) {
        canonical.set(key, r.id); retained.push(r); continue;
      }
      skipped.push({...r, reason:"exact_bot_duplicate", canonicalId:canonical.get(key)});
    } else skipped.push({...r, reason});
  }
  return {retained, skipped};
}
module.exports = {parse, filter};
