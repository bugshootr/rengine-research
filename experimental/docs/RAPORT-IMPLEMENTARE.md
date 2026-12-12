# Raport de implementare: motorul v2 (2026-12-11)

Implementeaza arhitectura din `ARHITECTURA-PROPUSA.md` cu modificarile aprobate
(D1 import generic JSON/JSONL/CSV, D2 varianta B cu automatizare ulterioara posibila,
D3-D7 aprobate, 500 de rezultate brute ca tinta fara plafon, fara email trimis nicaieri,
D8 Python 3.13).

## Module (`rengine/`)

| Modul | Rol |
|---|---|
| `config.py`, `profiles/default.toml` | profiluri TOML cu mostenire, ponderi pe 100 per tip de sursa, axe separate |
| `net.py` | HTTP onest: User-Agent declarat, robots.txt, interval pe domeniu, Retry-After, certificatele sistemului (truststore), fara dezactivarea verificarii TLS |
| `store.py` | baza de dovezi SQLite: rulari, query-uri, rezultate brute, documente, decizii, evaluari, selectie, relatii, afirmatii, concluzii, audit, acoperire, evenimente |
| `sources/` | SearXNG, OpenAlex, arXiv, Semantic Scholar, Crossref, Agent Reach, Exa/Tavily (doar cu cheie) |
| `importer.py` | import generic de dataseturi (inclusiv Listing-uri Reddit cu comentarii) |
| `plan.py` | subdirectii, matrice subdirectie x intentie, query-uri pentru lacune si contradictii |
| `extract.py` | HTML + comentarii, PDF, subtitrari, GitHub; versiunea open-access a articolelor; statusuri si motive |
| `screen.py` | pre-filtrare, relevanta pe pasaje, superficial/promotional, duplicate exacte/aproape identice/semantice, dependente, grupuri de origine |
| `score.py` | criterii euristice pe tip de sursa, 3 axe (relevanta, credibilitate, valoare informationala), combinare cu evaluarea LLM |
| `select.py` | selectie MMR cu penalizare adaptiva pe domeniu |
| `coverage.py` | matricea de acoperire conceptuala si pe origini independente |
| `engine.py` | bucla iterativa, snowballing, criterii de oprire, reluare, reutilizare |
| `llm.py` | export/import pentru evaluare si sinteza in ChatGPT/Claude (`run_automatic` pentru automatizare ulterioara) |
| `audit.py` | esantionare stratificata a respingerilor automate, rata de respingeri gresite |
| `export.py` | raport, CSV/JSONL, parti ChatGPT, loturi Claude |
| `cli.py`, `legacy.py` | comenzi noi + comenzile v1 neschimbate |

## Cum raspunde implementarea cerintelor metodologice

- **Relevanta, credibilitate, valoare informationala separate**: trei scoruri distincte in
  `assessments`, clasamente separate in raport; totalul e doar o combinatie configurabila.
- **Criterii pe tip de sursa**: ponderi si indicii diferite pentru academic, forum, Q&A,
  video, cod, documentatie, stiri, comercial (`[weights.by_type.*]`).
- **Audit prin esantionare**: `audit sample` alege stratificat pe motive de respingere,
  `audit import` aplica verdictele (respingerile gresite revin in analiza) si calculeaza rata.
- **Dependente si originea duplicatelor**: relatii `duplicate_of`, `near_duplicate_of`,
  `derived_from`, `semantic_duplicate_of`, `overlaps_with`, `links_to`, `cites`,
  `comment_of`; grupuri de origine (union-find) folosite la independenta si acoperire.
- **Acoperire conceptuala, nu cantitativa**: o celula e acoperita doar cu suficiente
  origini independente si grupuri conceptuale distincte, nu cu multe surse.
- **Reevaluare la reutilizare**: documentele din cercetari anterioare trec din nou prin
  relevanta si scor pentru obiectivul nou.
