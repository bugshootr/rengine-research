"""Export structurat: raport (Markdown), pachet GitHub (CSV/JSONL/MD), loturi pentru ChatGPT
si pentru Claude. Observatiile, opiniile, dovezile si concluziile sunt separate; fiecare
concluzie e urmarita pana la afirmatii, citate exacte si URL-ul original."""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

from . import __version__, discovery, keepall
from .audit import report as audit_report
from .engine import STOP_TEXT
from .util import est_tokens, slugify

INTENT_RO = {"overview": "privire generala", "recommendations": "recomandari",
             "experiences": "experiente directe", "professional": "opinii profesionale",
             "criticism": "critici", "comparisons": "comparatii", "evidence": "dovezi/date"}
KIND_RO = {"observation": "Observatii", "opinion": "Opinii", "evidence": "Dovezi"}


# ------------------------------------------------------------------------------------------------
def funnel(store, run_id: int) -> dict:
    one = lambda sql, *a: store.one(sql, (run_id, *a))["n"]  # noqa: E731
    f = {
        "rezultate_brute": one("SELECT COUNT(*) n FROM raw_results WHERE run_id=?"),
        "rezultate_brute_cautare": one("SELECT COUNT(*) n FROM raw_results WHERE run_id=? AND "
                                       "provider NOT LIKE 'snowball%'"),
        "rezultate_brute_snowballing": one("SELECT COUNT(*) n FROM raw_results WHERE run_id=? "
                                           "AND provider LIKE 'snowball%'"),
        "surse_distincte": one("SELECT COUNT(*) n FROM run_sources WHERE run_id=?"),
        "importate": one("SELECT COUNT(*) n FROM run_sources WHERE run_id=? AND origin='import'"),
        "reutilizate": one("SELECT COUNT(*) n FROM run_sources WHERE run_id=? AND origin='reuse'"),
        "trecute_de_prefiltrare": one("SELECT COUNT(*) n FROM screening WHERE run_id=? AND "
                                      "stage='pre' AND decision='keep'"),
    }
    ext = defaultdict(int)
    reasons = defaultdict(int)
    for r in store.q("SELECT d.status, d.reason, d.method FROM documents d JOIN screening sc ON "
                     "sc.source_id=d.source_id AND sc.run_id=? AND sc.stage='pre' AND "
                     "sc.decision='keep'", (run_id,)):
        ext[r["status"]] += 1
        if r["reason"]:
            reasons[r["reason"]] += 1
    f["extrase"] = dict(ext)
    f["extrase_total_cu_continut_integral"] = ext.get("complete", 0)
    f["motive_extragere_incompleta"] = dict(sorted(reasons.items(), key=lambda x: -x[1]))
    f["analizate"] = one("SELECT COUNT(*) n FROM assessments WHERE run_id=? AND method='combined'")
    f["evaluate_llm"] = one("SELECT COUNT(*) n FROM assessments WHERE run_id=? AND method='llm'")
    f["retinute"] = one("SELECT COUNT(*) n FROM selection WHERE run_id=? AND below_threshold=0")
    f["retinute_sub_prag"] = one("SELECT COUNT(*) n FROM selection WHERE run_id=? AND "
                                 "below_threshold=1")
    rej = defaultdict(int)
    for r in store.q("SELECT stage, reason FROM screening WHERE run_id=? AND decision='reject' "
                     "AND (override IS NULL OR override!='keep')", (run_id,)):
        rej[f"{r['stage']}:{r['reason'].split(':')[0]}"] += 1
    f["respinse"] = dict(sorted(rej.items(), key=lambda x: -x[1]))
    f["query_uri"] = {r["status"]: r["n"] for r in store.q(
        "SELECT status, COUNT(*) n FROM queries WHERE run_id=? GROUP BY status", (run_id,))}
    return f


