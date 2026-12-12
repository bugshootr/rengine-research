# Raport de cercetare #1: creatine cognitive performance

- Obiectiv: Does creatine supplementation improve cognitive performance in healthy adults, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PARTIAL VALIDAT: evaluarea LLM nu acopera inca sursele selectate sau lipseste sinteza. Rezultatele sunt PRELIMINARE. — review LLM pe 187/220 surse selectate, 9 concluzii, 406 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0+keepall.experimental, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 809 |
|   din cautari | 809 |
|   din snowballing | 0 |
| surse distincte | 484 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 461 |
| extrase (complet / partial / esuat / omis) | 133 / 9 / 75 / 33 |
| analizate (evaluate pe grila) | 220 |
|   evaluate si de LLM | 187 |
| retinute | 220 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:gunoi_fragment: 23, llm:llm_no: 14, dedup:duplicat_exact: 11, dedup:aproape_identic: 3, dedup:redundant_semantic: 2

Starea surselor: reviewed=187, pending_review=14, pending_screen=19, rejected=53, not_fetched=211 (lista completa: sources_state.csv). Sursele in asteptare sunt retinute, dar nu au fost evaluate si nu contribuie la concluzii.

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| creatine cognitive performance | LIPSA 0ind/0conc | OK 36ind/33conc | OK 26ind/26conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 68ind/68conc |
| creatine supplementation | slab 2ind/2conc | OK 16ind/16conc | OK 39ind/38conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 10ind/9conc | OK 35ind/36conc |
| supplementation increases brain | OK 4ind/4conc | OK 3ind/3conc | LIPSA 0ind/0conc | OK 11ind/11conc | OK 10ind/10conc | OK 21ind/22conc | OK 69ind/61conc |
| brain health | LIPSA 0ind/0conc | OK 23ind/23conc | OK 16ind/16conc | OK 4ind/4conc | slab 1ind/1conc | OK 4ind/4conc | OK 15ind/13conc |
| creatine monohydrate | slab 1ind/1conc | OK 4ind/4conc | OK 12ind/10conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 4ind/4conc | OK 5ind/5conc |
| muscle growth | OK 5ind/5conc | slab 2ind/2conc | OK 7ind/5conc | OK 6ind/5conc | slab 2ind/2conc | OK 12ind/12conc | OK 39ind/35conc |
| healthy adults | LIPSA 0ind/0conc | OK 5ind/5conc | OK 20ind/19conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 14ind/14conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 40.2 | 61 | 72 | 60 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 2 | 60.0 | 82 | 76 | 62 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 3 | 74.7 | 93 | 84 | 65 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 4 | 48.5 | 68 | 77 | 64 | academic | [Creatine supplementation with specific view to exercise/sports ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/) |
| 5 | 58.7 | 88 | 50 | 71 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 6 | 38.8 | 56 | 80 | 67 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 7 | 50.6 | 72 | 75 | 65 | academic | [The Impact of Creatine Supplementation on Physical Performance, Cognit](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) |
| 8 | 73.6 | 96 | 79 | 58 | academic | [Role Of Creatine Supplementation In Enhanching Cognitive Function In T](https://doi.org/10.33005/jdiversemedres.v2i12.289) |
| 9 | 62.9 | 86 | 65 | 72 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 10 | 51.1 | 80 | 56 | 61 | article | [Creatine's Impact on Brain Function and Dopamine](https://neurolaunch.com/creatine/) |
| 11 | 68.0 | 88 | 80 | 66 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |
| 12 | 85.4 | 100 | 89 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 13 | 43.6 | 64 | 75 | 63 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 14 | 84.5 | 100 | 88 | 69 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 15 | 41.0 | 69 | 57 | 54 | article | [Why Creatine Is Suddenly Trending Beyond The Gym](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm) |
| 16 | 73.1 | 92 | 79 | 70 | academic | [Dose-Response of Creatine Supplementation on Cognitive Function in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) |
| 17 | 67.6 | 87 | 80 | 69 | academic | ["Heads Up" for Creatine Supplementation and its Potential Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/) |
| 18 | 73.7 | 87 | 89 | 76 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 19 | 51.9 | 79 | 61 | 61 | article | [Creatine's Brain Benefits: Cognitive Boost and Risks](https://neurolaunch.com/creatine-for-brain-health/) |
| 20 | 38.1 | 59 | 72 | 59 | academic | [HEALTH, FUNCTIONAL AND QUALITY OF LIFE OUTCOMES OF CREATINE SUPPLEMENT](https://doi.org/10.31435/ijitss.3(51).2026.6431) |
| 21 | 65.8 | 89 | 66 | 71 | article | [Creatine and Cognitive Function: The Meta-Analysis Flaw Behind the ...](https://www.4neuroscience.com/articles/creatine-cognitive-function-meta-analysis-methodology-review/) |
| 22 | 60.4 | 84 | 73 | 60 | academic | [Creatine Supplementation and Cognitive Function: Mechanisms, Human Evi](https://doi.org/10.12775/qs.2026.65.74048) |
| 23 | 68.5 | 88 | 80 | 68 | academic | [Effects of Creatine Supplementation on Brain Function and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/) |
| 24 | 82.3 | 97 | 86 | 76 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 25 | 74.0 | 89 | 84 | 77 | academic | [Creatine and cognitive function: Why has physiological plausibility no](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/) |
| 26 | 43.5 | 70 | 66 | 53 | academic | [Creatine in adult health and performance: A literature review](https://doi.org/10.12775/qs.2025.47.66807) |
| 27 | 60.9 | 84 | 74 | 61 | academic | [Beyond the Muscle: Assessing the Efficacy of Oral Creatine Supplementa](https://oadoi.org/10.12775/qs.2026.55.71133) |
| 28 | 58.5 | 88 | 62 | 57 | article | [Single-dose creatine may support cognition in sleep deprivation: Study](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) |
| 29 | 49.0 | 73 | 72 | 57 | article | [The Impact of Creatine Supplementation on Physical Performance ...](https://apcz.umk.pl/QS/article/view/58256) |
| 30 | 50.7 | 67 | 82 | 74 | academic | [Reprogramming brain bioenergetics in depression: an integrative framew](https://doi.org/10.3389/fpsyt.2026.1830803) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 85.4 | 100 | 89 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 14 | 84.5 | 100 | 88 | 69 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 40 | 64.4 | 100 | 66 | 35 | academic | [The effects of creatine supplementation on cognitive performance-a ...](https://pubmed.ncbi.nlm.nih.gov/37968687/) |
| 60 | 55.3 | 100 | 46 | 33 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://www.sciencedirect.com/science/article/pii/S0531556518300263) |
| 73 | 62.6 | 100 | 61 | 36 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pubmed.ncbi.nlm.nih.gov/29704637/) |
| 109 | 62.1 | 100 | 61 | 35 | academic | [Effects of creatine supplementation on memory in healthy ... - PubMed](https://pubmed.ncbi.nlm.nih.gov/35984306/) |
| 129 | 52.3 | 98 | 46 | 28 | academic | [Effects of creatine supplementation on memory in healthy individuals: ](https://academic.oup.com/nutritionreviews/article/81/4/416/6671817) |
| 33 | 82.7 | 98 | 87 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ran](https://oadoi.org/10.1186/s12916-023-03146-5) |
| 24 | 82.3 | 97 | 86 | 76 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 55 | 68.3 | 96 | 67 | 58 | article | [Study finds single high dose of creatine boosts cognitive performance ](https://www.nutraingredients.com/Article/2024/04/03/single-high-dose-of-creatine-boosts-cognition-during-sleep-deprivation/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 71 | 74.0 | 86 | 90 | 79 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) |
| 12 | 85.4 | 100 | 89 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 18 | 73.7 | 87 | 89 | 76 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 14 | 84.5 | 100 | 88 | 69 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 63 | 77.3 | 92 | 87 | 72 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://pdfs.semanticscholar.org/f2c9/9d6548dccca65fba2a7986f5f9f2f0274a44.pdf) |
| 33 | 82.7 | 98 | 87 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ran](https://oadoi.org/10.1186/s12916-023-03146-5) |
| 24 | 82.3 | 97 | 86 | 76 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 53 | 71.7 | 87 | 86 | 75 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://doi.org/10.3390/nu18081192) |
| 42 | 74.2 | 90 | 85 | 72 | academic | [Single dose creatine improves cognitive performance and induces change](https://oadoi.org/10.1038/s41598-024-54249-9) |
| 3 | 74.7 | 93 | 84 | 65 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 71 | 74.0 | 86 | 90 | 79 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) |
| 141 | 58.4 | 80 | 62 | 79 | code | [tokyonocturn/creatine-evidence-review](https://github.com/tokyonocturn/creatine-evidence-review) |
| 25 | 74.0 | 89 | 84 | 77 | academic | [Creatine and cognitive function: Why has physiological plausibility no](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/) |
| 43 | 77.6 | 93 | 84 | 76 | academic | [Effect of Creatine Supplementation on Cognitive Performance ... - Spri](https://link.springer.com/article/10.1007/s41782-026-00380-8) |
| 18 | 73.7 | 87 | 89 | 76 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 85 | 42.5 | 57 | 84 | 76 | academic | [Creatine Supplementation Across Health and Performance Outcomes: An ..](https://www.mdpi.com/2072-6643/18/22/3776) |
| 24 | 82.3 | 97 | 86 | 76 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 53 | 71.7 | 87 | 86 | 75 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://doi.org/10.3390/nu18081192) |
| 30 | 50.7 | 67 | 82 | 74 | academic | [Reprogramming brain bioenergetics in depression: an integrative framew](https://doi.org/10.3389/fpsyt.2026.1830803) |
| 119 | 62.1 | 87 | 61 | 73 | article | [Does Creatine Work for the Brain? Examining Its Effects on Memory, Sle](https://note.com/txksr/n/nda823c4e9419?hl=en) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 40.2 | 61 | 72 | 60 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 2 | 60.0 | 82 | 76 | 62 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 3 | 74.7 | 93 | 84 | 65 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 4 | 48.5 | 68 | 77 | 64 | academic | [Creatine supplementation with specific view to exercise/sports ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/) |
| 6 | 38.8 | 56 | 80 | 67 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 7 | 50.6 | 72 | 75 | 65 | academic | [The Impact of Creatine Supplementation on Physical Performance, Cognit](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) |
| 8 | 73.6 | 96 | 79 | 58 | academic | [Role Of Creatine Supplementation In Enhanching Cognitive Function In T](https://doi.org/10.33005/jdiversemedres.v2i12.289) |
| 11 | 68.0 | 88 | 80 | 66 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 62.9 | 86 | 65 | 72 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 10 | 51.1 | 80 | 56 | 61 | article | [Creatine's Impact on Brain Function and Dopamine](https://neurolaunch.com/creatine/) |
| 15 | 41.0 | 69 | 57 | 54 | article | [Why Creatine Is Suddenly Trending Beyond The Gym](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm) |
| 19 | 51.9 | 79 | 61 | 61 | article | [Creatine's Brain Benefits: Cognitive Boost and Risks](https://neurolaunch.com/creatine-for-brain-health/) |
| 21 | 65.8 | 89 | 66 | 71 | article | [Creatine and Cognitive Function: The Meta-Analysis Flaw Behind the ...](https://www.4neuroscience.com/articles/creatine-cognitive-function-meta-analysis-methodology-review/) |
| 28 | 58.5 | 88 | 62 | 57 | article | [Single-dose creatine may support cognition in sleep deprivation: Study](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) |
| 29 | 49.0 | 73 | 72 | 57 | article | [The Impact of Creatine Supplementation on Physical Performance ...](https://apcz.umk.pl/QS/article/view/58256) |
| 35 | 57.6 | 87 | 67 | 52 | article | [Creatine supplements may boost cognitive performance after poor sleep](https://www.medicalnewstoday.com/articles/creatine-improves-cognitive-performance-sleep-deprivation-study) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 133 | 50.5 | 79 | 48 | 68 | code | [dawsonmiller03/creatine-cognition-study](https://github.com/dawsonmiller03/creatine-cognition-study) |
| 141 | 58.4 | 80 | 62 | 79 | code | [tokyonocturn/creatine-evidence-review](https://github.com/tokyonocturn/creatine-evidence-review) |
| 159 | 45.6 | 72 | 50 | 68 | code | [mesw/creatine-sleep-report](https://github.com/mesw/creatine-sleep-report) |
| 161 | 0.0 | 40 | 29 | 55 | code | [zubairyaqoob428-ship-it/Creatine-Monohydrate-Powder](https://github.com/zubairyaqoob428-ship-it/Creatine-Monohydrate-Powder) |
| 198 | 0.0 | 44 | 25 | 33 | code | [AlexanderGS0x/Creatine-Study-Project](https://github.com/AlexanderGS0x/Creatine-Study-Project) |
| 207 | 29.9 | 59 | 44 | 52 | code | [MrBenzene/creatine](https://github.com/MrBenzene/creatine) |
| 214 | 30.4 | 62 | 43 | 47 | code | [nicolasforcella/topic-modeling-creatine](https://github.com/nicolasforcella/topic-modeling-creatine) |
| 215 | 0.0 | 22 | 60 | 66 | code | [Ronsini/Creatine-Study-](https://github.com/Ronsini/Creatine-Study-) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 51.6 | 91 | 46 | 45 | forum | [Creatine supplementation does not improve cognitive function in young ](https://www.reddit.com/r/NooTopics/comments/v4z98x/creatine_supplementation_does_not_improve/) |
| 51 | 26.8 | 70 | 22 | 35 | forum | [Has anyone looked into the effects of creatine on brain function?](https://www.reddit.com/r/cognitiveTesting/comments/15rc8ce/has_anyone_looked_into_the_effects_of_creatine_on/) |
| 77 | 45.3 | 91 | 36 | 36 | forum | [Effects of creatine supplementation on cognitive function of ... - Red](https://www.reddit.com/r/Nootropics/comments/e8pbnf/effects_of_creatine_supplementation_on_cognitive/) |
| 83 | 44.8 | 87 | 38 | 42 | forum | [The effects of creatine supplementation on cognitive function in adult](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/) |
| 94 | 52.5 | 90 | 47 | 49 | forum | [Commentary: The effects of creatine supplementation on cognitive funct](https://www.reddit.com/r/ScientificNutrition/comments/1tilwwl/commentary_the_effects_of_creatine/) |
| 111 | 33.9 | 74 | 35 | 38 | forum | [The effects of creatine supplementation on cognitive function in adult](https://www.reddit.com/r/Biohackers/comments/1wsgjh2/the_effects_of_creatine_supplementation_on/) |
| 118 | 42.5 | 85 | 39 | 38 | forum | [A single dose creatine improves cognitive performance and ... - Reddit](https://www.reddit.com/r/DrugNerds/comments/1cewkeu/a_single_dose_creatine_improves_cognitive/) |
| 121 | 48.1 | 89 | 45 | 38 | forum | [Effects of creatine supplementation on cognitive function of healthy i](https://www.reddit.com/r/ScientificNutrition/comments/pftvm4/effects_of_creatine_supplementation_on_cognitive/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 58.7 | 88 | 50 | 71 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 45 | 38.7 | 69 | 52 | 52 | news | [Is creatine safe and effective for older adults? What the latest resea](https://medicalxpress.com/news/2025-03-creatine-safe-effective-older-adults.html) |
| 61 | 51.7 | 80 | 52 | 69 | news | [Should you take creatine? Benefits, side effects and safety](https://medicalxpress.com/news/2026-12-creatine-benefits-side-effects-safety.html) |
| 66 | 60.9 | 84 | 75 | 61 | news | [Creatine: The bodybuilding supplement that boosts brainpower - BBC](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder) |
| 67 | 41.6 | 67 | 66 | 53 | news | [Creatine offers broad health benefits beyond fitness](https://www.news-medical.net/news/20250609/Creatine-offers-broad-health-benefits-beyond-fitness.aspx) |
| 82 | 50.3 | 80 | 52 | 62 | news | [Creatine is claimed to benefit body and mind: The potential benefits a](https://medicalxpress.com/news/2026-05-creatine-benefit-body-mind-potential.html) |
| 88 | 58.3 | 86 | 69 | 55 | news | [Caffeine vs. creatine: The impact on cognitive and physical performanc](https://www.news-medical.net/news/20240311/Caffeine-vs-creatine-The-impact-on-cognitive-and-physical-performances.aspx) |
| 93 | 0.0 | 48 | 65 | 67 | news | [Rising from a chair gets harder with age. Could creatine help?](https://www.news-medical.net/news/20261210/Rising-from-a-chair-gets-harder-with-age-Could-creatine-help.aspx) |

### Subdirectia: brain health

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 70 | 57.0 | 84 | 64 | 60 | article | [Creatine Supplements and Brain Health: The Evidence](https://zoe.com/learn/creatine-supplements-brain-health) |
| 125 | 57.8 | 82 | 69 | 65 | article | [Can creatine help your mental health? Here's what the latest evidence ](https://theconversation.com/can-creatine-help-your-mental-health-heres-what-the-latest-evidence-says-289174) |
| 132 | 39.6 | 79 | 47 | 33 | academic | [Creatine in Cognitive Performance: A Commentary](https://doi.org/10.2174/0118761429272915231122112748) |
| 159 | 45.6 | 72 | 50 | 68 | code | [mesw/creatine-sleep-report](https://github.com/mesw/creatine-sleep-report) |
| 167 | 33.1 | 75 | 39 | 28 | academic | [(PDF) Creatine in Cognitive Performance: A Commentary - ResearchGate](https://www.researchgate.net/publication/377329462_Creatine_in_Cognitive_Performance_A_Commentary) |
| 168 | 47.5 | 88 | 40 | 45 | forum | [Creatine for cognition — what the brain research actually shows : r/Su](https://www.reddit.com/r/Supplements/comments/1ueck3p/creatine_for_cognition_what_the_brain_research/) |
| 172 | 29.4 | 68 | 36 | 35 | forum | [When to take creatine for brain health: My 30-day experiment results :](https://www.reddit.com/r/Supplements/comments/1rw4vno/when_to_take_creatine_for_brain_health_my_30day/) |
| 173 | 22.6 | 62 | 28 | 28 | article | [Can Creatine Boost Brain Health? AIIMS-Trained Neurosurgeon Says "It's](https://www.ndtv.com/health/living-healthy/can-creatine-boost-brain-health-aiims-trained-neurosurgeon-says-its-not-a-game-changer-12405865) |

### Subdirectia: creatine cognitive performance

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 60.0 | 82 | 76 | 62 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 5 | 58.7 | 88 | 50 | 71 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 18 | 73.7 | 87 | 89 | 76 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 20 | 38.1 | 59 | 72 | 59 | academic | [HEALTH, FUNCTIONAL AND QUALITY OF LIFE OUTCOMES OF CREATINE SUPPLEMENT](https://doi.org/10.31435/ijitss.3(51).2026.6431) |
| 21 | 65.8 | 89 | 66 | 71 | article | [Creatine and Cognitive Function: The Meta-Analysis Flaw Behind the ...](https://www.4neuroscience.com/articles/creatine-cognitive-function-meta-analysis-methodology-review/) |
| 24 | 82.3 | 97 | 86 | 76 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 26 | 43.5 | 70 | 66 | 53 | academic | [Creatine in adult health and performance: A literature review](https://doi.org/10.12775/qs.2025.47.66807) |
| 31 | 54.9 | 91 | 61 | 35 | academic | [The effects of creatine supplementation on cognitive function ... - Pu](https://pubmed.ncbi.nlm.nih.gov/39070254/) |

### Subdirectia: creatine monohydrate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 13 | 43.6 | 64 | 75 | 63 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 185 | 0.0 | 46 | 37 | 19 | academic | [Comparison between creatine monohydrate and creatine HCl on body compo](https://doi.org/10.28933/ijfnr-2019-05-2205) |
| 194 | 0.0 | 40 | 29 | 35 | article | [8 things to know before taking creatine monohydrate](https://www.msn.com/en-us/health/fitness-and-exercise/8-things-to-know-before-taking-creatine-monohydrate/ar-AA1VJkHV) |
| 212 | 31.3 | 77 | 24 | 34 | article | [The science on creatine dosage is shifting. Here’s how many grams you ](https://www.msn.com/en-us/health/mindandbody/the-science-on-creatine-dosage-is-shifting-here-s-how-many-grams-you-should-take/ar-AA22q1bO?ocid=BingNewsVerp) |
| 216 | 27.8 | 70 | 24 | 35 | article | [The science on creatine dosage is shifting. Here's how many grams you ](https://www.msn.com/en-us/health/mindandbody/the-science-on-creatine-dosage-is-shifting-here-s-how-many-grams-you-should-take/ar-AA22q1bO) |
| 218 | 24.3 | 64 | 24 | 35 | article | [The science on creatine dosage is shifting - here's how many grams you](https://www.msn.com/en-gb/health/mindandbody/the-science-on-creatine-dosage-is-shifting-here-s-how-many-grams-you-should-take/ar-AA22ZWgs) |

### Subdirectia: creatine supplementation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 48.5 | 68 | 77 | 64 | academic | [Creatine supplementation with specific view to exercise/sports ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/) |
| 17 | 67.6 | 87 | 80 | 69 | academic | ["Heads Up" for Creatine Supplementation and its Potential Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/) |
| 23 | 68.5 | 88 | 80 | 68 | academic | [Effects of Creatine Supplementation on Brain Function and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/) |
| 33 | 82.7 | 98 | 87 | 70 | academic | [The effects of creatine supplementation on cognitive performance—a ran](https://oadoi.org/10.1186/s12916-023-03146-5) |
| 65 | 52.7 | 76 | 71 | 62 | article | [Creatine: Is the Supplement Ready for Clinical Use?](https://www.medscape.com/viewarticle/creatine-supplement-ready-clinical-use-2025a1000inm) |
| 76 | 35.3 | 59 | 64 | 55 | article | [Should young people take creatine?](https://theconversation.com/should-young-people-take-creatine-267365) |
| 85 | 42.5 | 57 | 84 | 76 | academic | [Creatine Supplementation Across Health and Performance Outcomes: An ..](https://www.mdpi.com/2072-6643/18/22/3776) |
| 104 | 0.0 | 40 | 72 | 51 | academic | [Acute Effects of Different Creatine Supplementation Methods on Anaerob](https://doi.org/10.38021/asbid.1249053) |

### Subdirectia: healthy adults

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 58 | 33.6 | 71 | 44 | 35 | article | [Creatine improves muscle mass and cognitive function in older adults e](https://www.msn.com/en-us/health/fitness-and-exercise/creatine-improves-muscle-mass-and-cognitive-function-in-older-adults-even-without-exercise/ar-AA2bY8cO?ocid=BingNewsVerp) |

### Subdirectia: muscle growth

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 36 | 30.1 | 62 | 38 | 50 | article | [Creatine May Have Benefits Beyond the Gym, New Research Suggests](https://www.aol.com/articles/creatine-may-benefits-beyond-gym-164830000.html) |
| 38 | 59.6 | 78 | 80 | 72 | academic | [Creatine supplementation and exercise in aging: a narrative review of ](https://doi.org/10.3389/fnut.2025.1687719) |
| 49 | 35.7 | 76 | 39 | 35 | article | [Creatine improves muscle mass and cognitive function in older adults e](https://www.msn.com/en-us/health/fitness-and-exercise/creatine-improves-muscle-mass-and-cognitive-function-in-older-adults-even-without-exercise/ar-AA2bY8cO) |
| 67 | 41.6 | 67 | 66 | 53 | news | [Creatine offers broad health benefits beyond fitness](https://www.news-medical.net/news/20250609/Creatine-offers-broad-health-benefits-beyond-fitness.aspx) |
| 68 | 51.9 | 70 | 83 | 65 | academic | [Effects of Four Weeks of Beta-Alanine Supplementation Combined with On](https://oadoi.org/10.3390/ijerph19137992) |
| 74 | 41.5 | 70 | 55 | 55 | article | [Should Women Take Creatine?](https://www.healthline.com/health/menopause/should-women-take-creatine) |
| 78 | 54.7 | 74 | 82 | 65 | academic | [CREATINE MONOHYDRATE SUPPLEMENTATION IN ATHLETIC POPULATIONS: IMPLICAT](https://oadoi.org/10.31435/ijitss.2(50).2026.5329) |
| 80 | 34.5 | 57 | 66 | 56 | article | [Is creatine safe for older adults?](https://www.medicalnewstoday.com/articles/creatine-for-old-age) |

### Subdirectia: supplementation increases brain

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 40.2 | 61 | 72 | 60 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 3 | 74.7 | 93 | 84 | 65 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 6 | 38.8 | 56 | 80 | 67 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 7 | 50.6 | 72 | 75 | 65 | academic | [The Impact of Creatine Supplementation on Physical Performance, Cognit](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) |
| 8 | 73.6 | 96 | 79 | 58 | academic | [Role Of Creatine Supplementation In Enhanching Cognitive Function In T](https://doi.org/10.33005/jdiversemedres.v2i12.289) |
| 9 | 62.9 | 86 | 65 | 72 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 10 | 51.1 | 80 | 56 | 61 | article | [Creatine's Impact on Brain Function and Dopamine](https://neurolaunch.com/creatine/) |
| 11 | 68.0 | 88 | 80 | 66 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |

## 4. Observatii, opinii, dovezi (separate)

### Observatii (127, cu citat verificat in sursa)

- [C83] La cele două sesiuni experimentale randomizate au participat 17 sportivi de elită din squash și scrimă. — [S14](https://oadoi.org/10.1016/j.scispo.2015.04.002)
- [C405] Articolul prezintă efectele creatinei asupra țesuturilor care depind de un turnover energetic rapid ca întrebare de cercetare. — [S28](https://www.msn.com/en-in/health/mindandbody/creatine-outside-the-gym-what-researchers-are-actually-studying/ar-AA2jbUyR)
- [C48] Experimentul a urmărit în paralel metaboliții fosfați cerebrali și performanța cognitivă după administrarea unei doze unice. — [S22](https://www.nature.com/articles/s41598-024-54249-9)
- [C147] Creatina contribuie la regenerarea ATP în creier. — [S209](https://www.mindbodygreen.com/articles/best-brain-health-supplements)
- [C204] Cercetătorii investighează dacă susținerea metabolismului energetic cerebral se reflectă în memorie sau în alte rezultate cognitive. — [S1](https://medicalxpress.com/news/2026-12-creatine-benefits-side-effects-safety.html)
- [C216] Articolul identifică regenerarea rapidă a ATP prin sistemul creatină–fosfocreatină drept mecanism relevant pentru creier. — [S237](https://www.medscape.com/viewarticle/creatine-supplement-ready-clinical-use-2025a1000inm)
- [C223] Organismul transportă creatina prin sânge către țesuturi cu cerere energetică ridicată, inclusiv mușchii scheletici și creierul. — [S328](https://www.medicalnewstoday.com/articles/263269)
- [C242] Sinteza cartografiază literatura despre creatină și rezultate cognitive asociate demenței, luând în calcul doza, durata, formula și calea de administrare. — [S56](https://www.sciencedirect.com/science/article/pii/S1568163726003090)
- [C278] Articolul precizează că substanța se găsește preponderent în mușchi și este prezentă și în creier. — [S303](https://www.newsweek.com/how-take-creatine-dietary-supplement-safety-risks-1657416)
- [C297] Articolul relatează că un studiu recent sugerează posibile beneficii cognitive și de sănătate mintală. — [S355](https://www.msn.com/en-gb/health/mindandbody/creatine-isn-t-just-for-the-gym-here-are-3-reasons-why-it-can-improve-your-mental-health/ar-AA2gAPWg)
- [C303] Articolul prezintă disponibilitatea continuă a ATP ca necesară pentru memorie, concentrare și comunicare neuronală. — [S314](https://www.aol.com/articles/creatine-may-benefits-beyond-gym-164830000.html)
- [C310] Comentariul descrie rolul creatinei în refacerea ATP în țesutul muscular și cerebral. — [S397](https://doi.org/10.2174/0118761429272915231122112748)
- [C315] Rezumatul prezintă îmbunătățirea aportului energetic și neuroprotecția ca mecanisme ipotetice. — [S429](https://www.reddit.com/r/ScientificNutrition/comments/pftvm4/effects_of_creatine_supplementation_on_cognitive/)
- [C332] Raportul descrie sistemul fosfocreatină–ATP ca mecanism de amortizare a variațiilor rapide ale cererii de energie celulară. — [S392](https://github.com/mesw/creatine-sleep-report)
- [C336] Postarea descrie regenerarea rapidă a ATP prin creatin-kinaza cerebrală în timpul activității neuronale de frecvență ridicată. — [S379](https://www.reddit.com/r/Supplements/comments/1ueck3p/creatine_for_cognition_what_the_brain_research/)
- [C358] Revizuirea discutată examinează creatina în relație cu sănătatea cerebrală și musculară prin axa mușchi–creier. — [S130](https://www.news-medical.net/news/20250725/Creatine-may-enhance-neuroprotection-through-energy-pathways.aspx)
- [C359] Sursa arată că efectul suplimentării asupra BDNF și a altor miokine rămâne necunoscut. — [S130](https://www.news-medical.net/news/20250725/Creatine-may-enhance-neuroprotection-through-energy-pathways.aspx)
- [C382] Articolul menționează sănătatea cerebrală printre beneficiile pentru care este promovată creatina. — [S353](https://www.msn.com/en-au/health/fitness-and-exercise/creatine-isn-t-a-miracle-supplement-the-real-benefits-and-risks-you-should-know/ar-AA2aSuHf)
- [C393] Știrea atribuie creatinei beneficii cerebrale nespecificate. — [S267](https://www.msn.com/en-us/news/other/what-happens-to-your-brain-when-you-take-creatine/ar-AA2itKHI)
- [C4] Autorii raportează că au preregistrat un studiu încrucișat, dublu-orb și controlat cu placebo. — [S232](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/)
- [C27] Recenzia tratează efectele asupra cogniției cu accent pe privarea de somn și examinează și afecțiuni neurologice și de sănătate mintală. — [S312](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/)
- [C30] Autorii descriu un studiu preregistrat, încrucișat, dublu-orb și controlat cu placebo. — [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5)
- [C145] Figura 3 compară modificările procentuale față de evaluarea de la ora 18:00 sub creatină și placebo, agregând trei momente de testare. — [S414](https://doi.org/10.3390/nu18081192)
- [C171] Depozitul declară că furnizează datele și codul studiului publicat în BMC Medicine. — [S15](https://oadoi.org/10.17605/osf.io/xpwkc)
- [C176] Articolul relatează că EFSA a respins afirmația de sănătate privind efectele cognitive și că un comentariu din 2026 a criticat statistica meta-analizei. — [S196](https://www.4neuroscience.com/articles/creatine-cognitive-function-meta-analysis-methodology-review/)
- [C206] Autorii semnalează rezultate cognitive foarte diferite între studiile anterioare și propun populația, regimul de suplimentare și sarcinile de testare drept explicații posibile. — [S235](https://www.researchgate.net/publication/369895727_The_effects_of_creatine_supplementation_on_cognitive_performance_-_a_randomised_controlled_study)
- [C219] Studiul a folosit testul Stroop pentru a evalua atenția, viteza de procesare și flexibilitatea cognitivă. — [S26](https://www.news-medical.net/news/20240311/Caffeine-vs-creatine-The-impact-on-cognitive-and-physical-performances.aspx)
- [C234] Autorii au efectuat o revizuire sistematică și o meta-analiză a studiilor randomizate pentru a evalua efectul creatinei asupra memoriei la persoane sănătoase. — [S58](https://academic.oup.com/nutritionreviews/article/81/4/416/6671817)
- [C261] Textul enumeră veganii, vegetarienii, vârstnicii și persoanele expuse privării de somn sau hipoxiei printre grupurile pentru care s-a propus un posibil beneficiu cognitiv. — [S434](https://www.reddit.com/r/ScientificNutrition/comments/1ccmajk/creatine_supplementation_research_fails_to/)
- [C267] Revizuirea a urmărit și performanța cognitivă la sportivii de luptă. — [S375](https://doi.org/10.1080/19390211.2025.2539880)
- [C276] Participanții au efectuat testele Stroop și Trail înainte și după un test Wingate de 30 de secunde. — [S266](https://oadoi.org/10.1080/15438627.2026.2656695)
- [C280] Revizuirea a inclus studii primare evaluate colegial care au măsurat cogniția la persoane de cel puțin 55 de ani și au investigat suplimentarea sau aportul alimentar estimat. — [S342](https://academic.oup.com/nutritionreviews/article/84/2/333/8253584)
- [C292] Știrea atribuie cercetarea unei echipe de la Forschungszentrum Jülich. — [S27](https://www.technologynetworks.com/neuroscience/news/high-dose-of-creatine-boosts-cognitive-performance-386153)
- [C300] Postarea prezintă studiul ca raportând lipsa unei îmbunătățiri cognitive la adulți tineri. — [S442](https://www.reddit.com/r/NooTopics/comments/v4z98x/creatine_supplementation_does_not_improve/)
- [C302] Articolul relatează că cercetătorii testează dacă suplimentarea poate susține performanța cognitivă în condiții de cerere metabolică crescută. — [S314](https://www.aol.com/articles/creatine-may-benefits-beyond-gym-164830000.html)
- [C304] Revizuirea a urmat PRISMA 2020 și a căutat studii experimentale publicate între 2015 și 2026 în trei baze de date. — [S367](https://doi.org/10.1016/j.bbr.2026.116340)
- [C312] Comentariul raportează că meta-analiza lui Xu și colab. a concluzionat că suplimentarea are efecte cognitive pozitive la adulți. — [S433](https://www.reddit.com/r/ScientificNutrition/comments/1tilwwl/commentary_the_effects_of_creatine/)
- [C317] Autorii au raportat folosirea ghidului PRISMA 2020 și căutarea studiilor randomizate publicate între 1993 și 2024 în trei baze de date. — [S439](https://www.reddit.com/r/ScientificNutrition/comments/1ee6l75/the_effects_of_creatine_supplementation_on/)
- [C322] Participantul relatează o diferență mică la 5 g pe zi și, în săptămâna recentă, mai puțină ceață mentală și mai multă productivitate. — [S416](https://www.reddit.com/r/overemployed/comments/1thbj51/creatine_anyone_here_use_this_supplement_to_help/)
- [C323] Studiul a urmărit efectele nitratului de creatină și ale cofeinei asupra cogniției, separat și în combinație. — [S44](https://oadoi.org/10.1096/fasebj.2022.36.s1.l8047)
- [C325] Performanța cognitivă a fost evaluată prin testul Stroop înainte și după suplimentare. — [S44](https://oadoi.org/10.1096/fasebj.2022.36.s1.l8047)
- [C342] Autorul declară că experimentul a fost realizat fără placebo și fără orbirea participanților. — [S443](https://www.reddit.com/r/Nootropics/comments/820ozw/singlesubject_trial_with_2_people_does_creatine/)
- [C345] Autorul a încercat să ajusteze ora administrării pentru a evalua efectul perceput asupra clarității mentale și a concentrării. — [S418](https://www.reddit.com/r/Supplements/comments/1rw4vno/when_to_take_creatine_for_brain_health_my_30day/)
- [C350] Meta-analiza tratează rezultatele cognitive corelate, măsurate la aceiași participanți, ca mărimi independente ale efectului. — [S233](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1716285/full)
- [C366] Articolul atribuie unui studiu recent sugestia unui posibil beneficiu cognitiv. — [S324](https://www.msn.com/en-gb/health/mindandbody/creatine-isn-t-just-for-the-gym-here-are-3-reasons-why-it-can-improve-your-mental-health/ar-AA2gAPWg?ocid=BingNewsVerp)
- [C385] Un utilizator spune că senzația de ceață mentală i-a dispărut după trei luni la doza consemnată ca 5mg zilnic. — [S417](https://www.reddit.com/r/fitness40plus/comments/1v8mn67/has_anyone_noticed_cognitive_benefits_from_taking/)
- [C386] Un utilizator care spune că uneori doarme prost a încercat 20 g pe zi timp de câteva săptămâni și declară că nu a observat o diferență. — [S417](https://www.reddit.com/r/fitness40plus/comments/1v8mn67/has_anyone_noticed_cognitive_benefits_from_taking/)
- [C402] Utilizatorul spune că s-a simțit mai ager mental și a avut efecte digestive neplăcute. — [S96](https://www.reddit.com/r/Nootropics/comments/pfjw4y/creatine_has_everything_to_do_with_mental/)
- [C76] Forma de creatină evaluată pentru efectele cognitive la adulți a fost monohidratul. — [S19](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/)
- [C166] Un studiu pe 26 de sportive de Muay Thai a comparat 3 g/zi de monohidrat cu placebo timp de 28 de zile și a evaluat cogniția imediat după efort. — [S378](https://doi.org/10.3389/fpsyt.2026.1830803)
- [C200] Monohidratul este prezentat drept forma de creatină cea mai studiată și mai frecvent utilizată. — [S152](https://www.sciencedaily.com/releases/2026/05/260504023828.htm)
- [C224] Monohidratul și nitratul sunt două forme folosite în suplimente. — [S328](https://www.medicalnewstoday.com/articles/263269)
- [C251] Autoarea declară că a luat zilnic 5 g de creatină monohidrat timp de trei luni. — [S90](https://www.health.com/creatine-daily-results-12288920)
- [C272] Articolul identifică monohidratul ca forma de creatină cel mai mult studiată și utilizată. — [S133](https://medicalxpress.com/news/2026-05-creatine-benefit-body-mind-potential.html)
- [C316] Meta-analiza a evaluat creatina monohidrat în raport cu funcția cognitivă la adulți. — [S439](https://www.reddit.com/r/ScientificNutrition/comments/1ee6l75/the_effects_of_creatine_supplementation_on/)
- [C329] Participanții au primit oral o singură doză de 0,35 g/kg de creatină monohidrat și au efectuat teste cognitive în timpul privării de somn. — [S181](https://www.reddit.com/r/DrugNerds/comments/1cewkeu/a_single_dose_creatine_improves_cognitive/)
- [C355] Un studiu randomizat, dublu-orb, controlat cu placebo și cu design încrucișat a evaluat încărcarea cu monohidrat la 14 bărbați activi fizic. — [S131](https://www.nutraingredients.com/Article/2026/01/21/study-short-term-creatine-loading-provides-dual-recovery-and-performance-benefits/)
- [C374] Articolul identifică monohidratul ca forma cea mai comună de creatină. — [S300](https://www.medicalnewstoday.com/articles/creatine-vs-protein)
- [C388] În fiecare grup, participanții au fost alocați aleatoriu la 10 g de creatină monohidrat pe zi sau la placebo. — [S63](https://wsvn.com/news/us-world/creatine-helps-older-adults-research/)
- [C400] Articolul atribuie creatinei monohidrat efecte asupra puterii și forței musculare și evocă alte beneficii nespecificate. — [S339](https://www.msn.com/en-us/health/fitness-and-exercise/8-things-to-know-before-taking-creatine-monohydrate/ar-AA1VJkHV)
- [C21] Studiul a repartizat aleatoriu 30 de participanți, dintre care 11 bărbați și 19 femei. — [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/)
- [C40] La data recenziei, autorii semnalau lipsa studiilor doză–răspuns și eterogenitatea protocoalelor. — [S327](https://www.mdpi.com/2072-6643/13/2/586)
- [C55] Studiul a urmărit metaboliții cerebrali ai fosfaților și performanța cognitivă după o doză unică de 0,35 g/kg. — [S7](https://oadoi.org/10.1038/s41598-024-54249-9)
- [C65] Intervenția a combinat o săptămână de încărcare cu creatină cu patru săptămâni de suplimentare cu beta-alanină la personal militar. — [S288](https://oadoi.org/10.3390/ijerph19137992)
- [C92] Studiul a avut design încrucișat, randomizat, dublu-orb și controlat cu placebo, cu 5 g/zi timp de șase săptămâni în fiecare perioadă. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1)
- [C106] Revizuirea a evaluat eficacitatea suplimentării cu creatină asupra performanței la efort la femei active. — [S406](https://doi.org/10.3390/nu17020238)
- [C112] Autorii au exclus revizuirile în care efectul cantitativ independent al creatinei nu putea fi separat de alte intervenții. — [S201](https://www.mdpi.com/2072-6643/18/22/3776)
- [C121] Studiul randomizat și dublu-orb a inclus 21 de fotbaliști sănătoși de sex masculin. — [S403](https://doi.org/10.38021/asbid.1249053)
- [C122] Toți participanții au efectuat teste de săritură verticală, sprint și agilitate. — [S403](https://doi.org/10.38021/asbid.1249053)
- [C129] Studiul randomizat, dublu-orb și încrucișat a evaluat o doză orală unică de 0,2 g/kg în raport cu placebo și cu valorile inițiale. — [S140](https://pdfs.semanticscholar.org/f2c9/9d6548dccca65fba2a7986f5f9f2f0274a44.pdf)
- [C136] Studiul a comparat zece participanți care au primit creatină cu nouă care au primit placebo. — [S264](https://oadoi.org/10.1007/s00213-005-0269-z)
- [C141] În 2017, Kreider, Candow și coautorii au evaluat sute de studii din aproape trei decenii de cercetare asupra creatinei. — [S313](https://www.menshealth.com/uk/nutrition/a63369007/creatine-brain-health/)
- [C154] Studiul acut descris a inclus 15 persoane și a comparat creatina cu placebo. — [S276](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder)
- [C172] Studiul a fost preînregistrat, randomizat, dublu-orb, cu design încrucișat și control placebo, folosind 5 g/zi timp de șase săptămâni în fiecare perioadă. — [S15](https://oadoi.org/10.17605/osf.io/xpwkc)
- [C183] Meta-analiza a evaluat beneficiul suplimentar al creatinei față de placebo în condiții comparabile de antrenament de rezistență. — [S82](https://www.news-medical.net/news/20261210/Rising-from-a-chair-gets-harder-with-age-Could-creatine-help.aspx)
- [C185] Creatina a fost unul dintre cele nouă ingrediente eligibile, evaluate în studii cu placebo și cu doze și durate variate. — [S364](https://doi.org/10.1089/acm.2021.0135)
- [C189] Medicul citat precizează că doza și momentul optim al administrării sunt încă studiate. — [S317](https://livehealthy.muhealth.org/stories/want-bigger-gains-your-brain-6-facts-about-creatine-and-brain-health)
- [C194] Articolul descrie un studiu din 2024 care a testat o doză unică mare în condiții de oboseală. — [S57](https://www.verywellhealth.com/can-creatine-boost-cognition-11987067)
- [C197] Studiul pilot a combinat creatina cu acid guanidinoacetic pentru a încerca să faciliteze transportul către creier. — [S128](https://www.nutraingredients.com/Article/2025/05/28/can-creatine-and-gaa-improve-esports-performance/)
- [C209] Lucrarea descrie creșterea rezervelor musculare de fosfocreatină și contribuția lor la resinteza rapidă a ATP. — [S399](https://doi.org/10.51473/rcmos.v1i2.2025.1265)

### Opinii (91, cu citat verificat in sursa)

- [C10] Autorii propun că suplimentarea poate sprijini bioenergetica cerebrală în perioade de efort cognitiv intens, privare de somn sau oboseală mintală. — [S262](https://oadoi.org/10.12775/qs.2026.55.71133)
- [C37] Autorii propun creșterea rezervelor cerebrale ca posibilă explicație pentru unele rezultate cognitive favorabile. — [S290](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/)
- [C46] Articolul sugerează că efectul asupra disponibilității energiei cerebrale ar putea conta mai ales în condiții de stres sau privare de somn. — [S352](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm)
- [C53] Autorii consideră că dovezile emergente sugerează un posibil beneficiu pentru funcția cognitivă și sănătatea creierului. — [S363](https://doi.org/10.12775/qs.2025.47.66807)
- [C90] Printre mecanismele propuse se numără tamponarea ATP prin sistemul creatină–fosfocreatină și participarea la metabolismul fosfaților cerebrali cu energie înaltă. — [S369](https://doi.org/10.12775/qs.2026.74.75092)
- [C98] Autorii propun că metabolismul energetic cerebral și efectele neuroprotectoare ar putea explica beneficiile cognitive și de dispoziție pe care le discută. — [S374](https://doi.org/10.12775/jehs.2024.73.51712)
- [C125] Autorii propun disponibilitatea ATP, rolul de tampon al fosfocreatinei și funcția mitocondrială ca mecanisme probabile. — [S368](https://doi.org/10.12775/qs.2026.55.71118)
- [C128] Susținerea metabolismului energetic cerebral este propusă ca mecanism prin care creatina ar putea influența funcția executivă și memoria de lucru. — [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx)
- [C140] Articolul prezintă stresul celular provocat de lipsa somnului ca un posibil factor care favorizează captarea intracelulară la o doză mai mare. — [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/)
- [C153] Autorul interpretează diferențele alimentare ca posibil indiciu al unor rezerve energetice inițiale cronic reduse. — [S320](https://neurolaunch.com/creatine/)
- [C156] Cercetătorul propune stresul neuronal produs de privarea de somn și de sarcinile cognitive ca posibilă explicație. — [S276](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder)
- [C177] Autorul interpretează literatura ca fiind mai favorabilă unui efect în condiții de solicitare energetică cerebrală acută. — [S196](https://www.4neuroscience.com/articles/creatine-cognitive-function-meta-analysis-methodology-review/)
- [C218] Introducerea propune aportul energetic și neuroprotecția ca mecanisme ipotetice ale unui efect cognitiv. — [S124](https://www.sciencedirect.com/science/article/pii/S0531556518300263)
- [C228] Articolul prezintă protecția împotriva declinului cognitiv legat de vârstă ca posibil beneficiu la femei, în special după menopauză. — [S165](https://www.healthline.com/health/menopause/should-women-take-creatine)
- [C235] Expertul citat propune disponibilitatea crescută a energiei celulare ca explicație pentru posibile beneficii cognitive. — [S305](https://medicalxpress.com/news/2025-03-creatine-safe-effective-older-adults.html)
- [C250] Articolul sugerează că suplimentarea ar putea ajuta la menținerea funcției cognitive la femei odată cu înaintarea în vârstă. — [S66](https://rollingout.com/2024/12/07/creatine-benefits-women-guide/)
- [C256] Kreider susține că după încărcare 5–10 g pe zi mențin rezervele și asigură aportul necesar creierului. — [S156](https://www.news-medical.net/news/20250609/Creatine-offers-broad-health-benefits-beyond-fitness.aspx)
- [C265] Autorii consideră că literatura despre creatină, sănătatea cerebrală și cogniție este restrânsă, eterogenă și incompletă. — [S23](https://www.sciencedirect.com/science/article/pii/S3050624726000033)
- [C357] Autorii sugerează că o perioadă mai lungă de administrare ar putea fi necesară pentru efecte cerebrale semnificative. — [S131](https://www.nutraingredients.com/Article/2026/01/21/study-short-term-creatine-loading-provides-dual-recovery-and-performance-benefits/)
- [C362] Expertul citat consideră posibilă o interacțiune sinergică între creatină și cafeină la nivel cerebral. — [S61](https://www.nutraingredients.com/Article/2024/06/14/Study-explores-creatine-nitrate-caffeine-combo-for-performance/)
- [C394] Autorul susține fără dovezi în fragment că suplimentarea cu creatină crește nivelurile mai multor globine, inclusiv neuroglobina. — [S97](https://www.reddit.com/r/Supplements/comments/150c7rd/creatine_brain_benefits/)
- [C395] Autorul presupune că nivelurile mai mari de oxigen din organe îmbunătățesc funcționarea celulară. — [S97](https://www.reddit.com/r/Supplements/comments/150c7rd/creatine_brain_benefits/)
- [C396] Comentatorul speculează că un presupus efect cognitiv al creatinei ar putea ajuta în depresie. — [S103](https://www.reddit.com/r/AskMen/comments/1c6kbmk/those_who_take_creatine_did_it_help_and_how_much/)
- [C399] Articolul prezintă creatina drept benefică pentru sănătatea creierului și promovează o selecție de suplimente. — [S268](https://www.msn.com/en-us/health/mindandbody/the-surprising-benefits-of-creatine-for-strength-energy-and-aging-well/ar-AA20MwnG)
- [C6] Autorii sugerează că populațiile, regimurile de suplimentare și sarcinile cognitive diferite pot explica variația rezultatelor. — [S232](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/)
- [C14] Autorii propun că beneficiile cognitive pot deveni detectabile în condiții de stres sau când aportul ori sinteza de creatină sunt limitate. — [S93](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf)
- [C20] Autorii sugerează că beneficiile pot fi mai probabile la persoanele expuse la stres sau la cele în vârstă. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/)
- [C49] Autorii consideră că o doză de creatină ar putea avea utilitate în activitatea cognitivă prelungită în timpul privării de somn. — [S22](https://www.nature.com/articles/s41598-024-54249-9)
- [C62] Articolul apreciază că eventualele beneficii cognitive pot privi mai ales memoria și pot varia între abilități. — [S225](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm)
- [C68] Autorii sugerează că eventualele beneficii cognitive, inclusiv pentru memorie și concentrare, pot fi mai evidente când cererea energetică este crescută, inclusiv la vârstnici. — [S52](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf)
- [C71] Revizuirea indică posibile beneficii pentru memorie, raționament, viteză de procesare și oboseală mentală. — [S370](https://doi.org/10.12775/qs.2026.65.74048)
- [C72] Autorii sugerează că beneficiile pot fi mai evidente la vegetarieni, la vârstnici sau în condiții de privare de somn ori solicitare cognitivă crescută. — [S370](https://doi.org/10.12775/qs.2026.65.74048)
- [C82] Autorii apreciază că interesul pentru beneficiile cognitive ale creatinei a depășit dovezile disponibile. — [S197](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/)
- [C89] Creatina ar putea ajuta anumite componente ale performanței cognitive în timpul privării de somn, al oboselii mentale sau al încărcării mari la antrenament. — [S369](https://doi.org/10.12775/qs.2026.74.75092)
- [C97] Autorii sugerează beneficii pentru memorie, atenție și funcțiile executive, mai ales în condiții de stres sau privare de somn. — [S374](https://doi.org/10.12775/jehs.2024.73.51712)
- [C163] Sinteza apreciază că dovezile cognitive rămân neconcludente și subliniază dimensiunea redusă a majorității studiilor. — [S336](https://zoe.com/learn/creatine-supplements-brain-health)
- [C180] Autorii interpretează literatura ca sugerând beneficii pentru sarcinile care cer efort cognitiv susținut, inclusiv la niveluri scăzute de stres sau oboseală. — [S49](https://pdfs.semanticscholar.org/1de6/b7490568664bb57634efbbdbdf66580c0da5.pdf)
- [C186] Autorii apreciază că certitudinea scăzută a dovezilor pentru ingredientele evaluate îngreunează formularea recomandărilor. — [S364](https://doi.org/10.1089/acm.2021.0135)
- [C199] Extinderea rezultatelor la alte jocuri cu cerințe cognitive similare rămâne o ipoteză a cercetătorului. — [S128](https://www.nutraingredients.com/Article/2025/05/28/can-creatine-and-gaa-improve-esports-performance/)
- [C207] Materialul sugerează beneficii pentru memorie, claritate mentală și rezistență la oboseală în condiții de stres mental sau privare de somn. — [S64](https://www.bellevuereporter.com/2025/05/02/create-wellness-explained-modern-creatine-solutions-for-athletes-and-everyday-health/)
- [C227] Autorii consideră necesare studii randomizate mai ample pentru a stabili efectele asupra proceselor mentale. — [S13](https://oadoi.org/10.31435/ijitss.3%2847%29.2025.3546)
- [C243] Ipoteza cercetătorului este că o doză unică de 10 g de creatină monohidrat va îmbunătăți urmărirea mai multor obiecte față de placebo. — [S358](https://github.com/dawsonmiller03/creatine-cognition-study)
- [C282] Un comentator susține că studiile ar indica beneficii la sarcini asociate IQ-ului, fără să identifice acele studii. — [S98](https://www.reddit.com/r/Nootropics/comments/2nu5zc/creatine_a_cognitive_enhancer_i_would_appreciate/)
- [C285] Autorii recomandă studii clinice mai mari pentru confirmarea rezultatelor. — [S385](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/)
- [C296] Comentariul consideră că relația dintre creatină și performanța cognitivă rămâne discutabilă. — [S200](https://www.researchgate.net/publication/377329462_Creatine_in_Cognitive_Performance_A_Commentary)
- [C311] Autorii consideră că relația dintre creatină și performanța cognitivă rămâne discutabilă. — [S397](https://doi.org/10.2174/0118761429272915231122112748)
- [C313] Comentariul susține că meta-analiza a tratat drept independente rezultate cognitive corelate obținute de la aceiași participanți. — [S433](https://www.reddit.com/r/ScientificNutrition/comments/1tilwwl/commentary_the_effects_of_creatine/)
- [C318] Autorul susține că femeile ar beneficia în mod special și atribuie acest presupus avantaj unor niveluri naturale mai mici de creatină. — [S99](https://www.reddit.com/r/Creatine/comments/182v1yu/what_does_it_mean_if_creatine_helps_you_so_much/)
- [C338] Autorul consideră că există dovezi solide pentru îmbunătățirea memoriei de lucru și a raționamentului fluid la adulți. — [S95](https://www.reddit.com/r/cognitiveTesting/comments/15rc8ce/has_anyone_looked_into_the_effects_of_creatine_on/)
- [C351] Autorii recomandă modele multinivel sau agregarea rezultatelor corelate din fiecare studiu înainte de analiză. — [S233](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1716285/full)
- [C363] Autorii recomandă evaluarea efectelor cognitive și fizice ale combinației pe perioade mai lungi și în populații mai diverse. — [S61](https://www.nutraingredients.com/Article/2024/06/14/Study-explores-creatine-nitrate-caffeine-combo-for-performance/)
- [C367] Autorii consideră că dovezile în favoarea utilizării creatinei pentru cogniție rămân limitate. — [S275](https://www.sciencedirect.com/science/article/abs/pii/S0022316625004687)
- [C368] Autorii consideră că dovezile în favoarea utilizării creatinei pentru cogniție rămân limitate. — [S325](https://www.sciencedirect.com/science/article/pii/S0022316625004687)
- [C371] Autorii consideră că dovezile în favoarea utilizării creatinei pentru cogniție rămân limitate. — [S310](https://jn.nutrition.org/article/S0022-3166(25)00468-7/fulltext)
- [C373] Interpretarea reprodusă în comentariu propune creatina drept posibil mijloc de atenuare a efectelor privării de somn. — [S441](https://www.reddit.com/r/ScientificNutrition/comments/1gcefzo/single_dose_creatine_improves_cognitive/)
- [C376] Comentatorul consideră îmbunătățirea performanței cognitive unul dintre beneficiile principale ale creatinei. — [S186](https://www.reddit.com/r/nutrition/comments/y2vzqc/creatine_pros_and_cons/)
- [C377] Autorul consideră că beneficiile cognitive apar mai ales în condiții de stres, precum privarea de somn sau efortul mental intens. — [S387](https://www.reddit.com/r/PrettyGoodSuppStacker/comments/1s27afb/creatine_for_cognition_real_benefits_or_just/)
- [C378] Autorul apreciază că magnitudinea efectului cognitiv variază între persoane. — [S387](https://www.reddit.com/r/PrettyGoodSuppStacker/comments/1s27afb/creatine_for_cognition_real_benefits_or_just/)
- [C379] Comentatorul sugerează că suplimentarea ar putea atenua efectele privării de somn sau ale stresului asupra cogniției. — [S188](https://www.reddit.com/r/Supplements/comments/1c9zftn/what_benefits_have_you_noticed_since_taking/)
- [C383] Articolul susține că suplimentele cu creatină ar putea îmbunătăți memoria, viteza de procesare și rezistența la efort mental. — [S2](https://www.ndtv.com/health/living-healthy/can-creatine-boost-brain-health-aiims-trained-neurosurgeon-says-its-not-a-game-changer-12405865)
- [C384] Comentatorul descrie informațiile despre efectele cerebrale ca fiind contradictorii, dar consideră că unele studii indică efecte cognitive și antidepresive. — [S184](https://www.reddit.com/r/actuary/comments/1c76cbz/creatine_and_exams/)
- [C401] Autorul apreciază subiectiv creatina pentru performanța mentală și caută o schemă de administrare. — [S115](https://www.reddit.com/r/HubermanLab/comments/1863q3m/creatine_dosage_for_mental_performance_how_much/)
- [C59] Articolul prezintă creatina monohidrat drept forma preferată pe baza volumului de cercetare, a costului și a eficacității raportate. — [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle)
- [C142] Arent recomandă monohidratul și afirmă că formele alternative care s-au dovedit eficace nu îl depășesc. — [S313](https://www.menshealth.com/uk/nutrition/a63369007/creatine-brain-health/)
- [C188] Medicul citat recomandă creatina monohidrat, disponibilă de obicei ca pulbere. — [S317](https://livehealthy.muhealth.org/stories/want-bigger-gains-your-brain-6-facts-about-creatine-and-brain-health)
- [C291] Autorul prezintă monohidratul de creatină ca un posibil adaos la un program structurat de antrenament de forță. — [S446](https://github.com/zubairyaqoob428-ship-it/Creatine-Monohydrate-Powder)
- [C8] Autorii consideră că recomandările de dozare prezentate în recenzie se aplică și veganilor și vegetarienilor. — [S373](https://doi.org/10.3390/nu17010095)
- [C88] Autorii consideră că efectele observate sub stres metabolic ar putea depinde de doze mai mari sau de protocoale de încărcare acută. — [S405](https://doi.org/10.33005/jdiversemedres.v2i12.289)
- [C91] Autorii apreciază că dovezile directe privind reducerea oboselii centrale sunt încă limitate. — [S369](https://doi.org/10.12775/qs.2026.74.75092)
- [C107] Autorii consideră că rezultatele neuniforme justifică studii suplimentare privind performanța anaerobă la femei. — [S406](https://doi.org/10.3390/nu17020238)
- [C118] Autorii consideră că sunt necesare studii randomizate mai riguroase și de durată mai lungă. — [S362](https://doi.org/10.31435/ijitss.3(47).2025.3516)
- [C181] Autorii propun încărcarea pe termen scurt ca posibilă strategie de susținere a performanței și recuperării în sport. — [S49](https://pdfs.semanticscholar.org/1de6/b7490568664bb57634efbbdbdf66580c0da5.pdf)
- [C193] Autorul consideră că dovezile pentru creșterea dozei în scop cognitiv sunt insuficiente. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en)
- [C202] Articolul prezintă sexul, vârsta și dieta ca posibili factori de variație a răspunsului la creatină. — [S152](https://www.sciencedaily.com/releases/2026/05/260504023828.htm)
- [C208] Marca recomandă administrarea zilnică a produsului și susține că beneficiile devin sesizabile după două până la trei săptămâni. — [S64](https://www.bellevuereporter.com/2025/05/02/create-wellness-explained-modern-creatine-solutions-for-athletes-and-everyday-health/)
- [C236] Specialistul citat indică trei până la cinci grame pe zi și preferă limita superioară a intervalului. — [S305](https://medicalxpress.com/news/2025-03-creatine-safe-effective-older-adults.html)
- [C255] Autorii propun o posibilă sinergie între creatină și cofeină pentru efectul cognitiv observat. — [S270](https://www.nutraingredients.com/Article/2024/03/11/Creatine-nitrate-paired-with-caffeine-may-amplify-cognitive-benefits/)
- [C271] Autorul consideră că studiul mic oferă dovezi insuficiente pentru a recomanda creatina în caz de privare de somn. — [S168](https://theconversation.com/can-creatine-help-your-mental-health-heres-what-the-latest-evidence-says-289174)
- [C331] Reprezentantul companiei de suplimente sugerează un posibil beneficiu pentru capacitatea de efort și performanța anaerobă. — [S295](https://www.runnersworld.com/uk/nutrition/supplements/a43990690/what-is-creatine/)
- [C364] Comentatorul susține că persoanele care consumă regulat carne roșie își acoperă de obicei necesarul de creatină pentru performanța zilnică. — [S190](https://www.reddit.com/r/Nootropics/comments/u581aq/what_genuinely_improves_your_cognition/)

### Dovezi (188, cu citat verificat in sursa)

- [C210] Lucrarea indică beneficii pentru forța musculară la tinerii activi și semnalează incertitudine privind rezistența musculară. — [S399](https://doi.org/10.51473/rcmos.v1i2.2025.1265)
- [C229] Studiul din 2021 citat în articol a raportat îmbunătățiri ale forței, puterii și performanței anaerobe la ambele sexe. — [S165](https://www.healthline.com/health/menopause/should-women-take-creatine)
- [C237] La adulții de vârstă mijlocie și vârstnici, creatina combinată cu antrenamentul de rezistență a îmbunătățit semnificativ ridicarea de pe scaun față de placebo cu antrenament comparabil. — [S280](https://bioengineer.org/review-finds-creatine-with-resistance-training-may-improve-sit-to-stand-performance/)
- [C32] Studiile citate au găsit concentrații mai mici de creatină în ser și mușchi la vegetarieni, dar valori cerebrale totale comparabile cu cele ale omnivorilor. — [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5)
- [C44] Studiile citate raportează creatină serică și musculară mai redusă la vegetarieni, cu creatină cerebrală totală comparabilă între grupurile alimentare. — [S38](https://oadoi.org/10.1186/s12916-023-03146-5)
- [C131] Autorii raportează că într-un studiu anterior doza unică de 0,35 g/kg a modificat metabolismul cerebral și a atenuat declinul cognitiv în timpul privării de somn. — [S140](https://pdfs.semanticscholar.org/f2c9/9d6548dccca65fba2a7986f5f9f2f0274a44.pdf)
- [C286] Autorii citează dovezi că suplimentarea ar putea ajuta populațiile vârstnice să își mențină funcția cognitivă, forța și masa slabă. — [S356](https://www.tandfonline.com/doi/full/10.1080/15502783.2025.2488937)
- [C289] Fragmentul citat descrie niveluri mai mici de creatină serică și musculară la vegetarieni, cu valori cerebrale totale comparabile cu ale omnivorilor. — [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/)
- [C1] Sinteza citează îmbunătățiri ale memoriei în grupa de 66–76 de ani. — [S10](https://oadoi.org/10.12775/qs.2025.43.62359)
- [C11] Recenzia citează rezultate mai bune pentru masa musculară și reziliența cognitivă când creatina este combinată cu exercițiul structurat. — [S262](https://oadoi.org/10.12775/qs.2026.55.71133)
- [C17] Studiile incluse sugerează că administrarea orală de creatină poate îmbunătăți performanța la sarcini de memorie și inteligență. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/)
- [C18] Rezultatele pentru atenție, funcție executivă, inhibiție, fluență verbală, timp de reacție și oboseală mintală au fost neconcludente. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/)
- [C25] Recenzia raportează posibile îmbunătățiri ale procesării cognitive afectate de privarea de somn sau de îmbătrânire. — [S332](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/)
- [C31] Un studiu anterior citat a observat beneficii pentru memorie la vegetarieni, fără un beneficiu similar la omnivori. — [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5)
- [C33] Administrarea concomitentă de nitrat de creatină și cofeină a îmbunătățit în special performanța la sarcinile de interferență cognitivă. — [S138](https://pdfs.semanticscholar.org/fd70/35ece17aadf279dd4fb8cd1a884c940af072.pdf)
- [C36] Recenzia semnalează beneficii pentru cogniție și memorie mai ales la vârstnici și în condiții de stres metabolic precum privarea de somn. — [S290](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/)
- [C38] Un studiu pilot la vârstnici oferă dovezi limitate din cauza absenței unui grup de control care să facă exerciții și a variațiilor cognitive din grupul de control. — [S327](https://www.mdpi.com/2072-6643/13/2/586)
- [C39] Recenzia citează un studiu care a raportat îmbunătățiri cognitive la vegetarieni după suplimentare. — [S327](https://www.mdpi.com/2072-6643/13/2/586)
- [C43] Un studiu anterior citat a găsit un beneficiu pentru memorie la vegetarieni, dar nu la omnivori. — [S38](https://oadoi.org/10.1186/s12916-023-03146-5)
- [C45] Articolul prezintă rezultatele preliminare ca indicii ale unui posibil beneficiu pentru memorie și claritate mintală. — [S352](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm)
- [C47] O doză mare unică a atenuat declinul cognitiv indus de privarea de somn, cu un efect raportat până la nouă ore și un maxim la patru ore. — [S22](https://www.nature.com/articles/s41598-024-54249-9)
- [C50] Dovezile privind cogniția la adulții vârstnici rămân neconcludente, deși unele studii sugerează beneficii în anumite domenii cognitive. — [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063)
- [C56] Doza mare a atenuat declinul cognitiv în timpul privării de somn, cu un efect maxim raportat la 4 ore și o durată de până la 9 ore. — [S7](https://oadoi.org/10.1038/s41598-024-54249-9)
- [C61] Articolul descrie efectul observat în acel studiu asupra memoriei de lucru drept mic. — [S225](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm)
- [C63] Într-un studiu citat, creatina nu a îmbunătățit cogniția sau starea emoțională, iar antrenamentul de forță a avut beneficii pentru dispoziție și forță, fără câștig cognitiv. — [S365](https://doi.org/10.3389/fnut.2025.1687719)
- [C66] Autorii raportează îmbunătățiri ale performanței cognitive în comparațiile efectuate în interiorul grupurilor după adăugarea creatinei la beta-alanină. — [S288](https://oadoi.org/10.3390/ijerph19137992)
- [C74] Meta-analiza a găsit un efect mediu standardizat de 0,31 asupra memoriei, cu un interval de încredere de 95% între 0,17 și 0,44. — [S19](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/)
- [C78] Cele mai consecvente rezultate din studiile selectate au fost observate la vârstnici, mai ales pentru memorie. — [S366](https://doi.org/10.12775/jehs.2026.88.69419)
- [C79] Revizuirea raportează beneficii în condiții de cerere energetică crescută, precum privarea de somn. — [S366](https://doi.org/10.12775/jehs.2026.88.69419)
- [C84] După efort, combinația de creatină și guarana a avut efecte favorabile la testele de vigilență, Go/No-Go și motricitate oculară. — [S14](https://oadoi.org/10.1016/j.scispo.2015.04.002)
- [C85] Studiul nu a observat un efect asupra timpului de reacție simplu. — [S14](https://oadoi.org/10.1016/j.scispo.2015.04.002)
- [C87] Studiile sintetizate sugerează că suplimentarea poate atenua scăderea performanței cognitive în privare de somn și hipoxie, cu rezultate favorabile pentru acuratețe, viteză de procesare și atenție. — [S405](https://doi.org/10.33005/jdiversemedres.v2i12.289)
- [C94] Analiza a furnizat dovezi slabe în favoarea unui beneficiu cognitiv mic și dovezi puternice împotriva unui efect mare. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1)
- [C95] Testele cognitive exploratorii nu au arătat indicii de îmbunătățire a performanței. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1)
- [C99] Revizuirea semnalează posibile beneficii pentru memorie, în special la adulții în vârstă, cu îmbunătățiri moderate în condiții fără stres. — [S341](https://apcz.umk.pl/QS/article/view/58256)
- [C101] Articolul descrie un studiu în care suplimentarea a îmbunătățit performanța cognitivă și excitabilitatea corticomotorie în condiții de hipoxie. — [S318](https://neurolaunch.com/creatine-for-brain-health/)
- [C102] Participanții care au luat creatină au raportat mai puțină oboseală mentală decât cei care au primit placebo în timpul calculelor repetitive. — [S318](https://neurolaunch.com/creatine-for-brain-health/)
- [C104] Revizuirea identifică date preliminare privind posibile efecte favorabile asupra performanței cognitive și oboselii mentale. — [S372](https://doi.org/10.31435/ijitss.3(51).2026.6431)
- [C109] În acest studiu cu restricție de somn, autorii nu au detectat efecte ale suplimentării asupra variabilelor cognitive sau fiziologice măsurate. — [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8)
- [C114] Articolul relatează că o singură doză mare de creatină ar putea îmbunătăți performanța cognitivă după privare acută de somn. — [S293](https://www.medicalnewstoday.com/articles/creatine-improves-cognitive-performance-sleep-deprivation-study)
- [C116] Revizuirea indică posibile beneficii moderate pentru memorie și viteza de procesare la adulții în vârstă, mai ales la cei cu nivel inițial redus de creatină sau probleme cardiovasculare. — [S362](https://doi.org/10.31435/ijitss.3(47).2025.3516)
- [C117] Sinteza indică efecte limitate asupra cogniției globale și funcției executive. — [S362](https://doi.org/10.31435/ijitss.3(47).2025.3516)
- [C123] Sinteza nu identifică un efect pozitiv semnificativ asupra atenției sau vitezei de procesare, deși studiile individuale au rezultate variabile. — [S368](https://doi.org/10.12775/qs.2026.55.71118)
- [C124] Beneficiile par mai vizibile în contexte precum privarea de somn, oboseala mentală, hipoxia, înaintarea în vârstă sau un nivel inițial scăzut de creatină. — [S368](https://doi.org/10.12775/qs.2026.55.71118)
- [C126] Articolul descrie dovezile privind beneficiile cognitive ale monohidratului de creatină la femeile în vârstă ca fiind mixte. — [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx)
- [C127] Articolul raportează că analiza combinată a studiilor cu monohidrat nu a identificat un beneficiu semnificativ pentru funcția executivă. — [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx)
- [C130] În timpul privării de somn, doza unică a atenuat declinul performanței la mai multe sarcini cognitive. — [S140](https://pdfs.semanticscholar.org/f2c9/9d6548dccca65fba2a7986f5f9f2f0274a44.pdf)
- [C132] Revizuirea descrie rezultate cognitive eterogene, cu semnale mai favorabile în timpul privării de somn, oboselii mentale sau altor stări cu cerere energetică cerebrală crescută. — [S16](https://oadoi.org/10.31435/ijitss.2(50).2026.5329)
- [C135] Suplimentarea a îmbunătățit semnificativ performanța la testul de memorie de lucru și la Matricile Progresive Avansate Raven. — [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/)
- [C137] După 24 de ore de privare de somn, autorii au raportat efecte favorabile asupra dispoziției și a sarcinilor solicitante pentru cortexul prefrontal. — [S264](https://oadoi.org/10.1007/s00213-005-0269-z)
- [C138] Articolul relatează că o doză unică de 0,35 g/kg a atenuat deteriorarea cognitivă în timpul privării de somn într-un studiu anterior. — [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/)
- [C139] Studiile anterioare au avut rezultate mixte pentru cogniție și memorie, iar puține au evaluat suplimentarea în timpul privării de somn. — [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/)
- [C144] Autorii raportează că în studiul anterior o doză unică de 0,35 g/kg a modificat metabolismul cerebral și a atenuat declinul cognitiv în timpul privării de somn. — [S414](https://doi.org/10.3390/nu18081192)
- [C146] Articolul citează cercetări care sugerează beneficii cognitive în privare de somn, sub stres sau la persoane cu aport alimentar redus de creatină. — [S209](https://www.mindbodygreen.com/articles/best-brain-health-supplements)
- [C148] O doză unică de 0,2 g/kg a fost asociată cu atenuarea declinului cognitiv în timpul privării de somn. — [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/)
- [C150] În acest eșantion, femeile au beneficiat mai mult la unele probe de logică, vigilență și viteză de procesare. — [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/)
- [C151] Articolul raportează oboseală cognitivă mai mică și oxigenare cerebrală mai bună în timpul unor sarcini solicitante. — [S320](https://neurolaunch.com/creatine/)
- [C152] Articolul susține că vegetarienii pot avea câștiguri cognitive mai mari decât consumatorii de carne. — [S320](https://neurolaunch.com/creatine/)
- [C155] În studiul descris, viteza de procesare în timpul privării de somn a fost mai mare cu creatină decât cu placebo. — [S276](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder)
- [C158] Un studiu citat a raportat reducerea oboselii mentale la calcule repetate după 8 g/zi timp de cinci zile. — [S377](https://doi.org/10.3390/healthcare10020186)
- [C160] Studiul pe adulți tineri vegetarieni a raportat rezultate favorabile la memoria de lucru și la testul de inteligență. — [S377](https://doi.org/10.3390/healthcare10020186)
- [C161] Studiul Benton nu a constatat efecte asupra fluenței verbale sau vigilenței și a raportat rezultate mai bune la memorie în rândul vegetarienilor decât al consumatorilor de carne. — [S377](https://doi.org/10.3390/healthcare10020186)
- [C164] Într-un studiu rezumat, creatina administrată separat nu a produs efecte cognitive sau emoționale observabile. — [S378](https://doi.org/10.3389/fpsyt.2026.1830803)
- [C165] Un studiu citat a raportat scoruri Stroop mai bune cu nitrat de creatină și cafeină administrate împreună decât cu cafeină singură. — [S378](https://doi.org/10.3389/fpsyt.2026.1830803)
- [C167] Meta-analiza din 2024 a raportat îmbunătățiri ale memoriei, timpului de atenție și vitezei de procesare, cu cele mai puternice dovezi pentru memorie. — [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/)
- [C169] Articolul descrie dovezi preliminare că suplimentarea poate ajuta la menținerea performanței cognitive în privare de somn. — [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/)
- [C174] Articolul rezumă cercetări care sugerează posibile beneficii pentru memorie și atenție. — [S158](https://theconversation.com/should-young-people-take-creatine-267365)
- [C179] Un studiu anterior citat a raportat îmbunătățiri cognitive la persoane sănătoase expuse hipoxiei după 20 g/zi de monohidrat timp de șapte zile. — [S49](https://pdfs.semanticscholar.org/1de6/b7490568664bb57634efbbdbdf66580c0da5.pdf)
- [C187] Materialul atribuie unor cercetări cu aproape 500 de adulți efecte favorabile asupra memoriei, atenției și vitezei de procesare. — [S317](https://livehealthy.muhealth.org/stories/want-bigger-gains-your-brain-6-facts-about-creatine-and-brain-health)
- [C190] Articolul rezumă îmbunătățiri mici ale memoriei, atenției și vitezei de procesare. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en)
- [C191] Sinteza nu identifică un efect clar asupra cogniției globale sau funcției executive. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en)
- [C192] Articolul raportează o recuperare parțială a funcției cognitive în condiții de privare de somn după o singură doză mare. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en)
- [C195] În studiul cu privare de somn, participanții care au primit creatină au avut performanțe cognitive mai bune și mai puține modificări cerebrale asociate oboselii. — [S57](https://www.verywellhealth.com/can-creatine-boost-cognition-11987067)
- [C201] Studiile rezumate sugerează posibile beneficii pentru memorie, dispoziție și viteza de procesare. — [S152](https://www.sciencedaily.com/releases/2026/05/260504023828.htm)
- [C203] Unele studii sugerează beneficii cognitive mai ales la vârstnici și la persoane cu anumite dificultăți cognitive. — [S1](https://medicalxpress.com/news/2026-12-creatine-benefits-side-effects-safety.html)
- [C211] Sinteza raportează un efect global mic asupra memoriei, cu o diferență medie standardizată de 0,29 și un efect mai mare la vârstnici. — [S390](https://github.com/tokyonocturn/creatine-evidence-review)
- [C214] Revizuirea citată sugerează posibile beneficii pentru memoria de scurtă durată și raționament la persoane sănătoase. — [S237](https://www.medscape.com/viewarticle/creatine-supplement-ready-clinical-use-2025a1000inm)
- [C215] Efectele asupra altor domenii cognitive rămân incerte, iar doza optimă și mecanismul sunt întrebări deschise. — [S237](https://www.medscape.com/viewarticle/creatine-supplement-ready-clinical-use-2025a1000inm)
- [C220] Pentru interferența Stroop, combinația de nitrat de creatină și cofeină a obținut un scor mediu mai mare decât nitratul de creatină singur. — [S26](https://www.news-medical.net/news/20240311/Caffeine-vs-creatine-The-impact-on-cognitive-and-physical-performances.aspx)
- [C222] Cercetările descrise ca limitate sugerează un posibil beneficiu pentru funcția cognitivă. — [S328](https://www.medicalnewstoday.com/articles/263269)

### Afirmatii cu citat NEVERIFICAT (1) — nu sunt dovezi, nu sustin concluzii; de verificat manual

- (Observatii) Titlul atribuie unui studiu ipoteza că suplimentarea ar putea favoriza creșterea musculară și în absența exercițiilor. — [S284](https://www.msn.com/en-in/health/fitness-and-exercise/think-creatine-only-boosts-performance-new-study-suggests-it-may-also-help-build-muscle-without-exercise/ar-AA2dib5s)

## 5. Concluzii (cu trasabilitate)

### Adulți tineri sănătoși în condiții obișnuite: Un beneficiu cognitiv general și reproductibil rămâne neconfirmat. Unele studii au găsit câștiguri la probe specifice, inclusiv de memorie de lucru și raționament, iar altele au obținut rezultate nule. Un studiu controlat cu 5 g/zi timp de șase săptămâni a găsit dovezi slabe pentru un efect mic și dovezi puternice împotriva unui efect mare.
Incredere: medium
- sustine: [C13] (evidence) Autorii citează și date umane care nu indică beneficii cognitive la adulți sănătoși. — [S93](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) Citat: "However, other studies in healthy adults have found no cognitive benefit to creatine supplementation [7]"
- sustine: [C19] (evidence) Recenzia nu a identificat un efect la adulții tineri din studiile incluse. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) Citat: "Interestingly, young adults were not affected by supplementation."
- sustine: [C23] (evidence) În studiul Rawson citat, 0,03 g/kg pe zi timp de șase săptămâni nu a modificat indicatorii neuropsihologici automatizați la adulți tineri. — [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) Citat: "Rawson and colleagues [19] found that supplementation with 0.03 g/kg/day of Cr for 6 weeks did not alter automated neuropsychological assessment metrics in male and female young adults,"
- CONTRAZICE: [C57] (evidence) Articolul citează un studiu randomizat care a raportat îmbunătățiri ale memoriei de lucru și ale performanței la teste de inteligență la adulți tineri sănătoși cu dietă fără carne, după cinci săptămâni la 5 g/zi. — [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) Citat: "A 2003 Australian RCT (Rae et al.) found that 5 weeks of creatine supplementation (5g/day) significantly improved both working memory and intelligence test performance in healthy young adults on a mea"
- sustine: [C69] (evidence) Revizuirea raportează rezultate cognitive neuniforme la persoanele mai tinere. — [S52](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) Citat: "However, the results in younger individuals remain inconsistent"
- sustine: [C73] (evidence) Rezultatele sintetizate rămân neuniforme, mai ales la adulții tineri sănătoși. — [S370](https://doi.org/10.12775/qs.2026.65.74048) Citat: "However, findings remain inconsistent, particularly in healthy young adults."
- sustine: [C77] (evidence) Revizuirea raportează că rezultatele la adulții tineri sănătoși rămân neconcludente. — [S366](https://doi.org/10.12775/jehs.2026.88.69419) Citat: "In the population of young, healthy adults, the results remain inconclusive."
- sustine: [C86] (evidence) În condiții obișnuite, revizuirea a găsit beneficii cognitive limitate la adulții sănătoși, iar rezultatul pentru memoria de lucru nu a atins pragul convențional de semnificație statistică. — [S405](https://doi.org/10.33005/jdiversemedres.v2i12.289) Citat: "In healthy adults under normal conditions, supplementation showed minimal to no significant improvement in major cognitive domains; for instance, working memory tasks showed only borderline improvemen"
- sustine: [C92] (observation) Studiul a avut design încrucișat, randomizat, dublu-orb și controlat cu placebo, cu 5 g/zi timp de șase săptămâni în fiecare perioadă. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "Our trial was cross-over, double-blind, placebo-controlled, and randomised, with daily supplementation of 5g for six weeks each."
- sustine: [C94] (evidence) Analiza a furnizat dovezi slabe în favoarea unui beneficiu cognitiv mic și dovezi puternice împotriva unui efect mare. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "weak evidence in favour of a small beneficial creatine effect and strong evidence against a large creatine effect."
- sustine: [C95] (evidence) Testele cognitive exploratorii nu au arătat indicii de îmbunătățire a performanței. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "There was no indication that creatine improved the performance of our exploratory cognitive tasks."
- CONTRAZICE: [C135] (evidence) Suplimentarea a îmbunătățit semnificativ performanța la testul de memorie de lucru și la Matricile Progresive Avansate Raven. — [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/) Citat: "Creatine supplementation had a significant positive effect (p < 0.0001) on both working memory (backward digit span) and intelligence (Raven's Advanced Progressive Matrices), both tasks that require s"
- CONTRAZICE: [C162] (evidence) Un studiu cu 34 de adulți tineri sănătoși a raportat rezultate mai bune la unele sarcini cognitive după două săptămâni de suplimentare. — [S336](https://zoe.com/learn/creatine-supplements-brain-health) Citat: "For instance, in one study, 34 healthy young adults took creatine supplements for 2 weeks, and performance improved in some cognitive tasks."
- sustine: [C168] (evidence) O altă revizuire sistematică a considerat efectele cognitive generale incerte, în special la persoanele sănătoase fără stres. — [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/) Citat: "another systematic review characterized overall cognitive effects as equivocal, particularly in healthy, unstressed individuals."

### Atenție, viteză de procesare și funcție executivă: Sintezele diferă în privința atenției și vitezei de procesare, pentru care unele raportează îmbunătățiri mici. Pentru funcția executivă și cogniția globală lipsește un efect clar.
Incredere: medium
- sustine: [C18] (evidence) Rezultatele pentru atenție, funcție executivă, inhibiție, fluență verbală, timp de reacție și oboseală mintală au fost neconcludente. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) Citat: "For other aspects of cognition, such as attention, executive function, response inhibition, word fluency, reaction time and mental fatigue, the results were inconclusive."
- sustine: [C117] (evidence) Sinteza indică efecte limitate asupra cogniției globale și funcției executive. — [S362](https://doi.org/10.31435/ijitss.3(47).2025.3516) Citat: "Effects on global cognition and executive function appear limited."
- sustine: [C123] (evidence) Sinteza nu identifică un efect pozitiv semnificativ asupra atenției sau vitezei de procesare, deși studiile individuale au rezultate variabile. — [S368](https://doi.org/10.12775/qs.2026.55.71118) Citat: "Regarding attention and processing speed, current evidence suggests that although individual studies show varying degrees of effect, creatine supplementation does not have a significant positive impac"
- sustine: [C127] (evidence) Articolul raportează că analiza combinată a studiilor cu monohidrat nu a identificat un beneficiu semnificativ pentru funcția executivă. — [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx) Citat: "Pooled trials of CrM found no significant overall benefit for executive function"
- sustine: [C167] (evidence) Meta-analiza din 2024 a raportat îmbunătățiri ale memoriei, timpului de atenție și vitezei de procesare, cu cele mai puternice dovezi pentru memorie. — [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/) Citat: "A 2024 meta-analysis found improvements in memory, attention time, and processing speed, with the strongest evidence for memory"
- sustine: [C190] (evidence) Articolul rezumă îmbunătățiri mici ale memoriei, atenției și vitezei de procesare. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en) Citat: "Memory improves only slightly - Attention and processing speed also improve slightly"
- sustine: [C191] (evidence) Sinteza nu identifică un efect clar asupra cogniției globale sau funcției executive. — [S89](https://note.com/txksr/n/nda823c4e9419?hl=en) Citat: "However, there is no clear effect on "overall cognitive function" or "executive function (planning and switching)""

### Creatină cerebrală și mecanism: Puținele studii umane cu spectroscopie au raportat în general creșteri de aproximativ 3–10% ale creatinei cerebrale totale, cu variații după protocol și regiune. Creșterea nu s-a tradus constant în scoruri cognitive mai bune. Susținerea metabolismului energetic cerebral rămâne o explicație posibilă pentru beneficiile observate.
Incredere: medium
- sustine: [C5] (evidence) Un studiu anterior citat a măsurat o creștere de 8,7% a creatinei cerebrale după patru săptămâni cu 20 g pe zi. — [S232](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) Citat: "Crucially, Dechent et al. [17] found brain creatine increased by 8.7% following a 20 g/day 4-week supplementation regime;"
- sustine: [C80] (evidence) Puținele studii umane cu spectroscopie prin rezonanță magnetică au raportat în general creșteri de aproximativ 3–10% ale creatinei cerebrale totale, cu variații legate de protocol și de regiunea măsurată. — [S197](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/) Citat: "reported increases in total brain creatine have generally ranged from approximately 3% to 10%, with considerable variability related to dose, supplementation duration, brain region and acquisition met"
- sustine: [C131] (evidence) Autorii raportează că într-un studiu anterior doza unică de 0,35 g/kg a modificat metabolismul cerebral și a atenuat declinul cognitiv în timpul privării de somn. — [S140](https://pdfs.semanticscholar.org/f2c9/9d6548dccca65fba2a7986f5f9f2f0274a44.pdf) Citat: "In our previous study, we showed that a single dose of 0.35 g/kg creatine induces changes in brain metabolism during sleep deprivation and reduces deterioration in cognitive performance."
- sustine: [C147] (observation) Creatina contribuie la regenerarea ATP în creier. — [S209](https://www.mindbodygreen.com/articles/best-brain-health-supplements) Citat: "creatine also plays an important role in the brain, where it helps regenerate ATP, the body's primary cellular energy source."
- sustine: [C198] (evidence) Cercetările anterioare citate indică faptul că o creștere a creatinei cerebrale nu se traduce constant în scoruri cognitive mai bune. — [S128](https://www.nutraingredients.com/Article/2025/05/28/can-creatine-and-gaa-improve-esports-performance/) Citat: "While previous research has shown that supplementation can improve brain creatine levels, this does not always translate into improvements in cognitive performance tasks."
- sustine: [C262] (evidence) La cei 15 adulți sănătoși, după șapte zile de suplimentare a fost raportată o creștere medie de 9,2% a creatinei cerebrale. — [S411](https://doi.org/10.1523/jneurosci.3113-14.2015) Citat: "Fifteen healthy adults were supplemented with creatine and placebo treatments for 7 d, which increased brain creatine on average by 9.2%."
- sustine: [C315] (observation) Rezumatul prezintă îmbunătățirea aportului energetic și neuroprotecția ca mecanisme ipotetice. — [S429](https://www.reddit.com/r/ScientificNutrition/comments/pftvm4/effects_of_creatine_supplementation_on_cognitive/) Citat: "It is also an essential brain compound and some hypothesize that it aids cognition by improving energy supply and neuroprotection."

### Dietă vegetariană și nivel inițial de creatină: Unele studii au raportat câștiguri de memorie la vegetarieni, însă un avantaj reproductibil față de omnivori rămâne incert. Măsurătorile disponibile au găsit niveluri totale comparabile de creatină cerebrală, deși vegetarienii aveau niveluri mai mici în ser și mușchi.
Incredere: low
- sustine: [C31] (evidence) Un studiu anterior citat a observat beneficii pentru memorie la vegetarieni, fără un beneficiu similar la omnivori. — [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) Citat: "Another study comparing memory improvement under creatine supplementation in omnivores and vegetarians found that creatine supplementation benefited memory only for vegetarians but not omnivores [23]."
- sustine: [C32] (evidence) Studiile citate au găsit concentrații mai mici de creatină în ser și mușchi la vegetarieni, dar valori cerebrale totale comparabile cu cele ale omnivorilor. — [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) Citat: "Vegetarians have been found to have lower serum and muscle creatine concentration, but comparable total brain creatine to omnivores [22, 24, 25]."
- sustine: [C43] (evidence) Un studiu anterior citat a găsit un beneficiu pentru memorie la vegetarieni, dar nu la omnivori. — [S38](https://oadoi.org/10.1186/s12916-023-03146-5) Citat: "Another study comparing memory improvement under creatine supplementation in omni- vores and vegetarians found that creatine supplemen- tation benefited memory only for vegetarians but not omnivores ["
- sustine: [C57] (evidence) Articolul citează un studiu randomizat care a raportat îmbunătățiri ale memoriei de lucru și ale performanței la teste de inteligență la adulți tineri sănătoși cu dietă fără carne, după cinci săptămâni la 5 g/zi. — [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) Citat: "A 2003 Australian RCT (Rae et al.) found that 5 weeks of creatine supplementation (5g/day) significantly improved both working memory and intelligence test performance in healthy young adults on a mea"
- sustine: [C81] (evidence) Un studiu transversal cu spectroscopie a găsit concentrații cerebrale totale comparabile la vegetarieni și omnivori, în ciuda diferențelor mari de aport alimentar. — [S197](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/) Citat: "the cross‐sectional 1H‐MRS study most directly relevant to this question found comparable total brain creatine concentrations between vegetarians and omnivores despite markedly different dietary intak"
- sustine: [C135] (evidence) Suplimentarea a îmbunătățit semnificativ performanța la testul de memorie de lucru și la Matricile Progresive Avansate Raven. — [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/) Citat: "Creatine supplementation had a significant positive effect (p < 0.0001) on both working memory (backward digit span) and intelligence (Raven's Advanced Progressive Matrices), both tasks that require s"
- sustine: [C161] (evidence) Studiul Benton nu a constatat efecte asupra fluenței verbale sau vigilenței și a raportat rezultate mai bune la memorie în rândul vegetarienilor decât al consumatorilor de carne. — [S377](https://doi.org/10.3390/healthcare10020186) Citat: "Benton et al. showed that creatine supplementation did not affect the indicators of verbal fluency and alertness. However, in vegetarians, supplementation with creatine resulted in better memory compa"
- CONTRAZICE: [C288] (evidence) Studiul citat nu a găsit indicii că vegetarienii ar beneficia mai mult de suplimentare decât omnivorii. — [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/) Citat: "There was no indication that vegetarians benefited more from creatine than omnivores"

### Hipoxie și oboseală mintală: În hipoxie experimentală, suplimentarea a atenuat declinul cognitiv, cu rezultate favorabile în special pentru atenție. La calcule repetitive, unele rezultate indică o reducere a oboselii mintale raportate de participanți, dar dovezile generale pentru oboseala mintală rămân neconcludente.
Incredere: low
- CONTRAZICE: [C18] (evidence) Rezultatele pentru atenție, funcție executivă, inhibiție, fluență verbală, timp de reacție și oboseală mintală au fost neconcludente. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) Citat: "For other aspects of cognition, such as attention, executive function, response inhibition, word fluency, reaction time and mental fatigue, the results were inconclusive."
- sustine: [C87] (evidence) Studiile sintetizate sugerează că suplimentarea poate atenua scăderea performanței cognitive în privare de somn și hipoxie, cu rezultate favorabile pentru acuratețe, viteză de procesare și atenție. — [S405](https://doi.org/10.33005/jdiversemedres.v2i12.289) Citat: "Studies demonstrated that creatine can mitigate cognitive decline associated with sleep deprivation and hypoxia, particularly improving accuracy (p = 0.026), processing speed, and attention."
- sustine: [C101] (evidence) Articolul descrie un studiu în care suplimentarea a îmbunătățit performanța cognitivă și excitabilitatea corticomotorie în condiții de hipoxie. — [S318](https://neurolaunch.com/creatine-for-brain-health/) Citat: "Researchers found that creatine supplementation enhanced both cognitive performance and corticomotor excitability, the responsiveness of brain circuits controlling movement, when participants operated"
- sustine: [C102] (evidence) Participanții care au luat creatină au raportat mai puțină oboseală mentală decât cei care au primit placebo în timpul calculelor repetitive. — [S318](https://neurolaunch.com/creatine-for-brain-health/) Citat: "Participants doing repetitive calculations under creatine supplementation reported feeling less mentally drained than those on placebo."
- sustine: [C158] (evidence) Un studiu citat a raportat reducerea oboselii mentale la calcule repetate după 8 g/zi timp de cinci zile. — [S377](https://doi.org/10.3390/healthcare10020186) Citat: "Watanabe et al. found that dietary supplementation with creatine (8 g/day for 5 days) reduces mental fatigue when subjects repeatedly perform simple mathematical calculations"
- sustine: [C179] (evidence) Un studiu anterior citat a raportat îmbunătățiri cognitive la persoane sănătoase expuse hipoxiei după 20 g/zi de monohidrat timp de șapte zile. — [S49](https://pdfs.semanticscholar.org/1de6/b7490568664bb57634efbbdbdf66580c0da5.pdf) Citat: "20 g/day of CrM for 7 days improved multiple aspects of cognition during exposure to hypoxia (10% oxygen) in healthy individuals"
- sustine: [C263] (observation) Participanții au fost expuși timp de 90 de minute unui amestec cu 10% oxigen. — [S411](https://doi.org/10.1523/jneurosci.3113-14.2015) Citat: "A hypoxic gas mixture (10% oxygen) was administered for 90 min"
- sustine: [C264] (evidence) În hipoxie, suplimentarea a contracarat scăderea performanței cognitive, în special a capacității atenționale. — [S411](https://doi.org/10.1523/jneurosci.3113-14.2015) Citat: "Hypoxia-induced decrements in cognitive performance, specifically attentional capacity, were restored when participants were creatine supplemented, and corticomotor excitability increased."

### Memorie: Memoria are cel mai consistent semnal de beneficiu. Două estimări sintetizate indică un efect mediu mic, de 0,29–0,31 unități standardizate. Rezultatele pentru memoria de lucru sunt mai puțin uniforme.
Incredere: medium
- sustine: [C17] (evidence) Studiile incluse sugerează că administrarea orală de creatină poate îmbunătăți performanța la sarcini de memorie și inteligență. — [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) Citat: "The studies included in this review provide evidence that oral creatine intake may improve performance on memory and intelligence tasks."
- sustine: [C61] (evidence) Articolul descrie efectul observat în acel studiu asupra memoriei de lucru drept mic. — [S225](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) Citat: "The researchers found only a small improvement in working memory"
- sustine: [C74] (evidence) Meta-analiza a găsit un efect mediu standardizat de 0,31 asupra memoriei, cu un interval de încredere de 95% între 0,17 și 0,44. — [S19](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) Citat: "The findings demonstrated that creatine supplementation significantly improved memory (SMD = 0.31; 95% CI: 0.17–0.44; I2 = 23%; p < 0.00001)."
- CONTRAZICE: [C86] (evidence) În condiții obișnuite, revizuirea a găsit beneficii cognitive limitate la adulții sănătoși, iar rezultatul pentru memoria de lucru nu a atins pragul convențional de semnificație statistică. — [S405](https://doi.org/10.33005/jdiversemedres.v2i12.289) Citat: "In healthy adults under normal conditions, supplementation showed minimal to no significant improvement in major cognitive domains; for instance, working memory tasks showed only borderline improvemen"
- CONTRAZICE: [C95] (evidence) Testele cognitive exploratorii nu au arătat indicii de îmbunătățire a performanței. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "There was no indication that creatine improved the performance of our exploratory cognitive tasks."
- sustine: [C135] (evidence) Suplimentarea a îmbunătățit semnificativ performanța la testul de memorie de lucru și la Matricile Progresive Avansate Raven. — [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/) Citat: "Creatine supplementation had a significant positive effect (p < 0.0001) on both working memory (backward digit span) and intelligence (Raven's Advanced Progressive Matrices), both tasks that require s"
- sustine: [C167] (evidence) Meta-analiza din 2024 a raportat îmbunătățiri ale memoriei, timpului de atenție și vitezei de procesare, cu cele mai puternice dovezi pentru memorie. — [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/) Citat: "A 2024 meta-analysis found improvements in memory, attention time, and processing speed, with the strongest evidence for memory"
- sustine: [C211] (evidence) Sinteza raportează un efect global mic asupra memoriei, cu o diferență medie standardizată de 0,29 și un efect mai mare la vârstnici. — [S390](https://github.com/tokyonocturn/creatine-evidence-review) Citat: "Small memory effect overall (SMD 0.29), larger in older adults"
- sustine: [C248] (evidence) Meta-analiza sugerează posibile beneficii cognitive ale creatinei monohidrat la adulți, inclusiv în domeniul memoriei. — [S234](https://www.researchgate.net/publication/382224627_The_effects_of_creatine_supplementation_on_cognitive_function_in_adults_a_systematic_review_and_meta-analysis) Citat: "Current evidence suggests that creatine monohydrate supplementation may confer beneficial effects on cognitive function in adults, particularly in the domains of memory, attention time"
- sustine: [C326] (evidence) Articolul relatează că o meta-analiză a identificat beneficii de memorie la persoane sănătoase, mai ales la vârstnici. — [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/) Citat: "improves memory performance in healthy individuals, particularly in older adults, according to a meta-analysis"

### Monohidrat, doză și durată: Monohidratul este forma cel mai mult studiată. Doza, durata și momentul optim pentru efecte cognitive rămân necunoscute. Protocoalele cu rezultate favorabile în privarea de somn și rezultatele slabe la 5 g/zi timp de șase săptămâni provin din contexte diferite și nu stabilesc o relație doză–răspuns.
Incredere: medium
- sustine: [C40] (observation) La data recenziei, autorii semnalau lipsa studiilor doză–răspuns și eterogenitatea protocoalelor. — [S327](https://www.mdpi.com/2072-6643/13/2/586) Citat: "So far, dose-response studies are lacking and protocols are heterogenous."
- sustine: [C76] (observation) Forma de creatină evaluată pentru efectele cognitive la adulți a fost monohidratul. — [S19](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) Citat: "This study aimed to evaluate the effects of creatine monohydrate supplementation on cognitive function in adults"
- sustine: [C92] (observation) Studiul a avut design încrucișat, randomizat, dublu-orb și controlat cu placebo, cu 5 g/zi timp de șase săptămâni în fiecare perioadă. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "Our trial was cross-over, double-blind, placebo-controlled, and randomised, with daily supplementation of 5g for six weeks each."
- sustine: [C94] (evidence) Analiza a furnizat dovezi slabe în favoarea unui beneficiu cognitiv mic și dovezi puternice împotriva unui efect mare. — [S294](https://www.medrxiv.org/content/10.1101/2023.04.05.23288194v1) Citat: "weak evidence in favour of a small beneficial creatine effect and strong evidence against a large creatine effect."
- sustine: [C110] (evidence) Autorii citează studii anterioare în care 20 g de monohidrat pe zi timp de șapte zile au îmbunătățit performanța la sarcini cognitive complexe după privare totală de somn. — [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8) Citat: "ingesting 20 g⋅day−1 of creatine-monohydrate for 7 days improved complex cognitive task performance and mood following 18 to 36 h of total sleep deprivation in healthy university students"
- sustine: [C138] (evidence) Articolul relatează că o doză unică de 0,35 g/kg a atenuat deteriorarea cognitivă în timpul privării de somn într-un studiu anterior. — [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) Citat: "The current researchers previously demonstrated that a high single dose of 0.35 g/kg creatine attenuated cognitive impairment during sleep deprivation."
- sustine: [C148] (evidence) O doză unică de 0,2 g/kg a fost asociată cu atenuarea declinului cognitiv în timpul privării de somn. — [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) Citat: "Our results show that a dose of 0.2 g/kg creatine is associated with a reduced deterioration in cognitive performance during sleep deprivation."
- sustine: [C149] (evidence) Autorii raportează o îmbunătățire de până la 12%, cu un efect mai mic decât cel raportat anterior la 0,35 g/kg. — [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) Citat: "Although the effect is less pronounced than with a high dose of 0.35 g/kg, there is still an improvement of up to 12%."
- sustine: [C189] (observation) Medicul citat precizează că doza și momentul optim al administrării sunt încă studiate. — [S317](https://livehealthy.muhealth.org/stories/want-bigger-gains-your-brain-6-facts-about-creatine-and-brain-health) Citat: "Researchers are still studying how to optimize the dose and timing"
- sustine: [C200] (observation) Monohidratul este prezentat drept forma de creatină cea mai studiată și mai frecvent utilizată. — [S152](https://www.sciencedaily.com/releases/2026/05/260504023828.htm) Citat: "Creatine monohydrate is the most widely studied and commonly used form of creatine supplement."
- sustine: [C215] (evidence) Efectele asupra altor domenii cognitive rămân incerte, iar doza optimă și mecanismul sunt întrebări deschise. — [S237](https://www.medscape.com/viewarticle/creatine-supplement-ready-clinical-use-2025a1000inm) Citat: "but its effect on other cognitive domains remains unclear, leaving questions around ideal dosing and the mechanisms underlying potential cognitive enhancement."

### Privare sau restricție de somn: În privarea acută de somn, creatina poate atenua declinul la unele sarcini cognitive. Au fost raportate efecte după doze unice de 0,2 și 0,35 g/kg. Într-un experiment, efectul maxim a apărut la aproximativ patru ore și a fost observat până la nouă ore. Un studiu cu restricție de somn a avut rezultate nule.
Incredere: medium
- sustine: [C47] (evidence) O doză mare unică a atenuat declinul cognitiv indus de privarea de somn, cu un efect raportat până la nouă ore și un maxim la patru ore. — [S22](https://www.nature.com/articles/s41598-024-54249-9) Citat: "Our study showed the effect of a high dose of creatine against sleep deprivation-induced deterioration in cognitive performance, lasting up to 9 h and showing its maximum cognitive effect at 4 h after"
- sustine: [C79] (evidence) Revizuirea raportează beneficii în condiții de cerere energetică crescută, precum privarea de somn. — [S366](https://doi.org/10.12775/jehs.2026.88.69419) Citat: "Beneficial effects were also noted in conditions of increased energy demand, such as sleep deprivation."
- CONTRAZICE: [C109] (evidence) În acest studiu cu restricție de somn, autorii nu au detectat efecte ale suplimentării asupra variabilelor cognitive sau fiziologice măsurate. — [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8) Citat: "Contrary to our hypotheses, we observed no effect of CS on any cognitive or physiological variable."
- sustine: [C110] (evidence) Autorii citează studii anterioare în care 20 g de monohidrat pe zi timp de șapte zile au îmbunătățit performanța la sarcini cognitive complexe după privare totală de somn. — [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8) Citat: "ingesting 20 g⋅day−1 of creatine-monohydrate for 7 days improved complex cognitive task performance and mood following 18 to 36 h of total sleep deprivation in healthy university students"
- sustine: [C137] (evidence) După 24 de ore de privare de somn, autorii au raportat efecte favorabile asupra dispoziției și a sarcinilor solicitante pentru cortexul prefrontal. — [S264](https://oadoi.org/10.1007/s00213-005-0269-z) Citat: "Following 24-h sleep deprivation, creatine supplementation had a positive effect on mood state and tasks that place a heavy stress on the prefrontal cortex."
- sustine: [C138] (evidence) Articolul relatează că o doză unică de 0,35 g/kg a atenuat deteriorarea cognitivă în timpul privării de somn într-un studiu anterior. — [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) Citat: "The current researchers previously demonstrated that a high single dose of 0.35 g/kg creatine attenuated cognitive impairment during sleep deprivation."
- sustine: [C148] (evidence) O doză unică de 0,2 g/kg a fost asociată cu atenuarea declinului cognitiv în timpul privării de somn. — [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) Citat: "Our results show that a dose of 0.2 g/kg creatine is associated with a reduced deterioration in cognitive performance during sleep deprivation."
- sustine: [C155] (evidence) În studiul descris, viteza de procesare în timpul privării de somn a fost mai mare cu creatină decât cu placebo. — [S276](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder) Citat: "Gordjinejad found that processing speed was much faster in the creatine group compared with the placebo group."
- sustine: [C333] (evidence) Raportul identifică menținerea performanței în timpul privării de somn ca rezultatul cel mai consecvent din literatura sintetizată. — [S392](https://github.com/mesw/creatine-sleep-report) Citat: "The strongest and most consistent finding is that creatine protects performance during sleep deprivation"

### Vârstă: La adulții sănătoși în vârstă, semnalul pentru memorie pare mai pronunțat decât la adulții tineri. Amploarea beneficiului rămâne incertă, iar rezultatele privind cogniția la vârstnici, inclusiv la femeile vârstnice, sunt mixte.
Incredere: medium
- sustine: [C1] (evidence) Sinteza citează îmbunătățiri ale memoriei în grupa de 66–76 de ani. — [S10](https://oadoi.org/10.12775/qs.2025.43.62359) Citat: "Cognitively, older adults may derive relatively greater benefit from creatine, with notable improvements in memory observed in the 66–76 age group."
- sustine: [C36] (evidence) Recenzia semnalează beneficii pentru cogniție și memorie mai ales la vârstnici și în condiții de stres metabolic precum privarea de somn. — [S290](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/) Citat: "Creatine supplementation can improve cognition and memory, especially in older adults or during times of metabolic stress (i.e., sleep deprivation)."
- CONTRAZICE: [C50] (evidence) Dovezile privind cogniția la adulții vârstnici rămân neconcludente, deși unele studii sugerează beneficii în anumite domenii cognitive. — [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063) Citat: "Evidence regarding cognitive function remains inconclusive, although some studies reported potential benefits in selected cognitive domains."
- sustine: [C78] (evidence) Cele mai consecvente rezultate din studiile selectate au fost observate la vârstnici, mai ales pentru memorie. — [S366](https://doi.org/10.12775/jehs.2026.88.69419) Citat: "The most consistent results were observed in the elderly, especially in terms of memory."
- sustine: [C99] (evidence) Revizuirea semnalează posibile beneficii pentru memorie, în special la adulții în vârstă, cu îmbunătățiri moderate în condiții fără stres. — [S341](https://apcz.umk.pl/QS/article/view/58256) Citat: "It also showed potential benefits for memory, particularly in older adults, with moderate improvements in non-stress conditions."
- CONTRAZICE: [C126] (evidence) Articolul descrie dovezile privind beneficiile cognitive ale monohidratului de creatină la femeile în vârstă ca fiind mixte. — [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx) Citat: "Aging can affect memory, attention, and other cognitive abilities, with mixed evidence on the benefits of CrM supplementation in older women."
- sustine: [C211] (evidence) Sinteza raportează un efect global mic asupra memoriei, cu o diferență medie standardizată de 0,29 și un efect mai mare la vârstnici. — [S390](https://github.com/tokyonocturn/creatine-evidence-review) Citat: "Small memory effect overall (SMD 0.29), larger in older adults"
- sustine: [C326] (evidence) Articolul relatează că o meta-analiză a identificat beneficii de memorie la persoane sănătoase, mai ales la vârstnici. — [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/) Citat: "improves memory performance in healthy individuals, particularly in older adults, according to a meta-analysis"

## 6. Contradictii

- [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/) vs [S89](https://note.com/txksr/n/nda823c4e9419?hl=en): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/) vs [S385](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S10](https://oadoi.org/10.12775/qs.2025.43.62359) vs [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S10](https://oadoi.org/10.12775/qs.2025.43.62359) vs [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S10](https://oadoi.org/10.12775/qs.2025.43.62359) vs [S366](https://doi.org/10.12775/jehs.2026.88.69419): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S10](https://oadoi.org/10.12775/qs.2025.43.62359) vs [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S10](https://oadoi.org/10.12775/qs.2025.43.62359) vs [S390](https://github.com/tokyonocturn/creatine-evidence-review): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S89](https://note.com/txksr/n/nda823c4e9419?hl=en): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S318](https://neurolaunch.com/creatine-for-brain-health/): Rezultatele favorabile privind oboseala mintală în timpul calculelor repetitive coexistă cu rezultate neconcludente la nivelul literaturii sintetizate.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S336](https://zoe.com/learn/creatine-supplements-brain-health): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S368](https://doi.org/10.12775/qs.2026.55.71118): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S377](https://doi.org/10.3390/healthcare10020186): Rezultatele favorabile privind oboseala mintală în timpul calculelor repetitive coexistă cu rezultate neconcludente la nivelul literaturii sintetizate.
- [S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) vs [S385](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S22](https://www.nature.com/articles/s41598-024-54249-9) vs [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S22](https://www.nature.com/articles/s41598-024-54249-9) vs [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S22](https://www.nature.com/articles/s41598-024-54249-9) vs [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S38](https://oadoi.org/10.1186/s12916-023-03146-5) vs [S320](https://neurolaunch.com/creatine/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S38](https://oadoi.org/10.1186/s12916-023-03146-5) vs [S377](https://doi.org/10.3390/healthcare10020186): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S38](https://oadoi.org/10.1186/s12916-023-03146-5) vs [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8) vs [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S55](https://link.springer.com/article/10.1007/s41782-026-00380-8) vs [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S89](https://note.com/txksr/n/nda823c4e9419?hl=en) vs [S385](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx) vs [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx) vs [S390](https://github.com/tokyonocturn/creatine-evidence-review): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) vs [S38](https://oadoi.org/10.1186/s12916-023-03146-5): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) vs [S320](https://neurolaunch.com/creatine/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) vs [S377](https://doi.org/10.3390/healthcare10020186): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S125](https://link.springer.com/article/10.1186/s12916-023-03146-5) vs [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S132](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) vs [S337](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/): Mai multe studii în privare de somn au raportat atenuarea declinului cognitiv, iar un studiu cu restricție de somn a avut rezultate nule. Condițiile de somn și protocoalele diferă.
- [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) vs [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) vs [S336](https://zoe.com/learn/creatine-supplements-brain-health): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/) vs [S336](https://zoe.com/learn/creatine-supplements-brain-health): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) vs [S211](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) vs [S292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691485/): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) vs [S336](https://zoe.com/learn/creatine-supplements-brain-health): Unele studii la adulți tineri au raportat rezultate nule, iar altele au găsit câștiguri la anumite probe. Rezultatele favorabile includ studii pe participanți cu dietă fără carne, ceea ce limitează comparația directă.
- [S318](https://neurolaunch.com/creatine-for-brain-health/) vs [S377](https://doi.org/10.3390/healthcare10020186): Rezultatele favorabile privind oboseala mintală în timpul calculelor repetitive coexistă cu rezultate neconcludente la nivelul literaturii sintetizate.
- [S320](https://neurolaunch.com/creatine/) vs [S377](https://doi.org/10.3390/healthcare10020186): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S320](https://neurolaunch.com/creatine/) vs [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S366](https://doi.org/10.12775/jehs.2026.88.69419) vs [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S366](https://doi.org/10.12775/jehs.2026.88.69419) vs [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S366](https://doi.org/10.12775/jehs.2026.88.69419) vs [S390](https://github.com/tokyonocturn/creatine-evidence-review): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S368](https://doi.org/10.12775/qs.2026.55.71118) vs [S3](https://www.todaysdietitian.com/focus-on-fitness-creatine/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S368](https://doi.org/10.12775/qs.2026.55.71118) vs [S89](https://note.com/txksr/n/nda823c4e9419?hl=en): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S368](https://doi.org/10.12775/qs.2026.55.71118) vs [S385](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/): Unele sinteze raportează îmbunătățiri ale atenției și vitezei de procesare, în timp ce altele descriu rezultate neconcludente sau nu identifică efecte semnificative în aceste domenii.
- [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063) vs [S118](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063) vs [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063) vs [S366](https://doi.org/10.12775/jehs.2026.88.69419): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S371](https://doi.org/10.31435/ijitss.3(51).2026.6063) vs [S390](https://github.com/tokyonocturn/creatine-evidence-review): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.
- [S377](https://doi.org/10.3390/healthcare10020186) vs [S438](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/): Unele rezultate indică un avantaj de memorie sau de performanță cognitivă pentru vegetarieni, iar un alt studiu nu a găsit indicii că aceștia ar beneficia mai mult decât omnivorii.
- [S390](https://github.com/tokyonocturn/creatine-evidence-review) vs [S340](https://www.nutraingredients.com/Article/2025/03/07/from-muscle-to-memory-and-menstruation-a-round-up-of-the-latest-creatine-science/): Sintezele care evidențiază câștiguri de memorie la vârstnici coexistă cu evaluări care descriu dovezile cognitive la vârstnici sau la femeile vârstnice ca fiind mixte ori neconcludente.

## 7. Dependente intre surse si originea informatiilor duplicate

- Origine [S7]: [S7] derived_from [S22] (69% din text apare si in sursa mai veche); [S25] derived_from [S22] (58% din text apare si in sursa mai veche)
- Origine [S13]: [S360] duplicate_of [S13] (text identic)
- Origine [S18]: [S70] duplicate_of [S18] (text identic); [S343] duplicate_of [S18] (text identic)
- Origine [S19]: [S142] near_duplicate_of [S19] (jaccard=0.87); [S291] near_duplicate_of [S19] (jaccard=0.92)
- Origine [S32]: [S194] duplicate_of [S32] (text identic); [S309] duplicate_of [S32] (text identic); [S321] duplicate_of [S32] (text identic); [S334] duplicate_of [S32] (text identic)
- Origine [S38]: [S38] derived_from [S125] (77% din text apare si in sursa mai veche); [S38] derived_from [S232] (83% din text apare si in sursa mai veche); [S125] derived_from [S232] (93% din text apare si in sursa mai veche); [S265] duplicate_of [S38] (text identic)
- Origine [S49]: [S287] duplicate_of [S49] (text identic)
- Origine [S140]: [S140] derived_from [S337] (83% din text apare si in sursa mai veche); [S140] derived_from [S414] (74% din text apare si in sursa mai veche); [S414] derived_from [S337] (83% din text apare si in sursa mai veche)
- Origine [S143]: [S143] near_duplicate_of [S313] (jaccard=0.94)
- Origine [S233]: [S404] duplicate_of [S233] (text identic)
- Origine [S277]: [S277] derived_from [S312] (89% din text apare si in sursa mai veche); [S277] semantic_duplicate_of [S312] (100% din pasaje au echivalent)
- Origine [S278]: [S278] derived_from [S290] (91% din text apare si in sursa mai veche); [S278] semantic_duplicate_of [S290] (100% din pasaje au echivalent)
- Origine [S341]: [S361] duplicate_of [S341] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (33): creatine cognitive performance / privire generala, creatine cognitive performance / recomandari, creatine cognitive performance / experiente directe, creatine cognitive performance / opinii profesionale, creatine cognitive performance / critici, creatine cognitive performance / comparatii, creatine cognitive performance / dovezi/date, creatine supplementation / privire generala, creatine supplementation / recomandari, creatine supplementation / experiente directe, creatine supplementation / opinii profesionale, creatine supplementation / critici, supplementation increases brain / recomandari, supplementation increases brain / experiente directe, brain health / privire generala, brain health / recomandari, brain health / experiente directe, brain health / critici, creatine monohydrate / privire generala, creatine monohydrate / recomandari.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 168 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (6x), http_429 (4x), bing news (2x), wikinews (1x)
- 117 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 33, 'http_403': 28, 'fara_text': 22, 'pagina_blocaj': 20, 'text_scurt': 9, 'robots_disallowed': 4, 'http_404': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- 1 afirmatii au citate care NU au fost gasite exact in textul sursei.
- Semnalat la sinteza: Mai multe studii au eșantioane mici, inclusiv unele experimente cu privare sau restricție de somn. [C108] [C136] [C143] [C154] [C163]
- Semnalat la sinteza: Populațiile, dozele, duratele și sarcinile cognitive diferă între studii. Unele sinteze includ și persoane cu afecțiuni, ceea ce limitează aplicarea estimărilor lor la adulții sănătoși. [C6] [C40] [C75] [C206] [C225]
- Semnalat la sinteza: Mai multe afirmații rezumă același experiment sau aceeași meta-analiză. Numărul de ID-uri nu reprezintă numărul de confirmări independente. [C47] [C56] [C293] [C167] [C312] [C335]
- Semnalat la sinteza: Un comentariu metodologic susține că o meta-analiză favorabilă a tratat drept independente rezultate cognitive corelate, măsurate la aceiași participanți. [C176] [C312] [C313]
- Semnalat la sinteza: Rezultatele pentru combinațiile cu cofeină, guarana sau beta-alanină nu permit atribuirea întregului efect creatinei. Pentru combinația cu cofeină, rezultatele favorabile la interferența Stroop au coexistat cu lipsa unei îmbunătățiri clare la majoritatea măsurilor. [C65] [C66] [C84] [C165] [C220] [C221]
- Semnalat la sinteza: Diferența raportată între 0,2 și 0,35 g/kg provine dintr-o comparație cu un studiu anterior. Doza optimă pentru cogniție rămâne deschisă. [C129] [C131] [C149] [C215]
- Semnalat la sinteza: Acuratețea, reproductibilitatea și interpretarea măsurătorilor de creatină cerebrală limitează concluziile despre mecanism. [C80] [C198] [C266]
