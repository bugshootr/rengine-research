# Motorul de research v2 (`deep`)

Cercetare aprofundata, iterativa, reutilizabila pentru orice domeniu. Comenzile v1
(`run`, `copy`, `queries-prompt`) functioneaza exact ca inainte.

## Instalare

Python recomandat: **3.13** (cel mai bun echilibru stabilitate / compatibilitate; codul merge
pe 3.11+).

```powershell
cd C:\research-pipeline\research-pipeline
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Modelul de embeddings (`minishlab/potion-multilingual-128M`, ~530 MB) se descarca o singura
data in `.models\hf` la prima rulare. Fara el, motorul foloseste un fallback lexical (mai slab
la relevanta conceptuala) si o spune in raport.

SearXNG ramane optional (Docker, vezi README). Fara el, motorul foloseste sursele academice,
Agent Reach si dataseturile importate.

## Fluxul de lucru

```powershell
# 1. cercetarea (implicit: tinta 500 de rezultate brute, fara plafon maxim)
.\.venv\Scripts\python.exe research.py deep "home battery storage" --objective "Merita o baterie acasa in 2027?"

# optional: plan de subdirectii de la ChatGPT/Claude
.\.venv\Scripts\python.exe research.py plan-prompt "home battery storage" > plan_prompt.txt
.\.venv\Scripts\python.exe research.py deep "home battery storage" --plan plan.json

# optional: intai Reddit, apoi restul surselor; proportia bugetului pe grupuri
.\.venv\Scripts\python.exe research.py deep "home battery storage" --reddit-first --mix reddit=2,web=1,academic=1

# 2. reluare dupa intrerupere / extindere dupa oprire la buget
.\.venv\Scripts\python.exe research.py resume 3
.\.venv\Scripts\python.exe research.py status 3

# 3. evaluare LLM -- OBLIGATORIE pentru rezultatul final (altfel raportul e PRELIMINAR)
#    automat, prin abonamentul tau (fara API platit): screening -> evaluare -> sinteza
.\.venv\Scripts\python.exe research.py llm-run 3 --via codex     # ChatGPT (Codex CLI)
.\.venv\Scripts\python.exe research.py llm-run 3 --via claude    # Claude (Claude Code CLI)
.\.venv\Scripts\python.exe research.py llm-run 3 --via codex --check   # doar test
#    sau manual (dus-intors), aceleasi loturi:
.\.venv\Scripts\python.exe research.py llm-export 3 --task screen
.\.venv\Scripts\python.exe research.py llm-export 3 --task review
#    lipesti out\deep\run3_...\llm\review_01.md in ChatGPT/Claude, salvezi raspunsul
.\.venv\Scripts\python.exe research.py llm-import 3 review_01.answer.md review_02.answer.md
.\.venv\Scripts\python.exe research.py llm-export 3 --task synthesis
.\.venv\Scripts\python.exe research.py llm-import 3 synthesis_01.answer.md

# 4. auditul respingerilor automate
.\.venv\Scripts\python.exe research.py audit sample 3 --n 30
#    completezi coloana verdict in CSV (correct / false_reject / unsure)
.\.venv\Scripts\python.exe research.py audit import 3