def retained(store, run_id: int) -> list[dict]:
    rows = store.q(
        "SELECT sel.rank, sel.final_total, sel.unique_score, sel.domain_penalty, "
        "sel.below_threshold, a.relevance, a.credibility, a.information, a.criteria, a.reasons, "
        "a.source_type, s.id, s.url, s.domain, s.title, d.status, d.reason, d.method, d.words, "
        "d.published, d.author, d.text, d.raw_sha, rs.origin, rs.providers, rs.intent, "
        "sd.label AS subdirection FROM selection sel JOIN assessments a ON "
        "a.run_id=sel.run_id AND a.source_id=sel.source_id AND a.method='combined' "
        "JOIN sources s ON s.id=sel.source_id JOIN documents d ON d.source_id=sel.source_id "
        "JOIN run_sources rs ON rs.run_id=sel.run_id AND rs.source_id=sel.source_id "
        "LEFT JOIN subdirections sd ON sd.id=rs.subdirection_id WHERE sel.run_id=? "
        "ORDER BY sel.rank", (run_id,))
    out = []
    for r in rows:
        d = dict(r)
        crit = json.loads(d.pop("criteria"))
        d["criteria"] = {k: round(v, 3) for k, v in crit["criteria"].items()}
        d["reasons"] = json.loads(d["reasons"] or "{}")
        out.append(d)
    return out


def _md_table(headers: list[str], rows: list[list]) -> str:
    esc = lambda x: str(x).replace("|", "\\|").replace("\n", " ")  # noqa: E731
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows]
    return "\n".join(lines)


def coverage_rows(store, run_id: int, cfg: dict) -> tuple[list[str], list[list]]:
    run = store.run(run_id)
    it = store.one("SELECT MAX(iteration) n FROM coverage WHERE run_id=?", (run_id,))["n"]
    intents = list(cfg["plan"]["intents"])
    cells = {(r["subdirection_id"], r["intent"]): r for r in store.q(
        "SELECT * FROM coverage WHERE run_id=? AND iteration=?", (run_id, it))}
    rows = []
    for s in store.subdirections(run_id):
        row = [s["label"]]
        for i in intents:
            c = cells.get((s["id"], i))
            if not c:
                row.append("-")
                continue
            mark = {"covered": "OK", "thin": "slab", "gap": "LIPSA"}[c["status"]]
            row.append(f"{mark} {c['n_independent']}ind/{c['n_concepts']}conc")
        rows.append(row)
    return ["subdirectie"] + [INTENT_RO.get(i, i) for i in intents], rows


def claims_by_kind(store, run_id: int) -> dict[str, list]:
    out = defaultdict(list)
    for r in store.q("SELECT c.*, s.url, s.title, d.method FROM claims c JOIN sources s ON "
                     "s.id=c.source_id LEFT JOIN documents d ON d.source_id=c.source_id "
                     "WHERE c.run_id=? ORDER BY c.subdirection, c.id", (run_id,)):
        out[r["kind"]].append(dict(r))
    return out


def conclusions(store, run_id: int) -> list[dict]:
    out = []
    for c in store.q("SELECT * FROM conclusions WHERE run_id=? ORDER BY subdirection, id",
                     (run_id,)):
        links = store.q("SELECT cs.role, cl.id, cl.kind, cl.text, cl.quote, cl.quote_verified, "
                        "s.id AS sid, s.url FROM conclusion_support cs JOIN claims cl ON "
                        "cl.id=cs.claim_id JOIN sources s ON s.id=cl.source_id WHERE "
                        "cs.conclusion_id=? AND cl.quote_verified=1", (c["id"],))
        if not any(x["role"] == "supports" for x in links):
            continue        # fara sprijin verificat nu e concluzie demonstrata
        out.append({**dict(c), "evidence": [dict(x) for x in links]})
    return out


