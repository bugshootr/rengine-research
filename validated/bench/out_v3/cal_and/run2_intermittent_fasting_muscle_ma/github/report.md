# Raport de cercetare #2: intermittent fasting muscle mass

- Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/123 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 719 |
|   din cautari | 719 |
|   din snowballing | 0 |
| surse distincte | 387 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 316 |
| extrase (complet / partial / esuat / omis) | 119 / 35 / 60 / 36 |
| analizate (evaluate pe grila) | 213 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 123 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 71, content:irelevant_continut: 23, dedup:redundant_semantic: 7, dedup:duplicat_exact: 4, dedup:aproape_identic: 3

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| intermittent fasting muscle mass | OK 3ind/3conc | slab 1ind/1conc | OK 3ind/3conc | LIPSA 0ind/0conc | OK 7ind/7conc | OK 5ind/5conc | OK 18ind/18conc |
| weight loss | OK 3ind/3conc | OK 7ind/7conc | LIPSA 0ind/0conc | OK 4ind/4conc | OK 13ind/13conc | OK 13ind/13conc | OK 34ind/34conc |
| continuous energy restriction | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 12ind/13conc | OK 11ind/11conc |
| calorie restriction | slab 2ind/2conc | slab 1ind/1conc | slab 1ind/1conc | slab 1ind/1conc | OK 11ind/11conc | OK 16ind/16conc | OK 22ind/22conc |
| muscle loss | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 3ind/3conc | LIPSA 0ind/0conc | slab 2ind/2conc |
| lean muscle mass | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 6ind/6conc |
| fat loss | OK 3ind/3conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 13ind/13conc | OK 21ind/21conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.5 | 94 | 96 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human Anthropometric](https://doi.org/10.7150/ijms.99116) |
| 2 | 84.4 | 97 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 3 | 74.9 | 96 | 72 | 58 | article | [Does Intermittent Fasting Make You Gain or Lose Muscle?](https://www.healthline.com/nutrition/intermittent-fasting-muscle) |
| 4 | 73.7 | 86 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |
| 5 | 73.0 | 80 | 97 | 76 | academic | [The Effect of Intermittent Fasting on Appetite: A Systematic Review an](https://doi.org/10.3390/nu15112604) |
| 6 | 72.7 | 91 | 76 | 63 | article | [4 Weeks of Alternate-Day Fasting Aids Weight Loss, but Reduces Muscle](https://www.aol.com/articles/4-weeks-alternate-day-fasting-093917080.html) |
| 7 | 71.3 | 81 | 93 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 8 | 70.0 | 78 | 97 | 73 | academic | [Intermittent fasting: a comprehensive review of cellular mechanisms, m](https://doi.org/10.1007/s44361-025-00007-z) |
| 9 | 69.5 | 91 | 62 | 67 | article | [Intermittent Fasting and Muscle Gain: Here's What You Need ... - Bette](https://betterme.world/articles/intermittent-fasting-and-muscle-gain/) |
| 10 | 69.5 | 77 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 11 | 69.1 | 88 | 73 | 68 | article | [How Intermittent Fasting Can Help You Lose Weight - Healthline](https://www.healthline.com/nutrition/intermittent-fasting-and-weight-loss) |
| 12 | 68.4 | 93 | 77 | 40 | academic | [Metabolic changes with intermittent fasting](https://doi.org/10.1111/jhn.13253) |
| 13 | 67.5 | 90 | 62 | 66 | article | [Intermittent Fasting and Muscle Gain \| Explained by Simple](https://simple.life/blog/intermittent-fasting-and-muscle-gain/) |
| 14 | 66.7 | 85 | 77 | 71 | article | [Intermittent Fasting for Weight Loss: Does the Evidence Live Up to the](https://www.healthline.com/health-news/intermittent-fasting-weight-loss-evidence) |
| 15 | 64.8 | 73 | 93 | 79 | academic | [Associations between intermittent fasting and anthropometric data in h](https://oadoi.org/10.59476/hesdia.v0i1.701) |
| 16 | 64.2 | 72 | 96 | 79 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://oadoi.org/10.1007/s00394-022-02804-3) |
| 17 | 64.0 | 85 | 76 | 62 | article | [Does Intermittent Fasting Work for Weight Loss? - Healthline](https://www.healthline.com/nutrition/does-intermittent-fasting-work) |
| 18 | 63.4 | 70 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 19 | 62.4 | 99 | 59 | 36 | academic | [Metabolic changes with intermittent fasting - Lange - 2024 - Journal o](https://onlinelibrary.wiley.com/doi/full/10.1111/jhn.13253) |
| 20 | 62.2 | 87 | 47 | 74 | article | [Does Fasting Cause Muscle Loss? What the Evidence Actually Shows](https://fasting.peakwellnessjourney.com/2026/07/20/fasting-muscle-loss-evidence/) |
| 21 | 62.0 | 70 | 97 | 75 | academic | [Intermittent Fasting: Is the Wait Worth the Weight? - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5959807/) |
| 22 | 61.7 | 71 | 97 | 73 | academic | [Advances in Intermittent Fasting Applications for Critically Ill Patie](https://doi.org/10.2147/IJGM.S535478) |
| 23 | 61.7 | 81 | 67 | 68 | article | [Is Intermittent Fasting Good for Building Muscle? - Bony to Beastly](https://bonytobeastly.com/intermittent-fasting-for-muscle-gain/) |
| 24 | 61.4 | 79 | 79 | 74 | article | [Intermittent Fasting Can Help People With Type 2 Diabetes Control Bloo](https://www.healthline.com/health-news/intermittent-fasting-can-help-people-with-type-2-diabetes-control-blood-sugar-weight-loss) |
| 25 | 61.2 | 68 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 26 | 61.1 | 95 | 59 | 33 | academic | [(PDF) A Muscle-Centric Perspective on Intermittent Fasting: A ...](https://www.researchgate.net/publication/352257186_A_Muscle-Centric_Perspective_on_Intermittent_Fasting_A_Suboptimal_Dietary_Strategy_for_Supporting_Muscle_Protein_Remodeling_and_Muscle_Mass) |
| 27 | 60.9 | 100 | 59 | 19 | academic | [Effect of Intermittent Fasting on Fat Mass](https://doi.org/10.31525/ct1-nct04245007) |
| 28 | 60.6 | 82 | 60 | 71 | article | [Fasting and Muscle Mass: What the Evidence Actually Shows](https://livewellbell.com/fasting-and-muscle-mass-what-the-evidence-actually-shows/) |
| 29 | 60.5 | 71 | 93 | 73 | academic | [Therapeutic Potential of Various Intermittent Fasting Regimens in Alle](https://doi.org/10.3390/nu16162692) |
| 30 | 60.4 | 90 | 39 | 68 | article | [Intermittent Fasting Muscle Gain - Prolonged Fasting](https://www.prolongedfasting.com/fasting-nutrition/fasting-and-protein-fasting-nutrition/intermittent-fasting-muscle-gain/) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 27 | 60.9 | 100 | 59 | 19 | academic | [Effect of Intermittent Fasting on Fat Mass](https://doi.org/10.31525/ct1-nct04245007) |
| 19 | 62.4 | 99 | 59 | 36 | academic | [Metabolic changes with intermittent fasting - Lange - 2024 - Journal o](https://onlinelibrary.wiley.com/doi/full/10.1111/jhn.13253) |
| 2 | 84.4 | 97 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 78 | 50.4 | 96 | 27 | 37 | forum | [Intermittent Fasting muscle/mass gain? : r/Fitness - Reddit](https://www.reddit.com/r/Fitness/comments/7kdf32/intermittent_fasting_musclemass_gain/) |
| 3 | 74.9 | 96 | 72 | 58 | article | [Does Intermittent Fasting Make You Gain or Lose Muscle?](https://www.healthline.com/nutrition/intermittent-fasting-muscle) |
| 26 | 61.1 | 95 | 59 | 33 | academic | [(PDF) A Muscle-Centric Perspective on Intermittent Fasting: A ...](https://www.researchgate.net/publication/352257186_A_Muscle-Centric_Perspective_on_Intermittent_Fasting_A_Suboptimal_Dietary_Strategy_for_Supporting_Muscle_Protein_Remodeling_and_Muscle_Mass) |
| 86 | 48.2 | 95 | 24 | 36 | article | [Intermittent Fasting and Muscle Loss: Essential Insights for Fitness .](https://www.workingwhilefasting.com/articles/intermittent-fasting-muscle-loss-insights/) |
| 1 | 88.5 | 94 | 96 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human Anthropometric](https://doi.org/10.7150/ijms.99116) |
| 74 | 51.8 | 93 | 34 | 40 | article | [Nutrition expert says this less painful alternative to intermittent fa](https://www.msn.com/en-us/health/other/nutrition-expert-says-this-less-painful-alternative-to-intermittent-fasting-works-just-as-well/ar-AA1EyYMG) |
| 12 | 68.4 | 93 | 77 | 40 | academic | [Metabolic changes with intermittent fasting](https://doi.org/10.1111/jhn.13253) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 10 | 69.5 | 77 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 35 | 59.5 | 68 | 100 | 71 | academic | [Is Intermittent Fasting Better Than Continuous Energy Restriction for ](https://doi.org/10.2147/dmso.s376409) |
| 44 | 56.9 | 65 | 100 | 75 | academic | [The Role of Intermittent Fasting in the Management of Nonalcoholic Fat](https://doi.org/10.3390/nu14214655) |
| 49 | 55.9 | 63 | 100 | 79 | academic | [Effect of intermittent fasting on circulating inflammatory markers in ](https://doi.org/10.3389/fnut.2023.1146924) |
| 53 | 55.3 | 63 | 100 | 75 | academic | [Intermittent Fasting: Potential Bridge of Obesity and Diabetes to Heal](https://doi.org/10.3390/nu14050981) |
| 69 | 52.6 | 60 | 100 | 79 | academic | [A comprehensive review of intermittent fasting: Metabolic mechanisms, ](https://doi.org/10.54085/ap.2026.15.1.18) |
| 89 | 47.5 | 55 | 100 | 79 | academic | [Intermittent Fasting Promotes Weight Loss without Decreasing Performan](https://doi.org/10.3390/nu15143131) |
| 18 | 63.4 | 70 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 81 | 50.1 | 59 | 99 | 70 | academic | [A Literature Review On Intermittent Fasting](https://digitalcommons.liberty.edu/honors/999) |
| 25 | 61.2 | 68 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 64.8 | 73 | 93 | 79 | academic | [Associations between intermittent fasting and anthropometric data in h](https://oadoi.org/10.59476/hesdia.v0i1.701) |
| 16 | 64.2 | 72 | 96 | 79 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://oadoi.org/10.1007/s00394-022-02804-3) |
| 18 | 63.4 | 70 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 25 | 61.2 | 68 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 39 | 58.4 | 67 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://pdfs.semanticscholar.org/3509/0783269b29adc0a30107102594a9b4c04f0c.pdf) |
| 49 | 55.9 | 63 | 100 | 79 | academic | [Effect of intermittent fasting on circulating inflammatory markers in ](https://doi.org/10.3389/fnut.2023.1146924) |
| 69 | 52.6 | 60 | 100 | 79 | academic | [A comprehensive review of intermittent fasting: Metabolic mechanisms, ](https://doi.org/10.54085/ap.2026.15.1.18) |
| 89 | 47.5 | 55 | 100 | 79 | academic | [Intermittent Fasting Promotes Weight Loss without Decreasing Performan](https://doi.org/10.3390/nu15143131) |
| 102 | 44.8 | 53 | 97 | 79 | academic | [The Effectiveness of Intermittent Fasting to Reduce Body Mass Index an](https://doi.org/10.3390/jcm8101645) |
| 4 | 73.7 | 86 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.5 | 94 | 96 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human Anthropometric](https://doi.org/10.7150/ijms.99116) |
| 4 | 73.7 | 86 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |
| 5 | 73.0 | 80 | 97 | 76 | academic | [The Effect of Intermittent Fasting on Appetite: A Systematic Review an](https://doi.org/10.3390/nu15112604) |
| 7 | 71.3 | 81 | 93 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 8 | 70.0 | 78 | 97 | 73 | academic | [Intermittent fasting: a comprehensive review of cellular mechanisms, m](https://doi.org/10.1007/s44361-025-00007-z) |
| 10 | 69.5 | 77 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 12 | 68.4 | 93 | 77 | 40 | academic | [Metabolic changes with intermittent fasting](https://doi.org/10.1111/jhn.13253) |
| 15 | 64.8 | 73 | 93 | 79 | academic | [Associations between intermittent fasting and anthropometric data in h](https://oadoi.org/10.59476/hesdia.v0i1.701) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 84.4 | 97 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 3 | 74.9 | 96 | 72 | 58 | article | [Does Intermittent Fasting Make You Gain or Lose Muscle?](https://www.healthline.com/nutrition/intermittent-fasting-muscle) |
| 6 | 72.7 | 91 | 76 | 63 | article | [4 Weeks of Alternate-Day Fasting Aids Weight Loss, but Reduces Muscle](https://www.aol.com/articles/4-weeks-alternate-day-fasting-093917080.html) |
| 9 | 69.5 | 91 | 62 | 67 | article | [Intermittent Fasting and Muscle Gain: Here's What You Need ... - Bette](https://betterme.world/articles/intermittent-fasting-and-muscle-gain/) |
| 11 | 69.1 | 88 | 73 | 68 | article | [How Intermittent Fasting Can Help You Lose Weight - Healthline](https://www.healthline.com/nutrition/intermittent-fasting-and-weight-loss) |
| 13 | 67.5 | 90 | 62 | 66 | article | [Intermittent Fasting and Muscle Gain \| Explained by Simple](https://simple.life/blog/intermittent-fasting-and-muscle-gain/) |
| 14 | 66.7 | 85 | 77 | 71 | article | [Intermittent Fasting for Weight Loss: Does the Evidence Live Up to the](https://www.healthline.com/health-news/intermittent-fasting-weight-loss-evidence) |
| 17 | 64.0 | 85 | 76 | 62 | article | [Does Intermittent Fasting Work for Weight Loss? - Healthline](https://www.healthline.com/nutrition/does-intermittent-fasting-work) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 43 | 57.1 | 70 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 60 | 53.8 | 91 | 44 | 40 | forum | [Can you gain real muscle mass while doing Intermittent Fasting?](https://www.reddit.com/r/leangains/comments/91j8rj/can_you_gain_real_muscle_mass_while_doing/) |
| 65 | 53.0 | 90 | 44 | 40 | forum | [Intermittent fasting and muscle growth : r/intermittentfasting - Reddi](https://www.reddit.com/r/intermittentfasting/comments/9gsn8d/intermittent_fasting_and_muscle_growth/) |
| 78 | 50.4 | 96 | 27 | 37 | forum | [Intermittent Fasting muscle/mass gain? : r/Fitness - Reddit](https://www.reddit.com/r/Fitness/comments/7kdf32/intermittent_fasting_musclemass_gain/) |
| 83 | 49.7 | 85 | 45 | 40 | forum | [Intermittent fasting muscle loss : r/leangains](https://www.reddit.com/r/leangains/comments/fci5yh/intermittent_fasting_muscle_loss/) |
| 87 | 48.1 | 82 | 47 | 40 | forum | [What are Peter's thoughts on how to avoid muscle loss during fasts - R](https://www.reddit.com/r/PeterAttia/comments/15h704y/what_are_peters_thoughts_on_how_to_avoid_muscle/) |
| 92 | 46.7 | 80 | 47 | 40 | forum | [Is Intermittent Fasting Causing Muscle Loss Too? And Hurt Your Metabol](https://www.reddit.com/r/intermittentfasting/comments/1tf9zwp/is_intermittent_fasting_causing_muscle_loss_too/) |
| 94 | 46.1 | 88 | 34 | 40 | forum | [Does intermittent fasting in a calorie deficit cause muscle loss in in](https://www.reddit.com/r/ScientificNutrition/comments/1mxmg5z/does_intermittent_fasting_in_a_calorie_deficit/) |
| 98 | 45.6 | 77 | 51 | 40 | forum | [Evidence for Intermittent Fasting without losing muscle : r/PeterAttia](https://www.reddit.com/r/PeterAttia/comments/18uowp9/evidence_for_intermittent_fasting_without_losing/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 45 | 56.9 | 93 | 52 | 36 | news | [A Potential Downside of Intermittent Fasting - The New York Times](https://www.nytimes.com/2020/09/28/well/eat/a-potential-downside-of-intermittent-fasting.html) |
| 54 | 54.9 | 74 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 56 | 54.8 | 75 | 70 | 61 | news | [Intermittent fasting is an effective alternative to traditional diets,](https://medicalxpress.com/news/2025-01-intermittent-fasting-effective-alternative-traditional.html) |
| 70 | 52.5 | 74 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 85 | 48.3 | 67 | 68 | 72 | news | [Fasting after 60 changes more than waistlines, exposing a trade-off ma](https://medicalxpress.com/news/2026-06-fasting-waistlines-exposing-dieters.html) |
| 113 | 42.3 | 57 | 80 | 65 | news | [How Intermittent Fasting Affects Muscle Gains - BarBend](https://barbend.com/news/intermittent-fasting-muscle-gains/) |
| 116 | 42.0 | 65 | 64 | 66 | news | [Alternate Day Fasting: The Diet That Shrinks Fat but Steals Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-the-diet-that-shrinks-fat-but-steals-muscle-221739-1.htm) |

### Subdirectia: calorie restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 10 | 69.5 | 77 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 23 | 61.7 | 81 | 67 | 68 | article | [Is Intermittent Fasting Good for Building Muscle? - Bony to Beastly](https://bonytobeastly.com/intermittent-fasting-for-muscle-gain/) |
| 28 | 60.6 | 82 | 60 | 71 | article | [Fasting and Muscle Mass: What the Evidence Actually Shows](https://livewellbell.com/fasting-and-muscle-mass-what-the-evidence-actually-shows/) |
| 29 | 60.5 | 71 | 93 | 73 | academic | [Therapeutic Potential of Various Intermittent Fasting Regimens in Alle](https://doi.org/10.3390/nu16162692) |
| 32 | 60.2 | 83 | 59 | 71 | article | [What's the Best Intermittent Fasting Schedule for Muscle Gain?](https://betterme.world/articles/best-intermittent-fasting-for-muscle-gain/) |
| 42 | 57.2 | 76 | 72 | 66 | article | [Can you lose weight by fasting?](https://www.medicalnewstoday.com/articles/can-you-lose-weight-by-not-eating) |
| 48 | 56.1 | 86 | 55 | 63 | article | [Intermittent Fasting with Protein Pacing More Effective for Weight Los](https://www.healthline.com/health-news/intermittent-fasting-protein-pacing-weight-loss) |
| 57 | 54.7 | 78 | 64 | 63 | article | [Intermittent Fasting Bulking Study: Less Fat, Same Muscle](https://www.aol.com/articles/intermittent-fasting-bulking-study-less-212321000.html) |

### Subdirectia: continuous energy restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.5 | 94 | 96 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human Anthropometric](https://doi.org/10.7150/ijms.99116) |
| 4 | 73.7 | 86 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |
| 5 | 73.0 | 80 | 97 | 76 | academic | [The Effect of Intermittent Fasting on Appetite: A Systematic Review an](https://doi.org/10.3390/nu15112604) |
| 12 | 68.4 | 93 | 77 | 40 | academic | [Metabolic changes with intermittent fasting](https://doi.org/10.1111/jhn.13253) |
| 16 | 64.2 | 72 | 96 | 79 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://oadoi.org/10.1007/s00394-022-02804-3) |
| 35 | 59.5 | 68 | 100 | 71 | academic | [Is Intermittent Fasting Better Than Continuous Energy Restriction for ](https://doi.org/10.2147/dmso.s376409) |
| 37 | 59.3 | 92 | 59 | 36 | academic | [Short-term intermittent fasting and energy restriction do not impair .](https://www.sciencedirect.com/science/article/pii/S0261561424003455) |
| 53 | 55.3 | 63 | 100 | 75 | academic | [Intermittent Fasting: Potential Bridge of Obesity and Diabetes to Heal](https://doi.org/10.3390/nu14050981) |

### Subdirectia: fat loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 69.5 | 91 | 62 | 67 | article | [Intermittent Fasting and Muscle Gain: Here's What You Need ... - Bette](https://betterme.world/articles/intermittent-fasting-and-muscle-gain/) |
| 13 | 67.5 | 90 | 62 | 66 | article | [Intermittent Fasting and Muscle Gain \| Explained by Simple](https://simple.life/blog/intermittent-fasting-and-muscle-gain/) |
| 15 | 64.8 | 73 | 93 | 79 | academic | [Associations between intermittent fasting and anthropometric data in h](https://oadoi.org/10.59476/hesdia.v0i1.701) |
| 19 | 62.4 | 99 | 59 | 36 | academic | [Metabolic changes with intermittent fasting - Lange - 2024 - Journal o](https://onlinelibrary.wiley.com/doi/full/10.1111/jhn.13253) |
| 27 | 60.9 | 100 | 59 | 19 | academic | [Effect of Intermittent Fasting on Fat Mass](https://doi.org/10.31525/ct1-nct04245007) |
| 33 | 60.1 | 69 | 96 | 76 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 39 | 58.4 | 67 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://pdfs.semanticscholar.org/3509/0783269b29adc0a30107102594a9b4c04f0c.pdf) |
| 40 | 58.0 | 77 | 75 | 60 | article | [Why Intermittent Fasting May Do More Harm Than Good](https://www.scientificamerican.com/article/is-intermittent-fasting-helpful-or-harmful/) |

### Subdirectia: intermittent fasting muscle mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 70.0 | 78 | 97 | 73 | academic | [Intermittent fasting: a comprehensive review of cellular mechanisms, m](https://doi.org/10.1007/s44361-025-00007-z) |
| 20 | 62.2 | 87 | 47 | 74 | article | [Does Fasting Cause Muscle Loss? What the Evidence Actually Shows](https://fasting.peakwellnessjourney.com/2026/07/20/fasting-muscle-loss-evidence/) |
| 24 | 61.4 | 79 | 79 | 74 | article | [Intermittent Fasting Can Help People With Type 2 Diabetes Control Bloo](https://www.healthline.com/health-news/intermittent-fasting-can-help-people-with-type-2-diabetes-control-blood-sugar-weight-loss) |
| 44 | 56.9 | 65 | 100 | 75 | academic | [The Role of Intermittent Fasting in the Management of Nonalcoholic Fat](https://doi.org/10.3390/nu14214655) |
| 64 | 53.1 | 74 | 84 | 40 | academic | [The protective effect of intermittent fasting and physical exercise on](https://doi.org/10.15562/bmj.v11i2.3150) |
| 73 | 52.1 | 72 | 68 | 64 | article | [Small Frequent Meals vs. Intermittent Fasting: Is One Eating Plan Bett](https://www.health.com/intermittent-fasting-vs-small-frequent-meals-11934481) |
| 99 | 45.3 | 77 | 56 | 40 | article | [Intermittent fasting bulking study: Less fat, same muscle](https://www.msn.com/en-us/health/other/intermittent-fasting-bulking-study-less-fat-same-muscle/ar-AA284z41) |
| 122 | 40.3 | 67 | 64 | 40 | academic | [Intermittent Fasting and Fat-Free Mass Outcomes in Middle-Aged and Old](https://doi.org/10.1016/j.advnut.2026.100663) |

### Subdirectia: lean muscle mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 65 | 53.0 | 90 | 44 | 40 | forum | [Intermittent fasting and muscle growth : r/intermittentfasting - Reddi](https://www.reddit.com/r/intermittentfasting/comments/9gsn8d/intermittent_fasting_and_muscle_growth/) |
| 78 | 50.4 | 96 | 27 | 37 | forum | [Intermittent Fasting muscle/mass gain? : r/Fitness - Reddit](https://www.reddit.com/r/Fitness/comments/7kdf32/intermittent_fasting_musclemass_gain/) |
| 80 | 50.2 | 69 | 73 | 67 | article | [Myths about intermittent fasting, debunked](https://www.sciencedaily.com/releases/2024/06/240624125628.htm) |
| 100 | 45.1 | 61 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A ... - Frontier](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2021.640621/full) |

### Subdirectia: muscle loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 22 | 61.7 | 71 | 97 | 73 | academic | [Advances in Intermittent Fasting Applications for Critically Ill Patie](https://doi.org/10.2147/IJGM.S535478) |
| 26 | 61.1 | 95 | 59 | 33 | academic | [(PDF) A Muscle-Centric Perspective on Intermittent Fasting: A ...](https://www.researchgate.net/publication/352257186_A_Muscle-Centric_Perspective_on_Intermittent_Fasting_A_Suboptimal_Dietary_Strategy_for_Supporting_Muscle_Protein_Remodeling_and_Muscle_Mass) |
| 54 | 54.9 | 74 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 70 | 52.5 | 74 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 83 | 49.7 | 85 | 45 | 40 | forum | [Intermittent fasting muscle loss : r/leangains](https://www.reddit.com/r/leangains/comments/fci5yh/intermittent_fasting_muscle_loss/) |
| 86 | 48.2 | 95 | 24 | 36 | article | [Intermittent Fasting and Muscle Loss: Essential Insights for Fitness .](https://www.workingwhilefasting.com/articles/intermittent-fasting-muscle-loss-insights/) |
| 87 | 48.1 | 82 | 47 | 40 | forum | [What are Peter's thoughts on how to avoid muscle loss during fasts - R](https://www.reddit.com/r/PeterAttia/comments/15h704y/what_are_peters_thoughts_on_how_to_avoid_muscle/) |
| 93 | 46.4 | 92 | 24 | 37 | article | [Intermittent Fasting Can Lead to Muscle Loss, But It Doesn't Have to .](https://www.jeffersonhealth.org/your-health/living-well/intermittent-fasting-can-lead-muscle-loss-it-doesnt-have-heres-why) |

### Subdirectia: weight loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 84.4 | 97 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 3 | 74.9 | 96 | 72 | 58 | article | [Does Intermittent Fasting Make You Gain or Lose Muscle?](https://www.healthline.com/nutrition/intermittent-fasting-muscle) |
| 6 | 72.7 | 91 | 76 | 63 | article | [4 Weeks of Alternate-Day Fasting Aids Weight Loss, but Reduces Muscle](https://www.aol.com/articles/4-weeks-alternate-day-fasting-093917080.html) |
| 7 | 71.3 | 81 | 93 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 11 | 69.1 | 88 | 73 | 68 | article | [How Intermittent Fasting Can Help You Lose Weight - Healthline](https://www.healthline.com/nutrition/intermittent-fasting-and-weight-loss) |
| 14 | 66.7 | 85 | 77 | 71 | article | [Intermittent Fasting for Weight Loss: Does the Evidence Live Up to the](https://www.healthline.com/health-news/intermittent-fasting-weight-loss-evidence) |
| 17 | 64.0 | 85 | 76 | 62 | article | [Does Intermittent Fasting Work for Weight Loss? - Healthline](https://www.healthline.com/nutrition/does-intermittent-fasting-work) |
| 18 | 63.4 | 70 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |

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

- Origine [S318]: [S518] duplicate_of [S318] (text identic)
- Origine [S328]: [S328] derived_from [S333] (65% din text apare si in sursa mai veche); [S473] duplicate_of [S328] (text identic)
- Origine [S334]: [S475] derived_from [S334] (92% din text apare si in sursa mai veche); [S560] near_duplicate_of [S334] (jaccard=0.88)
- Origine [S337]: [S364] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S375] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S389] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S457] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S469] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S502] semantic_duplicate_of [S337] (100% din pasaje au echivalent); [S543] semantic_duplicate_of [S337] (100% din pasaje au echivalent)
- Origine [S441]: [S441] near_duplicate_of [S449] (jaccard=0.95)
- Origine [S450]: [S535] duplicate_of [S450] (text identic)
- Origine [S495]: [S495] near_duplicate_of [S568] (jaccard=0.91)
- Origine [S505]: [S566] duplicate_of [S505] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (26): intermittent fasting muscle mass / recomandari, intermittent fasting muscle mass / opinii profesionale, weight loss / experiente directe, continuous energy restriction / privire generala, continuous energy restriction / recomandari, continuous energy restriction / experiente directe, continuous energy restriction / opinii profesionale, calorie restriction / privire generala, calorie restriction / recomandari, calorie restriction / experiente directe, calorie restriction / opinii profesionale, muscle loss / privire generala, muscle loss / recomandari, muscle loss / experiente directe, muscle loss / opinii profesionale, muscle loss / comparatii, muscle loss / dovezi/date, lean muscle mass / privire generala, lean muscle mass / recomandari, lean muscle mass / experiente directe.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 536 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (11x), bing news (2x), http_429 (1x)
- 131 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 36, 'text_scurt': 35, 'http_403': 30, 'fara_text': 24, 'robots_disallowed': 2, 'http_402': 2, 'http_404': 1, 'http_401': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Relevanta conceptuala a folosit fallback-ul lexical (fara model de embeddings): mai aproape de potrivirea pe cuvinte.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
