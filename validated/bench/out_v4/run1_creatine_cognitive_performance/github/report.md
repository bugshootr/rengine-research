# Raport de cercetare #1: creatine cognitive performance

- Obiectiv: Does creatine supplementation improve cognitive performance in healthy adults, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/157 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 809 |
|   din cautari | 809 |
|   din snowballing | 0 |
| surse distincte | 484 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 461 |
| extrase (complet / partial / esuat / omis) | 133 / 29 / 55 / 33 |
| analizate (evaluate pe grila) | 215 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 157 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:gunoi_fragment: 23, dedup:redundant_semantic: 20, dedup:duplicat_exact: 11, dedup:aproape_identic: 3, content:gunoi_continut: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| creatine cognitive performance | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc |
| creatine supplementation | slab 2ind/2conc | slab 2ind/2conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc | OK 12ind/10conc | OK 23ind/24conc |
| supplementation increases brain | OK 5ind/5conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 13ind/13conc | OK 10ind/10conc | OK 21ind/22conc | OK 64ind/58conc |
| brain health | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 4ind/4conc | slab 1ind/1conc | OK 4ind/4conc | OK 13ind/12conc |
| creatine monohydrate | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 4ind/4conc | slab 2ind/2conc |
| muscle growth | OK 5ind/5conc | slab 2ind/2conc | LIPSA 0ind/0conc | OK 6ind/5conc | slab 2ind/2conc | OK 14ind/14conc | OK 34ind/32conc |
| healthy adults | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 5ind/5conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.7 | 100 | 96 | 73 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 2 | 94.5 | 100 | 95 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 3 | 86.9 | 100 | 93 | 73 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 4 | 85.5 | 92 | 100 | 71 | academic | [Beyond the Muscle: Assessing the Efficacy of Oral Creatine Supplementa](https://oadoi.org/10.12775/qs.2026.55.71133) |
| 5 | 84.8 | 96 | 93 | 76 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 6 | 84.1 | 95 | 100 | 77 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 7 | 83.3 | 99 | 93 | 67 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 8 | 82.9 | 97 | 91 | 74 | academic | [Dose-Response of Creatine Supplementation on Cognitive Function in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) |
| 9 | 82.8 | 98 | 95 | 74 | academic | [Creatine supplementation with specific view to exercise/sports ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/) |
| 10 | 82.6 | 100 | 91 | 71 | academic | [Effects of Creatine Supplementation on Brain Function and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/) |
| 11 | 82.2 | 100 | 92 | 72 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 12 | 82.1 | 91 | 97 | 77 | academic | [The Effect of Creatine Nitrate and Caffeine Individually or Combined o](https://pdfs.semanticscholar.org/fd70/35ece17aadf279dd4fb8cd1a884c940af072.pdf) |
| 13 | 81.4 | 99 | 91 | 73 | academic | ["Heads Up" for Creatine Supplementation and its Potential Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/) |
| 14 | 81.4 | 100 | 91 | 69 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |
| 15 | 81.0 | 97 | 90 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ran](https://oadoi.org/10.1186/s12916-023-03146-5) |
| 16 | 79.9 | 100 | 74 | 71 | article | [Why Creatine Is Suddenly Trending Beyond The Gym](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm) |
| 17 | 79.6 | 93 | 92 | 79 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 18 | 77.4 | 93 | 97 | 64 | academic | [THE EFFECTS OF CREATINE SUPPLEMENTATION ON MUSCLE AND COGNITIVE FUNCTI](https://doi.org/10.31435/ijitss.3(51).2026.6063) |
| 19 | 77.0 | 100 | 82 | 63 | academic | [Creatine in adult health and performance: A literature review](https://doi.org/10.12775/qs.2025.47.66807) |
| 20 | 75.8 | 92 | 90 | 79 | academic | [Single dose creatine improves cognitive performance and induces change](https://oadoi.org/10.1038/s41598-024-54249-9) |
| 21 | 75.6 | 100 | 69 | 75 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 22 | 75.0 | 87 | 97 | 64 | academic | [The Efficacy of Creatine Supplementation in Improving Cognitive Perfor](https://oadoi.org/10.21801/ppcrj.2022.84.4) |
| 23 | 74.8 | 97 | 79 | 79 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 24 | 74.6 | 91 | 91 | 74 | academic | [Creatine supplementation and exercise in aging: a narrative review of ](https://doi.org/10.3389/fnut.2025.1687719) |
| 25 | 74.0 | 87 | 99 | 72 | academic | [Effects of Four Weeks of Beta-Alanine Supplementation Combined with On](https://oadoi.org/10.3390/ijerph19137992) |
| 26 | 73.9 | 90 | 90 | 79 | academic | [The Impact of Creatine Supplementation on Physical Performance, Cognit](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) |
| 27 | 73.8 | 92 | 91 | 71 | academic | [Creatine Supplementation and Cognitive Function: Mechanisms, Human Evi](https://doi.org/10.12775/qs.2026.65.74048) |
| 28 | 73.6 | 85 | 95 | 80 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 29 | 73.4 | 95 | 91 | 61 | academic | [Creatine supplementation and cognitive function across different popul](https://doi.org/10.12775/jehs.2026.88.69419) |
| 30 | 73.2 | 89 | 93 | 76 | academic | [Creatine and cognitive function: Why has physiological plausibility no](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693954/) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.7 | 100 | 96 | 73 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 2 | 94.5 | 100 | 95 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 3 | 86.9 | 100 | 93 | 73 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 10 | 82.6 | 100 | 91 | 71 | academic | [Effects of Creatine Supplementation on Brain Function and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/) |
| 11 | 82.2 | 100 | 92 | 72 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 14 | 81.4 | 100 | 91 | 69 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |
| 16 | 79.9 | 100 | 74 | 71 | article | [Why Creatine Is Suddenly Trending Beyond The Gym](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm) |
| 19 | 77.0 | 100 | 82 | 63 | academic | [Creatine in adult health and performance: A literature review](https://doi.org/10.12775/qs.2025.47.66807) |
| 21 | 75.6 | 100 | 69 | 75 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 52 | 68.0 | 100 | 64 | 61 | article | [Single-dose creatine may support cognition in sleep deprivation: Study](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 85.5 | 92 | 100 | 71 | academic | [Beyond the Muscle: Assessing the Efficacy of Oral Creatine Supplementa](https://oadoi.org/10.12775/qs.2026.55.71133) |
| 6 | 84.1 | 95 | 100 | 77 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 44 | 69.3 | 82 | 100 | 72 | academic | [Effects of creatine hydrochloride supplementation on physical performa](https://doi.org/10.16926/par.2021.09.11) |
| 49 | 68.3 | 80 | 100 | 70 | academic | [CREATINE MONOHYDRATE SUPPLEMENTATION IN ATHLETIC POPULATIONS: IMPLICAT](https://oadoi.org/10.31435/ijitss.2(50).2026.5329) |
| 25 | 74.0 | 87 | 99 | 72 | academic | [Effects of Four Weeks of Beta-Alanine Supplementation Combined with On](https://oadoi.org/10.3390/ijerph19137992) |
| 59 | 65.8 | 80 | 98 | 69 | academic | [Can Nutrients and Dietary Supplements Potentially Improve Cognitive Pe](https://doi.org/10.3390/healthcare10020186) |
| 18 | 77.4 | 93 | 97 | 64 | academic | [THE EFFECTS OF CREATINE SUPPLEMENTATION ON MUSCLE AND COGNITIVE FUNCTI](https://doi.org/10.31435/ijitss.3(51).2026.6063) |
| 32 | 72.5 | 92 | 97 | 59 | academic | [Role Of Creatine Supplementation In Enhanching Cognitive Function In T](https://doi.org/10.33005/jdiversemedres.v2i12.289) |
| 12 | 82.1 | 91 | 97 | 77 | academic | [The Effect of Creatine Nitrate and Caffeine Individually or Combined o](https://pdfs.semanticscholar.org/fd70/35ece17aadf279dd4fb8cd1a884c940af072.pdf) |
| 22 | 75.0 | 87 | 97 | 64 | academic | [The Efficacy of Creatine Supplementation in Improving Cognitive Perfor](https://oadoi.org/10.21801/ppcrj.2022.84.4) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 56 | 67.0 | 82 | 93 | 83 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://pmc.ncbi.nlm.nih.gov/articles/PMC13119191/) |
| 40 | 70.3 | 83 | 92 | 83 | academic | [Effect of Creatine Supplementation on Cognitive Performance ... - Spri](https://link.springer.com/article/10.1007/s41782-026-00380-8) |
| 54 | 67.5 | 83 | 90 | 82 | academic | [Single-Dose Creatine Reduces Sleep Deprivation-Induced Deterioration i](https://doi.org/10.3390/nu18081192) |
| 80 | 59.1 | 81 | 58 | 81 | code | [tokyonocturn/creatine-evidence-review](https://github.com/tokyonocturn/creatine-evidence-review) |
| 41 | 69.9 | 83 | 93 | 81 | academic | [Creatine Supplementation Across Health and Performance Outcomes: An ..](https://www.mdpi.com/2072-6643/18/22/3776) |
| 28 | 73.6 | 85 | 95 | 80 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 23 | 74.8 | 97 | 79 | 79 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 20 | 75.8 | 92 | 90 | 79 | academic | [Single dose creatine improves cognitive performance and induces change](https://oadoi.org/10.1038/s41598-024-54249-9) |
| 26 | 73.9 | 90 | 90 | 79 | academic | [The Impact of Creatine Supplementation on Physical Performance, Cognit](https://pdfs.semanticscholar.org/bc69/09dd2d687689a031cb112c2d093879d008c8.pdf) |
| 31 | 72.7 | 82 | 93 | 79 | academic | [Effect of a creatine-guarana complex on muscular power and cognitive p](https://oadoi.org/10.1016/j.scispo.2015.04.002) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.7 | 100 | 96 | 73 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 2 | 94.5 | 100 | 95 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 3 | 86.9 | 100 | 93 | 73 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 4 | 85.5 | 92 | 100 | 71 | academic | [Beyond the Muscle: Assessing the Efficacy of Oral Creatine Supplementa](https://oadoi.org/10.12775/qs.2026.55.71133) |
| 5 | 84.8 | 96 | 93 | 76 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 6 | 84.1 | 95 | 100 | 77 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 7 | 83.3 | 99 | 93 | 67 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 8 | 82.9 | 97 | 91 | 74 | academic | [Dose-Response of Creatine Supplementation on Cognitive Function in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 16 | 79.9 | 100 | 74 | 71 | article | [Why Creatine Is Suddenly Trending Beyond The Gym](https://www.medindia.net/health/conditions/why-creatine-is-suddenly-trending-beyond-the-gym.htm) |
| 23 | 74.8 | 97 | 79 | 79 | article | [Can Creatine Boost Brain Power? What Science Says](https://www.medindia.net/health_statistics/health_facts/can-creatine-boost-brain-power-what-science-says.htm) |
| 36 | 71.3 | 94 | 82 | 68 | article | [The Impact of Creatine Supplementation on Physical Performance ...](https://apcz.umk.pl/QS/article/view/58256) |
| 37 | 70.8 | 95 | 75 | 70 | article | [Creatine's Brain Benefits: Cognitive Boost and Risks](https://neurolaunch.com/creatine-for-brain-health/) |
| 42 | 69.5 | 98 | 76 | 57 | article | [Creatine supplements may boost cognitive performance after poor sleep](https://www.medicalnewstoday.com/articles/creatine-improves-cognitive-performance-sleep-deprivation-study) |
| 47 | 68.8 | 92 | 73 | 76 | article | [Creatine and Women’s Brain Health: Effects on Cognition, Mood, and Ene](https://www.news-medical.net/health/Creatine-and-Womene28099s-Brain-Health-Effects-on-Cognition-Mood-and-Energy-Metabolism.aspx) |
| 52 | 68.0 | 100 | 64 | 61 | article | [Single-dose creatine may support cognition in sleep deprivation: Study](https://www.nutraingredients.com/Article/2026/04/21/single-dose-creatine-may-support-cognition-in-sleep-deprivation-study/) |
| 53 | 68.0 | 93 | 73 | 64 | article | [Can Creatine Make You Smarter?](https://www.menshealth.com/uk/nutrition/a63369007/creatine-brain-health/) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 80 | 59.1 | 81 | 58 | 81 | code | [tokyonocturn/creatine-evidence-review](https://github.com/tokyonocturn/creatine-evidence-review) |
| 94 | 54.3 | 79 | 62 | 70 | code | [dawsonmiller03/creatine-cognition-study](https://github.com/dawsonmiller03/creatine-cognition-study) |
| 123 | 47.7 | 85 | 42 | 61 | code | [zubairyaqoob428-ship-it/Creatine-Monohydrate-Powder](https://github.com/zubairyaqoob428-ship-it/Creatine-Monohydrate-Powder) |
| 149 | 41.6 | 62 | 55 | 77 | code | [mesw/creatine-sleep-report](https://github.com/mesw/creatine-sleep-report) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 104 | 52.3 | 100 | 37 | 40 | forum | [Creatine supplementation research fails to support the theoretical bas](https://www.reddit.com/r/ScientificNutrition/comments/1ccmajk/creatine_supplementation_research_fails_to/) |
| 115 | 50.0 | 100 | 30 | 40 | forum | [Creatine: A Cognitive Enhancer? I would appreciate any and all ... - R](https://www.reddit.com/r/Nootropics/comments/2nu5zc/creatine_a_cognitive_enhancer_i_would_appreciate/) |
| 119 | 48.8 | 98 | 37 | 40 | forum | [The effects of creatine supplementation on cognitive function in adult](https://www.reddit.com/r/Creatine/comments/1ehc67n/the_effects_of_creatine_supplementation_on/) |
| 122 | 48.1 | 88 | 52 | 40 | forum | ["The effects of creatine supplementation on cognitive performance - a ](https://www.reddit.com/r/Nootropics/comments/12rvgme/the_effects_of_creatine_supplementation_on/) |
| 130 | 45.7 | 93 | 34 | 40 | forum | [Creatine supplementation does not improve cognitive function in young ](https://www.reddit.com/r/NooTopics/comments/v4z98x/creatine_supplementation_does_not_improve/) |
| 136 | 44.4 | 94 | 34 | 35 | forum | [Effects of creatine supplementation on cognitive function of ... - Red](https://www.reddit.com/r/Nootropics/comments/e8pbnf/effects_of_creatine_supplementation_on_cognitive/) |
| 138 | 43.9 | 91 | 37 | 40 | forum | [Commentary: The effects of creatine supplementation on cognitive funct](https://www.reddit.com/r/ScientificNutrition/comments/1tilwwl/commentary_the_effects_of_creatine/) |
| 139 | 43.8 | 89 | 37 | 40 | forum | [Effects of creatine supplementation on cognitive function of healthy i](https://www.reddit.com/r/ScientificNutrition/comments/pftvm4/effects_of_creatine_supplementation_on_cognitive/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 21 | 75.6 | 100 | 69 | 75 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 58 | 65.8 | 92 | 79 | 60 | news | [Creatine: The bodybuilding supplement that boosts brainpower - BBC](https://www.bbc.com/future/article/20250523-the-surprising-health-benefits-of-taking-creatine-powder) |
| 68 | 62.7 | 92 | 69 | 72 | news | [Rising from a chair gets harder with age. Could creatine help?](https://www.news-medical.net/news/20261210/Rising-from-a-chair-gets-harder-with-age-Could-creatine-help.aspx) |
| 75 | 60.7 | 96 | 49 | 69 | news | [Should you take creatine? Benefits, side effects and safety](https://medicalxpress.com/news/2026-12-creatine-benefits-side-effects-safety.html) |
| 83 | 58.8 | 95 | 72 | 55 | news | [Caffeine vs. creatine: The impact on cognitive and physical performanc](https://www.news-medical.net/news/20240311/Caffeine-vs-creatine-The-impact-on-cognitive-and-physical-performances.aspx) |
| 89 | 55.9 | 100 | 54 | 52 | news | [Is creatine safe and effective for older adults? What the latest resea](https://medicalxpress.com/news/2025-03-creatine-safe-effective-older-adults.html) |
| 98 | 53.9 | 84 | 64 | 63 | news | [Why everyone's talking about creatine - UCLA Health](https://www.uclahealth.org/news/article/why-everyones-talking-about-creatine) |
| 102 | 52.8 | 95 | 70 | 55 | news | [Creatine offers broad health benefits beyond fitness](https://www.news-medical.net/news/20250609/Creatine-offers-broad-health-benefits-beyond-fitness.aspx) |

### Subdirectia: brain health

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 61 | 64.4 | 92 | 70 | 66 | article | [Creatine Supplements and Brain Health: The Evidence](https://zoe.com/learn/creatine-supplements-brain-health) |
| 108 | 51.9 | 86 | 67 | 60 | article | [Can creatine help your mental health? Here's what the latest evidence ](https://theconversation.com/can-creatine-help-your-mental-health-heres-what-the-latest-evidence-says-289174) |
| 120 | 48.5 | 79 | 69 | 40 | academic | [Cognitive performance and MR markers of cerebral injury in cognitively](https://oadoi.org/10.1212/01.WNL.0000072264.75989.B8) |
| 126 | 46.9 | 82 | 59 | 33 | academic | [(PDF) Creatine in Cognitive Performance: A Commentary - ResearchGate](https://www.researchgate.net/publication/377329462_Creatine_in_Cognitive_Performance_A_Commentary) |
| 137 | 44.0 | 78 | 64 | 37 | academic | [Creatine in Cognitive Performance: A Commentary](https://doi.org/10.2174/0118761429272915231122112748) |
| 149 | 41.6 | 62 | 55 | 77 | code | [mesw/creatine-sleep-report](https://github.com/mesw/creatine-sleep-report) |
| 150 | 40.8 | 86 | 37 | 40 | forum | [Creatine for cognition — what the brain research actually shows : r/Su](https://www.reddit.com/r/Supplements/comments/1ueck3p/creatine_for_cognition_what_the_brain_research/) |
| 156 | 40.1 | 80 | 44 | 40 | forum | [When to take creatine for brain health: My 30-day experiment results :](https://www.reddit.com/r/Supplements/comments/1rw4vno/when_to_take_creatine_for_brain_health_my_30day/) |

### Subdirectia: creatine cognitive performance

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.7 | 100 | 96 | 73 | academic | [Creatine supplementation: bioavailability and effects on physical and ](https://oadoi.org/10.12775/qs.2025.43.62359) |
| 12 | 82.1 | 91 | 97 | 77 | academic | [The Effect of Creatine Nitrate and Caffeine Individually or Combined o](https://pdfs.semanticscholar.org/fd70/35ece17aadf279dd4fb8cd1a884c940af072.pdf) |
| 17 | 79.6 | 93 | 92 | 79 | academic | [Single dose creatine improves cognitive performance and ... - Nature](https://www.nature.com/articles/s41598-024-54249-9) |
| 19 | 77.0 | 100 | 82 | 63 | academic | [Creatine in adult health and performance: A literature review](https://doi.org/10.12775/qs.2025.47.66807) |
| 21 | 75.6 | 100 | 69 | 75 | news | [Creatine for Brain Energy and Cognitive Performance: 2026 Science Guid](https://www.betterlife-lab.com/blogs/news/creatine-for-brain-energy-the-cognitive-benefits-beyond-muscle) |
| 22 | 75.0 | 87 | 97 | 64 | academic | [The Efficacy of Creatine Supplementation in Improving Cognitive Perfor](https://oadoi.org/10.21801/ppcrj.2022.84.4) |
| 28 | 73.6 | 85 | 95 | 80 | academic | [The effects of creatine supplementation on cognitive function in adult](https://pmc.ncbi.nlm.nih.gov/articles/PMC11275561/) |
| 38 | 70.5 | 89 | 92 | 66 | academic | [HEALTH, FUNCTIONAL AND QUALITY OF LIFE OUTCOMES OF CREATINE SUPPLEMENT](https://doi.org/10.31435/ijitss.3(51).2026.6431) |

### Subdirectia: creatine monohydrate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 86.9 | 100 | 93 | 73 | academic | [Creatine Supplementation Beyond Athletics: Benefits of Different Types](https://doi.org/10.3390/nu17010095) |
| 109 | 51.1 | 86 | 63 | 19 | academic | [Comparison between creatine monohydrate and creatine HCl on body compo](https://doi.org/10.28933/ijfnr-2019-05-2205) |

### Subdirectia: creatine supplementation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 82.8 | 98 | 95 | 74 | academic | [Creatine supplementation with specific view to exercise/sports ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC3407788/) |
| 10 | 82.6 | 100 | 91 | 71 | academic | [Effects of Creatine Supplementation on Brain Function and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC8912287/) |
| 13 | 81.4 | 99 | 91 | 73 | academic | ["Heads Up" for Creatine Supplementation and its Potential Applications](https://pmc.ncbi.nlm.nih.gov/articles/PMC10721691/) |
| 15 | 81.0 | 97 | 90 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ran](https://oadoi.org/10.1186/s12916-023-03146-5) |
| 41 | 69.9 | 83 | 93 | 81 | academic | [Creatine Supplementation Across Health and Performance Outcomes: An ..](https://www.mdpi.com/2072-6643/18/22/3776) |
| 45 | 69.0 | 85 | 93 | 64 | academic | [Acute Effects of Different Creatine Supplementation Methods on Anaerob](https://doi.org/10.38021/asbid.1249053) |
| 65 | 63.9 | 89 | 76 | 66 | article | [Should young people take creatine?](https://theconversation.com/should-young-people-take-creatine-267365) |
| 76 | 60.6 | 92 | 59 | 67 | article | [The Best Creatine Alternatives For Muscle Building & Energy](https://totalshape.com/supplements/creatine-alternatives/) |

### Subdirectia: healthy adults

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 111 | 50.7 | 88 | 56 | 40 | article | [Creatine improves muscle mass and cognitive function in older adults e](https://www.msn.com/en-us/health/fitness-and-exercise/creatine-improves-muscle-mass-and-cognitive-function-in-older-adults-even-without-exercise/ar-AA2bY8cO?ocid=BingNewsVerp) |

### Subdirectia: muscle growth

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 24 | 74.6 | 91 | 91 | 74 | academic | [Creatine supplementation and exercise in aging: a narrative review of ](https://doi.org/10.3389/fnut.2025.1687719) |
| 25 | 74.0 | 87 | 99 | 72 | academic | [Effects of Four Weeks of Beta-Alanine Supplementation Combined with On](https://oadoi.org/10.3390/ijerph19137992) |
| 31 | 72.7 | 82 | 93 | 79 | academic | [Effect of a creatine-guarana complex on muscular power and cognitive p](https://oadoi.org/10.1016/j.scispo.2015.04.002) |
| 49 | 68.3 | 80 | 100 | 70 | academic | [CREATINE MONOHYDRATE SUPPLEMENTATION IN ATHLETIC POPULATIONS: IMPLICAT](https://oadoi.org/10.31435/ijitss.2(50).2026.5329) |
| 60 | 65.0 | 94 | 66 | 68 | article | [The Best Creatine Alternatives That Help with Muscle Growth](https://www.garagegymreviews.com/creatine-alternatives) |
| 71 | 61.5 | 83 | 70 | 79 | article | [Does Creatine Work for the Brain? Examining Its Effects on Memory, Sle](https://note.com/txksr/n/nda823c4e9419?hl=en) |
| 74 | 60.8 | 93 | 55 | 69 | article | [Scientists reveal creatine's hidden power beyond muscle gains](https://www.sciencedaily.com/releases/2026/05/260504023828.htm) |
| 79 | 59.2 | 83 | 72 | 63 | academic | [Suplementação de creatina e performance muscular quais os efeitos da s](https://doi.org/10.51473/rcmos.v1i2.2025.1265) |

### Subdirectia: supplementation increases brain

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 94.5 | 100 | 95 | 75 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10647179/) |
| 4 | 85.5 | 92 | 100 | 71 | academic | [Beyond the Muscle: Assessing the Efficacy of Oral Creatine Supplementa](https://oadoi.org/10.12775/qs.2026.55.71133) |
| 5 | 84.8 | 96 | 93 | 76 | academic | [Effects of supplemental creatine and guanidinoacetic acid on spatial m](https://pdfs.semanticscholar.org/2142/2611090d0a7ca6bbe247295b64f7f58c3b24.pdf) |
| 6 | 84.1 | 95 | 100 | 77 | academic | [Creatine Supplementation: Effects on athletic performance, cognitive p](https://oadoi.org/10.54905/disssi.v29i155.e12ms3516) |
| 7 | 83.3 | 99 | 93 | 67 | academic | [Effects of creatine supplementation on cognitive function of healthy .](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093191/) |
| 8 | 82.9 | 97 | 91 | 74 | academic | [Dose-Response of Creatine Supplementation on Cognitive Function in ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC10526554/) |
| 11 | 82.2 | 100 | 92 | 72 | academic | [The effects of creatine supplementation on cognitive performance—a ...](https://link.springer.com/article/10.1186/s12916-023-03146-5) |
| 14 | 81.4 | 100 | 91 | 69 | academic | [Creatine Supplementation and Brain Health - MDPI](https://www.mdpi.com/2072-6643/13/2/586) |

## 4. Observatii, opinii, dovezi (separate)

_Nu exista afirmatii clasificate. Ruleaza `llm-export --task review`, lipeste loturile in ChatGPT/Claude si importa raspunsurile cu `llm-import`._

### Observatii (0, cu citat verificat in sursa)


### Opinii (0, cu citat verificat in sursa)


### Dovezi (0, cu citat verificat in sursa)


## 5. Concluzii (cu trasabilitate)

_Nu exista concluzii. Dupa review: `llm-export --task synthesis`, apoi `llm-import`._

## 6. Contradictii

_Nicio contradictie confirmata (se identifica la sinteza LLM). Query-urile de contradictie au fost rulate automat; vezi sursele de tip critica in clasamente._


## 7. Dependente intre surse si originea informatiilor duplicate

- Origine [S7]: [S7] derived_from [S22] (69% din text apare si in sursa mai veche); [S25] derived_from [S22] (58% din text apare si in sursa mai veche)
- Origine [S9]: [S21] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S24] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S34] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S35] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S41] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S74] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S75] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S76] semantic_duplicate_of [S9] (100% din pasaje au echivalent)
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
- 117 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 33, 'text_scurt': 29, 'http_403': 28, 'fara_text': 22, 'robots_disallowed': 4, 'http_404': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
