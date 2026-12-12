"""Evaluarea calitatii pe 100 de puncte, cu criterii adaptate tipului de sursa.

Trei scoruri SEPARATE (0-100): relevanta, credibilitate, valoare informationala.
Totalul pe 100 = suma criteriilor ponderate (ponderi din profil, ajustate per tip).
Popularitatea (numar de motoare, citari, upvote-uri) NU intra in niciun criteriu."""
from __future__ import annotations

import json
import math
import re
from datetime import datetime, timezone

from . import RUBRIC_VERSION
from .config import CRITERIA, weights_for
from .screen import promo_score
from .util import domain_matches, fold, now_iso, parse_date

FIRST_PERSON = re.compile(
    r"\b(i've been using|i have been using|in my experience|i tested|i measured|i tried|"
    r"i switched|we switched|i bought|i use|we use|we deployed|after \d+ (months|years|weeks)|"
    r"my setup|i ran|our team|as a (doctor|nurse|engineer|developer|lawyer|teacher|physician|"
    r"researcher|pharmacist|electrician|mechanic|accountant)|"
    r"am folosit|folosesc|experienta mea|am testat|am incercat|lucrez ca|dupa \d+ (luni|ani))\b",
    re.I)
CREDENTIALS = re.compile(r"\b(phd|ph\.d|md|m\.d\.|professor|prof\.|dr\.|engineer|certified|"
                         r"board.certified|licensed|senior|lead|specialist|medic|inginer|"
                         r"profesor|cercetator)\b", re.I)
EVIDENCE_WORDS = re.compile(
    r"\b(study|studies|research|data|dataset|survey|meta.analysis|randomi[sz]ed|trial|"
    r"sample|participants|according to|measured|benchmark|results show|statistically|"
    r"n\s?=\s?\d|p\s?<\s?0\.\d|confidence interval|source:|studiu|cercetare|date|masurat|"
    r"rezultate)\b", re.I)
METHOD_WORDS = re.compile(r"\b(method|methods|methodology|we propose|we evaluate|experiment|"
                          r"results|discussion|limitations|conclusion|abstract)\b", re.I)
CITATION_MARK = re.compile(r"(\[\d{1,3}\]|\(\w+ et al\.,? \d{4}\)|doi\.org/|\bdoi:)", re.I)
STEPS = re.compile(r"(^|\n)\s*(\d+[.)]|[-*•])\s+\w", re.M)
UNITS = re.compile(r"\d\s?(%|ms|s\b|gb|mb|kg|mg|ml|km|cm|mm|hz|ghz|w\b|kwh|°c|lei|eur|usd|\$|"
                   r"x\b|fps|tokens?)", re.I)
ACADEMIC_LINK = re.compile(r"(doi\.org|arxiv\.org|ncbi\.nlm\.nih\.gov|pubmed|springer|"
                           r"sciencedirect|nature\.com|ieee|acm\.org|\.edu/|\.gov/)", re.I)
PEER_VENUE = re.compile(r"(journal|proceedings|conference|review|transactions|lancet|nature|"
                        r"science|bmj|jama|nejm|plos|ieee|acm)", re.I)


def clip(x: float) -> float:
    return max(0.0, min(1.0, x))


def _density(n: int, words: int, per: int = 1000) -> float:
    return n * per / max(words, 50)


def recency(published: str, half_life_days: float, unknown: float) -> tuple[float, str]:
    d = parse_date(published)
    if not d:
        return unknown, "data_necunoscuta"
    age = max(0.0, (datetime.now(timezone.utc) - d).days)
    return clip(0.5 ** (age / max(1.0, half_life_days))), f"{age / 365:.1f}_ani"


