"""Matricea de acoperire (subdirectie x intentie), masurata conceptual si informational:
- n_sources: surse pastrate in celula
- n_independent: origini independente (sursele copiate/derivate conteaza o data)
- n_concepts: grupuri conceptuale distincte (embeddings, grupare greedy)
- info: valoarea informationala medie (scorul pe axa de informatie)
Acoperirea se demonstreaza prin PASAJE din continut (pastrate ca dovada in
coverage_evidence), nu din query-ul care a gasit sursa. Pasajul trebuie sa fie relevant pentru
obiectivul cercetarii si pentru subdirectie (prag adaptiv, peste nivelul de fond), iar felul
dovezii depinde de tipul sursei (vezi EVIDENCE_BY_TYPE)."""
from __future__ import annotations

import re

from .embed import sim_matrix

INTENT_PATTERNS = {
    "experiences": re.compile(r"\b(i've|i have|in my experience|i tried|i tested|i use|we use|"
                              r"after \d+ (months|years)|am folosit|experienta mea|am incercat)\b",
                              re.I),
    "recommendations": re.compile(r"\b(i recommend|recommend|i suggest|you should|go with|"
                                  r"best option|worth it|recomand|merita|sfatul meu)\b", re.I),
    "criticism": re.compile(r"\b(problem|issue|downside|drawback|limitation|criticism|risk|"
                            r"doesn't work|fails?|flaw|overrated|myth|problema|dezavantaj|"
                            r"riscuri?|nu merge|critic)\b", re.I),
    "comparisons": re.compile(r"(\bvs\.?\b|versus|compared|comparison|alternative|better than|"
                              r"worse than|comparatie|fata de|alternativ)", re.I),
}

# DOVEZI, adaptate tipului de sursa. Fiecare tip are propriul fel de a sustine o afirmatie;
# niciunul nu e favorizat automat (o experienta directa, concreta si datata e o dovada la fel
# de valida pentru "cum se comporta in uz real" ca un studiu). Procentele/cifrele singure NU
# sunt dovada: trebuie legate de o masurare, o observatie sau o sursa atribuita.
EVIDENCE_BY_TYPE = {
    # cercetare: rezultate obtinute prin metoda declarata
    "research": re.compile(
        r"\b(randomi[sz]ed|trial|meta-analys[ie]s|cohort|participants|we (found|measured|"
        r"observed)|results (show|showed|indicate|suggest)|statistically significant|"
        r"p ?[<=] ?0?\.\d+|field (data|measurements?)|data ?set of|over \d+ (years|months|"
        r"cycles)|rezultatele arata|am masurat)", re.I),
    # experienta directa: persoana relateaza ce a observat ea insasi, concret
    "experience": re.compile(
        r"\b(i('ve| have)? (measured|noticed|seen|observed|lost|got|tracked|logged)|"
        r"my (battery|system|unit|results?|numbers|readings?|app|setup|doctor|body|weight|"
        r"team|company|manager)\b.{0,60}\d|after \d+ (days|weeks|months|years)|"
        r"(years?|months?) (in|later|of use)|in my (case|experience)|we (switched|moved|"
        r"tracked|measured)|la mine|dupa \d+ (luni|ani))", re.I),
    # documentatie / producator: specificatii si conditii verificabile
    "specification": re.compile(
        r"\b(datasheet|specification|rated (for|at)|warranty (covers|guarantees|of)|"
        r"tested (to|at|under)|certified to|standard [A-Z]{2,}|according to the manual|"
        r"fisa tehnica|garantie)\b", re.I),
    # stiri / articole: fapte atribuite unei surse identificabile
    "attributed": re.compile(
        r"\b(according to|researchers (found|at)|a (study|report|survey) (by|from|published)|"
        r"data from|published in|told [A-Z]|said [A-Z][a-z]+|conform|potrivit)\b", re.I),
}
EVIDENCE_KINDS = {
    "academic": ("research",), "report": ("research", "attributed"),
    "forum": ("experience",), "qa": ("experience", "research"), "social": ("experience",),
    "video": ("experience", "attributed"), "code": ("specification", "experience"),
    "docs": ("specification", "research"), "reference": ("attributed", "research"),
    "news": ("attributed", "experience"), "commercial": ("specification",),
    "article": ("attributed", "experience", "research"),
}


