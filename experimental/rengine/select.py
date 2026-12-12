"""Selectia finala cu diversitate adaptiva (MMR), fara plafon fix pe domeniu.

La fiecare pas se alege sursa cu cel mai mare scor efectiv:
  scor_fara_unicitate + pondere_unicitate * unicitate - penalizare_domeniu
unicitate = 1 - similaritatea maxima cu sursele deja alese (si 0 daca are aceeasi origine)
penalizare_voce = domain_penalty * nr_deja_ales_din_aceeasi_voce * (1 - noutatea_medie_a_vocii)

"Vocea" e cine a scris de fapt: pe un site editorial e domeniul (aceeasi redactie); pe o
platforma cu autori independenti (forum, Q&A, video, cod, depozite academice, retele) e
autorul, iar fara autor cunoscut, discutia insasi. Sute de discutii independente de pe
Reddit nu se penalizeaza unele pe altele; redundanta lor reala e prinsa de termenul de
unicitate si de grupurile de origine (copii, derivate)."""
from __future__ import annotations

import json
import math

from .embed import sim_matrix
from .screen import calibrate
from .util import registrable

PLATFORM_TYPES = {"forum", "qa", "video", "code", "academic", "social"}
PLATFORM_DOMAINS = {"reddit.com", "youtube.com", "github.com", "stackexchange.com",
                    "stackoverflow.com", "medium.com", "substack.com", "doi.org", "arxiv.org",
                    "hdl.handle.net", "researchgate.net", "quora.com", "news.ycombinator.com",
                    "x.com", "twitter.com", "facebook.com", "linkedin.com", "tiktok.com",
                    "wordpress.com", "blogspot.com", "tumblr.com"}


def voice_of(domain: str, source_type: str, author: str, url: str, extra: set[str]) -> str:
    d = registrable(domain or "")
    if source_type in PLATFORM_TYPES or d in PLATFORM_DOMAINS or d in extra:
        a = (author or "").strip().lower()
        return f"{d}|autor:{a}" if a and a not in ("[deleted]", "deleted", "anonymous") \
            else f"{d}|{url}"
    return d


def select(cfg: dict, store, run_id: int, index, groups: dict[int, int]) -> dict:
    from . import keepall
    if keepall.enabled(cfg):
        return keepall.select_all(cfg, store, run_id, index)
    rows = store.q("SELECT a.source_id, a.total, a.relevance, a.criteria, a.source_type, s.domain, d.text, "
                   "s.title, s.url, d.author FROM assessments a JOIN sources s ON s.id=a.source_id "
                   "JOIN documents d ON d.source_id=a.source_id "
                   "WHERE a.run_id=? AND a.method='combined'", (run_id,))
    rows = [r for r in rows if not store.is_rejected(run_id, r["source_id"])]
    store.x("DELETE FROM selection WHERE run_id=?", (run_id,))
    if not rows:
        store.commit()
        return {"selected": 0, "candidates": 0}
    ids = [r["source_id"] for r in rows]
    vecs = index.get([(r["source_id"], "text", f"{(r['text'] or '')[:3000]}") for r in rows])
    M = sim_matrix([vecs[i] for i in ids])
    crit = [json.loads(r["criteria"]) for r in rows]
    w_unique = [c["weights"]["unique"] for c in crit]
    # unicitatea se recalculeaza la fiecare pas (MMR) pe scorul aditiv, apoi se aplica
    # conditionarea prin relevanta (aceeasi formula ca la scor)
    from .score import final_score
    add = [c.get("additive_total", rows[i]["total"]) for i, c in enumerate(crit)]
    base = [add[i] - w_unique[i] * crit[i]["criteria"]["unique"] for i in range(len(rows))]
    rel = [rows[i]["relevance"] or 0.0 for i in range(len(rows))]
    scfg = cfg.get("score", {})
    extra = set(cfg["diversity"].get("platform_domains", []))
    dom = [voice_of(r["domain"], r["source_type"], r["author"], r["url"], extra) for r in rows]

    thr = float(cfg["targets"].get("retain_min_score", 40))
    min_keep = int(cfg["targets"].get("min_retained", 0))
    pen_pts = float(cfg["diversity"].get("domain_penalty", 3.0))

    maxsim = [0.0] * len(rows)
    chosen_groups: set[int] = set()
    dom_count: dict[str, int] = {}
    dom_novelty: dict[str, list[float]] = {}
    remaining = set(range(len(rows)))
    order = []
    while remaining:
        best, best_eff, best_parts = None, -1e9, None
        for i in remaining:
            uniq = 1.0 - calibrate(maxsim[i], 0.5, 0.95)
            if groups.get(ids[i]) in chosen_groups and groups.get(ids[i]) is not None:
                uniq *= 0.3
            n = dom_count.get(dom[i], 0)
            nov = sum(dom_novelty.get(dom[i], [1.0])) / max(1, len(dom_novelty.get(dom[i], [1])))
            # penalizarea creste cu numarul de surse ale aceleiasi voci DOAR in masura in
            # care vocea se repeta (noutate mica); o voce care aduce mereu ceva nou nu e oprita
            pen = pen_pts * n * (1.0 - nov) * (1.5 if n >= 8 else 1.0)
            if "|" not in dom[i] and n:
                # o redactie = o singura perspectiva: penalizare blanda, logaritmica, chiar daca
                # paginile ei sunt diferite (nu un plafon: o sursa foarte buna tot trece)
                pen += 0.5 * pen_pts * math.log2(1 + n)
            eff = final_score(base[i] + w_unique[i] * uniq, rel[i], scfg)[0] - pen
            if eff > best_eff:
                best, best_eff, best_parts = i, eff, (uniq, pen)
        uniq, pen = best_parts
        below = best_eff < thr
        if below and len(order) >= min_keep:
            break
        order.append((best, best_eff, uniq, pen, below))
        remaining.discard(best)
        chosen_groups.add(groups.get(ids[best], ids[best]))
        dom_count[dom[best]] = dom_count.get(dom[best], 0) + 1
        dom_novelty.setdefault(dom[best], []).append(uniq)
        row = M[best]
        for i in remaining:
            if row[i] > maxsim[i]:
                maxsim[i] = row[i]
    for rank, (i, eff, uniq, pen, below) in enumerate(order, 1):
        store.x("INSERT INTO selection(run_id, source_id, rank, final_total, unique_score, "
                "domain_penalty, below_threshold) VALUES(?,?,?,?,?,?,?)",
                (run_id, ids[i], rank, round(eff, 2), round(uniq, 3), round(pen, 2), int(below)))
    store.commit()
    per_domain = {}
    for i, *_ in order:
        d = registrable(rows[i]["domain"] or "")
        per_domain[d] = per_domain.get(d, 0) + 1
    return {"selected": len(order), "candidates": len(rows),
            "max_per_domain": max(per_domain.values()) if per_domain else 0,
            "domains": len(per_domain)}