- **Finalizare vs. oprire**: `complete=1` doar pentru `completed`/`completed_saturated`;
  orice oprire la buget, blocaj, intrerupere sau saturatie cu lacune e raportata ca OPRITA,
  cu lacunele ramase.
- **Date originale si dovezi**: raspunsurile brute (comprimate), payload-urile, fisierele
  importate integral, citatele exacte cu verificare in text, legaturile concluzie -> afirmatii
  -> surse.

## Teste (toate trec: 45)

- `tests/test_components.py` (28): fiecare componenta izolat, inclusiv un server HTTP local
  real pentru User-Agent, robots.txt si Retry-After, si modelul real de embeddings.
- `tests/test_e2e.py` (17): fluxul complet pe un web simulat (80 de pagini + copii, agregator,
  pagini subtiri, irelevante, promotionale, PDF, robots), intrerupere si reluare, oprire la
  buget, blocaje, reutilizare pe alt obiectiv, run doar din import, LLM dus-intors, audit,
  comenzile v1 contra unui SearXNG simulat, CLI.

## Rulare reala (fara SearXNG)

Tema de test: degradarea bateriilor de acasa. Surse: OpenAlex, arXiv, Semantic Scholar,
Crossref, Agent Reach (Reddit, YouTube, GitHub). 437 de rezultate brute din 30 de query-uri,
101 documente extrase complet, 45 retinute (academice, Reddit, YouTube, GitHub), 27/49 celule
acoperite, oprire corect raportata ca "buget de query-uri".

Probleme gasite si reparate pe date reale:
- relevanta calculata pe toata pagina dilua articolele lungi -> acum pe cel mai relevant pasaj;
- duplicatele semantice pe vectorul mediu marcau pagini diferite pe aceeasi tema -> acum
  verificate pe pasaje;
- doi.org (editurile) intoarce 403 pentru ~80% din articole -> se incearca intai versiunea
  open-access (OpenAlex `best_oa_location`, PDF arXiv);
- subdirectii automate generice ("have", "energy") -> filtru de cuvinte generice, fraze de
  2-3 cuvinte si apropiere de obiectiv;
- arXiv cu prea multi termeni intorcea zero rezultate -> maximum 4 termeni;
- extragerea salva doar la final -> salvare progresiva, o intrerupere nu pierde descarcarile.

## Limitari

1. **SearXNG real netestat**: Docker nu e instalat pe calculator. Integrarea e testata pe un
   SearXNG simulat prin HTTP; prima rulare reala poate cere ajustari.
2. **Evaluarea LLM e manuala** (varianta B): fara ea, scorurile sunt euristice. Euristicile nu
   inteleg argumentatia; marcheaza indicii (date, metode, experienta directa, citari).
3. **Reddit**: doar prin dataseturi importate autorizate, fragmente de cautare si cautarea
   publica Agent Reach. Nu se descarca direct si nu se ocolesc restrictiile.
4. **Platforme cu restrictii** (X, Facebook, Instagram, LinkedIn, TikTok): nu se descarca;
   apar doar ca fragmente, marcate "politica_platformei".
5. **Articole academice fara versiune open-access**: raman la nivel de rezumat (marcat partial).
6. **YouTube**: limita de rata (429) opreste subtitrarile o ora; rularea continua fara ele.
7. **Semantic Scholar** limiteaza des cererile anonime (429); se reincearca politicos, apoi se
   trece mai departe.
8. **Android/Termux**: fara modelul de embeddings (fallback lexical, mai slab la sinonime si
   la alte limbi) si fara Agent Reach; restul functioneaza.
9. **Contradictiile** se cauta deliberat (query-uri dedicate), dar se confirma ca atare doar
   prin evaluarea LLM; euristic se semnaleaza doar candidati.
10. **Detectia promotionala** e pe indicii (afiliere, CTA, sponsorizat); continutul de tip
    "advertorial" bine scris poate trece. Auditul prin esantionare masoara cat de des se
    greseste.