def dependency_groups(store, run_id: int) -> list[dict]:
    from .screen import origin_groups
    groups = defaultdict(list)
    for sid, g in origin_groups(store, run_id).items():
        groups[g].append(sid)
    out = []
    for g, members in groups.items():
        if len(members) < 2:
            continue
        rows = store.q(f"SELECT s.id, s.url, d.published FROM sources s LEFT JOIN documents d "
                       f"ON d.source_id=s.id WHERE s.id IN ({','.join('?' * len(members))})",
                       members)
        rels = store.q(f"SELECT a, b, kind, detail FROM relations WHERE run_id=? AND a IN "
                       f"({','.join('?' * len(members))}) AND kind IN ('duplicate_of',"
                       f"'near_duplicate_of','derived_from','semantic_duplicate_of')",
                       (run_id, *members))
        out.append({"origin": g, "members": [dict(r) for r in rows],
                    "relations": [dict(r) for r in rels]})
    return out


def limitations(store, run_id: int, f: dict, embedder_name: str = "") -> list[str]:
    lim = []
    run = store.run(run_id)
    if not run["complete"]:
        lim.append(f"Cercetarea NU este finalizata: {STOP_TEXT.get(run['stop_reason'], run['stop_reason'])}.")
    detail = json.loads(run["stop_detail"] or "{}")
    if detail.get("gaps"):
        subs = {s["id"]: s["label"] for s in store.subdirections(run_id)}
        g = ", ".join(f"{subs.get(x['subdirection_id'], '?')} / "
                      f"{INTENT_RO.get(x['intent'], x['intent'])}" for x in detail["gaps"][:20])
        lim.append(f"Celule de acoperire ramase slabe sau goale ({len(detail['gaps'])}): {g}.")
    for r in store.q("SELECT detail FROM events WHERE run_id=? AND kind='provider_disabled'",
                     (run_id,)):
        lim.append(f"Sursa dezactivata in timpul rularii: {r['detail']}.")
    blocked = defaultdict(int)
    for r in store.q("SELECT detail FROM events WHERE run_id=? AND kind='blocked'", (run_id,)):
        for e in json.loads(r["detail"]).get("engines", []):
            blocked[e] += 1
    if blocked:
        lim.append("Motoare/canale care au refuzat cereri: " +
                   ", ".join(f"{k} ({v}x)" for k, v in sorted(blocked.items(), key=lambda x: -x[1])))
    ex = f.get("extrase", {})
    tot = sum(ex.values()) or 1
    inc = tot - ex.get("complete", 0)
    if inc:
        lim.append(f"{inc} din {tot} surse au continut incomplet (partial/esuat/omis); "
                   f"motive: {f.get('motive_extragere_incompleta')}.")
    if store.one("SELECT COUNT(*) n FROM documents d JOIN selection sel ON "
                 "sel.source_id=d.source_id AND sel.run_id=? WHERE d.method='snippet'",
                 (run_id,))["n"]:
        lim.append("Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare "
                   "(ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.")
    abstracts = store.q("SELECT d.meta FROM documents d JOIN selection sel ON sel.source_id="
                        "d.source_id AND sel.run_id=? WHERE d.method='pubmed-efetch'", (run_id,))
    if abstracts:
        lim.append(f"{len(abstracts)} surse retinute din PubMed contin DOAR REZUMATUL (API NCBI); "
                   "textul integral nu a fost citit.")
        retracted = sum(bool(json.loads(r["meta"] or "{}").get("retracted")) for r in abstracts)
        if retracted:
            lim.append(f"ATENTIE: {retracted} dintre ele sunt marcate RETRASE in PubMed.")
    if "lexical" in embedder_name:
        lim.append("Relevanta conceptuala a folosit fallback-ul lexical (fara model de "
                   "embeddings): mai aproape de potrivirea pe cuvinte.")
    if not f.get("evaluate_llm"):
        lim.append("Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar "
                   "afirmatiile nu sunt clasificate in observatii/opinii/dovezi.")
    unver = store.one("SELECT COUNT(*) n FROM claims WHERE run_id=? AND quote_verified=0",
                      (run_id,))["n"]
    if unver:
        lim.append(f"{unver} afirmatii au citate care NU au fost gasite exact in textul sursei.")
    for a in audit_report(store, run_id):
        if a["false_reject_rate"]:
            lim.append(f"Auditul respingerilor: motivul '{a['reason']}' are {a['false_reject_rate']:.0%} "
                       f"respingeri gresite in esantion.")
    for r in store.q("SELECT detail FROM events WHERE run_id=? AND kind='llm_limitation'",
                     (run_id,)):
        lim.append("Semnalat la sinteza: " + r["detail"])
    return lim