# 5. export
.\.venv\Scripts\python.exe research.py export 3 --to all
```

Optiunile globale (`--db`, `--out`, `--embeddings auto|model2vec|lexical`) se pun INAINTE de
comanda: `research.py --db alt.db status`.

## Import de dataseturi externe (D1)

```powershell
.\.venv\Scripts\python.exe research.py import export_reddit.json --run 3 --label reddit-oficial
.\.venv\Scripts\python.exe research.py import date.csv --map url=link --map text=comment_text
.\.venv\Scripts\python.exe research.py deep "tema" --import posts.jsonl --import comments.jsonl
```

- Formate: JSON (lista, `{"data": [...]}`, Listing Reddit cu arbore de raspunsuri), JSONL, CSV/TSV.
- Campuri recunoscute automat: url/permalink, title, selftext/body/text/content, author,
  created_utc/date, id, parent_id/link_id, kind (t1 = comentariu, t3 = postare).
- Comentariile pastreaza legatura cu postarea (`comment_of`).
- Fisierul original se pastreaza integral in baza de date; fiecare document retine randul sursa.
- Foloseste doar date obtinute prin mijloace autorizate (export oficial, API cu acces aprobat,
  arhive cu licenta). Scorul/upvote-urile se pastreaza ca metadate, dar NU intra in evaluare.

## `--reddit-first` si `--mix`

- `--reddit-first`: inainte de celelalte surse ruleaza o faza Reddit (cautarea publica Agent
  Reach si `site:reddit.com` prin SearXNG) pe toate celulele subdirectie x intentie, o proceseaza,
  apoi adauga **planul independent** (aceleasi sabloane ca fara Reddit, nimic preluat de pe
  Reddit) si un numar **plafonat** de cautari care **verifica** in alte surse (dovezi, critici)
  temele ridicate pe Reddit. Plafonul: `reddit_guided_share = 0.3` din cautarile de dupa faza
  Reddit; restul de 70% raman independente de concluziile comunitatii.
- `--mix reddit=2,web=1,academic=1`: imparte bugetul de cautari intre grupuri (reddit, web,
  academic, video, code) dupa ponderi; 0 opreste un grup. Grupul cel mai ramas in urma fata de
  pondere ruleaza primul. Cand un grup isi epuizeaza cautarile, bugetul trece la celelalte.
  Valorile implicite sunt in `[mix]` din profil. Saturatia se masoara pe fiecare grup: cercetarea
  se opreste ca saturata doar cand toate grupurile active sunt saturate.
- Reddit nu se descarca direct: Reddit blocheaza citirea firelor fara cont/token (verificat
  12-12 cu Agent Reach), iar motorul nu ocoleste blocarea. Continutul vine din fragmentele de
  cautare si din importurile autorizate (`--import`).

## Scorul final si validarea

- Cele trei axe raman separate (relevanta, credibilitate, valoare informationala). Scorul de
  ordonare/selectie e conditionat de relevanta (`[score]` in profil):
  `additive` (vechi) | `multiplicative` (total x (relevanta/100)^k) | `gate` (sub prag =
  eliminata) | `gate_multiplicative` (implicit: prag 50, k=1).
- Relevanta folosita la scor e graduala: jumatate calibrata absolut (peste nivelul de fond),
  jumatate pozitia sursei intre nivelul de fond si cele mai relevante surse ale cercetarii.
- Dovezile de acoperire depind de tipul sursei: rezultate de cercetare (academic), experienta
  directa concreta (forum, Q&A), specificatii (documentatie, producator), fapte atribuite
  (stiri). Cifrele singure nu sunt dovada. Niciun tip nu e favorizat automat.
- **Validare**: raportul si `status` arata `VALIDAT` doar dupa evaluarea LLM pe cel putin 90%
  din primele `review_top` surse selectate si o sinteza cu concluzii sprijinite de citate
  verificate; altfel `PARTIAL` sau `PRELIMINAR` (`[llm] required_for_final`).

## Filtrare "doar gunoi", screening LLM si reranker

Filtrele locale nu mai decid ce e relevant; elimina doar ce e evident fara legatura.

1. **Prefiltru** (titlu + fragment) si **filtru pe continut** resping o sursa doar daca
   AMBELE semnale spun "gunoi": nu contine termenii subiectului (nici macar un termen din
   obiectiv) SI relevanta semantica e sub prag (`[screen] junk_*`). Fragmentele goale si
   forumurile nu se resping niciodata din fragment. Ce e incert ramane, marcat `ambigu`.
   Calibrare (bench/filter_rule.py, doar temele de calibrare): 95-100% din respingerile
   gresite etichetate sunt recuperate; pe temele noi, 16/16. Pretul: majoritatea surselor
   respinse inainte ajung acum la screening (~100-180 in plus pe cercetare).
   `filter_mode = "legacy"` revine la pragurile vechi, eliminatorii.
2. **Promovare**: doar paginile de produs/magazin si promovarea flagranta se resping; un
   articol cu linkuri de afiliere doar coboara in scor si devine `ambigu`.
3. **Reranker local** (MiniLM, 0,12 GB, CPU; `[rerank]`): ordoneaza sursele pentru screening,
   cele mai probabil utile primele. NU elimina nimic. Pe Android lipseste (fara fastembed),
   ordinea ramane dupa relevanta.
4. **Screening LLM** (`llm-run --task screen`, inclus in `all`): pentru fiecare sursa ramasa,
   titlu + cel mai relevant pasaj (~130 tokeni) -> `yes` / `maybe` / `no`. `no` e o respingere
   in etapa `llm`, reversibila prin audit. Urmeaza re-scor si re-selectie, apoi evaluarea
   aprofundata doar pe sursele selectate.
5. **llm-run**: foloseste CLI-ul Codex (vine cu aplicatia Codex, contul ChatGPT) sau Claude
   Code (vine cu aplicatia Claude; o singura autentificare: `claude.exe auth login`). Fiecare
   lot si raspuns se salveaza in `out\deep\runN\llm\` (`screen_01.md` ->
   `screen_01.answer.md`); o rulare intrerupta se reia fara a retrimite loturile deja
   raspunse. Consumul (tokeni, timp) se afiseaza si se pastreaza in baza.
   `[llm] codex_effort = "low"` face Codex mult mai rapid la screening.

## Ce face fiecare etapa

| Etapa | Ce face |
|---|---|
| Plan | Subdirectii (automat din valul de explorare, date de tine cu `--subtopic`, sau plan LLM) x 7 intentii: privire generala, recomandari, experiente directe, opinii profesionale, critici, comparatii, dovezi. Query-urile aproape identice semantic sunt eliminate. Fiecare sursa primeste doar intentiile potrivite (ex. Reddit: experiente, recomandari, critici). |
| Descoperire | SearXNG, OpenAlex, arXiv, Semantic Scholar, Crossref (fara cheie, fara email), Agent Reach (Reddit, YouTube, GitHub), Exa/Tavily doar daca ai cheie. Rezultatele brute se pastreaza cu payload-ul original. |
| Filtrare | "Doar gunoi": local se respinge doar ce nu are nici termenii subiectului, nici relevanta semantica; restul ramane (incertul = `ambigu`) si decide screeningul LLM (vezi sectiunea de mai sus). Duplicate exacte, aproape identice (MinHash), redundante semantic (pe pasaje). |
| Extragere | HTML integral cu comentarii (trafilatura), PDF (pypdf), subtitrari YouTube (Agent Reach / yt-dlp), GitHub. Status complet / partial / esuat / omis, cu motiv. Raspunsul original se pastreaza comprimat. |
| Dependente | Surse copiate sau derivate (text comun), linkuri intre surse, citari academice. Sursele cu aceeasi origine conteaza o singura data la independenta si la acoperire. |
| Scor | Trei scoruri separate (relevanta, credibilitate, valoare informationala) + total pe 100 cu ponderile tale. Criterii adaptate tipului de sursa (academic, forum, Q&A, video, cod, documentatie, stiri, comercial). Popularitatea nu intra nicaieri. |
| Selectie | MMR: fiecare sursa noua trebuie sa aduca informatie noua; penalizare adaptiva pe domeniu (fara plafonul fix de 8). |
| Acoperire | Matrice subdirectie x intentie: surse, origini independente, grupuri conceptuale, valoare informationala medie. Intentia se deduce din continut. |
| Iterare | Lacune -> query-uri noi; cautari deliberate de contradictii; snowballing (linkuri + referinte OpenAlex); oprire la acoperire, saturatie sau buget. |
| Oprire | `completed`, `completed_saturated` = FINALIZATA. `saturated_with_gaps`, `no_queries_left`, `budget_*`, `blocked`, `interrupted` = OPRITA, cu lacunele ramase listate. |

## Profiluri (ponderi adaptate domeniului)

Copiaza `rengine/profiles/default.toml` (ex. `medical.toml`), pune `extends = "default"` si
schimba doar ce difera: ponderile, ajustarile pe tip (`[weights.by_type.forum]`), timpul de
injumatatire al actualitatii, pragurile, sursele. Ponderile se normalizeaza automat la 100.

```powershell
.\.venv\Scripts\python.exe research.py deep "tema" --profile medical
```

## Ce se pastreaza (research.db)

Rulari (cu configuratia folosita), query-uri, rezultate brute + payload original, surse,
documente (text + raspuns original comprimat + metadate + linkuri), decizii de filtrare cu
motiv, evaluari pe criterii (euristic si LLM separat), selectia, relatii intre surse,
afirmatii cu citat exact si verificarea lui, concluzii si legaturile lor, auditul, acoperirea
pe iteratii, evenimente (blocari, dezactivari). O cercetare noua reutilizeaza documentele
existente si le reevalueaza relevanta pentru noul obiectiv.

## Exporturi (out\deep\runN_tema\)

- `github\`: `report.md` (palnie, acoperire, clasamente pe categorii si pe axe, observatii /
  opinii / dovezi / concluzii separate, contradictii, dependente, limitari, audit),
  `sources.csv/jsonl`, `rejected.csv`, `coverage.csv`, `claims.jsonl`, `conclusions.jsonl`,
  `relations.csv`, `queries.csv`, `funnel.json`
- `chatgpt\part_NN.md`: parti de ~8.000 de tokeni; nicio sursa taiata sau pierduta
- `claude\batch_NN.md`: loturi de ~50.000 de tokeni cu etichete XML si index
- `llm\review_NN.md`, `llm\synthesis_NN.md`: loturile pentru evaluarea dus-intors

## Teste

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

`tests\test_components.py` testeaza fiecare componenta izolat; `tests\test_e2e.py` testeaza
fluxul complet pe un web simulat (inclusiv intrerupere + reluare, buget, blocaje, reutilizare,
LLM dus-intors, audit, comenzile v1 si CLI-ul).

## Limitari cunoscute

Vezi sectiunea de limitari din `docs\RAPORT-IMPLEMENTARE.md`.
