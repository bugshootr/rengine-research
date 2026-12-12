"""Filtrare inteligenta: relevanta conceptuala (embeddings), deduplicare exacta / aproape
identica / semantica, continut superficial sau promotional, dependente intre surse si
originea informatiilor duplicate. Fiecare respingere se salveaza cu motiv (pentru audit)."""
from __future__ import annotations

import hashlib
import heapq
import json
import re
from collections import defaultdict

from .anchors import Anchors
from .embed import cosine, sim_matrix
from .util import domain_matches, fold, normalize_url, parse_date, tokens

NONCONTENT_URL = re.compile(r"(/search\?|/tag/|/tags/|/login|/signin|/signup|/register|/cart"
                            r"|/checkout|/account|/privacy|/terms|/cookie)", re.I)
AFFILIATE = re.compile(r"([?&](tag|affid|aff_id|affiliate|ref_id|clickid)=|amzn\.to/|/go/|"
                       r"clickbank|shareasale|awin1\.com|/aff/|partner=)", re.I)
CTA = re.compile(r"\b(buy now|order now|shop now|add to cart|sign up today|free trial|use code|"
                 r"promo code|coupon|discount code|limited time|get started today|"
                 r"cumpara acum|comanda acum|cod de reducere|oferta limitata|reducere)\b", re.I)
SPONSORED = re.compile(r"\b(sponsored|advertorial|paid partnership|partner content|"
                       r"this post contains affiliate|articol sponsorizat|publicitate|"
                       r"continut sponsorizat)\b", re.I)
PRICE = re.compile(r"([$€£]\s?\d|\d\s?(usd|eur|lei|ron)\b)", re.I)
HYPE = re.compile(r"\b(revolutionary|game.?changer|guaranteed|best ever|miracle|amazing deal|"
                  r"incredibil|garantat|revolutionar)\b", re.I)


# ---------------------------------------------------------------------------------------------
def promo_score(text: str, url: str = "", links: list[str] | None = None) -> tuple[float, list]:
    t = fold(text or "")
    words = max(1, len(t.split()))
    per_k = 1000.0 / words
    reasons, s = [], 0.0
    aff = sum(1 for l in (links or []) if AFFILIATE.search(l)) + (1 if AFFILIATE.search(url) else 0)
    if aff:
        s += min(1.0, aff / 4) * 0.35
        reasons.append(f"linkuri_afiliere:{aff}")
    cta = len(CTA.findall(t))
    if cta:
        s += min(1.0, cta * per_k / 4) * 0.3
        reasons.append(f"cta:{cta}")
    if SPONSORED.search(t):
        s += 0.3
        reasons.append("sponsorizat")
    price = len(PRICE.findall(t))
    if price * per_k > 6:
        s += 0.15
        reasons.append(f"preturi:{price}")
    if len(HYPE.findall(t)) * per_k > 2:
        s += 0.1
        reasons.append("limbaj_hiperbolic")
    return min(1.0, s), reasons


# ---------------------------------------------------------------------------------------------
def shingles(text: str, n: int = 5) -> set[int]:
    toks = tokens(text)
    if len(toks) < n:
        return {int.from_bytes(hashlib.blake2b(" ".join(toks).encode(), digest_size=8).digest(),
                               "little")} if toks else set()
    return {int.from_bytes(hashlib.blake2b(" ".join(toks[i:i + n]).encode(),
                                           digest_size=8).digest(), "little")
            for i in range(len(toks) - n + 1)}


class Sketch:
    __slots__ = ("mins", "size")

    def __init__(self, sh: set[int], k: int = 128):
        self.mins = sorted(heapq.nsmallest(k, sh))
        self.size = len(sh)


def jaccard(a: Sketch, b: Sketch, k: int = 128) -> float:
    if not a.mins or not b.mins:
        return 0.0
    sa, sb = set(a.mins), set(b.mins)
    union = heapq.nsmallest(k, sa | sb)
    both = sum(1 for x in union if x in sa and x in sb)
    return both / len(union)


def containment(a: Sketch, b: Sketch, j: float) -> float:
    """Ce fractiune din A se regaseste in B (estimat din Jaccard si marimi)."""
    if a.size == 0:
        return 0.0
    inter = j * (a.size + b.size) / (1 + j)
    return min(1.0, inter / a.size)


def calibrate(cos: float, low: float, high: float) -> float:
    return max(0.0, min(1.0, (cos - low) / max(1e-6, high - low)))


# ---------------------------------------------------------------------------------------------
class UnionFind:
    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[max(ra, rb)] = min(ra, rb)