def heuristic_criteria(doc: dict, cfg: dict) -> tuple[dict, dict]:
    """doc: text, words, source_type, method, status, published, links, url, title,
    author, relevance, venue, derived (nr. de surse din care deriva)."""
    t = doc.get("text") or ""
    tf = fold(t)
    words = int(doc.get("words") or len(t.split()))
    stype = doc.get("source_type") or "article"
    snippet_only = doc.get("method") == "snippet"
    links = doc.get("links") or []
    c, why = {}, {}

    # relevanta: din filtrarea conceptuala (embeddings), nu din cuvinte-cheie.
    # Valoarea calibrata (absoluta) satureaza la 1 pentru tot ce e in tema; pentru ordonare
    # se combina cu pozitia similaritatii brute fata de celelalte surse ale cercetarii.
    r_abs = clip(float(doc.get("relevance") or 0.0))
    pct = doc.get("relevance_pct")
    c["relevance"] = clip(0.5 * r_abs + 0.5 * pct) if pct is not None else r_abs
    why["relevance"] = (f"calibrata={r_abs:.2f}" + (f", graduala_in_cercetare={pct:.2f}"
                                                     if pct is not None else ""))

    # profunzime si specificitate
    length = clip(math.log1p(words) / math.log1p(2500))
    nums = len(re.findall(r"\d+(?:[.,]\d+)?", t))
    spec = clip(0.35 * min(1, _density(nums, words) / 25) + 0.35 * min(1, _density(
        len(UNITS.findall(t)), words) / 8) + 0.3 * min(1, len(STEPS.findall(t)) / 6))
    depth = 0.55 * length + 0.45 * spec
    if snippet_only:
        depth = min(depth, 0.35)
    c["depth"] = clip(depth)
    why["depth"] = f"cuvinte={words}, cifre={nums}, specificitate={spec:.2f}" + \
        (" (doar fragment)" if snippet_only else "") + \
        (" (doar rezumat)" if doc.get("method") == "pubmed-efetch" else "")

    # dovezi si argumentare (dependent de tip)
    ev_words = len(EVIDENCE_WORDS.findall(t))
    cites = len(CITATION_MARK.findall(t)) + sum(1 for l in links if ACADEMIC_LINK.search(l))
    ev = 0.45 * min(1, _density(ev_words, words) / 12) + 0.35 * min(1, cites / 6) \
        + 0.2 * min(1, _density(nums, words) / 30)
    if stype == "academic":
        ev = 0.45 + 0.35 * min(1, len(METHOD_WORDS.findall(tf)) / 4) + 0.2 * min(1, cites / 5)
    elif stype in ("forum", "qa", "video"):
        concrete = min(1, _density(len(UNITS.findall(t)), words) / 6)
        ev = 0.5 * ev + 0.5 * concrete
    elif stype == "code":
        ev = 0.4 * ev + 0.6 * clip(len(re.findall(r"\b(test|benchmark|example|usage)\b", tf)) / 6)
    elif stype == "commercial":
        ev *= 0.6
    c["evidence"] = clip(ev)
    why["evidence"] = f"marcaje_dovezi={ev_words}, citari/linkuri_stiintifice={cites}"

    # expertiza sau experienta directa
    fp = len(FIRST_PERSON.findall(t))
    cred = len(CREDENTIALS.findall(t[:4000])) + (1 if CREDENTIALS.search(doc.get("author") or "")
                                                else 0)
    base = {"academic": 0.7, "docs": 0.65, "reference": 0.5, "news": 0.45, "report": 0.5,
            "qa": 0.35, "forum": 0.25, "video": 0.25, "code": 0.45, "article": 0.3,
            "commercial": 0.2, "social": 0.15}.get(stype, 0.3)
    if stype == "academic" and PEER_VENUE.search(doc.get("venue") or ""):
        base += 0.15
    if stype in ("forum", "qa", "video", "social"):
        ex = base + 0.55 * min(1, fp / 3) + 0.15 * min(1, cred)
    else:
        ex = base + 0.25 * min(1, cred / 2) + 0.2 * min(1, fp / 3) \
            + (0.05 if doc.get("author") else 0)
    c["expertise"] = clip(ex)
    why["expertise"] = f"tip={stype}, experienta_directa={fp}, acreditari={cred}"

    # independenta
    p, pwhy = promo_score(t, doc.get("url", ""), links)
    ind = 1.0 - 0.6 * p
    if stype == "commercial":
        ind -= 0.5
    if doc.get("derived"):
        ind -= min(0.5, 0.25 * doc["derived"])
    c["independence"] = clip(ind)
    why["independence"] = f"promo={p:.2f} {','.join(pwhy)}; derivat_din={doc.get('derived', 0)}"

    # actualitate
    rcfg = cfg.get("recency", {})
    c["recency"], why["recency"] = recency(doc.get("published") or "",
                                           float(rcfg.get("half_life_days", 730)),
                                           float(rcfg.get("unknown_date", 0.4)))
    # unicitatea se calculeaza la selectie (fata de sursele deja retinute)
    c["unique"] = float(doc.get("unique", 0.5))
    why["unique"] = "estimare_preliminara" if "unique" not in doc else "fata_de_selectie"
    return c, why


def axes_and_total(criteria: dict, stype: str, cfg: dict) -> dict:
    w = weights_for(cfg, stype)
    out = {"total": sum(w[k] * criteria[k] for k in CRITERIA)}
    for axis, crits in cfg["axes"].items():
        ws = sum(w[k] for k in crits) or 1.0
        out[axis] = 100.0 * sum(w[k] * criteria[k] for k in crits) / ws
    out["weights"] = w
    return out


FORMULAS = ("additive", "multiplicative", "gate", "gate_multiplicative")


def final_score(total: float, relevance: float, sc: dict) -> tuple[float, str]:
    """Scorul folosit la ordonare si selectie. Cele trei axe raman separate; aici se decide
    doar cum conditioneaza relevanta (0-100) restul:
      additive             total (grila de 100 de puncte, ca inainte)
      multiplicative       total * (relevanta/100)^k
      gate                 total daca relevanta >= prag, altfel 0 (eliminata)
      gate_multiplicative  ambele
    """
    f = str(sc.get("formula", "gate_multiplicative"))
    k = float(sc.get("relevance_exponent", 1.0))
    tau = float(sc.get("relevance_gate", 50))
    r = max(0.0, min(100.0, relevance or 0.0))
    if f not in FORMULAS:
        raise ValueError(f"formula necunoscuta: {f}")
    if f in ("gate", "gate_multiplicative") and r < tau:
        return 0.0, f"eliminata: relevanta {r:.0f} < {tau:.0f}"
    if f in ("multiplicative", "gate_multiplicative"):
        return total * (r / 100.0) ** k, f"{f} (k={k:g})"
    return total, f


