"""Pagina de evaluare oarba (autonoma, locala) + cheia separata. Nu arata clasificarile motorului."""
import csv, json, random, re, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(r"C:/Users/DailyUser/Documents/Codex/research/blind-review-2026-12-12")
RUNS = (("bench/v4_hold.db", 1), ("bench/v4_hold.db", 2), ("bench/v4_smoke.db", 1))
rnd = random.Random(20261212)
items, key = [], {}


def excerpt(d, sid):
    doc = d.execute("SELECT text, method FROM documents WHERE source_id=?", (sid,)).fetchone()
    sn = d.execute("SELECT snippet FROM raw_results WHERE source_id=? ORDER BY length(snippet) DESC LIMIT 1",
                   (sid,)).fetchone()
    text = " ".join(((doc["text"] if doc else "") or "").split())
    snip = " ".join(((sn["snippet"] if sn else "") or "").split())
    if len(text.split()) < 80 or re.search(r"cookies must be enabled|checking your browser", text[:300], re.I):
        text = snip
    return text[:1400]


concl = []
for db, rid in RUNS:
    d = sqlite3.connect(f"file:{ROOT / db}?mode=ro", uri=True); d.row_factory = sqlite3.Row
    run = d.execute("SELECT topic, objective FROM runs WHERE id=?", (rid,)).fetchone()
    q = lambda sql, *a: [r[0] for r in d.execute(sql, a)]
    sel = q("SELECT source_id FROM selection WHERE run_id=? ORDER BY source_id", rid)
    rej = q("SELECT DISTINCT source_id FROM screening WHERE run_id=? AND decision='reject' ORDER BY source_id", rid)
    amb = q("SELECT DISTINCT sc.source_id FROM screening sc JOIN documents dc ON dc.source_id=sc.source_id WHERE "
            "sc.run_id=? AND sc.decision='keep' AND (sc.reason LIKE 'llm_maybe%' OR sc.reason LIKE 'ambigu%') "
            "ORDER BY sc.source_id", rid)
    dropped = q("SELECT DISTINCT sc.source_id FROM screening sc WHERE sc.run_id=? AND sc.stage='llm' AND "
                "sc.reason LIKE 'llm_yes%' ORDER BY sc.source_id", rid)
    selset, rejset = set(sel), set(rej)
    pools = {"accepted": (sel, 6), "rejected": (rej, 6),
             "ambiguous": ([s for s in amb if s not in selset | rejset], 4),
             "llm_yes_not_retained": ([s for s in dropped if s not in selset | rejset], 3)}
    used = set()
    for cls, (pool, n) in pools.items():
        cand = [s for s in pool if s not in used]
        rnd.shuffle(cand)
        taken = 0
        for sid in cand:
            src = d.execute("SELECT url, title FROM sources WHERE id=?", (sid,)).fetchone()
            text = excerpt(d, sid)
            if not text and not src["title"]:
                continue
            used.add(sid)
            items.append({"kind": "source", "question": run["objective"], "title": src["title"] or "(no title)",
                          "url": src["url"], "text": text or "(no text available)"})
            key[len(items) - 1] = {"db": db, "run": rid, "source_id": sid, "class": cls, "population": len(pool)}
            taken += 1
            if taken == n:
                break
    lab = {}
    if "hold" in db:
        for r in csv.DictReader(open(ROOT / f"bench/labels/v4llm_run{rid}.csv", encoding="utf-8-sig")):
            if r["kind"] == "conclusion":
                lab[r["title"]] = r["label"]
    for c in d.execute("SELECT id, text FROM conclusions WHERE run_id=?", (rid,)):
        ev = d.execute("SELECT cs.role, cl.quote FROM conclusion_support cs JOIN claims cl ON cl.id=cs.claim_id "
                       "WHERE cs.conclusion_id=? AND cl.quote_verified=1 ORDER BY cl.id", (c["id"],)).fetchall()
        concl.append({"item": {"kind": "conclusion", "question": run["objective"], "title": c["text"], "url": "",
                               "text": "\n".join(f"- ({e['role']}) {e['quote']}" for e in ev)},
                      "key": {"db": db, "run": rid, "conclusion_id": c["id"], "class": "conclusion",
                              "claude_label": lab.get(c["text"], "")}})
