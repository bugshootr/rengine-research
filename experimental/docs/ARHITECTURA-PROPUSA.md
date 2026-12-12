# Motor general de research: arhitectură propusă

> **Stare: implementata (2026-12-11)** cu modificarile aprobate. Vezi `MOTOR-V2.md` (utilizare) si `RAPORT-IMPLEMENTARE.md` (teste, limitari).

Data: 11 decembrie 2026. Status: **propunere, neimplementată**. Așteaptă aprobarea deciziilor din secțiunea 6.

---

## 1. Audit: ce există acum în `research.py`

| Cerință | Ce există | Ce lipsește |
|---|---|---|
| 1. Planificare | Variații fixe ale query-ului (22 de modificatori EN, 18 RO), 8 operatori `site:`/`filetype:`, paginile 2-3, sugestiile SearXNG, `--queries-file` și `queries-prompt` pentru ChatGPT | Descompunere în subdirecții, matrice de query-uri, căutări dedicate pe intenții (recomandări, experiențe, opinii profesionale, critici, comparații) |
| 2. Descoperire | Doar SearXNG; cache 72 h; backoff după 3 răspunsuri goale; plafon de 120 de query-uri; `--min` 500 de surse **selectate** | Agent Reach, Reddrix, surse academice; țintă de rezultate **brute**; plafonul fix de 8 pe domeniu (`--max-per-domain`) |
| 3. Extragere | Opțional (`--fetch-text`), doar HTML prin trafilatura, primele 800 de caractere | Text integral, PDF, Reddit, comentarii, YouTube. **Erorile sunt ignorate fără urmă** (`except Exception: pass`) |
| 4. Filtrare | Deduplicare exactă: URL normalizat și perechea domeniu + titlu; filtru pe cuvinte-cheie | Deduplicare semantică, relevanță conceptuală, filtru pentru conținut superficial sau promoțional |
| 5. Calitate | Scor = scor SearXNG + număr de query-uri + număr de motoare | Grila de 100 de puncte. **Scorul actual măsoară popularitatea**, exact ce cerința interzice |
| 6. Iterare | Un query productiv primește pagina următoare | Matrice de acoperire, lacune, contradicții, snowballing, oprire la saturație |
| 7. Bază de date | Cache JSON pentru căutări; `results.csv`/`json` per run | Bază persistentă, reluare, reutilizare, trasabilitate |
| 8. Export | Părți pentru ChatGPT (`summarize`/`collect`), copiere în clipboard (inclusiv Termux) | Export pentru Claude și GitHub, raport-pâlnie, clasamente pe categorii, contradicții, limitări, separarea observații/opinii/dovezi/concluzii |
| 9. Cerințe | Rulează pe Windows (testat cu un SearXNG simulat); scripturi Termux (netestate pe telefon) | Structură modulară, teste |

Alte probleme găsite:
- La extragere, `research.py` se prezintă drept Chrome (User-Agent fals) și nu verifică `robots.txt`.
- `ranked()` e recalculat după fiecare query. Merge la ~1.000 de surse, dar nu scalează.

## 2. Ce există deja pe calculator și se poate folosi

| Componentă | Stare verificată (11.12.2026) | Limite |
|---|---|---|
| SearXNG (config + Docker) | Config gata; **Docker nu e instalat**, deci netestat pe un SearXNG real | Blocări pe IP (vezi conversația 1) |
| Agent Reach 1.6.1 | Instalat (`agent-reach.exe`); canalele web, github, youtube, reddit și v2ex sunt marcate „unverified” | Doar Windows. Canalele care folosesc browserul (X, subreddituri) nu merg din cauza Cold Turkey, care **nu se ocolește**. YouTube: `--lang en` obligatoriu; un 429 înseamnă 1 oră de pauză. Comenzile trebuie rulate una câte una |
| Reddrix 1.2.18 (sursă în `tools\reddrix-src`) | Prezent; anterior a dat `FatalAntiBotBlockError` | Vezi decizia D1 |
| Filtrarea ta (MediaFilter pe 127.0.0.1:5180, Cold Turkey) | `requests` către https://example.com a mers | Python 3.15 respinge certificatul Titanium pe unele căi; soluția fără ocolire e `truststore` (verificare prin Windows) |
| Python 3.15.2 | Există pachete gata compilate pentru numpy, pypdf, truststore, model2vec, tokenizers, yt-dlp și rapidfuzz | **onnxruntime nu are încă pachet pentru 3.15** (deci nici fastembed sau sentence-transformers pe ONNX) |
| Hardware | AMD Radeon integrat (512 MB), 15 GB RAM, fără Ollama | Un LLM local ar rula doar pe procesor, deci lent |

