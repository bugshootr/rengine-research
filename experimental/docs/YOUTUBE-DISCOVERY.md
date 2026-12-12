# Descoperirea video (EXPERIMENTAL, numai in versiunea keep-all) - 2026-12-12

## Cauza
Agent Reach limitat de YouTube -> pauza fixa de 1 h, cererile din pauza numarate ca esecuri ->
sursa oprita dupa 5 -> 0 videoclipuri. SearXNG nu cerea categoria `videos`.

## Ce s-a schimbat
- `searxng:videos`: a doua cale de descoperire (intentiile overview, experiences).
- `bing videos` exclus (`searxng_video_exclude`): ce aducea doar el erau colinde, anime, sobe.
- Limita de ritm: Retry-After / "Wait N seconds" respectat intocmai; fara indiciu 60, 120, 240 s,
  plafon 1 h. Query-ul ramane `pending`; pauza se pastreaza in baza, intre rulari.
- Erori temporare: 3 incercari. Refuzuri (403, CAPTCHA): sursa oprita, nu se reincearca singura.
- Subtitrari: 5 s intre cereri; la prima limita nu mai cere nimic, nu trece pe alt client;
  cele amanate se reiau dupa pauza.
- O rulare cu query-uri amanate se termina `discovery_deferred`, nu "completa".
- `research.py discover <run_id>` reia descoperirea si extragerea, fara LLM.
- Raport si `status`: pe sursa si origine; video: descoperite / subtitrari cerute / obtinute /
  transcript utilizabil (>= 100 cuvinte) / fara subtitrari / amanate / esuate / necerute.
- Fara dependinte noi. Versiunea validata si arhivele vechi: neschimbate.

## Masurat (aceleasi query-uri pe ambele cai, fara LLM)
Prima rulare, cu `bing videos` inclus (videoclipuri unice):

| Subiect | query-uri | Agent Reach | SearXNG | comune | total | timp AR / SearXNG | erori |
|---|---|---|---|---|---|---|---|
| heat pumps | 8 | 63 | 614 | 46 | 631 | 50 s / 31 s | 0 |
| creatine | 9 | 46 | 379 | 43 | 382 | 54 s / 35 s | 0 |
| music theory (beats) | 10 | 94 | 713 | 48 | 759 | 58 s / 39 s | 0 |

Inainte: 0 videoclipuri la heat pumps si creatine. Duplicare in interiorul unei cai (rulare 1):
AR 21% / 49% / 6% din rezultatele brute, SearXNG 29% / 47% / 27%.

Rulare 2 (repetare), configuratia finala (fara `bing videos`), relevanta pe esantion:

| Subiect | Agent Reach | relevante AR (est.) | doar SearXNG | relevante doar SearXNG (est.) | +partiale |
|---|---|---|---|---|---|
| heat pumps | 110* | - | 399 | ~106 (27%) | ~186 |
| creatine | 44 | ~23 | 221 | ~66 (30%) | ~199 |
| music | 95 | ~67 | 497 | ~348 (70%) | ~381 |

Relevanta AR din rulare 1 (40 pe subiect): heat pumps 13 relevante + 13 partiale, creatine 21+19,
music 28+11. *110 la heat pumps in rulare 2 includ si rezultatele AR pastrate din baza copiata.
Etichetele sunt ale modelului, din titlu si fragment, esantion mic (30-40): estimari, nu masuratori.

Refuzuri permanente la fiecare query (raman oprite): google videos (CAPTCHA), duckduckgo videos
(access denied), vimeo (eroare HTTP).

## Subtitrari
7 cerute la heat pumps: 2 transcripturi (596 si 2361 cuvinte), apoi limita; restul 5 amanate,
niciun alt client incercat. Creatine si music: necerute.

**Corectie:** ora de pauza nu a fost ceruta de YouTube. Agent Reach opreste singur canalul YouTube
(cautare si subtitrari) 3600 s dupa o limita (`~/.agent-reach/state.json`). "Reluarea dupa 60 s"
a fost refuzata de Agent Reach fara sa ajunga la YouTube. **Reluarea reusita dupa o limita este
verificata doar in teste.**

## Pauze comune intre rulari
- `~/.rengine/cooldowns.db`, pe (context de acces, serviciu); valabile pentru orice baza, rulare sau
  copie a motorului experimental. Context: `sources.access_context` ("default"); schimba-l daca
  schimbi reteaua sau conturile. Alt loc: `shared_state_dir` sau `RENGINE_STATE_DIR`.
- YouTube = un singur serviciu (cautare + subtitrari). La limita fara Retry-After prin Agent Reach:
  cel putin 3600 s. Cu Retry-After / "Wait N": exact atat. O pauza nu se scurteaza niciodata.
- In pauza, cererile raman `pending`; `searxng:videos` nu mai foloseste motorul `youtube`
  (verificat live: doar brave.videos, dailymotion, sepiasearch).
- `status` arata pauzele active. Versiunea validata nu foloseste aceasta stare.
- Limita: doua procese pornite simultan pot trimite cate o cerere inainte ca prima limita sa fie scrisa.
- 80 teste OK.

## Deschis
- Descoperirea video e larga, dar obtinerea subtitrarilor e acum limita reala.
- ~30% relevante la heat pumps/creatine din surplusul SearXNG: screening-ul trebuie sa le triaze.
- Nu s-a masurat efectul asupra unui raport complet (fara Codex).