def intent_pattern(intent: str, source_type: str = "article"):
    """Tiparul care demonstreaza o intentie pentru un anumit tip de sursa."""
    if intent != "evidence":
        return INTENT_PATTERNS[intent]
    kinds = EVIDENCE_KINDS.get(source_type or "article", EVIDENCE_KINDS["article"])
    return re.compile("|".join(f"(?:{EVIDENCE_BY_TYPE[k].pattern})" for k in kinds), re.I)


INTENT_PATTERNS["professional"] = re.compile(
    r"\b(engineer|researcher|professor|phd|dr\.|certified|licensed|installer|electrician|"
    r"consultant|clinician|practitioner|we measured|our (analysis|measurements|tests)|"
    r"methodology|peer.reviewed|in practice|inginer|cercetator|specialist|instalator)\b", re.I)
INTENT_PATTERNS["overview"] = re.compile(
    r"\b(what is|how (it|they) works?|explained|basics|definition|types of|in general|"
    r"consists of|is defined as|refers to|ce este|cum functioneaza)\b",
    re.I)


def detect_intents(text: str, source_type: str = "article", min_hits: int = 2) -> dict[str, int]:
    """Intentiile DEMONSTRATE de text: cate marcaje de continut are fiecare. Query-ul care a
    gasit sursa nu conteaza; tipul sursei decide doar CE fel de dovada se cauta in text
    (rezultate de cercetare, experienta directa, specificatii, fapte atribuite)."""
    t = text or ""
    hits = {intent: len(intent_pattern(intent, source_type).findall(t))
            for intent in list(INTENT_PATTERNS) + ["evidence"]}
    return {k: v for k, v in hits.items() if v >= min_hits}


