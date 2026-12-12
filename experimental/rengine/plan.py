"""Planificarea cercetarii: subdirectii, matricea de query-uri (subdirectie x intentie x
sursa), query-uri pentru lacune si pentru dovezi contradictorii."""
from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from .embed import sim_matrix
from .util import STOPWORDS, fold, keywords, tokens

TEMPLATES = {
    "en": {
        "overview": ["{s}", "{s} explained", "{s} overview guide", "how does {s} work"],
        "recommendations": ["best {s} recommendations", "{s} what do you recommend",
                            "{s} tips advice", "{s} which one should I choose"],
        "experiences": ["{s} my experience", "{s} site:reddit.com", "{s} forum experience",
                        "{s} long term review", "{s} lessons learned"],
        "professional": ["{s} expert opinion", "{s} site:stackexchange.com",
                         "{s} professional analysis", "{s} practitioner guide",
                         "{s} best practices"],
        "criticism": ["{s} problems", "{s} criticism", "{s} downsides limitations",
                      "{s} doesn't work", "{s} risks"],
        "comparisons": ["{s} vs", "{s} alternatives", "{s} comparison", "{s} compared"],
        "evidence": ["{s} study", "{s} data statistics", "{s} filetype:pdf",
                     "{s} benchmark results", "{s} research evidence"],
    },
    "ro": {
        "overview": ["{s}", "{s} explicat", "{s} ghid", "cum functioneaza {s}"],
        "recommendations": ["{s} recomandari", "{s} ce recomandati", "{s} sfaturi",
                            "{s} pe care sa il aleg"],
        "experiences": ["{s} experienta", "{s} site:reddit.com", "{s} forum pareri",
                        "{s} dupa un an", "{s} ce am invatat"],
        "professional": ["{s} opinie specialist", "{s} analiza", "{s} expert",
                         "{s} bune practici"],
        "criticism": ["{s} probleme", "{s} critici", "{s} dezavantaje", "{s} nu merge",
                      "{s} riscuri"],
        "comparisons": ["{s} vs", "{s} alternative", "{s} comparatie"],
        "evidence": ["{s} studiu", "{s} statistici date", "{s} filetype:pdf", "{s} cercetare"],
    },
}
CONTRADICTION = {
    "en": ["{s} myth", "{s} debunked", "{s} evidence against", "{s} overrated",
           "why {s} is wrong", "{s} contrary findings"],
    "ro": ["{s} mit", "{s} contraargumente", "{s} supraevaluat", "{s} de ce nu",
           "{s} dovezi contrare"],
}
ACADEMIC_HINT = {"criticism": "limitations", "comparisons": "comparison",
                 "evidence": "", "overview": "review", "professional": ""}
OPERATORS = re.compile(r"\b(site|filetype):\S+\s*")


def strip_ops(q: str) -> str:
    return " ".join(OPERATORS.sub("", q).split())


# ---------------------------------------------------------------------------------------------
# Subdirectii
# ---------------------------------------------------------------------------------------------

DOCS_OF: dict[str, set[int]] = defaultdict(set)
# cuvinte prea generice ca sa fie subteme (in plus fata de STOPWORDS)
GENERIC = set("""
have has had been being using used use uses also new one two three first many much some any
all each other such only well even still may might must get got make made like just really
time year years day days way ways thing things people work works based paper study studies
review analysis results result approach method methods system systems data use case cases
different important however within between through during after before while where there here
part high low large small number total value level levels process paper proposed present
development power energy information research article chapter section figure table
general good great better best need needs help find found show shows shown provide provides
including include includes several various possible available current recent future
sunt este fost fiind avea are foarte multe mult toate acest aceasta aceste poate trebuie
""".split())


def candidate_phrases(topic: str, docs: list[tuple[str, str]], max_n: int = 3) -> list[tuple[str, float]]:
    """docs: (domeniu, text). Fraze de 1-3 cuvinte frecvente pe domenii diferite,
    care nu sunt doar cuvintele temei. DOCS_OF retine in ce documente apare fiecare."""
    DOCS_OF.clear()
    topic_kw = set(keywords(topic))
    df: dict[str, set[str]] = defaultdict(set)
    tf: Counter = Counter()
    for di, (dom, text) in enumerate(docs):
        # frazele nu trec peste punctuatie ("cost; another" nu e o subtema)
        segments = [[t for t in tokens(seg) if not t.isdigit()]
                    for seg in re.split(r"[.;:,!?()\[\]|\n\"]+", text or "")]
        seen = set()
        grams = (toks[i:i + n] for n in range(1, max_n + 1) for toks in segments
                 for i in range(len(toks) - n + 1))
        for gram in grams:
            if any(g in STOPWORDS or len(g) < 3 for g in gram) or set(gram) <= topic_kw:
                continue
            if gram[0] in GENERIC or gram[-1] in GENERIC or (len(gram) == 1 and len(gram[0]) < 5):
                continue
            ph = " ".join(gram)
            if ph not in seen:
                df[ph].add(dom)
                DOCS_OF[ph].add(di)
                seen.add(ph)
            tf[ph] += 1
    n_docs = max(1, len(docs))
    scored = []
    for ph, doms in df.items():
        d = len(doms)
        if d < 2:
            continue
        words = ph.split()
        # frazele mai lungi si raspandite pe mai multe domenii sunt subteme mai bune
        # frazele de 2-3 cuvinte descriu subteme; cuvintele izolate doar ca ultima varianta
        score = d * (1 + 0.35 * (len(words) - 1)) * math.log(1 + n_docs / d) \
            * (0.5 if set(words) & topic_kw else 1.0) * (0.3 if len(words) == 1 else 1.0)
        scored.append((ph, score))
    scored.sort(key=lambda x: -x[1])
    return scored[:300]