# ------------------------------------------------------------------------------------------------
def _validation_line(store, cfg, run_id) -> str:
    from .llm import VALIDATION_TEXT, validation_status
    v = validation_status(store, cfg, run_id)
    return (f"{VALIDATION_TEXT[v['state']]} — review LLM pe {v['reviewed']}/"
            f"{v['selected_considered']} surse selectate, {v['conclusions']} concluzii, "
            f"{v['verified_claims']} afirmatii cu citat verificat")


def states_csv(store, run_id: int, path: Path) -> None:
    rows = keepall.source_states(store, run_id)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source_id", "state", "rank", "origin", "url", "title",
                                          "reason"])
        w.writeheader()
        w.writerows(rows)


def report_md(store, cfg: dict, run_id: int, embedder_name: str = "") -> str:
    run = store.run(run_id)
    f = funnel(store, run_id)
    src = retained(store, run_id)
    subs = {s["id"]: s["label"] for s in store.subdirections(run_id)}
    L = [f"# Raport de cercetare #{run_id}: {run['topic']}", "",
         f"- Obiectiv: {run['objective']}",
         f"- Stare: **{STOP_TEXT.get(run['stop_reason'], run['status'])}**",
         f"- Finalizata: **{'DA' if run['complete'] else 'NU'}** "
         f"(motiv: `{run['stop_reason']}`, iteratii: {run['iteration']})",
         f"- Validare: **{_validation_line(store, cfg, run_id)}**",
         f"- Motor: research-pipeline {__version__}, profil `{Path(json.loads(run['config']).get('_profile', 'default')).stem}`",
         "", "## 1. Palnia rezultatelor", "",
         _md_table(["etapa", "numar"], [
             ["rezultate brute (total)", f["rezultate_brute"]],
             ["  din cautari", f["rezultate_brute_cautare"]],
             ["  din snowballing", f["rezultate_brute_snowballing"]],
             ["surse distincte", f["surse_distincte"]],
             ["  importate / reutilizate", f"{f['importate']} / {f['reutilizate']}"],
             ["trecute de pre-filtrare", f["trecute_de_prefiltrare"]],
             ["extrase (complet / partial / esuat / omis)",
              " / ".join(str(f["extrase"].get(k, 0)) for k in
                         ("complete", "partial", "failed", "skipped"))],
             ["analizate (evaluate pe grila)", f["analizate"]],
             ["  evaluate si de LLM", f["evaluate_llm"]],
             ["retinute" if keepall.enabled(cfg) else "retinute (peste prag)", f["retinute"]],
             ["retinute sub prag (min_retained)", f["retinute_sub_prag"]]]),
         "", "Respinse, pe etapa si motiv: " + (", ".join(f"{k}: {v}" for k, v in
                                                       f["respinse"].items()) or "-"),
         "", "Starea surselor: " + ", ".join(
             f"{k}={v}" for k, v in keepall.state_counts(store, run_id).items()) +
         " (lista completa: sources_state.csv). Sursele in asteptare sunt retinute, dar nu au "
         "fost evaluate si nu contribuie la concluzii.",
         "", *discovery.report_lines(store, run_id),
         "", "## 2. Matricea de acoperire",
         "", "OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. "
             "`ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula "
             "conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat "
             "verificat); pasajele-dovada sunt in `coverage_evidence.csv`.", ""]
    h, rows = coverage_rows(store, run_id, cfg)
    L += [_md_table(h, rows), ""]

    def rank_table(items, title, key=None, n=10):
        items = sorted(items, key=lambda x: -x[key]) if key else items
        L.extend([f"### {title}", "", _md_table(
            ["#", "scor", "relev.", "credib.", "inform.", "tip", "sursa"],
            [[s["rank"], round(s["final_total"], 1), round(s["relevance"] or 0),
              round(s["credibility"] or 0), round(s["information"] or 0), s["source_type"],
              f"[{(s['title'] or s['url'])[:70]}]({s['url']})"] for s in items[:n]]), ""])

    L += ["## 3. Clasamente", ""]
    rank_table(src, "General (scor final, cu diversitate)", n=30)
    rank_table(src, "Dupa relevanta", "relevance")
    rank_table(src, "Dupa credibilitate", "credibility")
    rank_table(src, "Dupa valoare informationala", "information")
    by_type, by_sub = defaultdict(list), defaultdict(list)
    for s in src:
        by_type[s["source_type"]].append(s)
        by_sub[s["subdirection"] or "-"].append(s)
    for t, items in sorted(by_type.items()):
        rank_table(items, f"Categoria: {t}", n=8)
    for t, items in sorted(by_sub.items()):
        rank_table(items, f"Subdirectia: {t}", n=8)

    ck = claims_by_kind(store, run_id)
    L += ["## 4. Observatii, opinii, dovezi (separate)", ""]
    if not ck:
        L += ["_Nu exista afirmatii clasificate. Ruleaza `llm-export --task review`, lipeste "
              "loturile in ChatGPT/Claude si importa raspunsurile cu `llm-import`._", ""]
    for kind in ("observation", "opinion", "evidence"):
        items = [c for c in ck.get(kind, []) if c["quote_verified"]]
        L += [f"### {KIND_RO[kind]} ({len(items)}, cu citat verificat in sursa)", ""]
        for c in items[:80]:
            only = " _(doar rezumat)_" if c["method"] == "pubmed-efetch" else ""
            L.append(f"- [C{c['id']}] {c['text']} — [S{c['source_id']}]({c['url']}){only}")
        L.append("")
    unver = [c for k in ck.values() for c in k if not c["quote_verified"]]
    if unver:
        L += [f"### Afirmatii cu citat NEVERIFICAT ({len(unver)}) — nu sunt dovezi, nu sustin "
              "concluzii; de verificat manual", ""]
        for c in unver[:40]:
            L.append(f"- ({KIND_RO.get(c['kind'], c['kind'])}) {c['text']} — "
                     f"[S{c['source_id']}]({c['url']})")
        L.append("")
    concl = conclusions(store, run_id)
    L += ["## 5. Concluzii (cu trasabilitate)", ""]
    if not concl:
        L += ["_Nu exista concluzii. Dupa review: `llm-export --task synthesis`, apoi "
              "`llm-import`._", ""]
    for c in concl:
        L.append(f"### {c['subdirection'] or 'General'}: {c['text']}")
        L.append(f"Incredere: {c['confidence'] or '-'}")
        for e in c["evidence"]:
            role = "sustine" if e["role"] == "supports" else "CONTRAZICE"
            q = f" Citat: \"{e['quote'][:200]}\"" if e["quote"] else ""
            L.append(f"- {role}: [C{e['id']}] ({e['kind']}) {e['text']} — [S{e['sid']}]"
                     f"({e['url']}){q}")
        L.append("")
    L += ["## 6. Contradictii", ""]
    contra = store.q("SELECT r.a, r.b, r.detail, s1.url u1, s2.url u2 FROM relations r JOIN "
                     "sources s1 ON s1.id=r.a JOIN sources s2 ON s2.id=r.b WHERE r.run_id=? AND "
                     "r.kind='contradicts'", (run_id,))
    if not contra:
        L += ["_Nicio contradictie confirmata (se identifica la sinteza LLM). Query-urile de "
              "contradictie au fost rulate automat; vezi sursele de tip critica in clasamente._", ""]
    for r in contra:
        d = json.loads(r["detail"] or "{}")
        L.append(f"- [S{r['a']}]({r['u1']}) vs [S{r['b']}]({r['u2']}): {d.get('explanation', '')}")
    L += ["", "## 7. Dependente intre surse si originea informatiilor duplicate", ""]
    deps = dependency_groups(store, run_id)
    if not deps:
        L.append("_Nu s-au gasit surse copiate sau derivate una din alta._")
    for g in deps[:40]:
        L.append(f"- Origine [S{g['origin']}]: " + "; ".join(
            f"[S{r['a']}] {r['kind']} [S{r['b']}] ({r['detail']})" for r in g["relations"][:8]))
    L += ["", "## 8. Limitari", ""] + [f"- {x}" for x in limitations(store, run_id, f,
                                                                       embedder_name)]
    aud = audit_report(store, run_id)
    if aud:
        L += ["", "## 9. Auditul respingerilor", "", _md_table(
            ["motiv", "esantion", "corecte", "gresite", "nesigure", "nerevizuite", "rata erori"],
            [[a["reason"], a["sampled"], a["correct"], a["false_reject"], a["unsure"],
              a["pending"], "-" if a["false_reject_rate"] is None else f"{a['false_reject_rate']:.0%}"]
             for a in aud])]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------------------------------------