partial = [c for c in concl if c["key"]["claude_label"] == "partial"]
others = [c for c in concl if c not in partial]
rnd.shuffle(others)
for c in partial + others[:6 - len(partial) + 2]:
    items.append(c["item"]); key[len(items) - 1] = c["key"]

order = list(range(len(items)))
rnd.shuffle(order)
page_items = [dict(items[i], id=n + 1) for n, i in enumerate(order)]
keyed = {n + 1: key[i] for n, i in enumerate(order)}
data = json.dumps(page_items, ensure_ascii=False).replace("<", "\\u003c")
html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Blind source review</title>
<style>
body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#fff;color:#111}
.card{border:1px solid #ccc;border-radius:8px;padding:14px;margin:14px 0}
.q{color:#555;font-size:14px}.t{font-weight:600}
.x{white-space:pre-wrap;max-height:220px;overflow:auto;background:#f6f6f6;padding:8px;border-radius:6px;font-size:14px}
label{margin-right:16px;cursor:pointer}a{word-break:break-all;font-size:13px}
.bar{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:1px solid #ccc}
</style></head><body>
<h2>Blind review</h2>
<p><b>Sources:</b> would this help answer the research question? <b>Statements:</b> do the quotes under it support it?
Judge from what is shown; open the link only if you want. Choices are saved in this browser. When done, press
<b>Download labels</b>.</p>
<div class="bar"><span id="n"></span> <button id="dl">Download labels</button></div>
<div id="list"></div>
<script>
const items = __DATA__;
const store = "blind-2026-12-12";
let saved = {};
try { saved = JSON.parse(localStorage.getItem(store) || "{}"); } catch (e) {}
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls;
  if (text !== undefined) e.textContent = text; return e; };
const count = () => document.getElementById("n").textContent =
  Object.keys(saved).length + " of " + items.length + " done";
for (const it of items) {
  const c = el("div", "card");
  c.append(el("div", "q", "#" + it.id + " · " + (it.kind === "source" ? "Source" : "Statement") + " · " + it.question));
  c.append(el("div", "t", it.title));
  if (/^https?:/.test(it.url)) { const a = el("a", "", it.url); a.href = it.url; a.target = "_blank";
    a.rel = "noopener noreferrer"; c.append(a); }
  c.append(el("div", "x", it.text));
  const opts = it.kind === "source" ? ["relevant", "partial", "not relevant", "cannot tell"]
                                    : ["supported", "partly", "not supported", "cannot tell"];
  const row = el("div");
  for (const o of opts) {
    const l = el("label"); const r = document.createElement("input");
    r.type = "radio"; r.name = "i" + it.id; r.value = o; r.checked = saved[it.id] === o;
    r.onchange = () => { saved[it.id] = o; try { localStorage.setItem(store, JSON.stringify(saved)); } catch (e) {} count(); };
    l.append(r, " " + o); row.append(l);
  }
  c.append(row);
  document.getElementById("list").append(c);
}
count();
document.getElementById("dl").onclick = () => {
  const csv = "id,label\\n" + items.map(i => i.id + "," + (saved[i.id] || "")).join("\\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([csv], {type: "text/csv"}));
  a.download = "blind-labels.csv"; a.click();
};
</script></body></html>
""".replace("__DATA__", data)
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "blind-review.html").write_text(html, encoding="utf-8")
(ROOT / "bench/labels/blind_key_2026-12-12.json").write_text(json.dumps(keyed, indent=1), encoding="utf-8")
import collections
print(len(page_items), "items", dict(collections.Counter(v["class"] for v in keyed.values())))