GENERIC_PHRASES = {"real world", "long term", "short term", "case study", "state art",
                   "high quality", "wide range", "large scale", "recent years", "point view",
                   "united states", "more information", "read more", "click here"}


def decompose_auto(topic: str, docs: list[tuple[str, str]], embedder, k: int = 6,
                   objective: str = "") -> list[str]:
    cands = [(p, s) for p, s in candidate_phrases(topic, docs) if p not in GENERIC_PHRASES]
    if not cands:
        return []
    # subtemele trebuie sa fie si aproape de obiectiv, nu doar frecvente in rezultate
    top = cands[:150]
    pv = embedder.encode([p for p, _ in top])
    ov = embedder.encode([objective or topic])[0]
    rel = [sum(a * b for a, b in zip(v, ov)) for v in pv]
    lo = sorted(rel)[len(rel) // 4] if rel else 0
    ranked = sorted(zip(top, rel), key=lambda x: -(x[0][1] * max(0.05, x[1] - lo)))
    phrases = [p for (p, _), r in ranked[:120]]
    vecs = embedder.encode(phrases)
    sims = sim_matrix(vecs)
    docsets = {p: set(DOCS_OF.get(p, ())) for p in phrases}

    def same_subtopic(a: str, b: str) -> bool:
        wa, wb = set(a.split()), set(b.split())
        if len(wa & wb) / len(wa | wb) >= 0.34:          # fraze care se suprapun
            return True
        da, db = docsets[a], docsets[b]                  # apar in aceleasi documente
        return bool(da and db) and len(da & db) / len(da | db) >= 0.6

    chosen: list[int] = []
    for i, ph in enumerate(phrases):
        if any(sims[i][j] > 0.72 or same_subtopic(ph, phrases[j]) for j in chosen):
            continue
        chosen.append(i)
        if len(chosen) >= k:
            break
    return [phrases[i] for i in chosen]


def subdirection_query_text(topic: str, label: str) -> str:
    if fold(label) == fold(topic):
        return topic
    lk = set(keywords(label))
    if set(keywords(topic)) & lk:
        return label
    return f"{topic} {label}"


def load_plan_file(path: str) -> dict:
    """Plan importat (ex. de la ChatGPT/Claude): {"subdirections": [{"label", "description",
    "queries": [...]}]}"""
    text = Path(path).read_text(encoding="utf-8-sig")
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    data = json.loads(m.group(1) if m else text)
    subs = data.get("subdirections") if isinstance(data, dict) else data
    if not isinstance(subs, list) or not subs:
        raise SystemExit("Planul trebuie sa contina o lista 'subdirections'.")
    out = []
    for s in subs:
        if isinstance(s, str):
            s = {"label": s}
        if not s.get("label"):
            raise SystemExit("Fiecare subdirectie are nevoie de 'label'.")
        out.append({"label": str(s["label"]).strip(), "description": s.get("description", ""),
                    "queries": [str(q) for q in s.get("queries", [])]})
    return {"subdirections": out}


def plan_prompt(topic: str, objective: str, n: int = 8) -> str:
    return f"""Esti un cercetator. Descompune tema de mai jos in {n} subdirectii de cercetare
distincte (fara suprapuneri), care impreuna acopera complet obiectivul.
Tema: {topic}
Obiectiv: {objective or topic}

Raspunde DOAR cu JSON, in acest format:
```json
{{"subdirections": [
  {{"label": "nume scurt (2-5 cuvinte)", "description": "ce acopera, o propozitie",
    "queries": ["5-8 query-uri de cautare web diverse: recomandari, experiente directe,
                 opinii profesionale, critici, comparatii, date/studii"]}}
]}}
```"""


# ---------------------------------------------------------------------------------------------
# Matricea de query-uri
# ---------------------------------------------------------------------------------------------

GROUPS = ("reddit", "web", "academic", "video", "code")


def query_group(provider: str, text: str, sources: dict | None = None) -> str:
    """Grupul de surse al unui query, pentru --mix: reddit / web / academic / video / code."""
    if provider == "agentreach:reddit" or "site:reddit.com" in (text or ""):
        return "reddit"
    if provider in ("agentreach:youtube", "searxng:videos"):
        return "video"
    if provider == "agentreach:github":
        return "code"
    src = (sources or {}).get(provider)
    if src is not None and getattr(src, "kind", "") == "academic":
        return "academic"
    if provider in ("openalex", "arxiv", "semanticscholar", "crossref"):
        return "academic"
    return "web"


def parse_mix(spec: str | dict | None) -> dict[str, float]:
    """'reddit=2,web=1,academic=1' -> ponderi; grupurile nemetionate primesc 1, 0 = oprit."""
    out = {g: 1.0 for g in GROUPS}
    if not spec:
        return out
    items = spec.items() if isinstance(spec, dict) else (
        x.split("=", 1) for x in str(spec).split(",") if x.strip())
    for k, v in items:
        k = str(k).strip().lower()
        if k not in out:
            raise SystemExit(f"--mix: grup necunoscut '{k}' (grupuri: {', '.join(GROUPS)})")
        out[k] = max(0.0, float(v))
    if not any(out.values()):
        raise SystemExit("--mix: cel putin un grup trebuie sa aiba pondere > 0")
    return out


class Planner:
    def __init__(self, cfg: dict, store, run_id: int, topic: str, sources: dict, embedder):
        self.cfg, self.store, self.run_id, self.topic = cfg, store, run_id, topic
        self.sources = sources
        self.emb = embedder
        self.lang = cfg["plan"].get("lang", "en")
        self.intents = list(cfg["plan"]["intents"])
        self.templates = TEMPLATES.get(self.lang, TEMPLATES["en"])
        self._qvecs: dict[str, list[tuple[str, list[float]]]] = defaultdict(list)
        for r in store.q("SELECT provider, text FROM queries WHERE run_id=?", (run_id,)):
            self._qvecs[r["provider"]].append((r["text"], None))

    # ----- rutare: ce surse primesc ce intentie -----
    def providers_for(self, intent: str) -> list[str]:
        s = self.cfg["sources"]
        out = []
        for name, src in self.sources.items():
            if name == "searxng:videos":
                if intent in s.get("video_intents", ["overview", "experiences"]):
                    out.append(name)
            elif name == "searxng" or src.kind == "api":
                out.append(name)
            elif src.kind == "academic":
                if intent in s.get("academic_intents", []):
                    out.append(name)
            elif name.startswith("agentreach:"):
                ch = name.split(":", 1)[1]
                if intent in (s.get("agentreach_intents", {}) or {}).get(ch, []):
                    out.append(name)
        return out

    def _provider_query(self, provider: str, q: str, intent: str) -> str:
        src = self.sources.get(provider)
        if src is not None and (src.kind in ("academic", "social") or
                                provider.startswith("agentreach:") or
                                provider == "searxng:videos"):
            base = strip_ops(q)
            if src.kind == "academic":
                hint = ACADEMIC_HINT.get(intent, "")
                base = strip_ops(q.split(" site:")[0])
                if hint and hint not in base:
                    base = f"{base} {hint}"
            return base
        return q

    def _too_similar(self, provider: str, q: str) -> bool:
        thr = float(self.cfg["plan"].get("query_dedup_similarity", 0.92))
        lst = self._qvecs[provider]
        if not lst:
            return False
        v = self.emb.encode([q])[0]
        for i, (txt, vec) in enumerate(lst):
            if vec is None:
                vec = self.emb.encode([txt])[0]
                lst[i] = (txt, vec)
            if txt == q:
                return True
            if sum(a * b for a, b in zip(v, vec)) > thr:
                return True
        return False

    def add(self, q: str, intent: str, sub_id: int | None, purpose: str, iteration: int,
            priority: int, providers: list[str] | None = None) -> int:
        n = 0
        for prov in providers or self.providers_for(intent):
            pq = self._provider_query(prov, q, intent)
            if not pq or self._too_similar(prov, pq):
                continue
            if self.store.add_query(self.run_id, prov, pq, subdirection_id=sub_id, intent=intent,
                                    purpose=purpose, priority=priority, iteration=iteration):
                self._qvecs[prov].append((pq, None))
                n += 1
        return n

    def used_templates(self, sub_id: int, intent: str) -> set[str]:
        rows = self.store.q("SELECT text FROM queries WHERE run_id=? AND subdirection_id=? AND "
                            "intent=? AND provider='searxng'", (self.run_id, sub_id, intent))
        return {fold(r["text"]) for r in rows}

    def initial_wave(self, iteration: int = 1, exclude_groups: tuple = ()) -> int:
        n = 0
        per = int(self.cfg["plan"].get("templates_per_cell", 2))
        for sub in self.store.subdirections(self.run_id):
            s = subdirection_query_text(self.topic, sub["label"])
            for intent in self.intents:
                for t in self.templates.get(intent, [])[:per]:
                    provs = [p for p in self.providers_for(intent)
                             if query_group(p, "", self.sources) not in exclude_groups]
                    if provs:
                        n += self.add(t.format(s=s), intent, sub["id"], "plan", iteration, 3,
                                      providers=provs)
        return n

    def reddit_wave(self, iteration: int = 1) -> int:
        """Faza Reddit (--reddit-first): fiecare celula subdirectie x intentie, cautata intai
        pe Reddit: cautarea publica Agent Reach si site:reddit.com prin SearXNG."""
        n = 0
        per = int(self.cfg["plan"].get("templates_per_cell", 2))
        for sub in self.store.subdirections(self.run_id):
            s = subdirection_query_text(self.topic, sub["label"])
            for intent in self.intents:
                for t in self.templates.get(intent, [])[:per]:
                    q = t.format(s=s)
                    if "agentreach:reddit" in self.sources:
                        n += self.add(q, intent, sub["id"], "reddit_phase", iteration, 0,
                                      providers=["agentreach:reddit"])
                    if "searxng" in self.sources:
                        n += self.add(f"{strip_ops(q)} site:reddit.com", intent, sub["id"],
                                      "reddit_phase", iteration, 0, providers=["searxng"])
        return n

    def guided_queries(self, terms: dict[int, list[str]], iteration: int,
                       max_queries: int) -> int:
        """Cautari ghidate de faza Reddit: temele ridicate de comunitate se VERIFICA in
        celelalte surse (dovezi, critici), nu se preiau ca atare. Plafonate, ca planul
        independent (initial_wave) sa ramana majoritar."""
        n = 0
        subs = {x["id"]: x for x in self.store.subdirections(self.run_id)}
        verify = {"evidence": "evidence", "criticism": "criticism"}
        for sub_id, ts in terms.items():
            sub = subs.get(sub_id)
            if not sub:
                continue
            s = subdirection_query_text(self.topic, sub["label"])
            for term in ts[:2]:
                for intent in verify:
                    if n >= max_queries:
                        return n
                    tpl = self.templates.get(intent, ["{s}"])[0]
                    provs = [p for p in self.providers_for(intent)
                             if query_group(p, "", self.sources) != "reddit"]
                    n += self.add(tpl.format(s=f"{s} {term}"), intent, sub_id, "reddit_guided",
                                  iteration, 3, providers=provs)
        return n

    def gap_queries(self, gaps: list[tuple[int, str]], iteration: int,
                    refine_terms: dict[int, list[str]] | None = None) -> int:
        """Pentru fiecare celula descoperita: urmatorul sablon nefolosit, apoi rafinari."""
        n = 0
        subs = {s["id"]: s for s in self.store.subdirections(self.run_id)}
        for sub_id, intent in gaps:
            sub = subs.get(sub_id)
            if not sub:
                continue
            s = subdirection_query_text(self.topic, sub["label"])
            used = self.used_templates(sub_id, intent)
            added = 0
            for t in self.templates.get(intent, []):
                q = t.format(s=s)
                if fold(q) in used:
                    continue
                added += self.add(q, intent, sub_id, "gap", iteration, 1)
                if added >= 2:
                    break
            if not added:
                for term in (refine_terms or {}).get(sub_id, [])[:2]:
                    base = self.templates.get(intent, ["{s}"])[0].format(s=f"{s} {term}")
                    added += self.add(base, intent, sub_id, "gap", iteration, 1)
            n += added
        return n

    def contradiction_queries(self, iteration: int, claims: list[tuple[int | None, str]] = ()) -> int:
        n = 0
        tpls = CONTRADICTION.get(self.lang, CONTRADICTION["en"])
        for sub in self.store.subdirections(self.run_id):
            s = subdirection_query_text(self.topic, sub["label"])
            used = self.used_templates(sub["id"], "criticism")
            for t in tpls:
                q = t.format(s=s)
                if fold(q) not in used:
                    n += self.add(q, "criticism", sub["id"], "contradiction", iteration, 2)
                    break
        for sub_id, claim in list(claims)[:15]:
            short = " ".join(claim.split()[:12])
            n += self.add(f"{short} evidence against" if self.lang == "en"
                          else f"{short} contraargumente", "criticism", sub_id, "contradiction",
                          iteration, 2, providers=[p for p in self.providers_for("criticism")
                                                   if p == "searxng"])
        return n