class Screener:
    def __init__(self, cfg: dict, store, run_id: int, index, objective: str,
                 subdirections: list[tuple[int, str]], topic: str = ""):
        self.cfg, self.store, self.run_id, self.index = cfg, store, run_id, index
        self.junk_only = str(cfg["screen"].get("filter_mode", "legacy")) == "junk_only"
        self.anchors = Anchors(topic or objective, objective if topic else "",
                               [t for _, t in subdirections])
        self.sc = dict(cfg["screen"])
        # calibrare separata pentru fallback-ul lexical (cosinusurile lui sunt pe alta scara)
        if getattr(index.emb, "name", "").startswith("lexical"):
            self.sc.update(cfg["screen"].get("lexical", {}))
        self.obj_vec = index.encode([objective])[0]
        self.subs = subdirections
        self.sub_vecs = index.encode([t for _, t in subdirections]) if subdirections else []
        from .background import relevance_scale
        qt = [objective] + [t for _, t in subdirections]
        self.rel_lo, self.rel_hi = relevance_scale(cfg, index, qt)
        # titlu + fragment: texte scurte, nivel de fond diferit
        self.rel_lo_s, self.rel_hi_s = relevance_scale(cfg, index, qt, short=True)
        # nivelul de fond al cercetarii, folosit si la scorul gradual de relevanta
        store.x("INSERT OR REPLACE INTO meta VALUES(?, ?)", (f"rel_lo_{run_id}", str(self.rel_lo)))

    # ---- relevanta conceptuala ----------------------------------------------------------
    def relevance_of(self, vec, short: bool = False) -> tuple[float, int | None, float]:
        """(relevanta calibrata 0-1, subdirectia cea mai apropiata, cosinusul brut)."""
        c_obj = cosine(vec, self.obj_vec)
        best_sub, best_c = None, -1.0
        for (sid, _), sv in zip(self.subs, self.sub_vecs):
            c = cosine(vec, sv)
            if c > best_c:
                best_sub, best_c = sid, c
        raw = max(c_obj, 0.9 * best_c) if self.subs else c_obj
        lo, hi = (self.rel_lo_s, self.rel_hi_s) if short else (self.rel_lo, self.rel_hi)
        return calibrate(raw, lo, hi), \
            best_sub, raw

    def text_relevance(self, title: str, text: str) -> tuple[float, int | None, float]:
        """Relevanta pe text lung: cel mai relevant pasaj (~150 de cuvinte) sau titlul +
        inceputul. Un articol lung cu meniuri/comentarii nu e diluat de restul paginii."""
        words = (text or "").split()
        passages = [" ".join(words[i:i + 150]) for i in range(0, min(len(words), 3000), 120)]
        lead = f"{title or ''}. {' '.join(words[:120])}"
        vecs = self.index.encode([lead] + passages[:25])
        scored = [self.relevance_of(v) for v in vecs]
        return max(scored, key=lambda x: x[2])

    FORUMS = ("reddit.com", "news.ycombinator.com", "stackexchange.com", "stackoverflow.com",
              "/forum", "/forums/", "/community/", "/discussions/")

    def is_junk(self, text: str, rel: float, stage: str) -> bool:
        """Gunoi evident: niciun semnal nu leaga sursa de cercetare (vezi profil)."""
        sc = self.sc
        if self.anchors.anchored(text, float(sc.get("junk_anchor_frac", 0.34)),
                                 int(sc.get("junk_obj_hits", 1))):
            return False
        lim = sc.get("junk_pre_max_rel", 0.2) if stage == "pre" else \
            sc.get("junk_content_max_rel", 0.32)
        return rel < float(lim)

    def _decided(self, stage: str) -> set[int]:
        return {r["source_id"] for r in self.store.q(
            "SELECT source_id FROM screening WHERE run_id=? AND stage=?", (self.run_id, stage))}

    # ---- pre-filtrare pe titlu + fragment -------------------------------------------------
    def prescreen(self) -> dict:
        done = self._decided("pre")
        rows = self.store.q(
            "SELECT s.id, s.url, s.domain, s.title, rs.origin, "
            "(SELECT group_concat(snippet, ' ') FROM (SELECT snippet FROM raw_results r "
            " WHERE r.source_id=s.id ORDER BY length(snippet) DESC LIMIT 2)) AS snip "
            "FROM run_sources rs JOIN sources s ON s.id=rs.source_id WHERE rs.run_id=?",
            (self.run_id,))
        rows = [r for r in rows if r["id"] not in done]
        stats = defaultdict(int)
        block = set(self.sc.get("block_domains", []))
        texts = [(r["id"], "pre", f"{r['title'] or ''}. {r['snip'] or ''}") for r in rows]
        vecs = self.index.get(texts) if texts else {}
        for r in rows:
            sid = r["id"]
            if r["origin"] == "import":
                self.store.screen(self.run_id, sid, "pre", "keep", "import", None)
                stats["keep"] += 1
                continue
            if domain_matches(r["domain"], block):
                self.store.screen(self.run_id, sid, "pre", "reject", "domeniu_blocat", None)
                stats["domeniu_blocat"] += 1
                continue
            if NONCONTENT_URL.search(r["url"]):
                self.store.screen(self.run_id, sid, "pre", "reject", "pagina_fara_continut", None)
                stats["pagina_fara_continut"] += 1
                continue
            rel, _, raw = self.relevance_of(vecs[sid], short=True)
            short = f"{r['title'] or ''}. {r['snip'] or ''}"
            weak = rel < float(self.sc["prescreen_min_relevance"])
            if self.junk_only:
                # fragment gol sau forum: fragmentul nu spune destul ca sa respingem
                protected = (not (r["snip"] or "").strip() or r["origin"] == "snowball"
                             or any(f in (r["url"] or "") for f in self.FORUMS))
                if not protected and self.is_junk(short, rel, "pre"):
                    self.store.screen(self.run_id, sid, "pre", "reject", "gunoi_fragment", rel)
                    stats["gunoi_fragment"] += 1
                    continue
            elif weak and r["origin"] != "snowball":
                self.store.screen(self.run_id, sid, "pre", "reject", "irelevant_fragment", rel)
                stats["irelevant_fragment"] += 1
                continue
            p, why = promo_score(f"{r['title']} {r['snip'] or ''}", r["url"])
            promo_lim = float(self.sc.get("junk_promo_reject", 0.85)) if self.junk_only else 0.6
            if p >= promo_lim:
                self.store.screen(self.run_id, sid, "pre", "reject", "promotional_fragment", p)
                stats["promotional_fragment"] += 1
                continue
            amb = self.junk_only and (weak or p >= 0.6)
            self.store.screen(self.run_id, sid, "pre", "keep", "ambigu" if amb else "", rel)
            stats["ambigu" if amb else "keep"] += 1
        self.store.commit()
        return dict(stats)

    # ---- filtrare pe continut ------------------------------------------------------------
    def postscreen(self) -> dict:
        """Relevanta pe text, superficial, promotional. Reevalueaza la fiecare rulare
        relevanta fata de obiectivul ACESTEI cercetari (si pentru sursele reutilizate)."""
        done = self._decided("content")
        rows = self.store.q(
            "SELECT s.id, s.url, s.title, s.source_type, d.text, d.status, d.words, d.links, "
            "d.method "
            "FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
            "JOIN documents d ON d.source_id=s.id WHERE rs.run_id=?", (self.run_id,))
        rows = [r for r in rows if r["id"] not in done and not self.store.is_rejected(
            self.run_id, r["id"])]
        stats = defaultdict(int)
        min_rel = float(self.sc["min_relevance"])
        min_words = int(self.sc["min_words_full"])
        for r in rows:
            sid = r["id"]
            rel, sub, raw = self.text_relevance(r["title"], r["text"])
            self.store.x("UPDATE run_sources SET subdirection_id=COALESCE(?, subdirection_id), "
                         "relevance_raw=? WHERE run_id=? AND source_id=?",
                         (sub, raw, self.run_id, sid))
            text = r["text"] or ""
            amb = []              # motive de incertitudine (junk_only): decide screeningul LLM
            if rel < min_rel:
                if not self.junk_only or self.is_junk(
                        f"{r['title'] or ''} {text[:20000]}", rel, "content"):
                    reason = "gunoi_continut" if self.junk_only else "irelevant_continut"
                    self.store.screen(self.run_id, sid, "content", "reject", reason, rel)
                    stats[reason] += 1
                    continue
                amb.append("relevanta_slaba")
            full = r["method"] not in ("snippet",) and r["status"] == "complete"
            nums = len(re.findall(r"\d", text))
            if full and r["words"] < min_words // 2 and nums < 5:
                if not self.junk_only:
                    self.store.screen(self.run_id, sid, "content", "reject", "superficial",
                                      r["words"])
                    stats["superficial"] += 1
                    continue
                amb.append("superficial")
            links = json.loads(r["links"] or "[]")
            p, why = promo_score(text, r["url"], links)
            limit = float(self.sc["promo_reject"])
            if r["source_type"] == "commercial":      # pagini de produs: prag mai mic
                limit = float(self.sc.get("promo_reject_commercial", 0.4))
            # pagina de produs/magazin peste prag = reclama, se respinge si in junk_only;
            # un articol cu semne de promovare doar coboara in scor si devine "ambigu"
            hard = max(limit, float(self.sc.get("junk_promo_reject", 0.85))) \
                if self.junk_only and r["source_type"] != "commercial" else limit
            if p >= hard:
                self.store.screen(self.run_id, sid, "content", "reject",
                                  "promotional:" + ",".join(why), p)
                stats["promotional"] += 1
                continue
            if p >= limit:
                amb.append("promotional")
            partial = "doar_rezumat" if r["method"] == "pubmed-efetch" else "doar_fragment"
            note = ("ambigu:" + ",".join(amb)) if amb else ("" if full else partial)
            self.store.screen(self.run_id, sid, "content", "keep", note, rel)
            stats["ambigu" if amb else "keep"] += 1
        self.store.commit()
        return dict(stats)

    # ---- duplicate si dependente ------------------------------------------------------------
    def _kept_docs(self):
        rows = self.store.q(
            "SELECT s.id, s.url, s.norm_url, s.domain, d.text, d.text_sha, d.words, d.published, "
            "d.links, d.method, d.status FROM run_sources rs JOIN sources s ON s.id=rs.source_id "
            "JOIN documents d ON d.source_id=s.id WHERE rs.run_id=?", (self.run_id,))
        return [r for r in rows if not self.store.is_rejected(self.run_id, r["id"])]

    @staticmethod
    def _origin_order(r) -> tuple:
        d = parse_date(r["published"])
        # un rezumat nu inlocuieste niciodata textul integral al aceleiasi lucrari
        return (r["method"] == "pubmed-efetch", d.timestamp() if d else float("inf"),
                -(r["words"] or 0), r["id"])

    def dedup(self) -> dict:
        docs = self._kept_docs()
        stats = defaultdict(int)
        rid = self.run_id
        # 1. exact (acelasi text normalizat)
        by_sha = defaultdict(list)
        for r in docs:
            if r["method"] != "snippet" and (r["words"] or 0) >= 30:
                by_sha[r["text_sha"]].append(r)
        rejected = set()
        for group in by_sha.values():
            if len(group) < 2:
                continue
            group.sort(key=self._origin_order)
            origin = group[0]
            for r in group[1:]:
                self.store.relation(rid, r["id"], origin["id"], "duplicate_of", 1.0, "text identic")
                self.store.screen(rid, r["id"], "dedup", "reject", "duplicat_exact", 1.0)
                rejected.add(r["id"])
                stats["duplicat_exact"] += 1
        docs = [r for r in docs if r["id"] not in rejected]

        # 2. aproape identic / text comun (bottom-k MinHash pe shingle-uri de 5 cuvinte)
        full = [r for r in docs if r["method"] != "snippet" and (r["words"] or 0) >= 60]
        sketches = {r["id"]: Sketch(shingles(r["text"] or "")) for r in full}
        inv = defaultdict(list)
        for sid, sk in sketches.items():
            for h in sk.mins:
                inv[h].append(sid)
        pair_hits = defaultdict(int)
        for ids in inv.values():
            if 1 < len(ids) <= 200:
                for i in range(len(ids)):
                    for j in range(i + 1, len(ids)):
                        pair_hits[(ids[i], ids[j])] += 1
        byid = {r["id"]: r for r in full}
        near_thr = float(self.sc["near_dup_jaccard"])
        cont_thr = float(self.sc["shares_text_containment"])
        for (a, b), hits in pair_hits.items():
            if hits < 3 or a in rejected or b in rejected:
                continue
            j = jaccard(sketches[a], sketches[b])
            first, second = sorted((byid[a], byid[b]), key=self._origin_order)
            if j >= near_thr:
                self.store.relation(rid, second["id"], first["id"], "near_duplicate_of", j,
                                    f"jaccard={j:.2f}")
                self.store.screen(rid, second["id"], "dedup", "reject", "aproape_identic", j)
                rejected.add(second["id"])
                stats["aproape_identic"] += 1
                continue
            ca = containment(sketches[second["id"]], sketches[first["id"]], j)
            if ca >= cont_thr:
                self.store.relation(rid, second["id"], first["id"], "derived_from", ca,
                                    f"{ca:.0%} din text apare si in sursa mai veche")
                stats["dependente_text"] += 1

        # 3. redundanta semantica (aceeasi informatie, alte cuvinte), verificata pe PASAJE:
        # vectorul mediu al unui text lung seamana cu al oricarui text pe aceeasi tema, deci
        # perechile candidate (cos >= prefiltru) se confirma doar daca majoritatea pasajelor
        # sursei mai scurte isi gasesc un echivalent in cealalta.
        # textele foarte scurte (un singur pasaj) nu pot dovedi ca doua surse spun acelasi lucru
        min_words = int(self.sc.get("semantic_min_words", 80))
        remaining = [r for r in docs if r["id"] not in rejected and r["method"] != "snippet"
                     and (r["words"] or 0) >= min_words]
        if remaining:
            vecs = self.index.get([(r["id"], "text", f"{(r['text'] or '')[:3000]}")
                                   for r in remaining])
            ids = [r["id"] for r in remaining]
            M = sim_matrix([vecs[i] for i in ids])
            pre = float(self.sc.get("semantic_prefilter", 0.9))
            p_thr = float(self.sc["semantic_dup"])
            byid2 = {r["id"]: r for r in remaining}
            pcache: dict[int, list] = {}

            def passages(sid):
                if sid not in pcache:
                    w = (byid2[sid]["text"] or "").split()
                    ps = [" ".join(w[i:i + 120]) for i in range(0, min(len(w), 2400), 120)]
                    pcache[sid] = self.index.encode(ps) if ps else []
                return pcache[sid]

            for x in range(len(ids)):
                if ids[x] in rejected:
                    continue
                for y in range(x + 1, len(ids)):
                    if ids[y] in rejected or M[x][y] < pre:
                        continue
                    a, b = byid2[ids[x]], byid2[ids[y]]
                    short, long_ = sorted((a, b), key=lambda r: r["words"] or 0)
                    ps, pl = passages(short["id"]), passages(long_["id"])
                    if not ps or not pl:
                        continue
                    S = sim_matrix(ps, pl)
                    covered = sum(1 for row in S if max(row) >= p_thr) / len(ps)
                    first, second = sorted((a, b), key=self._origin_order)
                    if covered >= float(self.sc.get("semantic_dup_coverage", 0.8)):
                        self.store.relation(rid, second["id"], first["id"],
                                            "semantic_duplicate_of", covered,
                                            f"{covered:.0%} din pasaje au echivalent")
                        self.store.screen(rid, second["id"], "dedup", "reject",
                                          "redundant_semantic", covered)
                        rejected.add(second["id"])
                        stats["redundant_semantic"] += 1
                        if second["id"] == ids[x]:
                            break
                    elif covered >= 0.4:
                        self.store.relation(rid, second["id"], first["id"], "overlaps_with",
                                            covered, f"{covered:.0%} din pasaje se suprapun")
                        stats["suprapuneri_partiale"] += 1
        self.store.commit()
        return dict(stats)

    def link_dependencies(self) -> int:
        """Relatii links_to (sursa A trimite la sursa B din corpus) si cites (referinte
        academice). Folosite la independenta si la originea informatiilor."""
        docs = self._kept_docs()
        by_norm = {r["norm_url"]: r["id"] for r in docs}
        n = 0
        for r in docs:
            for link in json.loads(r["links"] or "[]"):
                nu = normalize_url(link)
                tgt = by_norm.get(nu)
                if tgt and tgt != r["id"]:
                    self.store.relation(self.run_id, r["id"], tgt, "links_to", 1.0, "")
                    n += 1
        # referinte academice (OpenAlex / Crossref) din payload
        for row in self.store.q(
                "SELECT DISTINCT rr.source_id, rr.payload FROM raw_results rr WHERE rr.run_id=? "
                "AND rr.provider IN ('openalex','crossref')", (self.run_id,)):
            try:
                refs = json.loads(row["payload"] or "{}").get("_refs", [])
            except ValueError:
                refs = []
            for ref in refs:
                tgt = by_norm.get(normalize_url(ref) or "")
                if tgt and tgt != row["source_id"]:
                    self.store.relation(self.run_id, row["source_id"], tgt, "cites", 1.0, "")
                    n += 1
        self.store.commit()
        return n


def origin_groups(store, run_id: int) -> dict[int, int]:
    """Grupuri de dependenta: sursele care copiaza/deriva una din alta (sau sunt duplicate)
    formeaza un singur grup = o singura origine a informatiei."""
    uf = UnionFind()
    for r in store.q("SELECT a, b FROM relations WHERE run_id=? AND kind IN "
                     "('duplicate_of','near_duplicate_of','derived_from',"
                     "'semantic_duplicate_of')", (run_id,)):
        uf.union(r["a"], r["b"])
    out = {}
    for r in store.q("SELECT source_id FROM run_sources WHERE run_id=?", (run_id,)):
        out[r["source_id"]] = uf.find(r["source_id"])
    return out
