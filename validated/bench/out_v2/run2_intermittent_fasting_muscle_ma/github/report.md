# Raport de cercetare #2: intermittent fasting muscle mass

- Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 1149 |
|   din cautari | 1149 |
|   din snowballing | 0 |
| surse distincte | 549 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 422 |
| extrase (complet / partial / esuat / omis) | 116 / 30 / 67 / 37 |
| analizate (evaluate pe grila) | 214 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 199 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 127, content:irelevant_continut: 19, dedup:redundant_semantic: 11, dedup:aproape_identic: 5, dedup:duplicat_exact: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| intermittent fasting muscle mass | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 5ind/5conc |
| weight loss | OK 5ind/5conc | OK 3ind/3conc | OK 3ind/3conc | slab 1ind/1conc | OK 19ind/17conc | OK 29ind/26conc | OK 59ind/57conc |
| restricted eating | OK 22ind/17conc | OK 8ind/6conc | slab 1ind/1conc | OK 3ind/3conc | OK 29ind/25conc | OK 30ind/30conc | OK 55ind/49conc |
| calorie restriction | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 5ind/5conc | OK 13ind/14conc |
| alternate day fasting | slab 3ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc | OK 8ind/7conc |
| body fat | slab 1ind/1conc | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 7ind/7conc | OK 23ind/22conc |
| muscle loss | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 3ind/3conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 2 | 97.5 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 7 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 8 | 91.9 | 100 | 95 | 79 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://doi.org/10.3390/nu12082349) |
| 9 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 10 | 90.7 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://pdfs.semanticscholar.org/b08f/c52680aced8e5156d0bc7357ad377da45230.pdf) |
| 11 | 89.5 | 100 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |
| 12 | 89.1 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 13 | 89.1 | 100 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 14 | 88.6 | 100 | 92 | 78 | academic | [Effect of intermittent fasting 5:2 on body composition and nutritional](https://link.springer.com/article/10.1186/s13104-022-06209-7) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 16 | 88.2 | 100 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 17 | 88.2 | 100 | 93 | 78 | academic | [The Influence of Intermittent Fasting on Selected Human ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539393/) |
| 18 | 88.0 | 100 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 19 | 87.8 | 100 | 93 | 77 | academic | [Effects of intermittent fasting combined with resistance training on .](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1879031/full) |
| 20 | 87.6 | 100 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 21 | 86.7 | 100 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |
| 22 | 86.1 | 100 | 90 | 72 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A Systematic ](https://doi.org/10.3390/nu16010168) |
| 23 | 86.0 | 100 | 83 | 77 | report | [Effects of Intermittent Fasting and Calorie Restriction on Exercise ..](https://researchonline.ljmu.ac.uk/id/eprint/27011/1/Effects%20of%20Intermittent%20Fasting%20and%20Calorie%20Restriction%20on%20Exercise%20Performance%20%20A%20Systematic%20Review%20and%20Meta%20Analysis.pdf) |
| 24 | 85.6 | 100 | 95 | 72 | academic | [Intermittent fasting for health care, a review](https://doi.org/10.37527/2023.73.1.006) |
| 25 | 85.4 | 100 | 93 | 71 | academic | [A Review of the Effects of Intermittent Fasting on Obesity and Metabol](https://doi.org/10.47278/book.tl/2026.147) |
| 26 | 83.2 | 100 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |
| 27 | 83.2 | 100 | 93 | 71 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A ... - MDPI](https://www.mdpi.com/2072-6643/16/1/168) |
| 28 | 82.5 | 100 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting - PMC - NIH](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219935/) |
| 29 | 82.0 | 100 | 96 | 60 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 30 | 81.5 | 100 | 93 | 48 | academic | [Precise Few-shot Fat-free Thigh Muscle Segmentation in T1-weighted MRI](http://arxiv.org/abs/2304.14053v1) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 2 | 97.5 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 7 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 8 | 91.9 | 100 | 95 | 79 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://doi.org/10.3390/nu12082349) |
| 9 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 10 | 90.7 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://pdfs.semanticscholar.org/b08f/c52680aced8e5156d0bc7357ad377da45230.pdf) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 97.5 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 7 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 39 | 76.2 | 100 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 9 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 11 | 89.5 | 100 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 33 | 78.8 | 100 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 8 | 91.9 | 100 | 95 | 79 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://doi.org/10.3390/nu12082349) |
| 10 | 90.7 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://pdfs.semanticscholar.org/b08f/c52680aced8e5156d0bc7357ad377da45230.pdf) |
| 12 | 89.1 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 13 | 89.1 | 100 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 2 | 97.5 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 7 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 8 | 91.9 | 100 | 95 | 79 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://doi.org/10.3390/nu12082349) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 32 | 79.3 | 100 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 33 | 78.8 | 100 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 34 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 37 | 77.2 | 100 | 77 | 71 | article | [Intermittent Fasting for Weight Loss: Does the Evidence Live Up to the](https://www.healthline.com/health-news/intermittent-fasting-weight-loss-evidence) |
| 40 | 76.2 | 100 | 80 | 64 | article | [Article: Intermittent Fasting and Exercise: Effects on Weight and Heal](https://ingredia-health.com/article-intermittent-fasting-and-exercise-effects-on-weight-and-health/) |
| 43 | 74.6 | 100 | 85 | 56 | article | [Intermittent fasting: What’s the best method?](https://www.rappler.com/culture-desk/health-and-wellness/235817-intermittent-fasting-best-method/) |
| 44 | 74.2 | 100 | 65 | 74 | article | [Bulking and Intermittent Fasting: Can You Build Muscle Effectively?](https://www.boltpharmacy.co.uk/guide/bulking-and-intermittent-fasting) |
| 45 | 74.2 | 100 | 73 | 67 | article | [Intermittent fasting strategies and their effects on body weight and .](https://eprints.gla.ac.uk/362817/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 31 | 80.6 | 100 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 39 | 76.2 | 100 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 55 | 71.4 | 100 | 88 | 47 | docs | [Myths about intermittent fasting, debunked](https://ahs.uic.edu/news-stories/myths-about-intermittent-fasting-debunked/) |
| 69 | 68.5 | 100 | 66 | 60 | docs | [Intermittent Fasting: What is it, How to do it, Who should do it, and ](https://lifestylemedicine.stanford.edu/intermittent-fasting/) |
| 130 | 56.8 | 100 | 56 | 39 | docs | [We Asked an Expert If Intermittent Fasting Is Bad For Building Muscle](https://news.hss.edu/jason-machowsky-intermittent-fasting/) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 119 | 59.6 | 100 | 51 | 40 | forum | [Evidence for Intermittent Fasting without losing muscle : r/PeterAttia](https://www.reddit.com/r/PeterAttia/comments/18uowp9/evidence_for_intermittent_fasting_without_losing/) |
| 126 | 57.6 | 100 | 48 | 40 | forum | [Best protein strategy for intermittent fasting/time restricted eating ](https://www.reddit.com/r/intermittentfasting/comments/hs041t/best_protein_strategy_for_intermittent/) |
| 132 | 56.0 | 100 | 30 | 40 | forum | [Is it possible to lose muscle mass while doing intermittent fasting? I](https://www.quora.com/Is-it-possible-to-lose-muscle-mass-while-doing-intermittent-fasting-If-so-what-can-be-done-to-prevent-it) |
| 133 | 55.3 | 100 | 30 | 40 | forum | [Building muscle while fasting 20 hours per day? : r/intermittentfastin](https://www.reddit.com/r/intermittentfasting/comments/aumapr/building_muscle_while_fasting_20_hours_per_day/) |
| 135 | 55.0 | 100 | 45 | 40 | forum | [Intermittent Fasting & Gaining Muscle Mass : r/intermittentfasting](https://www.reddit.com/r/intermittentfasting/comments/ao586b/intermittent_fasting_gaining_muscle_mass/) |
| 136 | 55.0 | 100 | 45 | 40 | forum | [Intermittent fasting muscle loss : r/leangains](https://www.reddit.com/r/leangains/comments/fci5yh/intermittent_fasting_muscle_loss/) |
| 138 | 54.4 | 100 | 45 | 40 | forum | [Muscle loss and IF? : r/intermittentfasting](https://www.reddit.com/r/intermittentfasting/comments/1tmmxlp/muscle_loss_and_if/) |
| 140 | 54.0 | 100 | 45 | 40 | forum | [Is fasting better than decreasing calories to maintain muscle mass?](https://www.reddit.com/r/nutrition/comments/l019cn/is_fasting_better_than_decreasing_calories_to/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 42 | 74.7 | 100 | 75 | 66 | news | [Intermittent fasting maintains long-term weight loss, regardless of me](https://medicalxpress.com/news/2026-07-intermittent-fasting-term-weight-loss.html) |
| 54 | 71.6 | 100 | 74 | 62 | news | [Intermittent fasting no better than typical weight loss diets, study f](https://www.theguardian.com/science/2026/feb/16/intermittent-fasting-no-better-than-typical-weight-loss-diet-study-finds) |
| 56 | 71.2 | 100 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 59 | 70.5 | 100 | 64 | 69 | news | [Can You Build Muscles While Intermittent Fasting? - Versa Gripps](https://www.versagripps.com/blogs/news/intermittent-fasting-and-weight-lifting) |
| 64 | 69.7 | 100 | 68 | 57 | news | [Intermittent fasting: benefits or risks? Study raises questions ... - ](https://www.bbc.com/news/articles/c0l6ye6xe12o) |
| 66 | 69.0 | 100 | 68 | 72 | news | [Fasting after 60 changes more than waistlines, exposing a trade-off ma](https://medicalxpress.com/news/2026-06-fasting-waistlines-exposing-dieters.html) |
| 67 | 68.8 | 100 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 73 | 67.2 | 100 | 66 | 52 | news | [Intermittent Fasting and Muscle Preservation \| U Perform \| Blog post](https://www.u-perform.co.uk/blogs/news/intermittent-fasting-and-muscle-preservation) |

### Categoria: qa

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 134 | 55.2 | 100 | 42 | 40 | qa | [How much am I undercutting gains if I slack on protein?](https://fitness.stackexchange.com/questions/4748/how-much-am-i-undercutting-gains-if-i-slack-on-protein) |
| 137 | 54.4 | 100 | 34 | 40 | qa | [Intermittent fasting and lifting? - Physical Fitness Stack Exchange](https://fitness.stackexchange.com/questions/36420/intermittent-fasting-and-lifting) |
| 139 | 54.0 | 100 | 34 | 40 | qa | [How to gain weight with a fast metabolism and constraints on ...](https://fitness.stackexchange.com/questions/32651/how-to-gain-weight-with-a-fast-metabolism-and-constraints-on-nutrition) |
| 146 | 53.2 | 100 | 34 | 40 | qa | [Intermittent fasting - losing more muscle than fat [closed]](https://fitness.stackexchange.com/questions/42101/intermittent-fasting-losing-more-muscle-than-fat) |
| 148 | 53.1 | 100 | 34 | 40 | qa | [Exercising deficit and daily caloric intake](https://fitness.stackexchange.com/questions/6808/exercising-deficit-and-daily-caloric-intake) |
| 151 | 52.9 | 100 | 34 | 40 | qa | [How to grow muscle while burning fat?](https://fitness.stackexchange.com/questions/4283/how-to-grow-muscle-while-burning-fat) |
| 154 | 52.6 | 100 | 34 | 40 | qa | [All things being equal, does muscle build faster than fat burns?](https://fitness.stackexchange.com/questions/22205/all-things-being-equal-does-muscle-build-faster-than-fat-burns) |
| 156 | 52.5 | 100 | 34 | 40 | qa | [bodybuilding - How to Create an Optimized Diet for Muscle Gain](https://fitness.stackexchange.com/questions/13633/how-to-create-an-optimized-diet-for-muscle-gain) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 23 | 86.0 | 100 | 83 | 77 | report | [Effects of Intermittent Fasting and Calorie Restriction on Exercise ..](https://researchonline.ljmu.ac.uk/id/eprint/27011/1/Effects%20of%20Intermittent%20Fasting%20and%20Calorie%20Restriction%20on%20Exercise%20Performance%20%20A%20Systematic%20Review%20and%20Meta%20Analysis.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 182 | 49.8 | 100 | 28 | 40 | social | [Worried about losing muscle while intermittent fasting? Kate Gdovin ..](https://www.facebook.com/JeffersonHealthEinstein/posts/worried-about-losing-muscle-while-intermittent-fasting-kate-gdovin-a-physician-a/1091214352359922/) |
| 185 | 49.6 | 100 | 28 | 40 | social | [You can still gain muscle while doing 16:8 intermittent fasting as ...](https://www.instagram.com/reel/C-I0-uaS4MU/) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 179 | 50.2 | 100 | 29 | 40 | video | [Can Intermittent Fasting Cost You Muscle? \| Dr. Jim Stoppani](https://www.youtube.com/watch?v=vZIkNAb4y3U) |

### Subdirectia: alternate day fasting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 5 | 94.5 | 100 | 99 | 79 | academic | [Intermittent Fasting: Myths, Fakes and Truth on This Dietary Regimen A](https://doi.org/10.3390/foods13131960) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 16 | 88.2 | 100 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 18 | 88.0 | 100 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 20 | 87.6 | 100 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 21 | 86.7 | 100 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |
| 24 | 85.6 | 100 | 95 | 72 | academic | [Intermittent fasting for health care, a review](https://doi.org/10.37527/2023.73.1.006) |

### Subdirectia: body fat

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 22 | 86.1 | 100 | 90 | 72 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A Systematic ](https://doi.org/10.3390/nu16010168) |
| 29 | 82.0 | 100 | 96 | 60 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 36 | 77.9 | 100 | 93 | 51 | academic | [Effects of intermittent fasting on markers of body composition and ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271606/) |
| 53 | 71.8 | 100 | 58 | 68 | article | [Simple's Top Intermittent Fasting Schedules by Body Type](https://simple.life/blog/intermittent-fasting-by-body-type/) |
| 58 | 70.8 | 100 | 68 | 64 | article | [Small Frequent Meals vs. Intermittent Fasting: Is One Eating Plan Bett](https://www.health.com/intermittent-fasting-vs-small-frequent-meals-11934481) |
| 61 | 70.2 | 100 | 84 | 40 | academic | [The protective effect of intermittent fasting and physical exercise on](https://doi.org/10.15562/bmj.v11i2.3150) |
| 63 | 69.8 | 100 | 60 | 67 | article | [Alternate-day fasting alters fat, muscle, and signaling by sex in rats](https://bioengineer.org/alternate-day-fasting-alters-fat-muscle-and-signaling-by-sex-in-rats/) |
| 68 | 68.5 | 94 | 71 | 51 | academic | [Intermittent Fasting: how long is enough?](http://hdl.handle.net/10034/594757) |

### Subdirectia: calorie restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 97.5 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 146 | 53.2 | 100 | 34 | 40 | qa | [Intermittent fasting - losing more muscle than fat [closed]](https://fitness.stackexchange.com/questions/42101/intermittent-fasting-losing-more-muscle-than-fat) |
| 160 | 52.0 | 100 | 34 | 40 | article | [Short-term intermittent fasting and energy restriction do not impair .](https://www.clinicalnutritionjournal.com/article/S0261-5614(24)00345-5/fulltext) |
| 164 | 51.5 | 100 | 34 | 40 | article | [Intermittent fasting plus exercise: Helpful or harmful?](https://www.bswhealth.com/blog/intermittent-fasting-plus-exercise-helpful-or-harmful) |

### Subdirectia: intermittent fasting muscle mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 91.9 | 100 | 95 | 79 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://doi.org/10.3390/nu12082349) |
| 23 | 86.0 | 100 | 83 | 77 | report | [Effects of Intermittent Fasting and Calorie Restriction on Exercise ..](https://researchonline.ljmu.ac.uk/id/eprint/27011/1/Effects%20of%20Intermittent%20Fasting%20and%20Calorie%20Restriction%20on%20Exercise%20Performance%20%20A%20Systematic%20Review%20and%20Meta%20Analysis.pdf) |
| 31 | 80.6 | 100 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 32 | 79.3 | 100 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 44 | 74.2 | 100 | 65 | 74 | article | [Bulking and Intermittent Fasting: Can You Build Muscle Effectively?](https://www.boltpharmacy.co.uk/guide/bulking-and-intermittent-fasting) |
| 52 | 71.9 | 100 | 70 | 67 | article | [Myths about intermittent fasting, debunked](https://www.sciencedaily.com/releases/2024/06/240624125628.htm) |
| 56 | 71.2 | 100 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 65 | 69.5 | 100 | 58 | 71 | article | [Does training on an empty stomach reduce muscle mass? The answer provi](https://note.com/unit88/n/n1d8944b1ab23?hl=en) |

### Subdirectia: muscle loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 30 | 81.5 | 100 | 93 | 48 | academic | [Precise Few-shot Fat-free Thigh Muscle Segmentation in T1-weighted MRI](http://arxiv.org/abs/2304.14053v1) |
| 35 | 78.0 | 100 | 93 | 48 | academic | [Insomnia impairs muscle function via regulating protein degradation an](http://arxiv.org/abs/2312.05033v1) |
| 41 | 75.8 | 100 | 77 | 55 | academic | [What the %PCSA? Addressing Diversity in Lower-Limb Musculoskeletal Mod](http://arxiv.org/abs/2411.00071v3) |
| 67 | 68.8 | 100 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 73 | 67.2 | 100 | 66 | 52 | news | [Intermittent Fasting and Muscle Preservation \| U Perform \| Blog post](https://www.u-perform.co.uk/blogs/news/intermittent-fasting-and-muscle-preservation) |
| 91 | 63.1 | 100 | 38 | 74 | article | [Build Muscle and Burn Fat at the Same Time - EGYM](https://us.egym.com/en-us/blog/build-muscles-and-burn-fat) |
| 113 | 60.6 | 100 | 59 | 40 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://onlinelibrary.wiley.com/doi/10.1155/jobe/6409069) |
| 119 | 59.6 | 100 | 51 | 40 | forum | [Evidence for Intermittent Fasting without losing muscle : r/PeterAttia](https://www.reddit.com/r/PeterAttia/comments/18uowp9/evidence_for_intermittent_fasting_without_losing/) |

### Subdirectia: restricted eating

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 95.1 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 7 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 14 | 88.6 | 100 | 92 | 78 | academic | [Effect of intermittent fasting 5:2 on body composition and nutritional](https://link.springer.com/article/10.1186/s13104-022-06209-7) |
| 17 | 88.2 | 100 | 93 | 78 | academic | [The Influence of Intermittent Fasting on Selected Human ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539393/) |
| 19 | 87.8 | 100 | 93 | 77 | academic | [Effects of intermittent fasting combined with resistance training on .](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1879031/full) |
| 28 | 82.5 | 100 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting - PMC - NIH](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219935/) |
| 33 | 78.8 | 100 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |

### Subdirectia: weight loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 93.1 | 100 | 98 | 79 | academic | [Comparative effects of intermittent fasting and calorie restriction on](https://www.nature.com/articles/s41598-025-32673-9) |
| 9 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 10 | 90.7 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://pdfs.semanticscholar.org/b08f/c52680aced8e5156d0bc7357ad377da45230.pdf) |
| 11 | 89.5 | 100 | 97 | 75 | academic | [Effect of High-Intensity Interval Training and Intermittent Fasting on](https://doi.org/10.3390/ijerph18126431) |
| 12 | 89.1 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 13 | 89.1 | 100 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 25 | 85.4 | 100 | 93 | 71 | academic | [A Review of the Effects of Intermittent Fasting on Obesity and Metabol](https://doi.org/10.47278/book.tl/2026.147) |
| 26 | 83.2 | 100 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |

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

- Origine [S514]: [S551] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S552] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S573] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S578] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S594] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S596] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S650] semantic_duplicate_of [S514] (100% din pasaje au echivalent); [S652] semantic_duplicate_of [S514] (100% din pasaje au echivalent)
- Origine [S517]: [S531] duplicate_of [S517] (text identic)
- Origine [S521]: [S529] derived_from [S521] (84% din text apare si in sursa mai veche); [S529] derived_from [S893] (65% din text apare si in sursa mai veche); [S893] derived_from [S521] (75% din text apare si in sursa mai veche); [S893] semantic_duplicate_of [S521] (100% din pasaje au echivalent)
- Origine [S601]: [S601] derived_from [S631] (79% din text apare si in sursa mai veche)
- Origine [S604]: [S604] near_duplicate_of [S646] (jaccard=0.91)
- Origine [S628]: [S628] near_duplicate_of [S643] (jaccard=0.95)
- Origine [S634]: [S634] near_duplicate_of [S749] (jaccard=0.98)
- Origine [S637]: [S803] derived_from [S637] (70% din text apare si in sursa mai veche)
- Origine [S638]: [S638] near_duplicate_of [S698] (jaccard=0.88); [S931] near_duplicate_of [S698] (jaccard=0.89)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (29): intermittent fasting muscle mass / privire generala, intermittent fasting muscle mass / recomandari, intermittent fasting muscle mass / experiente directe, intermittent fasting muscle mass / opinii profesionale, intermittent fasting muscle mass / critici, intermittent fasting muscle mass / comparatii, weight loss / opinii profesionale, restricted eating / experiente directe, calorie restriction / privire generala, calorie restriction / recomandari, calorie restriction / experiente directe, calorie restriction / opinii profesionale, alternate day fasting / privire generala, alternate day fasting / recomandari, alternate day fasting / experiente directe, alternate day fasting / opinii profesionale, alternate day fasting / critici, alternate day fasting / comparatii, body fat / privire generala, body fat / recomandari.
- Motoare/canale care au refuzat cereri: duckduckgo (18x), semantic scholar (17x), http_429 (4x), bing news (3x), blocked_network (1x)
- 134 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 40, 'politica_platformei': 37, 'text_scurt': 30, 'fara_text': 19, 'robots_disallowed': 6, 'blocked_network': 1, 'http_429': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
