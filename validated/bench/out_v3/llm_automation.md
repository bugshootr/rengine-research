# Automatizarea evaluării LLM fără transferuri manuale (investigație, 2026-12-12)

Acum: `llm-export` scrie loturi `.md`, utilizatorul le lipește în ChatGPT/Claude, salvează
răspunsurile, apoi `llm-import`. La 1.000 de surse înseamnă ~40 de lipiri (vezi `llm_cost.md`).

## Ce există pe calculator
| unealtă | stare | cont / cost |
|---|---|---|
| Codex (aplicația desktop) | instalată și logată (`%USERPROFILE%\.codex`); CLI-ul `codex` NU e în PATH; Node/npm nu sunt instalate | planul ChatGPT, fără API plătit |
| Claude Code (aplicația desktop, sesiunea aceasta) | funcționează; CLI-ul `claude` NU e în PATH | planul Claude, fără API plătit |

## Variante (de la cea mai simplă)
1. **Claude Code în sesiune (merge azi, fără instalări).** Motorul scrie loturile; o sesiune
   Claude Code le citește, scrie `review_NN.answer.md` lângă ele, apoi rulează `llm-import`.
   Fără copy-paste. Consumă din planul Claude. Așa se face evaluarea LLM a temelor de validare.
2. **Comandă nouă `research.py llm-run <id> --task review|synthesis --via claude|codex`.**
   Pentru fiecare lot: pornește CLI-ul în mod neinteractiv cu lotul pe stdin, salvează
   răspunsul, verifică JSON-ul (o reîncercare cu mesajul de eroare dacă nu se parsează), apoi
   importă. Reia de unde a rămas (loturile deja importate sunt sărite), respectă limitele de
   utilizare (pauză și reluare la „rate limit”).
   - Claude Code headless: `claude -p --output-format json` (prompt pe stdin).
   - Codex: `codex exec` cu promptul pe stdin și `--output-last-message <fișier>`.
   Ambele folosesc contul tău (abonament), nu chei API. **Necesită instalarea CLI-ului**
   (descărcare: Node.js + pachet npm, sau binarul oficial) — doar cu acordul tău; opțiunile
   exacte se verifică după instalare.
3. API-uri plătite (OpenAI/Anthropic API) — excluse fără aprobarea ta.

## Recomandare
Varianta 1 acum (validare), apoi varianta 2 cu Claude Code sau Codex, după ce aprobi instalarea
CLI-ului. Screeningul LLM (titlu + pasaj scurt, ~300–400 de surse pe lot) face ca 1.000 de
surse să însemne ~3 apeluri de screening + ~25–35 de evaluare aprofundată, toate automate.
