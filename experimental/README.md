# Research pipeline: SearXNG local + segmente pentru ChatGPT

Strange minimum N surse web distincte (implicit 500) dintr-un singur prompt,
le filtreaza si le ordoneaza, apoi le imparte automat in parti gata de lipit in ChatGPT.
Cost: 0 lei. Ruleaza pe calculatorul tau.

> **Nou in v2:** comanda `deep` face cercetare aprofundata iterativa (plan pe subdirectii,
> surse academice, Reddit/YouTube/GitHub prin Agent Reach, import de dataseturi, extragere
> integrala, duplicate si dependente, scor pe 3 axe, acoperire, contradictii, baza de dovezi,
> reluare, export pentru ChatGPT/Claude/GitHub). Vezi **docs/MOTOR-V2.md**.
> Comenzile de mai jos (`run`, `copy`, `queries-prompt`) functioneaza exact ca inainte.

## 1. Instalare (o singura data)

Ai nevoie de Docker si Python 3.10+.

```bash
cd research-pipeline
echo "SEARXNG_SECRET=$(openssl rand -hex 32)" > .env
docker compose up -d
pip install -r requirements.txt
```

Verificare: deschide http://localhost:8888 in browser. Trebuie sa vezi pagina de cautare SearXNG.

Daca containerul nu porneste (`docker logs searxng`) si logul se plange de un nume de motor,
sterge blocul acelui motor din `searxng/settings.yml` si ruleaza `docker compose restart`.

## 1b. Instalare pe Android (Termux, fara calculator)

Neverificat pe un telefon real. Daca un pas da eroare, trimite ultimele linii.

1. Instaleaza din **F-Droid** (nu din Play Store): **Termux** si **Termux:API**.
2. Pune `research-pipeline-android.zip` in Download pe telefon.
3. In Termux:
   ```bash
   termux-setup-storage            # accepti permisiunea de fisiere
   pkg install -y unzip
   cd ~ && unzip ~/storage/downloads/research-pipeline-android.zip
   bash ~/research-pipeline/termux/install.sh
   ```
4. Pornesti SearXNG (lasi sesiunea deschisa):
   ```bash
   bash ~/research-pipeline/termux/start-searxng.sh
   ```
5. Glisezi din marginea stanga -> **New session**, apoi:
   ```bash
   cd ~/research-pipeline
   python research.py run "tema ta" --min 100 --delay 5
   python research.py copy out/<folderul_rularii>
   ```
   `copy` pune fiecare parte in clipboard-ul telefonului; treci in ChatGPT, lipesti,
   revii in Termux si apesi Enter pentru urmatoarea.

Pe Wi-Fi acasa telefonul iese pe acelasi IP ca routerul; pe date mobile Google
blocheaza mai repede. Daca Android opreste Termux, scoate-l din optimizarea bateriei
(Setari -> Aplicatii -> Termux -> Baterie -> Fara restrictii).

## 2. Folosire

```bash
# 500 de surse (implicit)
python research.py run "local LLM inference on consumer GPUs"

# alegi minimul de surse si intrebarea finala pentru ChatGPT
python research.py run "credit ipotecar Romania" --min 300 --lang ro \
  --question "Merita refinantarea unui credit ipotecar in 2027?"

# cu extrase de text din pagini (mai mult context, mai multe parti)
python research.py run "tema" --min 200 --fetch-text
```

La final primesti un folder `out/<data>_<tema>/` cu:

- `results.csv` si `results.json`: toate sursele, cu scor, domeniu, motoare, fragment
- `chatgpt/part_01.md`, `part_02.md`, ...: partile pentru ChatGPT

## 3. Lipirea in ChatGPT

```bash
python research.py copy out/2026-12-11_163000_tema
```

Copiaza partea 1 in clipboard, tu o lipesti in ChatGPT, apesi Enter, urmeaza partea 2 si tot asa.
Daca te opresti, reiei cu `--start 4`.

Doua moduri (`--mode`):

- `summarize` (implicit, recomandat): ChatGPT extrage punctele importante din fiecare parte,
  cu citari [numar], iar la ultima parte combina tot si raspunde la intrebare. Merge si cand
  totalul depaseste ce poate tine ChatGPT in memorie intr-o conversatie.
- `collect`: ChatGPT doar confirma primirea partilor si raspunde abia la final.
  Mai rapid, dar la sute de surse e posibil sa "uite" partile de la inceput.

## 4. Query-uri mai bune cu ChatGPT (optional, recomandat)

Scriptul genereaza singur variatii (modificatori, `site:reddit.com`, pagini 2-3, sugestii SearXNG).
Pentru teme de nisa, query-urile scrise de ChatGPT dau surse mai diverse:

```bash
python research.py queries-prompt "tema ta" -n 40
# lipesti textul in ChatGPT, salvezi raspunsul in queries.txt
python research.py run "tema ta" --queries-file queries.txt
```

## 5. Optiuni utile

| Optiune | Implicit | Ce face |
|---|---|---|
| `--min` | 500 | numarul minim de surse |
| `--question` | tema | intrebarea finala pusa in ultima parte |
| `--chunk-tokens` | 8000 | marimea unei parti; scade la 5000 daca ChatGPT taie mesajul |
| `--chunk-max-sources` | 100 | maxim surse per parte |
| `--max-per-domain` | 8 | cate surse maxim de pe acelasi site (diversitate) |
| `--min-keyword-hits` | 1 | cate cuvinte din tema trebuie sa apara in rezultat; 0 = fara filtru |
| `--max-queries` | 120 | plafon de query-uri per run |
| `--delay` | 4 | secunde intre query-uri; mareste-l daca te blocheaza des |
| `--lang` | en | limba variatiilor automate (en sau ro) |
| `--categories` | general,science,news | categoriile SearXNG folosite |
| `--block` | | domenii de exclus, separate prin virgula |
| `--fetch-text` | oprit | descarca pagini si adauga extrase (nu pentru Reddit si retele sociale) |

## 6. Blocari

- Linia fiecarui query arata `motoare cu probleme: google` cand un motor te refuza.
  SearXNG il pune pe pauza (o ora pana la o zi) si continua cu restul.
- Dupa 3 raspunsuri goale la rand, scriptul face pauza (90s, 180s, 270s), apoi se opreste
  cu ce a strans.
- Rezultatele raman in cache 72 de ore (`.cache/searx`), deci un re-run pe aceeasi tema
  nu mai trimite cereri.
- Statistici pe motoare: http://localhost:8888/stats

## 7. Reddit

Accesul direct (API, `.json`) e inchis de Reddit. Sursele Reddit intra prin cautari
`site:reddit.com` pe motoarele generale: primesti titlul, URL-ul si fragmentul afisat de
motorul de cautare, fara thread-ul complet.
