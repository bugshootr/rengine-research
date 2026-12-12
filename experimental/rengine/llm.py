"""Evaluare cu LLM prin "dus-intors" (varianta B): motorul exporta loturi cu un prompt fix,
tu le lipesti in ChatGPT/Claude, apoi importi raspunsurile JSON. Importul valideaza tot:
ID-uri, intervale, tipuri, si verifica fiecare citat cuvant cu cuvant in textul pastrat.

Automatizarea ulterioara: o clasa cu metoda complete(prompt) -> str (API sau model local)
se poate folosi cu run_automatic(); interfata e aceeasi ca la importul manual."""
from __future__ import annotations

import json
import re
from pathlib import Path

from .util import est_tokens, fold, norm_ws, now_iso

LLM_CRITERIA = ["relevance", "depth", "evidence", "expertise", "independence"]
CLAIM_KINDS = {"observation", "opinion", "evidence"}

REVIEW_PROMPT = """Esti evaluator de surse pentru o cercetare. Obiectiv: {objective}
Subdirectii: {subs}

Pentru FIECARE sursa de mai jos, intoarce un obiect JSON. Reguli:
- scorurile sunt intre 0 si 10; NU tine cont de popularitate (vizualizari, citari, voturi)
- relevance: cat ajuta la obiectiv; depth: profunzime si detalii concrete;
  evidence: dovezi verificabile (date, studii, masuratori, surse citate);
  expertise: expertiza autorului SAU experienta directa reala; independence: lipsa interesului
  comercial/afilierii
- claims: maxim 6 afirmatii importante, fiecare cu "kind":
  "observation" (fapt constatat/raportat direct), "opinion" (parere, recomandare, judecata),
  "evidence" (rezultat sustinut de date, masuratori sau studii)
- "quote": un fragment COPIAT EXACT din textul sursei (8-40 de cuvinte) care sustine afirmatia
- "subdirection": numele subdirectiei la care se refera (din lista de mai sus) sau ""
Raspunde DOAR cu un bloc ```json care contine o lista:
[{{"id": 12, "relevance": 7, "depth": 6, "evidence": 4, "expertise": 8, "independence": 9,
  "note": "o propozitie", "claims": [{{"kind": "opinion", "text": "...", "quote": "...",
  "subdirection": "..."}}]}}]

LOT {batch}/{total} (cercetarea #{run_id}, sarcina review)
"""

SCREEN_PROMPT = """Esti filtru de relevanta pentru o cercetare. Obiectiv: {objective}
Subdirectii: {subs}

Pentru FIECARE sursa de mai jos (titlu + cel mai relevant pasaj) decide daca merita
evaluata in detaliu pentru obiectiv:
- "yes": raspunde direct la obiectiv sau la o subdirectie (date, experiente, analize, critici)
- "maybe": legatura partiala sau incerta; pasajul nu ajunge ca sa decizi
- "no": alt subiect, doar mentioneaza termenii, sau nu aduce nimic util obiectivului
Judeca DOAR continutul. NU tine cont de popularitate, prestigiul sitului sau tipul sursei:
o discutie de forum cu experienta directa poate fi "yes", un studiu tangential poate fi "no".
Raspunde DOAR cu un bloc ```json care contine o lista, cate un obiect pentru fiecare sursa:
[{{"id": 12, "decision": "yes", "reason": "maxim 12 cuvinte"}}]

LOT {batch}/{total} (cercetarea #{run_id}, sarcina screen)
"""

SYNTH_PROMPT = """Mai jos sunt afirmatiile extrase din sursele cercetarii, grupate pe
subdirectii. Fiecare are un ID [C12], tipul (observatie/opinie/dovada) si sursa [S5].
Obiectiv: {objective}

Formuleaza CONCLUZII: fiecare concluzie trebuie sa se sprijine pe ID-urile afirmatiilor
care o sustin si sa listeze ID-urile care o contrazic. Foloseste DOAR ID-uri [C..];
afirmatiile din sectiunea NEVERIFICATE nu pot fi dovezi. Nu introduce informatii fara afirmatii
care sa le sustina. Semnaleaza explicit contradictiile si limitarile.
Raspunde DOAR cu un bloc ```json:
{{"conclusions": [{{"subdirection": "...", "text": "...", "confidence": "high|medium|low",
   "supports": [12, 15], "contradicts": [31]}}],
  "contradictions": [{{"claims": [12, 31], "explanation": "..."}}],
  "limitations": ["..."]}}

LOT {batch}/{total} (cercetarea #{run_id}, sarcina synthesis)
"""


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", fold(s)).strip()


