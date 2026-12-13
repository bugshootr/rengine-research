# H02 — complete URL access-attempt audit
2026-12-13 | Owner requested verification of every URL from both CSV exports, after B3. B0–B3 preserved.
Inputs: Google 101 rows and Scholar 148 rows, 249 total, 247 destination keys after stripping tracking duplicates G100→G005 and G101→G007. No secondary pdf_url values populated. Actual current-turn web open requests: 242 for 236 distinct destinations (six retries for omitted initial tool responses); 10 restricted Facebook/Reddit URLs checked only via indexed search attempts, no exact matching result observed; S142 not opened because filename includes a confidentiality designation. No bypass or paid APIs.
## Results
|Status|Google|Scholar|Total|
|---|---:|---:|---:|
|Identifiable matching destination/title|38|24|62|
|Accessible, export title inconsistent (G002)|1|0|1|
|Open returned tool accessibility error|45|118|163|
|Challenge/access denied/empty document response|5|5|10|
|Restricted direct access, indexed search unresolved|10|0|10|
|Duplicate tracking-only destination|2|0|2|
|Confidential filename, not accessed|0|1|1|
|Total|101|148|249|
21 of the 173 direct errors/blocks had publication/page identity recovered through additional indexed or alternate-source results (5 Google, 16 Scholar, some are publication aliases). 84 rows with identifiable actual destination/publication (63 readable destination pages including G002 +21 recovered, excludes tracking duplicate rows). This is not a full-text verification rate. The remaining 152 direct-access failures have no additional identity confirmation in this audit; do not infer invalidity, deletion, or HTTP status code from a web-tool error. Restricted URLs and confidential item remain separately unresolved.
Seven PDF title-page screenshot attempts: BAPCo succeeded, six failed; other PDF titles identified from extracted headers. No figure-level inference based on failed screenshots. CSV H02-audit-249-linkuri.csv delivered in conversation, containing original title/URL, tested URL, status, tool refs, retry history, alternative source and notes for every row. It is not stored in repo in full. 
## Per-row dispositions
A = matching readable destination; M = title mismatch; E = access error; B = block/empty; R = restricted search unresolved; D = tracking duplicate; C = confidential excluded.
Google G001..G020: E M E R A R A A E A E E B A E A A E A E
Google G021..G040: E E E E E R E A E A A E E R R E R R E A
Google G041..G060: R A A R A E A E A E E A E A B E E E B A
Google G061..G080: E E E E A A E E R A B A A E A E A A E E
Google G081..G101: A A A E A E E E A E A E A E B E A A A D D
Scholar S001..S020: E E E E E E A E A E E E E E E A E E A E
Scholar S021..S040: E E B E E E E E E E E E E E E A E E E E
Scholar S041..S060: E E E E A E E E A A E A E B E E E A E E
Scholar S061..S080: A E E E E E A A E E E E E E E A E E E A
Scholar S081..S100: B B A E E A E E E E A E E E E E E A E E
Scholar S101..S120: E A E E E E E E E B E E A A E E E A E E
Scholar S121..S140: A E E E E E E E E E E E E E E E E E E E
Scholar S141..S148: E C E E E E E E
Alternate identity confirmations: G003 HP official indexed; G022 and S093 same ScienceDirect article S0378775318307262; G027/G059/S139 RSC Advances d5ra03735b; G061 Woody et al. indexed S2352152X19314227; S001 MDPI 11/4/127; S003 DBLP KimPCC14; S005 ScienceDirect S0378775325006007; S010 RSC d5ee06439b; S022 MDPI 12/19/4105; S031 TU Berlin repository thesis da669915-5951-4312-8142-7a941cbe312a; S034 MDPI 8/10/169; S077 IEEE indexed 10127965; S078 MDPI 13/5/178; S089 MDPI 10/7/220; S094 IEEE 9018113; S099 ScienceDirect S0378775326007251 (indexed text explicitly confirms H01 numeric finding); S125 AIP 12/3/031320; S134 IEEE 10415967. Source aliases not new independent evidence.
## Additional evidence review
S098 abstract from publisher (https://link.springer.com/article/10.1007/s13369-025-10801-x): six NCM pouch cells aged via three different driving/current profiles; at matched 90% SoH, distinct thermal distributions appeared. Useful supporting evidence that identical remaining capacity does not guarantee identical heat behavior. Automotive protocols, not laptop-specific, not yet admitted as a distinct unit.
S118 (https://doi.org/10.1016/j.energy.2017.12.144): original abstract reports relationship between active material loss, lithium inventory loss and changing coulombic efficiency; diagnostics, not direct intervention result. S102 arXiv https://arxiv.org/abs/2512.15440: model of internal material reservoirs; design intervention outside owner question. G089 Jarrod's Tech https://jarrods.tech/why-playing-games-on-laptop-battery-power-is-bad-in-my-opinion/: practitioner testing descriptions confirm gaming performance can drop on battery; no controlled battery longevity comparison. Independent complementary search located 2019 study on 152 discarded notebook packs/1034 cells https://www.sciencedirect.com/science/article/pii/S2352152X18308399; indexed author text only, direct open and find failed; second-life selection, not evidence comparing charging interventions. S099 numerical result rechecked via publisher indexed text, agrees with B3 H01. No new score claimed, no frozen report changed. 
## Remaining limitations
This is exhaustive coverage of the supplied URL rows for access-attempt dispositions, not a full-text audit or independent evaluation of all publications. Only 21 failed direct rows were recovered via targeted fallback search; remaining inaccessible rows not all individually searched by title in this turn. Future work could prioritize unresolved material by relevance; no new user batch or quota required. Earlier B3 remains exploratory due to comparator exposure. No engine changes.