## 3. Arhitectura propusă

```
research.py                 # punct de intrare; comenzile vechi run/copy/queries-prompt rămân compatibile
rengine/
  config.py                 # profiluri YAML pe domeniu: ponderi, ținte, surse, limite
  profiles/default.yml, medical.yml, tech.yml ...
  plan/
    decompose.py            # subdirecții: val de explorare + grupare; opțional plan importat de la un LLM
    matrix.py               # subdirecție × intenție × formă → query-uri
  sources/                  # adaptoare, toate cu aceeași interfață search(query) -> RawResult
    base.py                 # limitare de ritm per sursă, backoff, Retry-After, raportare blocări
    searxng.py
    agentreach.py           # apeluri CLI una câte una, ieșire JSON
    academic.py             # OpenAlex, Semantic Scholar, arXiv, Crossref (gratuite, fără cheie)
    exa.py, tavily.py       # opționale, oprite implicit, doar cu cheia ta
    reddrix.py              # doar dacă aprobi D1
  extract/
    html.py (trafilatura)  pdf.py (pypdf)  youtube.py (Agent Reach / yt-dlp)
    reddit.py (fragmente)  github.py (Agent Reach)
    → status: complet / parțial / eșuat + motiv (blocat de filtru, 403, robots.txt, timeout, fără text)
  screen/
    dedup.py                # exact: URL + hash de conținut; aproape identic: MinHash; semantic: embeddings
    relevance.py            # similaritate cu subdirecțiile, nu potrivire de cuvinte-cheie
    filters.py              # superficial (prea scurt, listă de linkuri), promoțional (afiliere, CTA), redundant
  score/
    rubric.py               # grila de 100 de puncte, ponderi din profil
    features.py             # semnale per criteriu (vezi 3.2)
    llm_review.py           # evaluare opțională printr-un LLM (vezi D2)
  select/diversity.py       # selecție MMR: penalizare adaptivă pe domeniu, nu plafon fix
  iterate/
    coverage.py             # matricea de acoperire subdirecție × intenție
    gaps.py                 # lacune → query-uri noi; query-uri de contradicție
    snowball.py             # referințele surselor valoroase (OpenAlex/Crossref, linkuri din text)
    stop.py                 # oprire: acoperire, saturație, buget
  store/db.py               # SQLite (stdlib), migrări, reluare
  export/
    chatgpt.py              # părțile existente, păstrate
    claude.py               # loturi mai mari, cu etichete XML
    github.py               # raport Markdown + CSV/JSON + dataset
    report.py               # pâlnie, clasamente, acoperire, contradicții, limitări
  net.py                    # sesiune HTTP: User-Agent onest, truststore, robots.txt, ritm per domeniu
tests/                      # unittest (stdlib) + servere simulate locale
```

### 3.1 Fluxul unui run

1. **Plan**: decompune tema în subdirecții, apoi construiește matricea de query-uri.
2. **Descoperire**: rulează valul curent pe toate sursele active și salvează rezultatele brute în DB.
3. **Filtrare**: deduplicare, relevanță, filtre.
4. **Extragere**: doar pentru candidații care trec filtrarea (economisește cereri).
5. **Scor**: grila de 100 de puncte.
6. **Acoperire**: recalculează matricea și află lacunele.
7. **Iterare**: query-uri pentru lacune, căutări de contradicții, snowballing; se întoarce la pasul 2.
8. **Oprire**: când e atinsă oricare dintre condiții:
   - acoperirea ≥ prag în fiecare celulă;
   - ultimele K query-uri aduc sub X% informație nouă (saturație);
   - s-a atins un buget (query-uri, timp, cereri pe motor);
   - s-a atins ținta de rezultate brute și acoperirea minimă.
9. **Export**.

Fiecare pas salvează în DB. `resume <run_id>` reia de la ultimul pas terminat.

### 3.2 Grila de calitate (100 de puncte, ponderi configurabile)

