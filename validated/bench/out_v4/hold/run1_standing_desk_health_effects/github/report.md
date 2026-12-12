# Raport de cercetare #1: standing desk health effects

- Obiectiv: Do standing desks reduce health risks or improve health outcomes compared with sitting desks?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/80 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 631 |
|   din cautari | 631 |
|   din snowballing | 0 |
| surse distincte | 382 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 331 |
| extrase (complet / partial / esuat / omis) | 114 / 61 / 34 / 41 |
| analizate (evaluate pe grila) | 188 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 80 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:gunoi_fragment: 51, dedup:redundant_semantic: 45, content:gunoi_continut: 11, dedup:aproape_identic: 3, dedup:duplicat_exact: 3

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| standing desk health effects | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc |
| standing desks | slab 1ind/1conc | OK 3ind/3conc | slab 2ind/2conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 5ind/5conc | OK 5ind/5conc |
| prolonged sitting | slab 1ind/1conc | OK 5ind/5conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 28ind/25conc | OK 26ind/24conc | OK 27ind/28conc |
| health benefits | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| sit stand | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc |
| health risks | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| height adjustable desks | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 6ind/6conc | OK 7ind/7conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 91.6 | 99 | 93 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://pdfs.semanticscholar.org/8392/6a082dd5cff3751d7481e0d7adcca080e876.pdf) |
| 2 | 86.2 | 96 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 3 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 4 | 82.4 | 89 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 5 | 80.9 | 97 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 6 | 79.5 | 94 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 7 | 75.3 | 100 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 8 | 74.1 | 86 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 9 | 74.0 | 90 | 93 | 71 | academic | [Evidence of Health Risks Associated with Prolonged Standing at Work an](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591921/) |
| 10 | 71.7 | 100 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |
| 11 | 71.6 | 89 | 85 | 70 | academic | [Novel standing desk intervention in Japanese elementary education: mix](https://pdfs.semanticscholar.org/f817/56817516897dae8c6ee3a22349db3f969d2f.pdf) |
| 12 | 71.4 | 100 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 13 | 70.8 | 87 | 92 | 71 | academic | ["Some People Sit, Some People Stand, That's Just What We Do](https://link.springer.com/article/10.1007/s41542-024-00176-0) |
| 14 | 69.9 | 99 | 61 | 71 | article | [Standing Desk Benefits (December 2026) What the Research Actually Says](https://www.comstock-interactivedata.com/standing-desk-benefits/) |
| 15 | 68.8 | 97 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 16 | 67.9 | 86 | 93 | 71 | academic | [Checking your browser - reCAPTCHA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8582919/) |
| 17 | 67.6 | 100 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 18 | 66.7 | 95 | 63 | 66 | article | [Standing Desks: Benefits, Precautions, and Tips - hingehealth](https://www.hingehealth.com/resources/articles/standing-desk-benefits/) |
| 19 | 65.6 | 100 | 75 | 39 | news | [Health effects of sit-stand desks, interventions aimed to reduce sitti](https://medicalxpress.com/news/2016-03-health-effects-sit-stand-desks-interventions.html) |
| 20 | 65.6 | 92 | 61 | 81 | article | [Standing Desk Health Benefits: Science-Backed Evidence (2026)](https://www.guidespot.com/standing-desk-health-benefits/) |
| 21 | 64.6 | 79 | 94 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 22 | 64.1 | 85 | 57 | 81 | article | [Standing Desk User Statistics 2026 - makerstations.io](https://www.makerstations.io/standing-desk-user-statistics/) |
| 23 | 64.0 | 98 | 66 | 50 | article | [Is standing at your desk actually better than ... - The Conversation](https://theconversation.com/is-standing-at-your-desk-actually-better-than-sitting-heres-what-the-evidence-says-212618) |
| 24 | 63.2 | 85 | 59 | 84 | article | [Standing Desk Statistics for Remote Work \| Stealth Agents](https://stealthagents.com/research/remote-work-standing-desk-statistics-2026) |
| 25 | 61.9 | 87 | 69 | 70 | article | [Does the type of workstation you use make a difference in your health ](https://www.sciencedaily.com/releases/2024/07/240717162504.htm) |
| 26 | 61.2 | 100 | 55 | 51 | article | [Are standing desks helping or hurting our health?](https://www.observer-reporter.com/living/health_wellness/2025/mar/06/are-standing-desks-helping-or-hurting-our-health/) |
| 27 | 60.8 | 91 | 69 | 56 | article | [6 Benefits of Standing Desks - Cleveland Clinic Health Essentials](https://health.clevelandclinic.org/benefits-of-standing-desks) |
| 28 | 60.0 | 100 | 59 | 36 | academic | [A systematic review of standing and treadmill desks in the workplace .](https://www.sciencedirect.com/science/article/pii/S009174351400454X) |
| 29 | 60.0 | 83 | 67 | 80 | article | [9 Health Benefits of Standing Instead of Sitting - Develop Good Habits](https://www.developgoodhabits.com/standing-vs-sitting/) |
| 30 | 59.9 | 94 | 51 | 66 | article | [Standing Desk Health Benefits: What the Data Shows - iMovR](https://www.imovr.com/blogs/guides/standing-desk-health-benefits) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 7 | 75.3 | 100 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 10 | 71.7 | 100 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |
| 12 | 71.4 | 100 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 17 | 67.6 | 100 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 19 | 65.6 | 100 | 75 | 39 | news | [Health effects of sit-stand desks, interventions aimed to reduce sitti](https://medicalxpress.com/news/2016-03-health-effects-sit-stand-desks-interventions.html) |
| 26 | 61.2 | 100 | 55 | 51 | article | [Are standing desks helping or hurting our health?](https://www.observer-reporter.com/living/health_wellness/2025/mar/06/are-standing-desks-helping-or-hurting-our-health/) |
| 28 | 60.0 | 100 | 59 | 36 | academic | [A systematic review of standing and treadmill desks in the workplace .](https://www.sciencedirect.com/science/article/pii/S009174351400454X) |
| 31 | 59.5 | 100 | 40 | 63 | article | [Are Standing Desks Actually Saving Your Health, or Just a Scam?](https://www.betterhealthfacts.com/2025/08/are-standing-desks-actually-healthy.html) |
| 63 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 82.4 | 89 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 8 | 74.1 | 86 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 2 | 86.2 | 96 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 67 | 45.3 | 58 | 95 | 75 | academic | [The Impact of Standing Desks on Cardiometabolic and Vascular Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC9578685/) |
| 21 | 64.6 | 79 | 94 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 1 | 91.6 | 99 | 93 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://pdfs.semanticscholar.org/8392/6a082dd5cff3751d7481e0d7adcca080e876.pdf) |
| 6 | 79.5 | 94 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 9 | 74.0 | 90 | 93 | 71 | academic | [Evidence of Health Risks Associated with Prolonged Standing at Work an](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591921/) |
| 16 | 67.9 | 86 | 93 | 71 | academic | [Checking your browser - reCAPTCHA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8582919/) |
| 13 | 70.8 | 87 | 92 | 71 | academic | ["Some People Sit, Some People Stand, That's Just What We Do](https://link.springer.com/article/10.1007/s41542-024-00176-0) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 55.6 | 72 | 76 | 84 | article | [64 Standing Desk Statistics: Adoption, Use, and Workplace Outcomes](https://thebestdesks.com/standing-desk-statistics/) |
| 24 | 63.2 | 85 | 59 | 84 | article | [Standing Desk Statistics for Remote Work \| Stealth Agents](https://stealthagents.com/research/remote-work-standing-desk-statistics-2026) |
| 45 | 52.8 | 75 | 59 | 84 | article | [Standing Desk Adoption Statistics (2026): 48 Data Points on Height ...](https://voxbooster.com/blog/standing-desk-statistics-2026/) |
| 3 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 20 | 65.6 | 92 | 61 | 81 | article | [Standing Desk Health Benefits: Science-Backed Evidence (2026)](https://www.guidespot.com/standing-desk-health-benefits/) |
| 22 | 64.1 | 85 | 57 | 81 | article | [Standing Desk User Statistics 2026 - makerstations.io](https://www.makerstations.io/standing-desk-user-statistics/) |
| 29 | 60.0 | 83 | 67 | 80 | article | [9 Health Benefits of Standing Instead of Sitting - Develop Good Habits](https://www.developgoodhabits.com/standing-vs-sitting/) |
| 67 | 45.3 | 58 | 95 | 75 | academic | [The Impact of Standing Desks on Cardiometabolic and Vascular Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC9578685/) |
| 21 | 64.6 | 79 | 94 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 6 | 79.5 | 94 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 91.6 | 99 | 93 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://pdfs.semanticscholar.org/8392/6a082dd5cff3751d7481e0d7adcca080e876.pdf) |
| 2 | 86.2 | 96 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 4 | 82.4 | 89 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 5 | 80.9 | 97 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 6 | 79.5 | 94 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 8 | 74.1 | 86 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 9 | 74.0 | 90 | 93 | 71 | academic | [Evidence of Health Risks Associated with Prolonged Standing at Work an](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591921/) |
| 11 | 71.6 | 89 | 85 | 70 | academic | [Novel standing desk intervention in Japanese elementary education: mix](https://pdfs.semanticscholar.org/f817/56817516897dae8c6ee3a22349db3f969d2f.pdf) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 7 | 75.3 | 100 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 12 | 71.4 | 100 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 14 | 69.9 | 99 | 61 | 71 | article | [Standing Desk Benefits (December 2026) What the Research Actually Says](https://www.comstock-interactivedata.com/standing-desk-benefits/) |
| 17 | 67.6 | 100 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 18 | 66.7 | 95 | 63 | 66 | article | [Standing Desks: Benefits, Precautions, and Tips - hingehealth](https://www.hingehealth.com/resources/articles/standing-desk-benefits/) |
| 20 | 65.6 | 92 | 61 | 81 | article | [Standing Desk Health Benefits: Science-Backed Evidence (2026)](https://www.guidespot.com/standing-desk-health-benefits/) |
| 22 | 64.1 | 85 | 57 | 81 | article | [Standing Desk User Statistics 2026 - makerstations.io](https://www.makerstations.io/standing-desk-user-statistics/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 10 | 71.7 | 100 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 44 | 54.2 | 93 | 58 | 40 | forum | [My thoughts after owning a standing desk for 3 months : r/StandingDesk](https://www.reddit.com/r/StandingDesk/comments/ntb5pn/my_thoughts_after_owning_a_standing_desk_for_3/) |
| 63 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |
| 66 | 45.6 | 100 | 27 | 35 | forum | [Is using a standing desk better for my health than sitting?](https://www.reddit.com/r/StandingDesks/comments/16ihp3l/is_using_a_standing_desk_better_for_my_health/) |
| 68 | 45.2 | 86 | 47 | 40 | forum | [Study finds standing desks increase bodily pain and slow down people’s](https://www.reddit.com/r/science/comments/80pwee/study_finds_standing_desks_increase_bodily_pain/) |
| 69 | 44.7 | 98 | 27 | 31 | forum | [Health effects of sit-stand desks, interventions aimed to ... - Reddit](https://www.reddit.com/r/science/comments/4aqktv/health_effects_of_sitstand_desks_interventions/) |
| 73 | 43.6 | 86 | 37 | 40 | forum | [Standing desks might genuinely be having a positive effect on ... - Re](https://www.reddit.com/r/Health/comments/1bwedr9/standing_desks_might_genuinely_be_having_a/) |
| 78 | 42.0 | 86 | 36 | 40 | forum | [Are standing desks healthier than sitting? : r/exercisescience](https://www.reddit.com/r/exercisescience/comments/1kg8f8w/are_standing_desks_healthier_than_sitting/) |
| 79 | 41.8 | 86 | 37 | 40 | forum | [Best Standing Desk Recommendations for back pain and bad posture : r/b](https://www.reddit.com/r/backpain/comments/12lhvx7/best_standing_desk_recommendations_for_back_pain/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 68.8 | 97 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 19 | 65.6 | 100 | 75 | 39 | news | [Health effects of sit-stand desks, interventions aimed to reduce sitti](https://medicalxpress.com/news/2016-03-health-effects-sit-stand-desks-interventions.html) |
| 32 | 59.0 | 96 | 57 | 51 | news | [Study finds standing desks may be bad for your health](https://www.techspot.com/news/105176-study-finds-standing-desks-may-bad-health-increasing.html) |
| 36 | 56.5 | 98 | 64 | 48 | news | [Study finds standing desks may not be the healthy alternative people t](https://medicalxpress.com/news/2024-11-desks-healthy-alternative-people.html) |
| 64 | 46.6 | 87 | 52 | 36 | news | [Your standing desk isn't making you any healthier](https://www.washingtonpost.com/wellness/2024/11/08/healthy-standing-desk-disadvantages/) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 57 | 49.0 | 89 | 43 | 55 | video | [Do Standing Desks' Benefits Stand Up to Research?](https://www.youtube.com/watch?v=m0ecRdZtJOY) |
| 60 | 48.0 | 99 | 28 | 50 | video | [Standing vs Sitting Desks  : Health Comparison](https://www.youtube.com/watch?v=sKuYGQd_Y8Q) |
| 70 | 44.6 | 85 | 42 | 53 | video | [The TRUTH About STANDING DESKS](https://www.youtube.com/watch?v=yhkigA368mE) |

### Subdirectia: height adjustable desks

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 40 | 55.6 | 86 | 63 | 58 | article | [Standing Desk Research Reinforces Benefits of Standing](https://www.steelcase.com/research/articles/topics/wellbeing/year-long-study-reinforces-benefits-standing-desks/) |

### Subdirectia: prolonged sitting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 79.5 | 94 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 17 | 67.6 | 100 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 39 | 55.6 | 72 | 76 | 84 | article | [64 Standing Desk Statistics: Adoption, Use, and Workplace Outcomes](https://thebestdesks.com/standing-desk-statistics/) |

### Subdirectia: standing desk health effects

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 91.6 | 99 | 93 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://pdfs.semanticscholar.org/8392/6a082dd5cff3751d7481e0d7adcca080e876.pdf) |
| 2 | 86.2 | 96 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 3 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 5 | 80.9 | 97 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 7 | 75.3 | 100 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 9 | 74.0 | 90 | 93 | 71 | academic | [Evidence of Health Risks Associated with Prolonged Standing at Work an](https://pmc.ncbi.nlm.nih.gov/articles/PMC4591921/) |
| 10 | 71.7 | 100 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |
| 11 | 71.6 | 89 | 85 | 70 | academic | [Novel standing desk intervention in Japanese elementary education: mix](https://pdfs.semanticscholar.org/f817/56817516897dae8c6ee3a22349db3f969d2f.pdf) |

### Subdirectia: standing desks

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 82.4 | 89 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 8 | 74.1 | 86 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 42 | 54.9 | 87 | 45 | 73 | article | [Standing Desk vs Sitting Desk: Is the Switch Actually Worth It? (3-Yea](https://wetried.it/standing-desk-vs-sitting-desk/) |
| 44 | 54.2 | 93 | 58 | 40 | forum | [My thoughts after owning a standing desk for 3 months : r/StandingDesk](https://www.reddit.com/r/StandingDesk/comments/ntb5pn/my_thoughts_after_owning_a_standing_desk_for_3/) |
| 47 | 52.3 | 93 | 42 | 59 | article | [Standing Desks: 10 Pros and Cons - PTProgress](https://www.ptprogress.com/10-pros-and-cons-of-standing-desks/) |
| 55 | 49.8 | 87 | 49 | 55 | article | [Desk Chair Alternatives (Sitting, Standing, or Kneeling) \| Wellness Ma](https://wellnessmama.com/health/desk-chair-alternatives/) |
| 61 | 47.8 | 80 | 59 | 60 | article | [Standing desks may cut pain and boost productivity](https://www.futurity.org/standing-desks-health-productivity-3242202/) |
| 63 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |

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

- Origine [S2]: [S3] near_duplicate_of [S2] (jaccard=0.86); [S129] near_duplicate_of [S2] (jaccard=0.96)
- Origine [S5]: [S203] duplicate_of [S5] (text identic)
- Origine [S16]: [S16] derived_from [S134] (87% din text apare si in sursa mai veche)
- Origine [S19]: [S19] derived_from [S103] (37% din text apare si in sursa mai veche); [S19] derived_from [S112] (40% din text apare si in sursa mai veche); [S25] derived_from [S120] (37% din text apare si in sursa mai veche); [S25] derived_from [S205] (38% din text apare si in sursa mai veche); [S25] derived_from [S226] (36% din text apare si in sursa mai veche); [S28] derived_from [S226] (38% din text apare si in sursa mai veche); [S49] derived_from [S34] (35% din text apare si in sursa mai veche); [S49] derived_from [S61] (36% din text apare si in sursa mai veche)
- Origine [S24]: [S29] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S33] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S36] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S45] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S47] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S48] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S66] semantic_duplicate_of [S24] (100% din pasaje au echivalent); [S67] semantic_duplicate_of [S24] (100% din pasaje au echivalent)
- Origine [S26]: [S26] derived_from [S41] (74% din text apare si in sursa mai veche); [S26] near_duplicate_of [S214] (jaccard=0.80); [S41] derived_from [S214] (89% din text apare si in sursa mai veche); [S42] duplicate_of [S26] (text identic)
- Origine [S35]: [S35] derived_from [S287] (82% din text apare si in sursa mai veche)
- Origine [S39]: [S289] derived_from [S39] (94% din text apare si in sursa mai veche); [S289] semantic_duplicate_of [S39] (100% din pasaje au echivalent)
- Origine [S55]: [S135] derived_from [S55] (61% din text apare si in sursa mai veche)
- Origine [S91]: [S212] derived_from [S91] (65% din text apare si in sursa mai veche); [S212] semantic_duplicate_of [S91] (83% din pasaje au echivalent)
- Origine [S130]: [S282] duplicate_of [S130] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (40): standing desk health effects / privire generala, standing desk health effects / recomandari, standing desk health effects / experiente directe, standing desk health effects / opinii profesionale, standing desk health effects / critici, standing desk health effects / comparatii, standing desk health effects / dovezi/date, standing desks / privire generala, standing desks / experiente directe, standing desks / opinii profesionale, standing desks / critici, prolonged sitting / privire generala, prolonged sitting / experiente directe, prolonged sitting / opinii profesionale, health benefits / privire generala, health benefits / recomandari, health benefits / experiente directe, health benefits / opinii profesionale, health benefits / critici, health benefits / comparatii.
- Motoare/canale care au refuzat cereri: google cse (11x), semantic scholar (5x), http_429 (4x), bing news (2x), duckduckgo (1x)
- 136 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'text_scurt': 58, 'politica_platformei': 41, 'http_403': 15, 'fara_text': 7, 'cooldown': 5, 'robots_disallowed': 4, 'fara_subtitrari': 3, 'http_402': 1, 'timeout': 1, 'http_429': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