def _passages(text: str, size: int = 90, step: int = 70, max_words: int = 3000) -> list[str]:
    w = (text or "").split()[:max_words]
    if len(w) <= size:
        return [" ".join(w)] if w else []
    return [" ".join(w[i:i + size]) for i in range(0, len(w) - size // 3, step)]


def concept_clusters(vecs: list[list[float]], thr: float = 0.82) -> int:
    if not vecs:
        return 0
    M = sim_matrix(vecs)
    leaders: list[int] = []
    for i in range(len(vecs)):
        if not any(M[i][j] >= thr for j in leaders):
            leaders.append(i)
    return len(leaders)


def compute(cfg: dict, store, run_id: int, iteration: int, index,
            groups: dict[int, int]) -> dict:
    """O celula (subdirectie x intentie) e acoperita doar daca PASAJE din surse diferite,
    relevante pentru subdirectie, contin marcaje ale intentiei. Pentru fiecare sursa care
    contribuie se pastreaza pasajul-dovada (tabelul coverage_evidence). Afirmatiile LLM cu
    citat verificat, legate de subdirectie, sunt dovezi suplimentare (cu citatul ca pasaj)."""
    from .embed import cosine
    from .screen import calibrate
    intents = list(cfg["plan"]["intents"])
    subs = store.subdirections(run_id)
    min_ind = int(cfg["stop"]["cell_min_independent"])
    min_con = int(cfg["stop"]["cell_min_concepts"])
    sc = dict(cfg["screen"])
    if getattr(getattr(index, "emb", None), "name", "").startswith("lexical"):
        sc.update(cfg["screen"].get("lexical", {}))
    min_rel = float(sc["min_relevance"])
    from .background import relevance_scale
    from .plan import subdirection_query_text
    run = store.run(run_id)
    sub_texts = [subdirection_query_text(run["topic"], s["label"]) for s in subs]
    lo, hi = relevance_scale(cfg, index, [run["objective"]] + sub_texts)
    rows = store.q("SELECT a.source_id, a.relevance, a.information, a.source_type, d.text "
                   "FROM assessments a "
                   "JOIN documents d ON d.source_id=a.source_id "
                   "WHERE a.run_id=? AND a.method='combined'", (run_id,))
    rows = [r for r in rows if not store.is_rejected(run_id, r["source_id"])
            and (r["relevance"] or 0) >= min_rel * 100]
    sub_vecs = index.encode(sub_texts) if subs else []
    sub_ids = [s["id"] for s in subs]
    sub_label = {s["id"]: s["label"] for s in subs}
    cells: dict[tuple[int, str], dict[int, tuple]] = {(s, i): {} for s in sub_ids for i in intents}
    info_of = {r["source_id"]: r["information"] or 0 for r in rows}

    for r in rows:
        ps = _passages(r["text"])
        if not ps or not sub_vecs:
            continue
        pv = index.encode(ps)
        per_sub: dict[int, list[int]] = {}
        for k, v in enumerate(pv):
            sims = [cosine(v, sv) for sv in sub_vecs]
            j = max(range(len(sims)), key=sims.__getitem__)
            if calibrate(sims[j], lo, hi) >= min_rel:
                per_sub.setdefault(sub_ids[j], []).append(k)
        for sid, ks in per_sub.items():
            joined = " ".join(ps[k] for k in ks)
            for intent in detect_intents(joined, r["source_type"]):
                if (sid, intent) not in cells:
                    continue
                pat = intent_pattern(intent, r["source_type"])
                best = max(ks, key=lambda k: len(pat.findall(ps[k])))
                cells[(sid, intent)][r["source_id"]] = (ps[best], pv[best], "text")

    # afirmatii verificate (dupa review LLM): dovada directa pentru celula subdirectiei
    kind_intent = {"evidence": "evidence", "observation": "experiences",
                   "opinion": "recommendations"}
    by_label = {v.lower(): k for k, v in sub_label.items()}
    claims = store.q("SELECT source_id, kind, quote, subdirection FROM claims WHERE run_id=? "
                     "AND quote_verified=1", (run_id,))
    for c in claims:
        sid = by_label.get((c["subdirection"] or "").lower())
        intent = kind_intent.get(c["kind"])
        if sid and intent in intents and not store.is_rejected(run_id, c["source_id"]):
            cell = cells[(sid, intent)]
            if c["source_id"] not in cell or cell[c["source_id"]][2] == "text":
                cell[c["source_id"]] = (c["quote"], index.encode([c["quote"]])[0], "claim")

    store.x("DELETE FROM coverage_evidence WHERE run_id=? AND iteration=?", (run_id, iteration))
    matrix, gaps, covered = [], [], 0
    all_vecs = []
    for (sid, intent), members in cells.items():
        n_ind = len({groups.get(m, m) for m in members})
        vecs = [v for _, v, _ in members.values()]
        all_vecs += vecs
        n_con = concept_clusters(vecs)
        info = sum(info_of.get(m, 0) for m in members) / len(members) if members else 0.0
        if n_ind >= min_ind and n_con >= min_con:
            status = "covered"
            covered += 1
        elif members:
            status = "thin"
            gaps.append((sid, intent))
        else:
            status = "gap"
            gaps.append((sid, intent))
        store.x("INSERT OR REPLACE INTO coverage VALUES(?,?,?,?,?,?,?,?,?)",
                (run_id, iteration, sid, intent, len(members), n_ind, n_con, round(info, 1),
                 status))
        for src, (passage, _, how) in members.items():
            store.x("INSERT INTO coverage_evidence VALUES(?,?,?,?,?,?,?)",
                    (run_id, iteration, sid, intent, src, how, passage[:700]))
        matrix.append({"subdirection_id": sid, "intent": intent, "n": len(members),
                       "independent": n_ind, "concepts": n_con, "info": round(info, 1),
                       "status": status})
    store.commit()
    total = len(cells) or 1
    return {"cells": len(cells), "covered": covered, "ratio": covered / total, "gaps": gaps,
            "matrix": matrix, "concepts_total": concept_clusters(all_vecs[:1500])}
