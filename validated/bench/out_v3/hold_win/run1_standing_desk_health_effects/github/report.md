# Raport de cercetare #1: standing desk health effects

- Obiectiv: Do standing desks reduce health risks or improve health outcomes compared with sitting desks?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/126 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 895 |
|   din cautari | 895 |
|   din snowballing | 0 |
| surse distincte | 545 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 216 |
| extrase (complet / partial / esuat / omis) | 121 / 28 / 36 / 31 |
| analizate (evaluate pe grila) | 181 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 126 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 329, content:irelevant_continut: 29, dedup:duplicat_exact: 4, dedup:aproape_identic: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| standing desk health effects | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| standing desks | slab 2ind/2conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 6ind/6conc | OK 8ind/8conc |
| health benefits | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| prolonged sitting | slab 1ind/1conc | OK 5ind/5conc | slab 2ind/2conc | slab 2ind/2conc | OK 37ind/36conc | OK 26ind/23conc | OK 39ind/39conc |
| sit stand | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc |
| desks actually | OK 4ind/4conc | slab 2ind/2conc | slab 1ind/1conc | OK 3ind/3conc | OK 19ind/19conc | OK 19ind/18conc | OK 30ind/29conc |
| standing desk benefits | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 2ind/2conc | LIPSA 0ind/0conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 90.8 | 97 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 2 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 3 | 84.4 | 94 | 100 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 4 | 79.5 | 92 | 90 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the Craniovertebr](https://doi.org/10.3390/healthcare12232436) |
| 5 | 78.7 | 95 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 6 | 77.5 | 86 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 7 | 76.8 | 99 | 74 | 67 | article | [7 Standing Desk Benefits - UPLIFT Desk](https://www.upliftdesk.com/blog/7-standing-desk-benefits/) |
| 8 | 76.4 | 99 | 67 | 80 | docs | [Sit-stand desks - Health Safety & Wellbeing - Monash University](https://www.monash.edu/hsw/safety/ergonomics/sit-stand-desks) |
| 9 | 75.9 | 91 | 92 | 72 | academic | [The impact and perceptions of standing desk interventions on ...](https://link.springer.com/article/10.1186/s12889-025-22912-z) |
| 10 | 74.2 | 91 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ... - MDPI](https://www.mdpi.com/2227-9032/12/23/2436) |
| 11 | 73.7 | 87 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |
| 12 | 72.9 | 86 | 95 | 75 | academic | [“Thinking on your feet”: A qualitative evaluation of sit-stand desks i](https://doi.org/10.1186/1471-2458-13-365) |
| 13 | 71.9 | 85 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 14 | 71.7 | 83 | 93 | 71 | academic | [To what extent does working from a standing desk affect working memory](https://hdl.handle.net/10652/3504) |
| 15 | 69.6 | 84 | 93 | 70 | academic | [Effect of Using a Sit-Stand Desk on Ratings of Discomfort, Fatigue ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC6982465/) |
| 16 | 69.1 | 86 | 92 | 71 | academic | ["Some People Sit, Some People Stand, That's Just What We Do](https://link.springer.com/article/10.1007/s41542-024-00176-0) |
| 17 | 69.0 | 88 | 83 | 70 | report | [The Physical and Psychological Effects of Standing Desks in Office ...](https://ir.library.illinoisstate.edu/cgi/viewcontent.cgi?article=1803&context=etd) |
| 18 | 68.8 | 80 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 19 | 68.8 | 84 | 93 | 70 | academic | [To what extent does working from a standing desk affect cognitive atte](https://hdl.handle.net/10652/3491) |
| 20 | 68.6 | 97 | 61 | 71 | article | [Standing Desk Benefits (December 2026) What the Research Actually Says](https://www.comstock-interactivedata.com/standing-desk-benefits/) |
| 21 | 68.4 | 80 | 97 | 72 | academic | [Effects of using standing desks for 45 minutes on the stress and execu](https://doi.org/10.1371/journal.pone.0272035) |
| 22 | 68.4 | 99 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health? - Verywell Health](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 23 | 68.1 | 100 | 77 | 42 | news | [Health effects of sit-stand desks and interventions aimed to reduce ..](https://www.cochrane.org/about-us/news/health-effects-sit-stand-desks-and-interventions-aimed-reduce-sitting-work-are-still-unproven) |
| 24 | 67.2 | 95 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 25 | 66.9 | 100 | 61 | 53 | article | [The truth behind standing desks - Harvard Health](https://www.harvardhealth.org/blog/the-truth-behind-standing-desks-2016092310264) |
| 26 | 66.5 | 83 | 91 | 71 | academic | [The standing desk study : to what extent does working from a standing ](https://hdl.handle.net/10652/3497) |
| 27 | 66.3 | 85 | 93 | 71 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC8582919/) |
| 28 | 65.7 | 94 | 71 | 58 | article | [Are Standing Desks Good for You? \| Blog - Vonhaus](https://www.vonhaus.com/vh_en/blog/are-standing-desks-good-for-you) |
| 29 | 65.7 | 78 | 97 | 79 | academic | [The effectiveness of a 6-month intervention with sit-stand ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11492196/) |
| 30 | 65.5 | 94 | 63 | 71 | article | [Standing Desk vs Sitting: What the Research Actually Says](https://standingdeskbasics.com/articles/standing-desk-vs-sitting) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 23 | 68.1 | 100 | 77 | 42 | news | [Health effects of sit-stand desks and interventions aimed to reduce ..](https://www.cochrane.org/about-us/news/health-effects-sit-stand-desks-and-interventions-aimed-reduce-sitting-work-are-still-unproven) |
| 25 | 66.9 | 100 | 61 | 53 | article | [The truth behind standing desks - Harvard Health](https://www.harvardhealth.org/blog/the-truth-behind-standing-desks-2016092310264) |
| 36 | 62.5 | 100 | 56 | 52 | article | [Experts issue a health warning over standing desks, but you still ...](https://www.techradar.com/health-fitness/experts-issue-a-health-warning-over-standing-desks-but-you-still-shouldnt-be-sitting-down-all-day-so-whats-the-answer) |
| 42 | 60.3 | 100 | 59 | 36 | academic | [A systematic review of standing and treadmill desks in the workplace .](https://www.sciencedirect.com/science/article/pii/S009174351400454X) |
| 45 | 59.7 | 100 | 47 | 55 | article | [A Standing Desk Might Not (Necessarily) Save Your Life - SitePoint](https://www.sitepoint.com/standing-desk-might-necessarily-save-life/) |
| 46 | 59.5 | 100 | 40 | 63 | article | [Are Standing Desks Actually Saving Your Health, or Just a Scam?](https://www.betterhealthfacts.com/2025/08/are-standing-desks-actually-healthy.html) |
| 50 | 58.0 | 100 | 68 | 41 | news | [Press Release: Health effects of sit-stand desks and ... - Cochrane](https://canada.cochrane.org/news/press-release-health-effects-sit-stand-desks-and-interventions-aimed-reduce-sitting-work-are-st) |
| 75 | 52.3 | 100 | 29 | 56 | video | [How standing desks can help prevent the health risks of prolonged sitt](https://www.youtube.com/watch?v=wMI1lVapsEY) |
| 99 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 84.4 | 94 | 100 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 13 | 71.9 | 85 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 1 | 90.8 | 97 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 6 | 77.5 | 86 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 18 | 68.8 | 80 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 21 | 68.4 | 80 | 97 | 72 | academic | [Effects of using standing desks for 45 minutes on the stress and execu](https://doi.org/10.1371/journal.pone.0272035) |
| 83 | 50.0 | 62 | 97 | 75 | academic | [Implementation of Active Workstations in University Libraries—A Compar](https://doi.org/10.3390/ijerph15061242) |
| 29 | 65.7 | 78 | 97 | 79 | academic | [The effectiveness of a 6-month intervention with sit-stand ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11492196/) |
| 35 | 62.6 | 75 | 96 | 78 | academic | [Adverse Effects of Sit and Stand Workstations on the Health ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9351412/) |
| 12 | 72.9 | 86 | 95 | 75 | academic | [“Thinking on your feet”: A qualitative evaluation of sit-stand desks i](https://doi.org/10.1186/1471-2458-13-365) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 77 | 51.7 | 74 | 59 | 84 | article | [Standing Desk Adoption Statistics (2026): 48 Data Points on Height ...](https://voxbooster.com/blog/standing-desk-statistics-2026/) |
| 2 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 32 | 63.8 | 90 | 61 | 81 | article | [Standing Desk Health Benefits: Science-Backed Evidence (2026)](https://www.guidespot.com/standing-desk-health-benefits/) |
| 34 | 62.6 | 83 | 57 | 81 | article | [Standing Desk User Statistics 2026 - makerstations.io](https://www.makerstations.io/standing-desk-user-statistics/) |
| 8 | 76.4 | 99 | 67 | 80 | docs | [Sit-stand desks - Health Safety & Wellbeing - Monash University](https://www.monash.edu/hsw/safety/ergonomics/sit-stand-desks) |
| 18 | 68.8 | 80 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 55 | 56.6 | 88 | 45 | 79 | article | [Standing Desks: The Research Behind Sit-Stand Benefits](https://smartbuylabs.com/standing-desks-research-sit-stand-benefits/) |
| 29 | 65.7 | 78 | 97 | 79 | academic | [The effectiveness of a 6-month intervention with sit-stand ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11492196/) |
| 35 | 62.6 | 75 | 96 | 78 | academic | [Adverse Effects of Sit and Stand Workstations on the Health ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9351412/) |
| 12 | 72.9 | 86 | 95 | 75 | academic | [“Thinking on your feet”: A qualitative evaluation of sit-stand desks i](https://doi.org/10.1186/1471-2458-13-365) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 90.8 | 97 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 3 | 84.4 | 94 | 100 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 4 | 79.5 | 92 | 90 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the Craniovertebr](https://doi.org/10.3390/healthcare12232436) |
| 5 | 78.7 | 95 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 6 | 77.5 | 86 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 9 | 75.9 | 91 | 92 | 72 | academic | [The impact and perceptions of standing desk interventions on ...](https://link.springer.com/article/10.1186/s12889-025-22912-z) |
| 10 | 74.2 | 91 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ... - MDPI](https://www.mdpi.com/2227-9032/12/23/2436) |
| 11 | 73.7 | 87 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 7 | 76.8 | 99 | 74 | 67 | article | [7 Standing Desk Benefits - UPLIFT Desk](https://www.upliftdesk.com/blog/7-standing-desk-benefits/) |
| 20 | 68.6 | 97 | 61 | 71 | article | [Standing Desk Benefits (December 2026) What the Research Actually Says](https://www.comstock-interactivedata.com/standing-desk-benefits/) |
| 22 | 68.4 | 99 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health? - Verywell Health](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 25 | 66.9 | 100 | 61 | 53 | article | [The truth behind standing desks - Harvard Health](https://www.harvardhealth.org/blog/the-truth-behind-standing-desks-2016092310264) |
| 28 | 65.7 | 94 | 71 | 58 | article | [Are Standing Desks Good for You? \| Blog - Vonhaus](https://www.vonhaus.com/vh_en/blog/are-standing-desks-good-for-you) |
| 30 | 65.5 | 94 | 63 | 71 | article | [Standing Desk vs Sitting: What the Research Actually Says](https://standingdeskbasics.com/articles/standing-desk-vs-sitting) |
| 31 | 64.3 | 93 | 63 | 66 | article | [Standing Desks: Benefits, Precautions, and Tips - Hinge Health](https://www.hingehealth.com/resources/articles/standing-desk-benefits/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 76.4 | 99 | 67 | 80 | docs | [Sit-stand desks - Health Safety & Wellbeing - Monash University](https://www.monash.edu/hsw/safety/ergonomics/sit-stand-desks) |
| 33 | 63.0 | 92 | 70 | 62 | docs | [Sit-Stand Workstations \| Office of Environmental Health and Safety](https://ehs.princeton.edu/workplace-construction/workplace-safety/computer-workstations/sit-stand-workstations) |
| 39 | 61.5 | 79 | 89 | 64 | docs | [The Effect of Sit-Stand Desks on Office Worker Behavioral and ...](https://stacks.cdc.gov/view/cdc/224972) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 80 | 50.4 | 88 | 58 | 40 | forum | [My thoughts after owning a standing desk for 3 months : r/StandingDesk](https://www.reddit.com/r/StandingDesk/comments/ntb5pn/my_thoughts_after_owning_a_standing_desk_for_3/) |
| 99 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |
| 112 | 44.1 | 98 | 27 | 35 | forum | [Is using a standing desk better for my health than sitting?](https://www.reddit.com/r/StandingDesks/comments/16ihp3l/is_using_a_standing_desk_better_for_my_health/) |
| 116 | 43.4 | 85 | 37 | 40 | forum | [Standing desks might genuinely be having a positive effect on ... - Re](https://www.reddit.com/r/Health/comments/1bwedr9/standing_desks_might_genuinely_be_having_a/) |
| 118 | 43.2 | 96 | 27 | 31 | forum | [Health effects of sit-stand desks, interventions aimed to ... - Reddit](https://www.reddit.com/r/science/comments/4aqktv/health_effects_of_sitstand_desks_interventions/) |
| 119 | 43.1 | 83 | 47 | 40 | forum | [Study finds standing desks increase bodily pain and slow ... - Reddit](https://www.reddit.com/r/science/comments/80pwee/study_finds_standing_desks_increase_bodily_pain/) |
| 126 | 40.2 | 85 | 37 | 40 | forum | [Best Standing Desk Recommendations for back pain and bad posture : r/b](https://www.reddit.com/r/backpain/comments/12lhvx7/best_standing_desk_recommendations_for_back_pain/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 23 | 68.1 | 100 | 77 | 42 | news | [Health effects of sit-stand desks and interventions aimed to reduce ..](https://www.cochrane.org/about-us/news/health-effects-sit-stand-desks-and-interventions-aimed-reduce-sitting-work-are-still-unproven) |
| 24 | 67.2 | 95 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 44 | 60.1 | 96 | 64 | 48 | news | [Study finds standing desks may not be the healthy alternative people t](https://medicalxpress.com/news/2024-11-desks-healthy-alternative-people.html) |
| 50 | 58.0 | 100 | 68 | 41 | news | [Press Release: Health effects of sit-stand desks and ... - Cochrane](https://canada.cochrane.org/news/press-release-health-effects-sit-stand-desks-and-interventions-aimed-reduce-sitting-work-are-st) |
| 52 | 57.3 | 90 | 57 | 65 | news | [The Truth About Sitting and Standing - Wellness Alliance](https://www.wellnessalliance.org/d/news/2025/08/11/the-truth-about-sitting-and-standing) |
| 59 | 55.5 | 94 | 54 | 51 | news | [Study finds standing desks may be bad for your health](https://www.techspot.com/news/105176-study-finds-standing-desks-may-bad-health-increasing.html) |
| 61 | 55.0 | 99 | 52 | 36 | news | [Why standing at your desk may be little better than sitting](https://www.economist.com/science-and-technology/2026/08/14/why-standing-at-your-desk-may-be-little-better-than-sitting) |
| 64 | 54.6 | 92 | 60 | 48 | news | [Standing desk health benefits overblown and may increase ... - RNZ](https://www.rnz.co.nz/news/health/533349/standing-desk-health-benefits-overblown-and-may-increase-circulatory-disease-study-finds) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 17 | 69.0 | 88 | 83 | 70 | report | [The Physical and Psychological Effects of Standing Desks in Office ...](https://ir.library.illinoisstate.edu/cgi/viewcontent.cgi?article=1803&context=etd) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 75 | 52.3 | 100 | 29 | 56 | video | [How standing desks can help prevent the health risks of prolonged sitt](https://www.youtube.com/watch?v=wMI1lVapsEY) |
| 96 | 47.3 | 87 | 43 | 55 | video | [Do Standing Desks' Benefits Stand Up to Research?](https://www.youtube.com/watch?v=m0ecRdZtJOY) |
| 104 | 46.2 | 97 | 28 | 50 | video | [Standing vs Sitting Desks  : Health Comparison](https://www.youtube.com/watch?v=sKuYGQd_Y8Q) |

### Subdirectia: desks actually

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 66 | 54.1 | 94 | 53 | 40 | article | [Why standing desks aren't the solution to a sedentary lifestyle](https://www.msn.com/en-us/health/medical/why-standing-desks-aren-t-the-solution-to-a-sedentary-lifestyle/vi-AA1W33kk) |
| 80 | 50.4 | 88 | 58 | 40 | forum | [My thoughts after owning a standing desk for 3 months : r/StandingDesk](https://www.reddit.com/r/StandingDesk/comments/ntb5pn/my_thoughts_after_owning_a_standing_desk_for_3/) |
| 116 | 43.4 | 85 | 37 | 40 | forum | [Standing desks might genuinely be having a positive effect on ... - Re](https://www.reddit.com/r/Health/comments/1bwedr9/standing_desks_might_genuinely_be_having_a/) |
| 121 | 42.8 | 79 | 59 | 60 | article | [Standing desks may cut pain and boost productivity](https://www.futurity.org/standing-desks-health-productivity-3242202/) |

### Subdirectia: prolonged sitting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 77.5 | 86 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 10 | 74.2 | 91 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ... - MDPI](https://www.mdpi.com/2227-9032/12/23/2436) |
| 12 | 72.9 | 86 | 95 | 75 | academic | [“Thinking on your feet”: A qualitative evaluation of sit-stand desks i](https://doi.org/10.1186/1471-2458-13-365) |
| 15 | 69.6 | 84 | 93 | 70 | academic | [Effect of Using a Sit-Stand Desk on Ratings of Discomfort, Fatigue ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC6982465/) |
| 22 | 68.4 | 99 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health? - Verywell Health](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 28 | 65.7 | 94 | 71 | 58 | article | [Are Standing Desks Good for You? \| Blog - Vonhaus](https://www.vonhaus.com/vh_en/blog/are-standing-desks-good-for-you) |
| 35 | 62.6 | 75 | 96 | 78 | academic | [Adverse Effects of Sit and Stand Workstations on the Health ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9351412/) |
| 40 | 60.8 | 90 | 64 | 67 | article | [Sit-Stand Workstations – Are They Equal to the Hype?](https://uwaterloo.ca/centre-of-research-expertise-for-the-prevention-of-musculoskeletal-disorders/resources/position-papers/sit-stand-workstations-are-they-equal-hype) |

### Subdirectia: sit stand

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 108 | 45.0 | 78 | 59 | 40 | academic | [Effect of standing desk use on cognitive performance and physical ...](https://www.sciencedirect.com/science/article/abs/pii/S0003687020302544) |

### Subdirectia: standing desk benefits

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 65 | 54.2 | 96 | 30 | 66 | article | [The best standing desks for improved workplace ergonomics](https://www.mercurynews.com/2026/07/20/the-best-standing-desks-for-improved-workplace-ergonomics/) |
| 71 | 53.3 | 85 | 55 | 63 | article | [Standing Desk Ergonomics: 7 Benefits of Standing at Work](https://www.ohow.com/2021/02/08/standing-desk-ergonomics-7-benefits-of-standing-at-work/) |
| 115 | 43.4 | 100 | 24 | 35 | article | [Ergonomic standing desks you'll love using](https://www.chicagotribune.com/2025/04/22/ergonomic-standing-desks-youll-love-using/) |

### Subdirectia: standing desk health effects

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 90.8 | 97 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 2 | 85.7 | 100 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 3 | 84.4 | 94 | 100 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 4 | 79.5 | 92 | 90 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the Craniovertebr](https://doi.org/10.3390/healthcare12232436) |
| 5 | 78.7 | 95 | 90 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 7 | 76.8 | 99 | 74 | 67 | article | [7 Standing Desk Benefits - UPLIFT Desk](https://www.upliftdesk.com/blog/7-standing-desk-benefits/) |
| 8 | 76.4 | 99 | 67 | 80 | docs | [Sit-stand desks - Health Safety & Wellbeing - Monash University](https://www.monash.edu/hsw/safety/ergonomics/sit-stand-desks) |
| 14 | 71.7 | 83 | 93 | 71 | academic | [To what extent does working from a standing desk affect working memory](https://hdl.handle.net/10652/3504) |

### Subdirectia: standing desks

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 75.9 | 91 | 92 | 72 | academic | [The impact and perceptions of standing desk interventions on ...](https://link.springer.com/article/10.1186/s12889-025-22912-z) |
| 11 | 73.7 | 87 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |
| 13 | 71.9 | 85 | 100 | 70 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://doi.org/10.3390/ijerph15081668) |
| 18 | 68.8 | 80 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 82 | 50.1 | 78 | 64 | 62 | article | [Sit-stand desks boost active work time by 43 minutes a day - Futurity](https://www.futurity.org/sit-stand-desks-3353642/) |
| 99 | 46.7 | 100 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |
| 100 | 46.6 | 90 | 35 | 56 | article | [Standing Desks: Benefits, Risks, and Tips for a Healthier Workday \|](https://www.orthocarolina.com/blog/7-of-your-most-burning-questions-about-standing-desks-answered-by-a-physical-therapist) |
| 110 | 44.5 | 81 | 64 | 35 | academic | [The effect of sit-stand desks on office worker behavioral and health .](https://www.sciencedirect.com/science/article/pii/S0003687019300304) |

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

- Origine [S5]: [S86] derived_from [S5] (44% din text apare si in sursa mai veche)
- Origine [S6]: [S30] duplicate_of [S6] (text identic)
- Origine [S8]: [S181] near_duplicate_of [S8] (jaccard=0.96)
- Origine [S11]: [S11] derived_from [S198] (87% din text apare si in sursa mai veche)
- Origine [S22]: [S22] near_duplicate_of [S34] (jaccard=0.80); [S28] duplicate_of [S22] (text identic); [S284] derived_from [S34] (89% din text apare si in sursa mai veche)
- Origine [S43]: [S43] derived_from [S388] (82% din text apare si in sursa mai veche)
- Origine [S49]: [S201] derived_from [S49] (61% din text apare si in sursa mai veche)
- Origine [S78]: [S326] derived_from [S78] (88% din text apare si in sursa mai veche)
- Origine [S182]: [S430] duplicate_of [S182] (text identic)
- Origine [S213]: [S289] duplicate_of [S213] (text identic)
- Origine [S342]: [S436] derived_from [S342] (82% din text apare si in sursa mai veche)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (38): standing desk health effects / privire generala, standing desk health effects / recomandari, standing desk health effects / experiente directe, standing desk health effects / opinii profesionale, standing desk health effects / critici, standing desk health effects / comparatii, standing desk health effects / dovezi/date, standing desks / privire generala, standing desks / recomandari, standing desks / experiente directe, standing desks / opinii profesionale, standing desks / critici, health benefits / privire generala, health benefits / recomandari, health benefits / experiente directe, health benefits / opinii profesionale, health benefits / critici, health benefits / comparatii, health benefits / dovezi/date, prolonged sitting / privire generala.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:github", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 3433 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: semantic scholar (11x), bing news (2x), http_429 (2x), duckduckgo (1x)
- 95 din 216 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 31, 'text_scurt': 26, 'http_403': 19, 'fara_text': 8, 'robots_disallowed': 7, 'fara_subtitrari': 2, 'timeout': 1, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