| Criteriu | Pondere | Semnale automate (fără LLM) | Cu LLM (D2) |
|---|---|---|---|
| Relevanță | 25 | Similaritatea embedding-ului cu tema și subdirecția | Judecată conceptuală |
| Profunzime / specificitate | 20 | Lungime utilă, cifre, unități, pași concreți, termeni tehnici | Da |
| Dovezi / argumentare | 20 | Citări, linkuri către studii sau date, DOI, tabele, metodă | Da |
| Expertiză / experiență directă | 15 | Persoana întâi + detalii („am folosit 6 luni”), autor sau instituție, sursă academică | Da |
| Informație unică | 10 | Distanța semantică față de sursele deja reținute | — |
| Independență | 5 | Fără afiliere, sponsor sau pagină de produs a producătorului | Da |
| Actualitate | 5 | Data publicării, cu o curbă de vechime setabilă per domeniu | — |

Numărul de motoare și de query-uri care au găsit o sursă rămâne doar semnal de descoperire. **Nu intră în scor.** Fiecare evaluare se salvează cu toate punctajele parțiale și motivele lor.

### 3.3 Diversitate adaptivă (înlocuiește plafonul fix de 8 pe domeniu)

Selecția se face prin MMR (Maximal Marginal Relevance): fiecare sursă nouă e aleasă după scor minus redundanța față de ce e deja ales. Mai multe surse de pe același domeniu primesc o penalizare crescătoare. Domeniile care aduc informație nouă (de exemplu un forum de specialitate) pot da zeci de surse, iar cele repetitive (ferme de conținut) puține. Un plafon fix rămâne disponibil doar ca opțiune (`--max-per-domain`), oprit implicit.

### 3.4 Baza de date (SQLite, `research.db`)

Tabele:
- `projects`, `runs`: configurația, starea și pasul curent;
- `queries`: ce s-a căutat, unde, rezultatul și eventualele blocări;
- `raw_results`: fiecare rezultat brut, cu sursa și rangul;
- `sources`: URL unic normalizat, metadate și URL-ul original;
- `documents`: conținutul extras, statusul extragerii, hash-ul, lungimea;
- `assessments`: scorurile pe criterii, versiunea grilei, metoda (heuristic sau LLM);
- `subdirections`, `coverage`;
- `claims`: tip observație / opinie / dovadă / concluzie, text;
- `claim_evidence`: claim ↔ sursă ↔ citat, cu poziția în document;
- `relations`: citează / contrazice / duplicat de / susține.

Reutilizare: o sursă deja extrasă și evaluată în alt proiect nu se mai descarcă. Trasabilitate: concluzie → claim-uri → fragmente → document → URL original.

### 3.5 Export

- **ChatGPT**: părțile actuale; păstrează modurile și `copy`.
- **Claude**: loturi mai mari (~40-60k tokeni), cu etichete `<source id>`.
- **GitHub**: `report.md`, `sources.csv`, `claims.json`, `coverage.csv`, `contradictions.md`, `limitations.md`.
- **Raportul-pâlnie**: rezultate brute → distincte → extrase (complet / parțial / eșuat) → analizate → reținute.
- **Loturile fără pierderi**: fiecare lot are un rezumat al loturilor anterioare și un index al surselor, iar sursele foarte bune nu sunt tăiate între loturi.

## 4. Dependențe

Toate gratuite, fără API plătit.

| Pachet | Rol | Windows (Python 3.15) | Termux |
|---|---|---|---|
| requests, trafilatura, pyperclip | Există deja | OK, instalate | OK (compilare) |
| truststore | Verificarea certificatelor prin Windows, prin MediaFilter | Pachet disponibil | Nu e nevoie |
| pypdf | Text din PDF | Pachet disponibil | OK (pur Python) |
| yt-dlp | Subtitrări YouTube în Termux, unde Agent Reach nu există | Pachet disponibil | OK (pur Python) |
| rapidfuzz | Deduplicare aproape identică, rapidă | Pachet disponibil | Compilare; fallback pur Python |
| numpy + model2vec (+ tokenizers) | Embeddings locale, multilingve, fără GPU | Pachete disponibile | numpy prin `pkg`; tokenizers cere Rust (greu); **fallback lexical TF-IDF** |
| PyYAML | Profiluri | De verificat | OK |
| SQLite, unittest | Bază de date, teste | stdlib | stdlib |

Modelul de embeddings se descarcă o singură dată de pe Hugging Face (câteva sute de MB, mărimea exactă o verific înainte să descarc).

## 5. Limitări cunoscute dinainte