def quote_in_text(quote: str, text: str) -> bool:
    q = _norm(re.sub(r"[\"'“”„]", "", quote))
    if len(q.split()) < 4:
        return False
    return q in _norm(re.sub(r"[\"'“”„]", "", text))


def _batches(items: list[str], budget: int) -> list[list[str]]:
    out, cur, used = [], [], 0
    for it in items:
        t = est_tokens(it)
        if cur and used + t > budget:
            out.append(cur)
            cur, used = [], 0
        cur.append(it)
        used += t
    if cur:
        out.append(cur)
    return out


ABSTRACT_ONLY = "DOAR REZUMAT (textul integral nu a fost citit)"


def extraction_label(row) -> str:
    return ABSTRACT_ONLY if row["method"] == "pubmed-efetch" else row["status"]


def split_passages(text: str, size: int = 90, step: int = 70) -> list[tuple[int, str]]:
    """Ferestre de ~90 de cuvinte, suprapuse usor: (pozitia primului cuvant, text)."""
    words = (text or "").split()
    if len(words) <= size:
        return [(0, " ".join(words))] if words else []
    return [(i, " ".join(words[i:i + size])) for i in range(0, len(words) - size // 3, step)]


def relevant_excerpt(text: str, title: str, query_vecs: list, encode, chars: int) -> str:
    """Extras pentru evaluator: pasajele cele mai apropiate de obiectiv si de subdirectii,
    in ordinea din document, separate prin [...]. Inceputul intra doar daca e relevant sau
    ca scurt context (primele ~40 de cuvinte). Citatele raman verificabile: pasajele sunt
    copiate exact din textul pastrat."""
    from .embed import cosine
    text = text or ""
    if len(text) <= chars:
        return text
    passages = split_passages(text)
    vecs = encode([p for _, p in passages])
    scored = [(max(cosine(v, q) for q in query_vecs), i) for i, v in enumerate(vecs)]
    scored.sort(reverse=True)
    lead = " ".join(text.split()[:40])
    budget = chars - len(lead) - 20
    chosen, used = [], 0
    for _, i in scored:
        p = passages[i][1]
        if used + len(p) > budget:
            continue
        if any(abs(passages[i][0] - passages[j][0]) < 70 for j in chosen):
            continue
        chosen.append(i)
        used += len(p) + 7
    chosen.sort()
    parts = [] if chosen and chosen[0] == 0 else [lead + " [...]"]
    for k, i in enumerate(chosen):
        if k and passages[i][0] - passages[chosen[k - 1]][0] > 90:
            parts.append("[...]")
        parts.append(passages[i][1])
    return "\n".join(parts) + ("\n[...]" if chosen and passages[chosen[-1]][0] + 90 <
                                  len(text.split()) else "")


def export_review(store, cfg: dict, run_id: int, out_dir: Path, top: int | None = None,
                  encode=None) -> list[Path]:
    run = store.run(run_id)
    lc = cfg.get("llm", {})
    from . import keepall
    keep = keepall.enabled(cfg)
    if keep:
        budget = top if top is not None else keepall.parse_budget(
            keepall.settings(cfg)["review_budget"])
        pending = keepall.pending_ids(store, run_id, budget)
        top = -1
    else:
        top = top or int(lc.get("review_top", 300))
    chars = int(lc.get("excerpt_chars", 2500))
    subs = [s["label"] for s in store.subdirections(run_id)]
    if encode is None:
        from .embed import EmbeddingIndex, get_embedder
        encode = EmbeddingIndex(store, get_embedder("auto")).encode
    query_vecs = encode([run["objective"]] + subs)
    rows = store.q("SELECT sel.source_id, s.url, s.title, s.source_type, d.text, d.status, d.method "
                   "FROM selection sel JOIN sources s ON s.id=sel.source_id JOIN documents d ON "
                   "d.source_id=sel.source_id WHERE sel.run_id=? ORDER BY sel.rank LIMIT ?",
                   (run_id, top))
    if keep:
        wanted = set(pending)
        rows = [r for r in rows if r["source_id"] in wanted]
    entries = [f"[{r['source_id']}] {r['title']}\nURL: {r['url']}\nTip: {r['source_type']} | "
               f"extragere: {extraction_label(r)} | {len((r['text'] or '').split())} cuvinte in total\n"
               f"Pasajele cele mai relevante pentru obiectiv:\n"
               f"{relevant_excerpt(r['text'], r['title'], query_vecs, encode, chars)}"
               for r in rows]
    groups = _batches(entries, int(lc.get("batch_tokens", 12000)))
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, g in enumerate(groups, 1):
        head = REVIEW_PROMPT.format(objective=run["objective"], subs="; ".join(subs), batch=i,
                                    total=len(groups), run_id=run_id)
        p = out_dir / f"review_{i:02d}.md"
        p.write_text(head + "\n" + "\n\n---\n\n".join(g) + "\n", encoding="utf-8")
        paths.append(p)
    return paths


def export_synthesis(store, cfg: dict, run_id: int, out_dir: Path) -> list[Path]:
    run = store.run(run_id)
    rows = store.q("SELECT c.id, c.kind, c.text, c.subdirection, c.source_id, c.quote_verified, "
                   "d.method FROM claims c LEFT JOIN documents d ON d.source_id=c.source_id "
                   "WHERE c.run_id=? ORDER BY c.subdirection, c.id", (run_id,))
    if not any(r["quote_verified"] for r in rows):
        raise SystemExit("Nu exista afirmatii cu citat verificat. Ruleaza llm-export --task "
                         "review si llm-import (cere citate copiate exact din text).")
    kinds = {"observation": "observatie", "opinion": "opinie", "evidence": "dovada"}
    # doar afirmatiile cu citat verificat in text pot sustine sau contrazice concluzii;
    # celelalte se listeaza separat, ca indicii de verificat, fara ID utilizabil
    entries, cur_sub = [], None
    for r in [r for r in rows if r["quote_verified"]]:
        only = ", DOAR REZUMAT" if r["method"] == "pubmed-efetch" else ""
        line = f"[C{r['id']}] ({kinds.get(r['kind'], r['kind'])}, sursa [S{r['source_id']}]{only}) {r['text']}"
        if r["subdirection"] != cur_sub:
            cur_sub = r["subdirection"]
            line = f"\n## {cur_sub or '(fara subdirectie)'}\n" + line
        entries.append(line)
    unver = [r for r in rows if not r["quote_verified"]]
    if unver:
        entries.append("\n## NEVERIFICATE (citatul nu a fost gasit in sursa). NU le folosi in "
                       "supports/contradicts; le poti mentiona doar la limitations.")
        entries += [f"- ({kinds.get(r['kind'], r['kind'])}, sursa [S{r['source_id']}]) {r['text']}"
                    for r in unver]
    groups = _batches(entries, int(cfg.get("llm", {}).get("batch_tokens", 12000)) * 2)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, g in enumerate(groups, 1):
        p = out_dir / f"synthesis_{i:02d}.md"
        p.write_text(SYNTH_PROMPT.format(objective=run["objective"], batch=i, total=len(groups),
                                         run_id=run_id) + "\n".join(g) + "\n", encoding="utf-8")
        paths.append(p)
    return paths


def parse_json_blocks(text: str):
    blocks = re.findall(r"```(?:json)?\s*(.*?)```", text, re.S) or [text]
    out = []
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        out.append(json.loads(b))
    return out


def import_review(store, run_id: int, text: str) -> dict:
    """Valideaza si importa raspunsul pentru sarcina review."""
    stats = {"sources": 0, "claims": 0, "quotes_verified": 0, "quotes_rejected": 0,
             "errors": []}
    sel_ids = {r["source_id"] for r in store.q("SELECT source_id FROM selection WHERE run_id=?",
                                               (run_id,))}
    for block in parse_json_blocks(text):
        items = block if isinstance(block, list) else block.get("sources", [block])
        for it in items:
            try:
                sid = int(it["id"])
            except (KeyError, TypeError, ValueError):
                stats["errors"].append(f"element fara id valid: {str(it)[:80]}")
                continue
            if sid not in sel_ids:
                stats["errors"].append(f"id {sid} nu apartine acestei cercetari")
                continue
            crit = {}
            for k in LLM_CRITERIA:
                v = it.get(k)
                if v is None:
                    continue
                try:
                    v = float(v)
                except (TypeError, ValueError):
                    stats["errors"].append(f"id {sid}: {k} nu e numar")
                    continue
                if not 0 <= v <= 10:
                    stats["errors"].append(f"id {sid}: {k}={v} in afara 0-10")
                    continue
                crit[k] = v / 10.0
            store.x("INSERT OR REPLACE INTO assessments(run_id, source_id, method, rubric, "
                    "criteria, reasons, created) VALUES(?,?,?,?,?,?,?)",
                    (run_id, sid, "llm", "llm-review-v1", json.dumps(crit),
                     json.dumps({"note": it.get("note", "")}, ensure_ascii=False), now_iso()))
            stats["sources"] += 1
            doc = store.one("SELECT text FROM documents WHERE source_id=?", (sid,))
            if "claims" in it:        # un raspuns nou cu afirmatii le inlocuieste pe cele vechi
                store.x("DELETE FROM claims WHERE run_id=? AND source_id=?", (run_id, sid))
            for c in it.get("claims") or []:
                kind = str(c.get("kind", "")).lower()
                if kind not in CLAIM_KINDS or not c.get("text"):
                    stats["errors"].append(f"id {sid}: afirmatie invalida ({kind})")
                    continue
                quote = norm_ws(c.get("quote", ""))
                ok = bool(quote) and quote_in_text(quote, doc["text"] if doc else "")
                stats["quotes_verified" if ok else "quotes_rejected"] += 1
                store.x("INSERT INTO claims(run_id, source_id, kind, text, quote, quote_verified, "
                        "subdirection, created) VALUES(?,?,?,?,?,?,?,?)",
                        (run_id, sid, kind, norm_ws(c["text"]), quote, int(ok),
                         c.get("subdirection") or "", now_iso()))
                stats["claims"] += 1
    store.commit()
    return stats


def import_synthesis(store, run_id: int, text: str) -> dict:
    stats = {"conclusions": 0, "links": 0, "contradictions": 0, "ignored_unverified": 0,
             "errors": []}
    all_claims = {r["id"]: r for r in store.q(
        "SELECT id, source_id, quote_verified FROM claims WHERE run_id=?", (run_id,))}
    # numai afirmatiile cu citat verificat pot servi drept dovezi
    claim_ids = {i: r["source_id"] for i, r in all_claims.items() if r["quote_verified"]}

    def _ids(values) -> list[int]:
        out = []
        for x in values or []:
            v = str(x).lstrip("C")
            if not v.isdigit():
                continue
            v = int(v)
            if v in claim_ids:
                out.append(v)
            elif v in all_claims:
                stats["ignored_unverified"] += 1
        return out
    for block in parse_json_blocks(text):
        for c in block.get("conclusions", []):
            sup = _ids(c.get("supports"))
            con = _ids(c.get("contradicts"))
            if not sup:
                stats["errors"].append("concluzie fara afirmatii cu citat verificat: "
                                       f"{c.get('text', '')[:80]}")
                continue
            cur = store.x("INSERT INTO conclusions(run_id, subdirection, text, confidence, created)"
                          " VALUES(?,?,?,?,?)", (run_id, c.get("subdirection", ""),
                                                 norm_ws(c.get("text", "")),
                                                 c.get("confidence", ""), now_iso()))
            for cid in sup:
                store.x("INSERT OR IGNORE INTO conclusion_support VALUES(?,?,?)",
                        (cur.lastrowid, cid, "supports"))
            for cid in con:
                store.x("INSERT OR IGNORE INTO conclusion_support VALUES(?,?,?)",
                        (cur.lastrowid, cid, "contradicts"))
            stats["conclusions"] += 1
            stats["links"] += len(sup) + len(con)
        for k in block.get("contradictions", []):
            ids = _ids(k.get("claims"))
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    a, b = claim_ids[ids[i]], claim_ids[ids[j]]
                    if a != b:
                        store.relation(run_id, a, b, "contradicts", 1.0,
                                       json.dumps({"claims": [ids[i], ids[j]],
                                                   "explanation": k.get("explanation", "")},
                                                  ensure_ascii=False))
                        stats["contradictions"] += 1
        for lim in block.get("limitations", []):
            store.event(run_id, "llm_limitation", str(lim))
    store.commit()
    return stats


SCREEN_DECISIONS = {"yes", "maybe", "no"}


def screen_candidates(store, run_id: int, top: int | None = None) -> list:
    """Sursele ramase dupa filtrele locale (inclusiv cele ambigue), in ordinea rerankerului
    daca exista, altfel dupa relevanta. Screeningul LLM decide asupra lor."""
    rows = store.q(
        "SELECT s.id AS source_id, s.url, s.title, s.source_type, d.text, d.status, d.method, "
        "rs.rerank, rs.relevance_raw FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
        "JOIN documents d ON d.source_id=rs.source_id WHERE rs.run_id=? AND NOT EXISTS ("
        "SELECT 1 FROM screening sc WHERE sc.run_id=rs.run_id AND sc.source_id=rs.source_id "
        "AND sc.decision='reject' AND sc.stage!='llm' AND (sc.override IS NULL OR "
        "sc.override!='keep')) ORDER BY rs.rerank IS NULL, rs.rerank DESC, "
        "rs.relevance_raw DESC", (run_id,))
    return rows[:top] if top else rows


def export_screen(store, cfg: dict, run_id: int, out_dir: Path, top: int | None = None,
                  encode=None) -> list[Path]:
    from . import keepall
    run = store.run(run_id)
    lc = cfg.get("llm", {})
    top = top or int(lc.get("screen_top", 1500))
    chars = int(lc.get("screen_excerpt_chars", 700))
    subs = [s["label"] for s in store.subdirections(run_id)]
    if encode is None:
        from .embed import EmbeddingIndex, get_embedder
        encode = EmbeddingIndex(store, get_embedder("auto")).encode
    query_vecs = encode([run["objective"]] + subs)
    cands = screen_candidates(store, run_id)
    if keepall.enabled(cfg):          # nu repetam verdictele deja date
        done = keepall.screened_ids(store, run_id)
        cands = [r for r in cands if r["source_id"] not in done]
    entries = [f"[{r['source_id']}] {r['title']}\nURL: {r['url']} | tip: {r['source_type']}"
               f"{' | ' + ABSTRACT_ONLY if r['method'] == 'pubmed-efetch' else ''}\n"
               f"{relevant_excerpt(r['text'] or '', r['title'] or '', query_vecs, encode, chars)}"
               for r in cands[:top]]
    groups = _batches(entries, int(lc.get("screen_batch_tokens", 16000)))
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, g in enumerate(groups, 1):
        head = SCREEN_PROMPT.format(objective=run["objective"], subs="; ".join(subs), batch=i,
                                    total=len(groups), run_id=run_id)
        path = out_dir / f"screen_{i:02d}.md"
        path.write_text(head + "\n" + "\n\n---\n\n".join(g) + "\n", encoding="utf-8")
        paths.append(path)
    return paths


def import_screen(store, run_id: int, text: str) -> dict:
    """"no" = respinsa (etapa llm, reversibila cu audit/override); "yes"/"maybe" = pastrata."""
    stats = {"sources": 0, "yes": 0, "maybe": 0, "no": 0, "errors": []}
    valid = {r["source_id"] for r in store.q("SELECT source_id FROM run_sources WHERE run_id=?",
                                             (run_id,))}
    try:
        blocks = parse_json_blocks(text)
    except ValueError as e:
        stats["errors"].append(f"JSON invalid: {e}")
        return stats
    for block in blocks:
        items = block if isinstance(block, list) else block.get("sources", [block])
        for it in items:
            try:
                sid = int(it["id"])
            except (KeyError, TypeError, ValueError):
                stats["errors"].append(f"element fara id valid: {str(it)[:80]}")
                continue
            dec = str(it.get("decision", "")).lower().strip()
            if sid not in valid or dec not in SCREEN_DECISIONS:
                stats["errors"].append(f"id {sid}: decizie invalida sau sursa straina ({dec})")
                continue
            reason = norm_ws(str(it.get("reason", "")))[:200]
            store.screen(run_id, sid, "llm", "reject" if dec == "no" else "keep",
                         f"llm_{dec}: {reason}", {"yes": 1.0, "maybe": 0.5, "no": 0.0}[dec])
            stats["sources"] += 1
            stats[dec] += 1
    store.commit()
    return stats


def detect_task(text: str) -> str:
    m = re.search(r"sarcina (screen|review|synthesis)", text)
    if m:
        return m.group(1)
    return "synthesis" if '"conclusions"' in text else "review"


def run_automatic(store, cfg: dict, run_id: int, provider, out_dir: Path) -> dict:
    """Pentru automatizare ulterioara: provider.complete(prompt) -> raspuns text."""
    total = {"review": [], "synthesis": []}
    for p in export_review(store, cfg, run_id, out_dir):
        total["review"].append(import_review(store, run_id, provider.complete(
            p.read_text(encoding="utf-8"))))
    for p in export_synthesis(store, cfg, run_id, out_dir):
        total["synthesis"].append(import_synthesis(store, run_id, provider.complete(
            p.read_text(encoding="utf-8"))))
    return total


def validation_status(store, cfg: dict, run_id: int) -> dict:
    """Pentru research aprofundat, rezultatul final e VALIDAT doar dupa evaluarea LLM:
    review pe sursele selectate (cel putin min_review_coverage din primele review_top)
    + sinteza cu concluzii sprijinite de citate verificate. Altfel e PRELIMINAR."""
    lc = cfg.get("llm", {})
    top = int(lc.get("review_top", 300))
    need = float(lc.get("min_review_coverage", 0.9))
    from . import keepall
    if keepall.enabled(cfg):
        top = -1
    sel = [r["source_id"] for r in store.q(
        "SELECT source_id FROM selection WHERE run_id=? ORDER BY rank LIMIT ?", (run_id, top))]
    reviewed = {r["source_id"] for r in store.q(
        "SELECT source_id FROM assessments WHERE run_id=? AND method='llm'", (run_id,))}
    cov = (sum(1 for s in sel if s in reviewed) / len(sel)) if sel else 0.0
    concl = store.one("SELECT COUNT(*) n FROM conclusions WHERE run_id=?", (run_id,))["n"]
    verified = store.one("SELECT COUNT(*) n FROM claims WHERE run_id=? AND quote_verified=1",
                         (run_id,))["n"]
    if cov >= need and concl > 0:
        state = "validat"
    elif cov > 0 or concl > 0:
        state = "partial"
    else:
        state = "neevaluat"
    required = bool(lc.get("required_for_final", True))
    return {"state": state, "review_coverage": cov, "reviewed": len(reviewed & set(sel)),
            "selected_considered": len(sel), "conclusions": concl, "verified_claims": verified,
            "required": required,
            "final": state == "validat" or not required}


VALIDATION_TEXT = {
    "validat": "VALIDAT (evaluare LLM pe sursele selectate + sinteza cu citate verificate)",
    "partial": "PARTIAL VALIDAT: evaluarea LLM nu acopera inca sursele selectate sau lipseste "
               "sinteza. Rezultatele sunt PRELIMINARE.",
    "neevaluat": "PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza "
                 "llm-export --task review, apoi llm-import; apoi --task synthesis.",
}
