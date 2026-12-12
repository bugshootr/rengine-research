# Raport de cercetare #2: intermittent fasting muscle mass

- Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/165 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 844 |
|   din cautari | 844 |
|   din snowballing | 0 |
| surse distincte | 489 |
|   importate / reutilizate | 0 / 6 |
| trecute de pre-filtrare | 389 |
| extrase (complet / partial / esuat / omis) | 113 / 28 / 56 / 53 |
| analizate (evaluate pe grila) | 216 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 165 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 100, content:irelevant_continut: 17, dedup:redundant_semantic: 12, dedup:aproape_identic: 3, dedup:duplicat_exact: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| intermittent fasting muscle mass | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc |
| weight loss | OK 8ind/7conc | OK 4ind/3conc | OK 3ind/3conc | slab 2ind/2conc | OK 28ind/26conc | OK 31ind/29conc | OK 54ind/51conc |
| alternate day fasting | slab 4ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | OK 4ind/4conc |
| restricted eating | OK 23ind/18conc | OK 7ind/5conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 29ind/25conc | OK 30ind/29conc | OK 52ind/48conc |
| continuous energy restriction | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 4ind/4conc | OK 8ind/8conc | OK 17ind/17conc |
| body fat | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | slab 1ind/1conc | slab 2ind/2conc | OK 8ind/7conc | OK 25ind/23conc |
| fat mass | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 93.4 | 99 | 90 | 79 | academic | [The Effectiveness of Intermittent Fasting on weight loss: A Systematic](https://doi.org/10.5455/mjhs.2022.02.007) |
| 2 | 89.2 | 94 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 3 | 86.7 | 97 | 100 | 73 | docs | [Research shows that intermittent fasting is safe and effective](https://today.uic.edu/benefits-intermittent-fasting-research/) |
| 4 | 84.8 | 96 | 91 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human ...](https://pdfs.semanticscholar.org/2e29/a1dffdfa60e88f61cb2b811a92672e6f3573.pdf) |
| 5 | 84.6 | 92 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 6 | 83.5 | 93 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 7 | 82.9 | 95 | 95 | 77 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7468742/) |
| 8 | 82.1 | 95 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 9 | 81.5 | 93 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |
| 10 | 80.5 | 96 | 95 | 72 | academic | [Intermittent fasting for health care, a review](https://doi.org/10.37527/2023.73.1.006) |
| 11 | 79.7 | 99 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 12 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 13 | 78.3 | 94 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 14 | 78.2 | 96 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting - PMC - NIH](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219935/) |
| 15 | 78.1 | 93 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |
| 16 | 78.0 | 93 | 93 | 71 | academic | [A Review of the Effects of Intermittent Fasting on Obesity and Metabol](https://doi.org/10.47278/book.tl/2026.147) |
| 17 | 77.6 | 86 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 18 | 77.5 | 87 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 19 | 76.9 | 90 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 20 | 76.5 | 97 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 21 | 76.3 | 93 | 96 | 60 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 22 | 75.8 | 87 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 23 | 75.5 | 85 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 24 | 75.2 | 87 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 25 | 75.1 | 88 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 26 | 74.6 | 97 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 27 | 74.3 | 85 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 28 | 74.3 | 87 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 29 | 74.2 | 90 | 93 | 71 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A ... - MDPI](https://www.mdpi.com/2072-6643/16/1/168) |
| 30 | 74.2 | 86 | 96 | 77 | academic | [Effect of a Six-Week Intermittent Fasting Intervention Program on the ](https://doi.org/10.3390/ijerph17114138) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 31 | 74.1 | 100 | 76 | 63 | article | [4 Weeks of Alternate-Day Fasting Aids Weight Loss, but Reduces Muscle](https://www.aol.com/articles/4-weeks-alternate-day-fasting-093917080.html) |
| 33 | 73.2 | 100 | 64 | 77 | article | [Intermittent Fasting & Muscle Quality - The Broken Science Initiative](https://brokenscience.org/intermittent-fasting-muscle-quality/) |
| 40 | 71.1 | 100 | 66 | 67 | article | [Simple's guide to intermittent fasting while bodybuilding](https://simple.life/blog/intermittent-fasting-bodybuilding/) |
| 45 | 69.8 | 100 | 72 | 58 | article | [Does Intermittent Fasting Make You Gain or Lose Muscle? - Healthline](https://www.healthline.com/nutrition/intermittent-fasting-muscle) |
| 47 | 69.2 | 100 | 64 | 66 | news | [Alternate Day Fasting: The Diet That Shrinks Fat but Steals Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-the-diet-that-shrinks-fat-but-steals-muscle-221739-1.htm) |
| 50 | 66.8 | 100 | 61 | 60 | article | [Will I Lose Muscle Mass and Strength Under Intermittent Fasting?](https://consensus.app/home/blog/will-i-lose-muscle-mass-and-strength-under-intermittent-fasting/) |
| 64 | 64.1 | 100 | 62 | 66 | article | [Intermittent Fasting and Muscle Gain \| Explained by Simple](https://simple.life/blog/intermittent-fasting-and-muscle-gain/) |
| 66 | 62.0 | 100 | 49 | 60 | article | [Intermittent Fasting? You Might Be Losing Muscle & Here's Why](https://health.yahoo.com/wellness/nutrition/articles/intermittent-fasting-might-losing-muscle-111800527.html) |
| 73 | 61.1 | 100 | 41 | 68 | article | [Does Intermittent Fasting Cause Muscle Loss After 40?](https://www.freedomfromdiabetes.org/blog/post/intermittent-fasting-muscle-loss-after-40/5072) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 84.6 | 92 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 6 | 83.5 | 93 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 28 | 74.3 | 87 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 3 | 86.7 | 97 | 100 | 73 | docs | [Research shows that intermittent fasting is safe and effective](https://today.uic.edu/benefits-intermittent-fasting-research/) |
| 17 | 77.6 | 86 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 23 | 75.5 | 85 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 18 | 77.5 | 87 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 36 | 72.8 | 86 | 98 | 71 | academic | [Eat, Train, Sleep—Retreat? Hormonal Interactions of Intermittent Fasti](https://doi.org/10.3390/biom11040516) |
| 35 | 73.0 | 97 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 9 | 81.5 | 93 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 26 | 74.6 | 97 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 18 | 77.5 | 87 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 22 | 75.8 | 87 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 23 | 75.5 | 85 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 24 | 75.2 | 87 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 32 | 73.9 | 88 | 93 | 79 | academic | [Optimal dosage of exercise combined with intermittent fasting for ...](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1772836/full) |
| 17 | 77.6 | 86 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 25 | 75.1 | 88 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 1 | 93.4 | 99 | 90 | 79 | academic | [The Effectiveness of Intermittent Fasting on weight loss: A Systematic](https://doi.org/10.5455/mjhs.2022.02.007) |
| 2 | 89.2 | 94 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 93.4 | 99 | 90 | 79 | academic | [The Effectiveness of Intermittent Fasting on weight loss: A Systematic](https://doi.org/10.5455/mjhs.2022.02.007) |
| 2 | 89.2 | 94 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 84.8 | 96 | 91 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human ...](https://pdfs.semanticscholar.org/2e29/a1dffdfa60e88f61cb2b811a92672e6f3573.pdf) |
| 5 | 84.6 | 92 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 6 | 83.5 | 93 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 7 | 82.9 | 95 | 95 | 77 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7468742/) |
| 8 | 82.1 | 95 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 9 | 81.5 | 93 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 20 | 76.5 | 97 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 26 | 74.6 | 97 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 31 | 74.1 | 100 | 76 | 63 | article | [4 Weeks of Alternate-Day Fasting Aids Weight Loss, but Reduces Muscle](https://www.aol.com/articles/4-weeks-alternate-day-fasting-093917080.html) |
| 33 | 73.2 | 100 | 64 | 77 | article | [Intermittent Fasting & Muscle Quality - The Broken Science Initiative](https://brokenscience.org/intermittent-fasting-muscle-quality/) |
| 34 | 73.2 | 98 | 73 | 72 | article | [Myths and Facts in the Debates on the Effects of Long-Term Fasting](https://www.intechopen.com/chapters/1203489) |
| 38 | 72.4 | 96 | 80 | 64 | article | [Article: Intermittent Fasting and Exercise: Effects on Weight and Heal](https://ingredia-health.com/article-intermittent-fasting-and-exercise-effects-on-weight-and-health/) |
| 40 | 71.1 | 100 | 66 | 67 | article | [Simple's guide to intermittent fasting while bodybuilding](https://simple.life/blog/intermittent-fasting-bodybuilding/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 86.7 | 97 | 100 | 73 | docs | [Research shows that intermittent fasting is safe and effective](https://today.uic.edu/benefits-intermittent-fasting-research/) |
| 11 | 79.7 | 99 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 35 | 73.0 | 97 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 61 | 64.4 | 96 | 88 | 47 | docs | [Myths about intermittent fasting, debunked](https://ahs.uic.edu/news-stories/myths-about-intermittent-fasting-debunked/) |
| 75 | 60.3 | 91 | 66 | 60 | docs | [Intermittent Fasting: What is it, How to do it, Who should do it, and ](https://lifestylemedicine.stanford.edu/intermittent-fasting/) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 123 | 49.7 | 96 | 37 | 40 | forum | [Is fasting better than decreasing calories to maintain muscle mass?](https://www.reddit.com/r/nutrition/comments/l019cn/is_fasting_better_than_decreasing_calories_to/) |
| 128 | 47.7 | 88 | 49 | 40 | forum | [Did someone ever warn you that you'd lose more muscle mass than fat if](https://www.reddit.com/r/intermittentfasting/comments/cea0hg/did_someone_ever_warn_you_that_youd_lose_more/) |
| 130 | 47.6 | 93 | 37 | 40 | forum | [Peter Attia lost nearly 20 lbs of muscle from extended fasting. Here's](https://www.reddit.com/r/PeterAttia/comments/1sv81g1/peter_attia_lost_nearly_20_lbs_of_muscle_from/) |
| 132 | 47.5 | 89 | 45 | 40 | forum | [Preserving muscle while fasting - Reddit](https://www.reddit.com/r/fasting/comments/1il9dma/preserving_muscle_while_fasting/) |
| 133 | 47.4 | 95 | 37 | 40 | forum | [In a randomized clinical trial including 116 people classified as over](https://www.reddit.com/r/science/comments/j2li46/in_a_randomized_clinical_trial_including_116/) |
| 138 | 46.2 | 93 | 30 | 40 | forum | [How to not to lose muscle while on an intermittent or a warrior diet](https://www.reddit.com/r/fasting/comments/uu29w1/how_to_not_to_lose_muscle_while_on_an/) |
| 140 | 45.6 | 87 | 45 | 40 | forum | [Building more muscle while doing IF : r/intermittentfasting - Reddit](https://www.reddit.com/r/intermittentfasting/comments/10ycr5b/building_more_muscle_while_doing_if/) |
| 144 | 45.0 | 94 | 30 | 40 | forum | [Has anyone been doing intermittent fasting and going to the gym ...](https://www.reddit.com/r/Gimnasio/comments/1ie4zrl/alguien_ha_estado_en_ayuno_intermitente_y_en_el/?tl=en) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 72.2 | 99 | 68 | 72 | news | [Fasting after 60 changes more than waistlines, exposing a trade-off ma](https://medicalxpress.com/news/2026-06-fasting-waistlines-exposing-dieters.html) |
| 47 | 69.2 | 100 | 64 | 66 | news | [Alternate Day Fasting: The Diet That Shrinks Fat but Steals Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-the-diet-that-shrinks-fat-but-steals-muscle-221739-1.htm) |
| 49 | 67.0 | 97 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 79 | 59.8 | 92 | 66 | 52 | news | [Intermittent Fasting and Muscle Preservation \| U Perform \| Blog post](https://www.u-perform.co.uk/blogs/news/intermittent-fasting-and-muscle-preservation) |
| 82 | 58.8 | 93 | 70 | 61 | news | [Intermittent fasting is an effective alternative to traditional diets,](https://medicalxpress.com/news/2025-01-intermittent-fasting-effective-alternative-traditional.html) |
| 85 | 58.5 | 93 | 73 | 55 | news | [How HIIT and intermittent fasting alter metabolism in postmenopausal w](https://www.news-medical.net/news/20250328/How-HIIT-and-intermittent-fasting-alter-metabolism-in-postmenopausal-women.aspx) |
| 91 | 57.4 | 93 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 96 | 56.2 | 85 | 68 | 57 | news | [Intermittent fasting: benefits or risks? Study raises questions ... - ](https://www.bbc.com/news/articles/c0l6ye6xe12o) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 90 | 57.8 | 96 | 56 | 40 | social | [Worried about losing muscle while intermittent fasting? Kate Gdovin ..](https://www.facebook.com/JeffersonHealthEinstein/posts/worried-about-losing-muscle-while-intermittent-fasting-kate-gdovin-a-physician-a/1091214352359922/) |
| 163 | 41.2 | 88 | 28 | 40 | social | [You can still gain muscle while doing 16:8 intermittent fasting as ...](https://www.instagram.com/reel/C-I0-uaS4MU/) |

### Subdirectia: alternate day fasting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 82.1 | 95 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 10 | 80.5 | 96 | 95 | 72 | academic | [Intermittent fasting for health care, a review](https://doi.org/10.37527/2023.73.1.006) |
| 13 | 78.3 | 94 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 15 | 78.1 | 93 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |
| 17 | 77.6 | 86 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 19 | 76.9 | 90 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 23 | 75.5 | 85 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 28 | 74.3 | 87 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |

### Subdirectia: body fat

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 82.9 | 95 | 95 | 77 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7468742/) |
| 21 | 76.3 | 93 | 96 | 60 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 32 | 73.9 | 88 | 93 | 79 | academic | [Optimal dosage of exercise combined with intermittent fasting for ...](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1772836/full) |
| 40 | 71.1 | 100 | 66 | 67 | article | [Simple's guide to intermittent fasting while bodybuilding](https://simple.life/blog/intermittent-fasting-bodybuilding/) |
| 43 | 70.5 | 88 | 90 | 72 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A Systematic ](https://doi.org/10.3390/nu16010168) |
| 44 | 70.1 | 92 | 93 | 51 | academic | [Effects of intermittent fasting on markers of body composition and ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271606/) |
| 48 | 67.9 | 98 | 84 | 40 | academic | [The protective effect of intermittent fasting and physical exercise on](https://doi.org/10.15562/bmj.v11i2.3150) |
| 55 | 65.8 | 95 | 68 | 64 | article | [Small Frequent Meals vs. Intermittent Fasting: Is One Eating Plan Bett](https://www.health.com/intermittent-fasting-vs-small-frequent-meals-11934481) |

### Subdirectia: continuous energy restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 89.2 | 94 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 84.8 | 96 | 91 | 77 | academic | [The Influence of Intermittent Fasting on Selected Human ...](https://pdfs.semanticscholar.org/2e29/a1dffdfa60e88f61cb2b811a92672e6f3573.pdf) |
| 6 | 83.5 | 93 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 79 | 59.8 | 92 | 66 | 52 | news | [Intermittent Fasting and Muscle Preservation \| U Perform \| Blog post](https://www.u-perform.co.uk/blogs/news/intermittent-fasting-and-muscle-preservation) |
| 109 | 53.3 | 88 | 67 | 40 | academic | [Metabolic effects of intermittent fasting.](https://openresearch.surrey.ac.uk/esploro/outputs/doctoral/Metabolic-effects-of-intermittent-fasting/99513237502346) |
| 159 | 41.9 | 97 | 24 | 33 | article | [Short-term intermittent fasting and energy restriction do not impair .](https://www.clinicalnutritionjournal.com/article/S0261-5614(24)00345-5/fulltext) |

### Subdirectia: fat mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 129 | 47.6 | 83 | 59 | 40 | academic | [Intermittent Fasting and Fat-Free Mass Outcomes in Middle-Aged and ...](https://www.sciencedirect.com/science/article/pii/S2161831326000773) |
| 134 | 47.0 | 80 | 59 | 40 | academic | [Longer‐term effects of intermittent fasting on body composition and ..](https://onlinelibrary.wiley.com/doi/abs/10.1111/obr.13855) |

### Subdirectia: intermittent fasting muscle mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 11 | 79.7 | 99 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 20 | 76.5 | 97 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 46 | 69.5 | 97 | 70 | 67 | article | [Myths about intermittent fasting, debunked](https://www.sciencedaily.com/releases/2024/06/240624125628.htm) |
| 49 | 67.0 | 97 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 50 | 66.8 | 100 | 61 | 60 | article | [Will I Lose Muscle Mass and Strength Under Intermittent Fasting?](https://consensus.app/home/blog/will-i-lose-muscle-mass-and-strength-under-intermittent-fasting/) |
| 56 | 65.7 | 92 | 65 | 74 | article | [Bulking and Intermittent Fasting: Can You Build Muscle Effectively?](https://www.boltpharmacy.co.uk/guide/bulking-and-intermittent-fasting) |
| 67 | 61.8 | 92 | 58 | 71 | article | [Does training on an empty stomach reduce muscle mass? The answer provi](https://note.com/unit88/n/n1d8944b1ab23?hl=en) |
| 73 | 61.1 | 100 | 41 | 68 | article | [Does Intermittent Fasting Cause Muscle Loss After 40?](https://www.freedomfromdiabetes.org/blog/post/intermittent-fasting-muscle-loss-after-40/5072) |

### Subdirectia: restricted eating

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 86.7 | 97 | 100 | 73 | docs | [Research shows that intermittent fasting is safe and effective](https://today.uic.edu/benefits-intermittent-fasting-research/) |
| 5 | 84.6 | 92 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 14 | 78.2 | 96 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting - PMC - NIH](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219935/) |
| 18 | 77.5 | 87 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 26 | 74.6 | 97 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 33 | 73.2 | 100 | 64 | 77 | article | [Intermittent Fasting & Muscle Quality - The Broken Science Initiative](https://brokenscience.org/intermittent-fasting-muscle-quality/) |
| 35 | 73.0 | 97 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 36 | 72.8 | 86 | 98 | 71 | academic | [Eat, Train, Sleep—Retreat? Hormonal Interactions of Intermittent Fasti](https://doi.org/10.3390/biom11040516) |

### Subdirectia: weight loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 93.4 | 99 | 90 | 79 | academic | [The Effectiveness of Intermittent Fasting on weight loss: A Systematic](https://doi.org/10.5455/mjhs.2022.02.007) |
| 9 | 81.5 | 93 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |
| 12 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 16 | 78.0 | 93 | 93 | 71 | academic | [A Review of the Effects of Intermittent Fasting on Obesity and Metabol](https://doi.org/10.47278/book.tl/2026.147) |
| 22 | 75.8 | 87 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 24 | 75.2 | 87 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 25 | 75.1 | 88 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 27 | 74.3 | 85 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |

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

- Origine [S477]: [S489] derived_from [S477] (84% din text apare si in sursa mai veche); [S489] derived_from [S502] (65% din text apare si in sursa mai veche); [S502] derived_from [S477] (75% din text apare si in sursa mai veche); [S502] semantic_duplicate_of [S477] (100% din pasaje au echivalent); [S704] duplicate_of [S489] (text identic)
- Origine [S504]: [S803] near_duplicate_of [S504] (jaccard=0.88)
- Origine [S518]: [S520] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S524] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S537] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S540] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S600] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S602] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S676] semantic_duplicate_of [S518] (100% din pasaje au echivalent); [S678] semantic_duplicate_of [S518] (100% din pasaje au echivalent)
- Origine [S592]: [S592] near_duplicate_of [S680] (jaccard=0.91)
- Origine [S597]: [S597] derived_from [S661] (79% din text apare si in sursa mai veche)
- Origine [S658]: [S658] near_duplicate_of [S670] (jaccard=0.95)
- Origine [S702]: [S788] derived_from [S702] (70% din text apare si in sursa mai veche)
- Origine [S713]: [S866] duplicate_of [S713] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (31): intermittent fasting muscle mass / privire generala, intermittent fasting muscle mass / recomandari, intermittent fasting muscle mass / experiente directe, intermittent fasting muscle mass / opinii profesionale, intermittent fasting muscle mass / critici, intermittent fasting muscle mass / comparatii, intermittent fasting muscle mass / dovezi/date, weight loss / opinii profesionale, alternate day fasting / privire generala, alternate day fasting / recomandari, alternate day fasting / experiente directe, alternate day fasting / opinii profesionale, alternate day fasting / critici, alternate day fasting / comparatii, restricted eating / experiente directe, continuous energy restriction / privire generala, continuous energy restriction / recomandari, continuous energy restriction / experiente directe, continuous energy restriction / opinii profesionale, body fat / privire generala.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 1378 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: semantic scholar (12x), duckduckgo (7x), bing news (2x), http_429 (2x)
- 137 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 53, 'http_403': 32, 'text_scurt': 28, 'fara_text': 17, 'robots_disallowed': 5, 'http_404': 1, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
