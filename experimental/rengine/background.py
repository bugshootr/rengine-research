"""Texte de control, fara legatura cu vreo tema de cercetare, pentru calibrarea relevantei.

Similaritatea dintre embeddings depinde de model si de lungimea textului: cu modelul static,
doua pasaje de 150 de cuvinte fara legatura intre ele au deja cosinus ~0,3-0,4. Un prag fix
lasa sa treaca surse irelevante. De aceea pragul se stabileste PER CERCETARE: cat de
apropiat e obiectivul de pasaje de control (amestecuri de propozitii din domenii diverse,
de lungimea pasajelor reale). Tot ce nu depaseste clar acest nivel de fond e irelevant."""
from __future__ import annotations

import random

SENTENCES = [
    "The recipe calls for two cups of flour, butter and a pinch of salt; bake for forty minutes.",
    "The football club signed a new striker for the next season after a long negotiation.",
    "Quarterly earnings beat analyst expectations as revenue grew in the cloud division.",
    "To install the package, run the command and restart the development server.",
    "The medieval castle was rebuilt in the fifteenth century after a fire destroyed the tower.",
    "Our hotel offers sea views, a rooftop pool and free breakfast for all guests.",
    "The court ruled that the contract was void because one party lacked capacity.",
    "Grow tomatoes in full sun and water them deeply twice a week during summer.",
    "The new smartphone has a larger screen, better camera and longer battery life.",
    "Electricity prices rose sharply this winter due to higher gas costs and grid demand.",
    "Patients with the infection were treated with antibiotics for ten days in hospital.",
    "The film follows a detective investigating a series of crimes in a rainy city.",
    "Students must submit the assignment before the deadline to receive full marks.",
    "The airline cancelled flights because of the storm and offered refunds to passengers.",
    "Inflation slowed as central banks kept interest rates high for another quarter.",
    "The museum exhibition features paintings by impressionist artists from France.",
    "Regular exercise and a balanced diet improve overall health and wellbeing.",
    "The software update fixes security vulnerabilities and improves performance.",
    "Housing prices in the capital increased while rents remained stable.",
    "The orchestra performed a symphony by Beethoven to a sold-out audience.",
    "Volunteers cleaned the beach and collected plastic waste over the weekend.",
    "The startup raised funding to expand its delivery service to new cities.",
    "Researchers discovered a new species of frog in the tropical rainforest.",
    "The car manufacturer recalled vehicles because of a faulty brake component.",
    "The city council approved a plan to build a new bridge across the river.",
    "Our customer support team is available by phone and chat every weekday.",
    "The novel tells the story of a family across three generations in a small village.",
    "Farmers expect a smaller harvest this year after months of drought.",
    "The conference brings together teachers to share classroom practices.",
    "Wear comfortable shoes and bring water for the six kilometre mountain hike.",
]


def passages(n: int = 40, per: int = 9, seed: int = 11) -> list[str]:
    rnd = random.Random(seed)
    return [" ".join(rnd.sample(SENTENCES, per)) for _ in range(n)]


def bounds(encode, query_texts: list[str], low_margin: float = 0.03,
           span: float = 0.30, per: int = 9) -> tuple[float, float]:
    """(prag_jos, prag_sus) pentru calibrarea relevantei, din nivelul de fond:
    jos = percentila 95 a similaritatii obiectivului/subdirectiilor cu pasajele de control
    + o marja; sus = jos + span (scalat la ce a ramas pana la 1).
    per = cate propozitii de control intr-un pasaj: 2 pentru titlu+fragment (pre-filtrare),
    9 pentru pasaje de ~150 de cuvinte (continut). Similaritatea depinde de lungime.

    Masurat pe etichete reale (benchmark 2026-12-12): in interiorul temei, embeddings-urile
    statice NU separa bine sursele utile de cele tangente; separa bine doar ce e in afara
    temei. Pragul e deci o poarta "peste nivelul de fond", nu un judecator fin; ordonarea
    fina ramane la scor si la evaluarea LLM."""
    from .embed import cosine
    bg = encode(passages(per=per))
    qs = encode(query_texts)
    sims = sorted(max(cosine(q, b) for q in qs) for b in bg)
    p95 = sims[int(0.95 * (len(sims) - 1))]
    low = p95 + low_margin
    return low, low + span * (1 - low)


def relevance_scale(cfg: dict, index, query_texts: list[str],
                    short: bool = False) -> tuple[float, float]:
    """Pragurile folosite de filtrare, acoperire si reutilizare. Implicit adaptive (din fond);
    [screen] relevance_calibration = "fixed" pastreaza pragurile din profil."""
    sc = dict(cfg["screen"])
    if getattr(getattr(index, "emb", None), "name", "").startswith("lexical"):
        sc.update(cfg["screen"].get("lexical", {}))
    if str(sc.get("relevance_calibration", "adaptive")) == "fixed":
        return float(sc["relevance_low"]), float(sc["relevance_high"])
    return bounds(index.encode, query_texts, per=2 if short else 9)