def export_github(store, cfg: dict, run_id: int, out: Path, embedder_name: str = "",
                  with_texts: bool = False) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(report_md(store, cfg, run_id, embedder_name), encoding="utf-8")
    src = retained(store, run_id)
    states_csv(store, run_id, out / "sources_state.csv")
    with open(out / "sources.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "source_id", "final_total", "relevance", "credibility", "information",
                    "source_type", "subdirection", "title", "url", "domain", "published",
                    "extraction", "extraction_reason", "words", "origin", "providers",
                    "raw_sha256"] + [f"crit_{k}" for k in
                                     ("relevance", "depth", "evidence", "expertise", "unique",
                                      "independence", "recency")])
        for s in src:
            w.writerow([s["rank"], s["id"], s["final_total"], round(s["relevance"] or 0, 1),
                        round(s["credibility"] or 0, 1), round(s["information"] or 0, 1),
                        s["source_type"], s["subdirection"], s["title"], s["url"], s["domain"],
                        s["published"], s["status"], s["reason"], s["words"], s["origin"],
                        s["providers"], s["raw_sha"]] +
                       [s["criteria"].get(k) for k in ("relevance", "depth", "evidence",
                                                       "expertise", "unique", "independence",
                                                       "recency")])
    with open(out / "sources.jsonl", "w", encoding="utf-8") as f:
        for s in src:
            f.write(json.dumps({k: v for k, v in s.items() if k != "text"}, ensure_ascii=False,
                               default=str) + "\n")
    with open(out / "rejected.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["source_id", "stage", "reason", "value", "override", "url", "title"])
        for r in store.q("SELECT sc.*, s.url, s.title FROM screening sc JOIN sources s ON "
                         "s.id=sc.source_id WHERE sc.run_id=? AND sc.decision='reject'",
                         (run_id,)):
            w.writerow([r["source_id"], r["stage"], r["reason"], r["value"], r["override"],
                        r["url"], r["title"]])
    h, rows = coverage_rows(store, run_id, cfg)
    with open(out / "coverage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(h)
        w.writerows(rows)
    it = store.one("SELECT MAX(iteration) n FROM coverage_evidence WHERE run_id=?",
                   (run_id,))["n"]
    with open(out / "coverage_evidence.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["subdirectie", "intentie", "source_id", "url", "tip_dovada", "pasaj"])
        for r in store.q("SELECT sd.label, ce.intent, ce.source_id, s.url, ce.how, ce.passage "
                         "FROM coverage_evidence ce JOIN subdirections sd ON "
                         "sd.id=ce.subdirection_id JOIN sources s ON s.id=ce.source_id WHERE "
                         "ce.run_id=? AND ce.iteration=? ORDER BY sd.id, ce.intent",
                         (run_id, it if it is not None else -1)):
            w.writerow(list(r))
    with open(out / "claims.jsonl", "w", encoding="utf-8") as f:
        for kind, items in claims_by_kind(store, run_id).items():
            for c in items:
                f.write(json.dumps(c, ensure_ascii=False, default=str) + "\n")
    with open(out / "conclusions.jsonl", "w", encoding="utf-8") as f:
        for c in conclusions(store, run_id):
            f.write(json.dumps(c, ensure_ascii=False, default=str) + "\n")
    with open(out / "relations.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["a", "b", "kind", "weight", "detail"])
        for r in store.q("SELECT a, b, kind, weight, detail FROM relations WHERE run_id=?",
                         (run_id,)):
            w.writerow(list(r))
    with open(out / "queries.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "provider", "text", "page", "intent", "purpose", "status", "n_results",
                    "n_new", "error", "blocked"])
        for r in store.q("SELECT id, provider, text, page, intent, purpose, status, n_results, "
                         "n_new, error, blocked FROM queries WHERE run_id=?", (run_id,)):
            w.writerow(list(r))
    (out / "funnel.json").write_text(json.dumps(funnel(store, run_id), ensure_ascii=False,
                                                indent=1), encoding="utf-8")
    if with_texts:
        td = out / "texts"
        td.mkdir(exist_ok=True)
        for s in src:
            (td / f"S{s['id']}.txt").write_text(f"{s['url']}\n\n{s['text'] or ''}",
                                                encoding="utf-8")
    (out / "README.md").write_text(
        f"# Dataset cercetare #{run_id}\n\n- `report.md` raportul complet\n- `sources.csv` / "
        f"`sources.jsonl` sursele retinute, cu scoruri pe criterii\n- `rejected.csv` toate "
        f"respingerile cu motiv\n- `coverage.csv` matricea de acoperire\n- `coverage_evidence.csv` pasajele care demonstreaza fiecare celula\n- `claims.jsonl`, "
        f"`conclusions.jsonl` afirmatii si concluzii cu legaturi la surse\n- `relations.csv` "
        f"duplicate, derivari, linkuri, contradictii\n- `queries.csv` toate cautarile\n- "
        f"`funnel.json` palnia rezultatelor\n\nDatele originale (raspunsuri brute, texte "
        f"complete, payload-uri) raman in `research.db`; `raw_sha256` identifica raspunsul "
        f"original.\n", encoding="utf-8")
    return out


# ------------------------------------------------------------------------------------------------
def _entry(s: dict, excerpt_chars: int) -> str:
    sc = (f"scor {s['final_total']:.0f}/100 | relevanta {s['relevance'] or 0:.0f} | "
          f"credibilitate {s['credibility'] or 0:.0f} | informatie {s['information'] or 0:.0f}")
    lines = [f"[{s['id']}] {s['title']}", f"URL: {s['url']}",
             f"Tip: {s['source_type']} | subdirectie: {s['subdirection'] or '-'} | {sc}"
             + (f" | data: {s['published'][:10]}" if s.get("published") else ""),
             f"Extragere: {s['status']}" + (f" ({s['reason']})" if s.get("reason") else "")
             + (" - textul integral nu a fost citit" if s.get("method") == "pubmed-efetch" else "")]
    text = (s.get("text") or "").strip()
    if text:
        lines.append("Text: " + " ".join(text[:excerpt_chars].split())
                     + (" ..." if len(text) > excerpt_chars else ""))
    return "\n".join(lines)


def _pack(entries: list[str], budget: int, max_items: int) -> list[list[str]]:
    groups, cur, used = [], [], 0
    for e in entries:                           # o sursa nu se taie niciodata intre loturi
        t = est_tokens(e) + 2
        if cur and (used + t > budget or len(cur) >= max_items):
            groups.append(cur)
            cur, used = [], 0
        cur.append(e)
        used += t
    if cur:
        groups.append(cur)
    return groups


def excerpt_len(rank: int, base: int) -> int:
    """Sursele de top primesc extrase mai lungi; nimic important nu e taiat la mijloc."""
    return base * 3 if rank <= 30 else base * 2 if rank <= 100 else base


def export_chatgpt(store, cfg: dict, run_id: int, out: Path, question: str = "") -> list[Path]:
    run = store.run(run_id)
    ec = cfg["export"]
    src = [s for s in retained(store, run_id)]
    entries = [_entry(s, excerpt_len(s["rank"], int(ec.get("snippet_chars", 300))))
               for s in src]
    groups = _pack(entries, int(ec["chatgpt_chunk_tokens"]) - 700,
                   int(ec["chatgpt_max_sources"]))
    question = question or run["objective"]
    subs = "; ".join(s["label"] for s in store.subdirections(run_id))
    n = len(groups)
    out.mkdir(parents=True, exist_ok=True)
    for p in out.glob("part_*.md"):
        p.unlink()
    paths = []
    for i, g in enumerate(groups, 1):
        head = (f"Cercetare: \"{run['topic']}\". Obiectiv: {question}\nSubdirectii: {subs}\n"
                f"PARTEA {i}/{n} ({len(g)} surse; scorurile sunt calculate local, popularitatea "
                f"nu conteaza).\n")
        tail = ("Pentru aceasta parte: extrage punctele relevante pentru obiectiv, separat pe "
                "OBSERVATII, OPINII si DOVEZI, fiecare cu sursa [numar]. Noteaza contradictiile. "
                "Maxim 350 de cuvinte.")
        if i == n:
            tail += ("\n\nUltima parte: combina punctele din TOATE partile si formuleaza "
                     f"CONCLUZII pentru: {question}\nFiecare concluzie cu sursele [numar] care o "
                     "sustin si cele care o contrazic; separa clar concluziile de opinii.")
        p = out / f"part_{i:02d}.md"
        p.write_text(f"{head}\n" + "\n\n".join(g) + f"\n\n{tail}\n", encoding="utf-8")
        paths.append(p)
    return paths


def export_claude(store, cfg: dict, run_id: int, out: Path) -> list[Path]:
    run = store.run(run_id)
    ec = cfg["export"]
    src = retained(store, run_id)
    entries = []
    for s in src:
        text = (s.get("text") or "")[:excerpt_len(s["rank"], 2000)]
        entries.append(
            f'<source id="{s["id"]}" rank="{s["rank"]}" type="{s["source_type"]}" '
            f'url="{s["url"]}" score="{s["final_total"]:.0f}" relevance="{s["relevance"] or 0:.0f}" '
            f'credibility="{s["credibility"] or 0:.0f}" information="{s["information"] or 0:.0f}" '
            f'extraction="{s["status"]}" subdirection="{s["subdirection"] or ""}">\n'
            f'<title>{s["title"]}</title>\n<text>{text}</text>\n</source>')
    groups = _pack(entries, int(ec.get("claude_batch_tokens", 50000)) - 1500, 10_000)
    out.mkdir(parents=True, exist_ok=True)
    for p in out.glob("batch_*.md"):
        p.unlink()
    index = "\n".join(f"{s['id']}: {s['title'][:80]}" for s in src)
    paths = []
    for i, g in enumerate(groups, 1):
        head = (f"<research id=\"{run_id}\" batch=\"{i}/{len(groups)}\">\n<objective>"
                f"{run['objective']}</objective>\n<subdirections>"
                + "; ".join(s["label"] for s in store.subdirections(run_id))
                + "</subdirections>\n<instructions>Separa observatiile, opiniile, dovezile si "
                "concluziile. Citeaza sursele cu id. Semnaleaza contradictiile si limitarile."
                "</instructions>\n")
        if i == 1:
            head += f"<index>\n{index}\n</index>\n"
        p = out / f"batch_{i:02d}.md"
        p.write_text(head + "\n".join(g) + "\n</research>\n", encoding="utf-8")
        paths.append(p)
    return paths


def run_dir(base: Path, store, run_id: int) -> Path:
    run = store.run(run_id)
    return base / f"run{run_id}_{slugify(run['topic'], 30)}"