- **Reddit**: thread-uri complete și comentarii nu se pot obține legal de pe rețeaua asta. Reddit răspunde 403 la citirea publică și la `.json`, iar canalele Agent Reach cu browser nu merg din cauza Cold Turkey. Rămân fragmentele din motoarele de căutare (~1.000 de caractere).
- **Agent Reach**: nu rulează pe Termux. Pe Android rămân SearXNG, sursele academice, yt-dlp și extragerea HTML/PDF.
- **Evaluarea fără LLM e aproximativă**: „dovezi” și „expertiză” se deduc din semnale de suprafață. Separarea observații/opinii/dovezi/concluzii cere practic un LLM (D2).
- **SearXNG real nu e testat** până nu instalezi Docker. Testele folosesc servere simulate.
- **Site-uri blocate de filtrul tău**: apar ca „blocat de filtru” în raport și nu se mai încearcă pe altă cale.

## 6. Decizii care necesită aprobarea ta

**D1. Reddrix.** Citește reddit.com fără cont. Modurile lui „stealth” (browser care imită un utilizator real) și rotația de proxy-uri sunt făcute ca să ocolească blocările anti-bot ale Reddit. Asta intră în conflict cu cerința ta de a respecta restricțiile platformelor, iar termenii Reddit interzic scrapingul neautorizat.
- **Recomandat:** nu îl integrez. Reddit intră prin `site:reddit.com` în SearXNG și prin căutarea Agent Reach (fragmente + URL).
- Alternativă: adaptor în mod simplu (fără stealth, fără proxy), oprit implicit, care se oprește la primul refuz.
- Moduri de ocolire nu implementez în niciun caz.

**D2. Ce LLM face evaluarea fină și extragerea concluziilor** (niciun API plătit):
- a) doar local, fără LLM: automat, dar mai slab;
- b) **recomandat, a + b**: scor automat pentru tot, apoi un „dus-întors” cu ChatGPT Plus sau Claude pentru primele ~150-300 de surse și pentru claim-uri. Motorul exportă loturi cu un prompt fix, tu lipești înapoi răspunsul JSON, iar motorul îl validează și îl importă. Pentru ~300 de surse estimez 10-20 de loturi;
- c) Ollama pe procesor, cu un model mic: pe hardware-ul tău estimez ore pentru câteva sute de documente (neverificat).

**D3. Embeddings locale cu model2vec** (descărcare unică, câteva sute de MB de pe Hugging Face) pe Windows, cu fallback lexical pe Termux. Alternativa e totul lexical: mai slab la „relevanță conceptuală”.

**D4. Ținta de 500.** Propun: 500 de rezultate **brute** implicit, cum ai cerut. Numărul de surse reținute îl decid calitatea și acoperirea, cu un minim opțional `--min-retained`. Vechiul `--min` (500 selectate) rămâne pentru comanda `run` veche.

**D5. Comportament de rețea mai strict** (schimbă comportamentul actual):
- User-Agent onest `research-pipeline/2.0` în loc de Chrome fals;
- respectarea `robots.txt` la descărcarea conținutului;
- `truststore` pentru certificate, fără dezactivarea verificării.

Efect: unele site-uri vor apărea ca „extragere refuzată”.

**D6. Surse academice gratuite** (OpenAlex, Semantic Scholar, arXiv, Crossref) ca surse și pentru snowballing pe referințe. OpenAlex oferă un ritm mai bun dacă primește un email. **Nu îl trimit** decât dacă îmi spui tu.

**D7. Restructurarea în pachetul `rengine/`.** `research.py` rămâne compatibil: aceleași comenzi și opțiuni. Versiunea actuală se arhivează ca `archive/research-v1.py`, nu se șterge.

**D8. Python 3.15** pentru motor (pachetele necesare există, mai puțin onnxruntime). Agent Reach rămâne în mediul lui separat, apelat ca program.

## 7. Ordinea de implementare (după aprobare)

Fiecare etapă vine cu teste pe servere simulate și cu limitările notate în README.

1. `store` + `net` + adaptorul SearXNG mutat în pachet; comenzile vechi trec testele de compatibilitate.
2. Planificare (subdirecții, matrice, intenții) + raport-pâlnie.
3. Extragere (HTML, PDF, YouTube, GitHub, fragmente Reddit) cu statusuri de eroare.
4. Filtrare (deduplicare exactă, aproape identică, semantică; relevanță; filtre) + diversitate MMR.
5. Grila de 100 de puncte + profiluri + `llm_review` dus-întors.
6. Iterare (acoperire, lacune, contradicții, snowballing, oprire) + `resume`.
7. Adaptoare Agent Reach și surse academice; Exa și Tavily opționale.
8. Exporturi (ChatGPT, Claude, GitHub) + claims și trasabilitate.
9. Pachetul Termux actualizat + documentația limitărilor.