def blend(heur: dict, llm: dict | None, b: float) -> dict:
    if not llm:
        return dict(heur)
    return {k: (1 - b) * heur[k] + b * llm[k] if k in llm and llm[k] is not None else heur[k]
            for k in heur}


class Scorer:
    def __init__(self, cfg: dict, store, run_id: int, groups: dict[int, int] | None = None):
        self.cfg, self.store, self.run_id = cfg, store, run_id
        self.groups = groups or {}

    def doc_rows(self) -> list[dict]:
        rows = self.store.q(
            "SELECT s.id, s.url, s.domain, s.title AS stitle, s.source_type, rs.subdirection_id, "
            "d.text, d.words, d.method, d.status, d.published, d.links, d.author, d.meta, "
            "rs.relevance_raw, "
            "(SELECT value FROM screening sc WHERE sc.run_id=rs.run_id AND sc.source_id=s.id AND "
            " sc.stage='content') AS rel, "
            "(SELECT payload FROM raw_results rr WHERE rr.source_id=s.id AND rr.payload LIKE "
            " '%venue%' LIMIT 1) AS payload "
            "FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
            "JOIN documents d ON d.source_id=s.id WHERE rs.run_id=?", (self.run_id,))
        derived = {}
        for r in self.store.q("SELECT a, COUNT(*) n FROM relations WHERE run_id=? AND "
                              "kind='derived_from' GROUP BY a", (self.run_id,)):
            derived[r["a"]] = r["n"]
        raws = sorted(r["relevance_raw"] for r in rows if r["relevance_raw"] is not None)
        lo_row = self.store.one("SELECT value FROM meta WHERE key=?", (f"rel_lo_{self.run_id}",))
        lo = float(lo_row["value"]) if lo_row else None
        top = raws[int(0.95 * (len(raws) - 1))] if raws else None

        def pct(v):
            """Relevanta graduala: intre nivelul de fond si cele mai relevante surse ale
            cercetarii (percentila 95). Nu e un clasament fortat: daca toate sursele sunt
            la fel de relevante, toate primesc ~1."""
            if v is None or lo is None or top is None or top <= lo:
                return None
            return max(0.0, min(1.0, (v - lo) / (top - lo)))
        out = []
        for r in rows:
            if self.store.is_rejected(self.run_id, r["id"]):
                continue
            if r["rel"] is None:          # inca nefiltrat pe continut
                continue
            venue = ""
            try:
                venue = (json.loads(r["payload"] or "{}") or {}).get("venue") or ""
            except ValueError:
                pass
            out.append({"id": r["id"], "url": r["url"], "domain": r["domain"],
                        "title": r["stitle"], "source_type": r["source_type"] or "article",
                        "text": r["text"], "words": r["words"], "method": r["method"],
                        "status": r["status"], "published": r["published"],
                        "links": json.loads(r["links"] or "[]"), "author": r["author"],
                        "relevance": r["rel"], "venue": venue,
                        "relevance_pct": pct(r["relevance_raw"]),
                        "derived": derived.get(r["id"], 0),
                        "subdirection_id": r["subdirection_id"]})
        return out

    def llm_criteria(self, sid: int) -> dict | None:
        row = self.store.one("SELECT criteria FROM assessments WHERE run_id=? AND source_id=? "
                             "AND method='llm'", (self.run_id, sid))
        return json.loads(row["criteria"]) if row else None

    def run(self) -> int:
        n = 0
        b = float(self.cfg.get("llm", {}).get("blend", 0.6))
        for doc in self.doc_rows():
            heur, why = heuristic_criteria(doc, self.cfg)
            crit = blend(heur, self.llm_criteria(doc["id"]), b)
            ax = axes_and_total(crit, doc["source_type"], self.cfg)
            additive = ax["total"]
            final, how = final_score(additive, ax.get("relevance") or 0.0,
                                     self.cfg.get("score", {}))
            why["final"] = how
            self.store.x(
                "INSERT OR REPLACE INTO assessments(run_id, source_id, method, rubric, source_type, "
                "relevance, credibility, information, total, criteria, reasons, subdirection_id, "
                "created) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (self.run_id, doc["id"], "combined", RUBRIC_VERSION, doc["source_type"],
                 ax.get("relevance"), ax.get("credibility"), ax.get("information"), final,
                 json.dumps({"criteria": crit, "heuristic": heur, "weights": ax["weights"],
                             "additive_total": additive}), json.dumps(why, ensure_ascii=False),
                 doc["subdirection_id"], now_iso()))
            n += 1
        self.store.commit()
        return n
