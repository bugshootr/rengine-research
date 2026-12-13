# H03 Numbered Topic Pack (experimental)

Derivat din H03 Topic Pack, aceleași 41 de loturi, 8.398 de înregistrări și 481 de discuții. 36.150 de segmente numerotate global, alocate în ordinea source_line. Nicio eliminare de conținut. Segmentele sunt aproximări ale propozițiilor/paragrafelor, nu afirmații atomice; segmentarea poate separa abrevieri sau fraze. Păstrează toate segmentele necesare pentru susținerea unei afirmații. 3.819.158 B → 4.097.252 B în textele destinate modelului (+7,28%). Arhiva include și originalele pentru resolver, nu le furniza simultan modelului ca text de interpretat.

- `batches/`: texte numerotate; `originals/`: texte neschimbate și offseturi originale.
- `source-index.jsonl`: indexul Topic Pack neschimbat; offseturile se referă EXCLUSIV la `originals/`, nu la textul numerotat.
- `pointer-index.jsonl`: fiecare rând `[pointer,R_id,field,start,end]`; offseturi relative la corp/titlu original, Python Unicode codepoints, interval semi-deschis.
- `resolve.py`: verifică integritatea lotului, pointerii, stările înregistrărilor și reconstruiește dovezi exacte și proveniență.
- `google-discovery-ledger.csv`: registru Google, nu textul integral al paginilor.

Reluare: folosește checkpointurile reale; nu te baza pe progresul presupus. Pentru un lot, citește `PROMPT.md`, redactează răspunsul JSON și validează: `python resolve.py . response.json resolved.json --processed-ids processed.json`. `processed.json` este o listă JSON de ID-uri Rxxxx confirmate în checkpoint; dacă nu există înregistrări finalizate, omite argumentul. O înregistrare procesată anterior poate fi citată ca sursă contextuală, dar nu este numărată ca progres nou. `missing`/`pending` nu sunt procesate. Dacă resolverul raportează erori, nu accepta lotul înainte de corecție. Validarea este mecanică, nu recall semantic. Nu schimba schema checkpointurilor existente fără migrare verificată.

Testul precedent (24 de înregistrări) sugerează output mai mic și viteză mai bună, dar nu este independent. Diagnosticul extins (55) nu oferă cronometrare A/B comparabilă; vezi arhiva de comparație. Metoda trebuie evaluată în conversații Instant separate, pe aceleași date, și comparată semantic. Nu se declară întregul corpus analizat. Nu se modifică snapshoturile, motorul sau repository-ul. Date private, nu publica fără acord.
