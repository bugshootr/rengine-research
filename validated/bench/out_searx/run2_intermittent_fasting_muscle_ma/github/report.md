# Raport de cercetare #2: intermittent fasting muscle mass

- Obiectiv: Does intermittent fasting cause loss of muscle mass compared with continuous calorie restriction?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 1227 |
|   din cautari | 1227 |
|   din snowballing | 0 |
| surse distincte | 710 |
|   importate / reutilizate | 0 / 101 |
| trecute de pre-filtrare | 667 |
| extrase (complet / partial / esuat / omis) | 220 / 27 / 54 / 38 |
| analizate (evaluate pe grila) | 298 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 280 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 43, dedup:redundant_semantic: 21, dedup:duplicat_exact: 12, content:irelevant_continut: 4, dedup:aproape_identic: 4

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| intermittent fasting muscle mass | OK 29ind/27conc | OK 6ind/4conc | slab 1ind/1conc | OK 11ind/11conc | OK 40ind/36conc | OK 54ind/52conc | OK 98ind/90conc |
| weight loss | OK 4ind/4conc | slab 2ind/2conc | OK 3ind/3conc | slab 2ind/2conc | OK 13ind/13conc | OK 24ind/22conc | OK 48ind/47conc |
| restricted eating | OK 9ind/9conc | OK 6ind/4conc | slab 1ind/1conc | OK 4ind/4conc | OK 19ind/19conc | OK 13ind/13conc | OK 46ind/41conc |
| calorie restriction | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 6ind/6conc |
| continuous energy restriction | OK 39ind/31conc | OK 10ind/10conc | slab 2ind/2conc | OK 14ind/14conc | OK 34ind/34conc | OK 40ind/36conc | OK 49ind/49conc |
| alternate day fasting | OK 15ind/7conc | OK 3ind/2conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc | OK 10ind/7conc | OK 34ind/31conc |
| muscle loss | OK 3ind/3conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 3ind/3conc | OK 13ind/13conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 98.5 | 100 | 100 | 80 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917691/) |
| 2 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 93.5 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 92.5 | 100 | 100 | 80 | academic | [Intermittent Fasting for the Prevention of Cardiovascular Disease Risk](https://link.springer.com/article/10.1007/s13668-025-00684-7) |
| 6 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 7 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 8 | 91.0 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 9 | 90.2 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 10 | 89.2 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 11 | 89.0 | 100 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 12 | 88.9 | 100 | 95 | 79 | academic | [Age-Specific Analysis of the Effects of Intermittent Fasting on Body .](https://www.mdpi.com/2072-6643/18/11/1799) |
| 13 | 88.8 | 100 | 99 | 73 | academic | [Effects of eight weeks of time-restricted feeding (16/8) on basal ...](https://link.springer.com/article/10.1186/s12967-016-1044-0) |
| 14 | 88.6 | 100 | 90 | 72 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A Systematic ](https://doi.org/10.3390/nu16010168) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 16 | 88.4 | 100 | 95 | 77 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7468742/) |
| 17 | 88.3 | 100 | 88 | 76 | report | [Short-term intermittent fasting and energy restriction do not impair .](https://acuresearchbank.acu.edu.au/bitstreams/e510428d-8e25-4fdb-926c-66a526c871aa/download) |
| 18 | 88.2 | 100 | 93 | 78 | academic | [The Influence of Intermittent Fasting on Selected Human ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539393/) |
| 19 | 88.1 | 100 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 20 | 87.7 | 100 | 93 | 77 | academic | [Effects of intermittent fasting combined with resistance training on .](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1879031/full) |
| 21 | 87.5 | 100 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 22 | 87.2 | 100 | 88 | 82 | academic | [Long-term Effects of Intermittent Fasting on Weight Loss and Metabolic](https://doi.org/10.4103/aptj.aptj_18_25) |
| 23 | 87.2 | 100 | 94 | 76 | academic | [Effect of intermittent fasting on obesity and metabolic indices in pat](https://doi.org/10.1186/s12902-025-01952-x) |
| 24 | 87.0 | 100 | 93 | 79 | academic | [Optimal dosage of exercise combined with intermittent fasting for body](https://doi.org/10.3389/fnut.2026.1772836) |
| 25 | 86.4 | 100 | 97 | 73 | academic | [Intermittent fasting: a comprehensive review of cellular mechanisms, m](https://doi.org/10.1007/s44361-025-00007-z) |
| 26 | 86.2 | 100 | 92 | 78 | academic | [Effect of intermittent fasting 5:2 on body composition and nutritional](https://link.springer.com/article/10.1186/s13104-022-06209-7) |
| 27 | 86.0 | 100 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |
| 28 | 86.0 | 100 | 90 | 70 | academic | [A Muscle-Centric Perspective on Intermittent Fasting: A Suboptimal Die](https://oadoi.org/10.3389/fnut.2021.640621) |
| 29 | 85.3 | 100 | 93 | 74 | academic | [Time-restricted feeding with resistance training is not superior to co](https://doi.org/10.1590/0001-3765202620240672) |
| 30 | 85.2 | 100 | 95 | 72 | academic | [Intermittent fasting for health care, a review](https://doi.org/10.37527/2023.73.1.006) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 98.5 | 100 | 100 | 80 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917691/) |
| 2 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 93.5 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 92.5 | 100 | 100 | 80 | academic | [Intermittent Fasting for the Prevention of Cardiovascular Disease Risk](https://link.springer.com/article/10.1007/s13668-025-00684-7) |
| 6 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 7 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 8 | 91.0 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 9 | 90.2 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 10 | 89.2 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 98.5 | 100 | 100 | 80 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917691/) |
| 5 | 92.5 | 100 | 100 | 80 | academic | [Intermittent Fasting for the Prevention of Cardiovascular Disease Risk](https://link.springer.com/article/10.1007/s13668-025-00684-7) |
| 6 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 9 | 90.2 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 31 | 84.8 | 59 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 52 | 75.8 | 53 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 2 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 13 | 88.8 | 100 | 99 | 73 | academic | [Effects of eight weeks of time-restricted feeding (16/8) on basal ...](https://link.springer.com/article/10.1186/s12967-016-1044-0) |
| 4 | 93.5 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 102 | 65.7 | 60 | 52 | 85 | article | [Solar Battery Storage Technology Explained for 2026](https://www.highflowenergy.com.au/solar-battery-storage-technology/) |
| 40 | 78.8 | 100 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 113 | 63.8 | 66 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 179 | 55.5 | 59 | 39 | 82 | article | [What is the disadvantage of a battery storage system? – JMBatteries](https://jmbatteries.com/blogs/blog/what-is-the-disadvantage-of-a-battery-storage-system?srsltid=AY6E962H1oV8VfrSh0FIQCBAubvnGTYL8s3xZlgujUdV2PHY2c9W1jGg) |
| 22 | 87.2 | 100 | 88 | 82 | academic | [Long-term Effects of Intermittent Fasting on Weight Loss and Metabolic](https://doi.org/10.4103/aptj.aptj_18_25) |
| 165 | 58.2 | 49 | 50 | 81 | article | [Home battery backup without solar: Is it worth it? - EnergySage](https://www.energysage.com/energy-storage/home-battery-backup-without-solar-is-it-worth-it/) |
| 161 | 58.5 | 64 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 206 | 52.5 | 47 | 38 | 81 | article | [Not sold on Tesla Powerwall? There are great battery alternatives out ](https://electrek.co/2026/11/28/not-sold-on-tesla-powerwall-there-are-some-great-home-battery-alternatives-out-there/) |
| 91 | 67.9 | 66 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 178 | 55.7 | 70 | 37 | 80 | article | [How Battery Degradation Works – And How to Minimise It](https://www.energymatters.com.au/renewable-news/how-battery-degradation-works-minimise-it-australia/) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 98.5 | 100 | 100 | 80 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917691/) |
| 2 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 4 | 93.5 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 5 | 92.5 | 100 | 100 | 80 | academic | [Intermittent Fasting for the Prevention of Cardiovascular Disease Risk](https://link.springer.com/article/10.1007/s13668-025-00684-7) |
| 6 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 7 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 8 | 91.0 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 79.3 | 100 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 40 | 78.8 | 100 | 70 | 83 | article | [Does Intermittent Fasting Beat Regular Dieting for Body ... - FitChef](https://fitchef.com/claims/intermittent-fasting-body-composition/) |
| 41 | 78.8 | 100 | 85 | 67 | article | [Does intermittent fasting cause muscle loss? - Diet Doctor](https://www.dietdoctor.com/intermittent-fasting/muscle-loss) |
| 46 | 77.2 | 100 | 77 | 71 | article | [Intermittent Fasting for Weight Loss: Does the Evidence Live Up to the](https://www.healthline.com/health-news/intermittent-fasting-weight-loss-evidence) |
| 54 | 75.3 | 100 | 73 | 72 | article | [Myths and Facts in the Debates on the Effects of Long-Term Fasting](https://www.intechopen.com/chapters/1203489) |
| 58 | 74.8 | 100 | 69 | 75 | article | [expert reaction to Cochrane review looking at intermittent fasting ...](https://www.sciencemediacentre.org/expert-reaction-to-cochrane-review-looking-at-intermittent-fasting-and-weight-loss/) |
| 61 | 74.6 | 100 | 85 | 56 | article | [Intermittent fasting: What’s the best method?](https://www.rappler.com/culture-desk/health-and-wellness/235817-intermittent-fasting-best-method/) |
| 63 | 74.2 | 100 | 65 | 74 | article | [Bulking and Intermittent Fasting: Can You Build Muscle Effectively?](https://www.boltpharmacy.co.uk/guide/bulking-and-intermittent-fasting) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 37 | 80.6 | 100 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 49 | 76.2 | 100 | 98 | 59 | docs | [Intermittent fasting may be effective for weight loss, cardiometabolic](https://hsph.harvard.edu/news/intermittent-fasting-may-be-effective-for-weight-loss-cardiometabolic-health/) |
| 74 | 71.4 | 100 | 88 | 47 | docs | [Myths about intermittent fasting, debunked](https://ahs.uic.edu/news-stories/myths-about-intermittent-fasting-debunked/) |
| 92 | 67.8 | 100 | 66 | 60 | docs | [Intermittent Fasting: What is it, How to do it, Who should do it, and ](https://lifestylemedicine.stanford.edu/intermittent-fasting/) |
| 100 | 66.5 | 40 | 84 | 68 | docs | [Li-ion Battery Aging Datasets - NASA Open Data Portal](https://data.nasa.gov/dataset/li-ion-battery-aging-datasets) |
| 129 | 62.0 | 47 | 75 | 62 | docs | [Battery Energy Storage Systems: Main Considerations for Safe ...](https://www.epa.gov/electronics-batteries-management/battery-energy-storage-systems-main-considerations-safe) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 109 | 64.3 | 100 | 55 | 54 | forum | [Intermittent fasting not so good? - new study suggests it isn't - Nutr](https://www.trainerroad.com/forum/t/intermittent-fasting-not-so-good-new-study-suggests-it-isn-t/43670) |
| 158 | 59.4 | 100 | 51 | 40 | forum | [Evidence for Intermittent Fasting without losing muscle : r/PeterAttia](https://www.reddit.com/r/PeterAttia/comments/18uowp9/evidence_for_intermittent_fasting_without_losing/) |
| 175 | 56.1 | 100 | 45 | 40 | forum | [Building more muscle while doing IF : r/intermittentfasting - Reddit](https://www.reddit.com/r/intermittentfasting/comments/10ycr5b/building_more_muscle_while_doing_if/) |
| 177 | 56.0 | 100 | 30 | 40 | forum | [Is it possible to lose muscle mass while doing intermittent fasting? I](https://www.quora.com/Is-it-possible-to-lose-muscle-mass-while-doing-intermittent-fasting-If-so-what-can-be-done-to-prevent-it) |
| 181 | 55.1 | 100 | 44 | 40 | forum | [Can you gain real muscle mass while doing Intermittent Fasting?](https://www.reddit.com/r/leangains/comments/91j8rj/can_you_gain_real_muscle_mass_while_doing/) |
| 188 | 54.2 | 100 | 30 | 40 | forum | [Does working out during Intermittent Fasting leads to muscle loss ...](https://www.reddit.com/r/WeightLossAdvice/comments/14wovgl/does_working_out_during_intermittent_fasting/) |
| 192 | 53.7 | 100 | 37 | 40 | forum | [Does anyone here do a 16:8 intermittent fasting? What's your results .](https://www.reddit.com/r/bodyweightfitness/comments/gkk76b/does_anyone_here_do_a_168_intermittent_fasting/) |
| 198 | 53.2 | 100 | 30 | 40 | forum | [Is intermittent fasting compatible with muscle growth? - Reddit](https://www.reddit.com/r/naturalbodybuilding/comments/1jsj2em/is_intermittent_fasting_compatible_with_muscle/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 50 | 76.2 | 100 | 80 | 65 | news | [How Intermittent Fasting Affects Muscle Gains - BarBend](https://barbend.com/news/intermittent-fasting-muscle-gains/) |
| 60 | 74.7 | 100 | 75 | 66 | news | [Intermittent fasting maintains long-term weight loss, regardless of me](https://medicalxpress.com/news/2026-07-intermittent-fasting-term-weight-loss.html) |
| 76 | 71.2 | 100 | 65 | 69 | news | [Alternate-day fasting cuts body fat but also reduces muscle](https://www.news-medical.net/news/20251128/Alternate-day-fasting-cuts-body-fat-but-also-reduces-muscle.aspx) |
| 83 | 69.7 | 100 | 68 | 57 | news | [Intermittent fasting: benefits or risks? Study raises questions ... - ](https://www.bbc.com/news/articles/c0l6ye6xe12o) |
| 86 | 69.1 | 100 | 68 | 72 | news | [Fasting after 60 changes more than waistlines, exposing a trade-off ma](https://medicalxpress.com/news/2026-06-fasting-waistlines-exposing-dieters.html) |
| 87 | 68.8 | 100 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 96 | 67.1 | 100 | 66 | 52 | news | [Intermittent Fasting and Muscle Preservation \| U Perform \| Blog post](https://www.u-perform.co.uk/blogs/news/intermittent-fasting-and-muscle-preservation?srsltid=AY6E963iJgGIMiPID0obU4kqXfDp3zq9a0dD6eyUejm_Yaj1EInUJtUy) |
| 106 | 65.1 | 100 | 73 | 55 | news | [How HIIT and intermittent fasting alter metabolism in postmenopausal w](https://www.news-medical.net/news/20250328/How-HIIT-and-intermittent-fasting-alter-metabolism-in-postmenopausal-women.aspx) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 17 | 88.3 | 100 | 88 | 76 | report | [Short-term intermittent fasting and energy restriction do not impair .](https://acuresearchbank.acu.edu.au/bitstreams/e510428d-8e25-4fdb-926c-66a526c871aa/download) |
| 62 | 74.3 | 100 | 69 | 71 | report | [Intermittent fasting in athletes: PROs and CONs](http://jhsrm.org/magazine/005/9_Intermittent%20fasting%20in%20athletes%20PROs%20and%20CONs.pdf) |
| 131 | 61.7 | 64 | 61 | 69 | report | [Grid-Scale Battery Storage: Frequently Asked Questions](https://docs.nlr.gov/docs/fy19osti/74426.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 168 | 57.6 | 100 | 51 | 40 | social | [A new study on intermittent fasting found that people who limited ...](https://www.facebook.com/CBSMornings/videos/how-effective-is-intermittent-fasting/705169435183374/) |
| 238 | 49.8 | 100 | 28 | 40 | social | [Worried about losing muscle while intermittent fasting? Kate Gdovin ..](https://www.facebook.com/JeffersonHealthEinstein/posts/worried-about-losing-muscle-while-intermittent-fasting-kate-gdovin-a-physician-a/1091214352359922/) |
| 251 | 47.6 | 100 | 28 | 40 | social | [You can still gain muscle while doing 16:8 intermittent fasting as ...](https://www.instagram.com/reel/C-I0-uaS4MU/) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 216 | 51.4 | 100 | 34 | 49 | video | [Does intermittent fasting make you weaker? - YouTube](https://www.youtube.com/watch?v=4HcAarWPTcQ) |

### Subdirectia: alternate day fasting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 97.6 | 100 | 99 | 79 | academic | [Effect of Intermittent Fasting on Reproductive Hormone Levels in Femal](https://doi.org/10.3390/nu14112343) |
| 5 | 92.5 | 100 | 100 | 80 | academic | [Intermittent Fasting for the Prevention of Cardiovascular Disease Risk](https://link.springer.com/article/10.1007/s13668-025-00684-7) |
| 13 | 88.8 | 100 | 99 | 73 | academic | [Effects of eight weeks of time-restricted feeding (16/8) on basal ...](https://link.springer.com/article/10.1186/s12967-016-1044-0) |
| 15 | 88.5 | 100 | 100 | 71 | academic | [Beneficial effects of intermittent fasting: a narrative review](https://doi.org/10.12701/jyms.2022.00010) |
| 19 | 88.1 | 100 | 91 | 77 | academic | [Energy Metabolism and Intermittent Fasting: The Ramadan Perspective](https://doi.org/10.3390/nu11051192) |
| 21 | 87.5 | 100 | 96 | 70 | academic | [Intermittent Fasting: Methods, Health Benefits, and Risks](https://doi.org/10.36255/intermittent-fasting-methods-health-benefits-risks) |
| 22 | 87.2 | 100 | 88 | 82 | academic | [Long-term Effects of Intermittent Fasting on Weight Loss and Metabolic](https://doi.org/10.4103/aptj.aptj_18_25) |
| 27 | 86.0 | 100 | 92 | 76 | academic | [Effects of time-restricted eating with exercise on body composition in](https://www.nature.com/articles/s41366-024-01704-2) |

### Subdirectia: calorie restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 214 | 51.5 | 100 | 34 | 40 | article | [Intermittent fasting plus exercise: Helpful or harmful?](https://www.bswhealth.com/blog/intermittent-fasting-plus-exercise-helpful-or-harmful) |

### Subdirectia: continuous energy restriction

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 95.9 | 100 | 97 | 79 | academic | [Effects of Intermittent Fasting on Specific Exercise Performance Outco](https://doi.org/10.3390/nu12051390) |
| 9 | 90.2 | 100 | 100 | 77 | academic | [Intermittent fasting and continuous energy restriction result in simil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9106626/) |
| 23 | 87.2 | 100 | 94 | 76 | academic | [Effect of intermittent fasting on obesity and metabolic indices in pat](https://doi.org/10.1186/s12902-025-01952-x) |
| 31 | 84.8 | 59 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 42 | 78.2 | 65 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 48 | 76.2 | 61 | 93 | 77 | academic | [AI-Enabled Battery Storage and Electric Vehicle Flexibility for Power-](https://doi.org/10.3390/batteries12110456) |
| 51 | 76.0 | 55 | 95 | 73 | academic | [Modeling Battery Degradation in Home Energy Management ... - MDPI](https://www.mdpi.com/1996-1073/18/24/6578) |
| 52 | 75.8 | 53 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |

### Subdirectia: intermittent fasting muscle mass

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 98.5 | 100 | 100 | 80 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917691/) |
| 14 | 88.6 | 100 | 90 | 72 | academic | [Intermittent Fasting: Does It Affect Sports Performance? A Systematic ](https://doi.org/10.3390/nu16010168) |
| 17 | 88.3 | 100 | 88 | 76 | report | [Short-term intermittent fasting and energy restriction do not impair .](https://acuresearchbank.acu.edu.au/bitstreams/e510428d-8e25-4fdb-926c-66a526c871aa/download) |
| 25 | 86.4 | 100 | 97 | 73 | academic | [Intermittent fasting: a comprehensive review of cellular mechanisms, m](https://doi.org/10.1007/s44361-025-00007-z) |
| 29 | 85.3 | 100 | 93 | 74 | academic | [Time-restricted feeding with resistance training is not superior to co](https://doi.org/10.1590/0001-3765202620240672) |
| 37 | 80.6 | 100 | 90 | 68 | docs | [Diet Review: Intermittent Fasting for Weight Loss](https://nutritionsource.hsph.harvard.edu/healthy-weight/diet-reviews/intermittent-fasting/) |
| 39 | 79.3 | 100 | 80 | 74 | article | [Intermittent Fasting: Effects on Body Weight and Blood Sugar ...](https://nourishedbyscience.com/intermittent-fasting-effects/) |
| 44 | 77.9 | 100 | 93 | 51 | academic | [Effects of intermittent fasting on markers of body composition and ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271606/) |

### Subdirectia: muscle loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 36 | 81.5 | 100 | 93 | 48 | academic | [Precise Few-shot Fat-free Thigh Muscle Segmentation in T1-weighted MRI](http://arxiv.org/abs/2304.14053v1) |
| 43 | 78.0 | 100 | 93 | 48 | academic | [Insomnia impairs muscle function via regulating protein degradation an](http://arxiv.org/abs/2312.05033v1) |
| 53 | 75.8 | 100 | 77 | 55 | academic | [What the %PCSA? Addressing Diversity in Lower-Limb Musculoskeletal Mod](http://arxiv.org/abs/2411.00071v3) |
| 87 | 68.8 | 100 | 58 | 69 | news | [Alternate-Day Fasting: Quick Fat Loss, but Can Cost Your Muscle](https://www.medindia.net/news/healthwatch/alternate-day-fasting-quick-fat-loss-but-can-cost-your-muscle-221793-1.htm) |
| 112 | 63.9 | 93 | 61 | 30 | academic | [Intermittent fasting reduces mouse body fat while maintaining muscle m](https://www.ncbi.nlm.nih.gov/pubmed/37454541) |
| 142 | 60.6 | 100 | 59 | 40 | academic | [Intermittent Fasting May Enhance Resistance Training Effects on the ..](https://onlinelibrary.wiley.com/doi/10.1155/jobe/6409069) |
| 158 | 59.4 | 100 | 51 | 40 | forum | [Evidence for Intermittent Fasting without losing muscle : r/PeterAttia](https://www.reddit.com/r/PeterAttia/comments/18uowp9/evidence_for_intermittent_fasting_without_losing/) |
| 166 | 57.8 | 100 | 59 | 33 | academic | [(PDF) A Muscle-Centric Perspective on Intermittent Fasting: A ...](https://www.researchgate.net/publication/352257186_A_Muscle-Centric_Perspective_on_Intermittent_Fasting_A_Suboptimal_Dietary_Strategy_for_Supporting_Muscle_Protein_Remodeling_and_Muscle_Mass) |

### Subdirectia: restricted eating

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 93.5 | 100 | 98 | 79 | academic | [Intermittent fasting: is there a role in the treatment of diabetes? A ](https://doi.org/10.1186/s40842-020-00116-1) |
| 6 | 92.2 | 100 | 100 | 75 | academic | [Intermittent Fasting and Metabolic Health](https://doi.org/10.3390/nu14030631) |
| 16 | 88.4 | 100 | 95 | 77 | academic | [The Effects of Intermittent Fasting Combined with Resistance Training ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7468742/) |
| 18 | 88.2 | 100 | 93 | 78 | academic | [The Influence of Intermittent Fasting on Selected Human ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11539393/) |
| 20 | 87.7 | 100 | 93 | 77 | academic | [Effects of intermittent fasting combined with resistance training on .](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1879031/full) |
| 26 | 86.2 | 100 | 92 | 78 | academic | [Effect of intermittent fasting 5:2 on body composition and nutritional](https://link.springer.com/article/10.1186/s13104-022-06209-7) |
| 33 | 82.6 | 100 | 92 | 73 | academic | [The Effects of Intermittent Fasting Combined with Resistance ... - MDP](https://www.mdpi.com/2072-6643/12/8/2349) |
| 34 | 82.5 | 100 | 93 | 68 | academic | [A Muscle-Centric Perspective on Intermittent Fasting - PMC - NIH](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219935/) |

### Subdirectia: weight loss

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 91.4 | 100 | 97 | 75 | academic | [Intermittent Fasting in Cardiovascular Disorders—An Overview](https://doi.org/10.3390/nu11030673) |
| 8 | 91.0 | 100 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 10 | 89.2 | 100 | 93 | 79 | academic | [Intermittent Fasting and Fat Mass: What Is the Clinical Magnitude?](https://doi.org/10.3390/obesities2010001) |
| 11 | 89.0 | 100 | 92 | 79 | academic | [Combined versus independent effects of exercise training and ...](https://link.springer.com/article/10.1186/s12937-023-00909-x) |
| 12 | 88.9 | 100 | 95 | 79 | academic | [Age-Specific Analysis of the Effects of Intermittent Fasting on Body .](https://www.mdpi.com/2072-6643/18/11/1799) |
| 24 | 87.0 | 100 | 93 | 79 | academic | [Optimal dosage of exercise combined with intermittent fasting for body](https://doi.org/10.3389/fnut.2026.1772836) |
| 35 | 82.0 | 100 | 96 | 60 | academic | [Effect of intermittent fasting on fat mass and fat free mass among obe](https://doi.org/10.25220/wnj.v04.i2.0008) |
| 38 | 80.0 | 100 | 80 | 78 | academic | [Intermittent fasting interventions for treatment of overweight and obe](https://doi.org/10.11124/jbisrir-2016-003248) |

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

- Origine [S14]: [S53] duplicate_of [S14] (text identic)
- Origine [S61]: [S70] duplicate_of [S61] (text identic); [S373] duplicate_of [S61] (text identic)
- Origine [S93]: [S315] duplicate_of [S93] (text identic)
- Origine [S512]: [S518] derived_from [S512] (84% din text apare si in sursa mai veche); [S518] derived_from [S608] (65% din text apare si in sursa mai veche); [S608] derived_from [S512] (75% din text apare si in sursa mai veche); [S608] semantic_duplicate_of [S512] (100% din pasaje au echivalent); [S717] duplicate_of [S518] (text identic); [S831] duplicate_of [S518] (text identic)
- Origine [S521]: [S527] duplicate_of [S521] (text identic); [S860] duplicate_of [S521] (text identic)
- Origine [S524]: [S532] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S533] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S554] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S555] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S567] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S568] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S569] semantic_duplicate_of [S524] (100% din pasaje au echivalent); [S570] semantic_duplicate_of [S524] (100% din pasaje au echivalent)
- Origine [S595]: [S595] near_duplicate_of [S658] (jaccard=0.91); [S638] duplicate_of [S595] (text identic); [S709] duplicate_of [S595] (text identic); [S822] duplicate_of [S595] (text identic)
- Origine [S600]: [S600] derived_from [S640] (79% din text apare si in sursa mai veche)
- Origine [S641]: [S641] near_duplicate_of [S656] (jaccard=0.95)
- Origine [S644]: [S654] derived_from [S644] (92% din text apare si in sursa mai veche); [S846] near_duplicate_of [S644] (jaccard=0.88)
- Origine [S651]: [S651] near_duplicate_of [S721] (jaccard=0.88)
- Origine [S763]: [S830] derived_from [S763] (70% din text apare si in sursa mai veche)
- Origine [S815]: [S866] duplicate_of [S815] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (16): intermittent fasting muscle mass / experiente directe, weight loss / recomandari, weight loss / opinii profesionale, restricted eating / experiente directe, calorie restriction / privire generala, calorie restriction / recomandari, calorie restriction / experiente directe, calorie restriction / opinii profesionale, calorie restriction / critici, calorie restriction / comparatii, continuous energy restriction / experiente directe, alternate day fasting / experiente directe, alternate day fasting / opinii profesionale, muscle loss / recomandari, muscle loss / experiente directe, muscle loss / opinii profesionale.
- Motoare/canale care au refuzat cereri: semantic scholar (17x), duckduckgo (11x), bing news (3x), http_429 (3x), blocked_network (1x)
- 119 din 339 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 38, 'http_403': 30, 'text_scurt': 27, 'fara_text': 17, 'robots_disallowed': 6, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
