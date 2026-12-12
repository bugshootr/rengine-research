# Raport de cercetare #1: standing desk health effects

- Obiectiv: Do standing desks reduce health risks or improve health outcomes compared with sitting desks?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/69 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 520 |
|   din cautari | 520 |
|   din snowballing | 0 |
| surse distincte | 313 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 215 |
| extrase (complet / partial / esuat / omis) | 74 / 40 / 41 / 60 |
| analizate (evaluate pe grila) | 163 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 69 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 98, content:irelevant_continut: 47, dedup:redundant_semantic: 3, dedup:duplicat_exact: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| standing desk health effects | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 2ind/2conc | OK 11ind/11conc |
| standing desks | OK 3ind/3conc | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 10ind/10conc | OK 14ind/14conc | OK 25ind/25conc |
| stand desks | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 1ind/1conc | OK 4ind/4conc |
| reduce sitting | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 12ind/12conc | OK 6ind/6conc | OK 15ind/15conc |
| health outcomes | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 4ind/5conc | slab 1ind/1conc | OK 3ind/3conc |
| cardiometabolic outcomes compared | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc | OK 7ind/7conc |
| desks actually | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 6ind/6conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 80.5 | 88 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 2 | 76.2 | 85 | 97 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 3 | 75.2 | 81 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 4 | 73.5 | 82 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 5 | 72.7 | 79 | 100 | 75 | academic | [Workplace Standing Desks and Arterial Stiffness](https://doi.org/10.37099/mtu.dc.etdr/582) |
| 6 | 66.7 | 75 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 7 | 66.6 | 82 | 66 | 83 | article | [Standing desks and your health: facts, myths and what the research say](https://mebway.com/blog/standing-desk-facts-myths) |
| 8 | 66.6 | 74 | 97 | 79 | academic | [Learning to Stand: The Acceptability and Feasibility of Introducing St](https://doi.org/10.3390/ijerph13080823) |
| 9 | 66.5 | 87 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 10 | 66.2 | 76 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |
| 11 | 65.7 | 89 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 12 | 64.4 | 72 | 95 | 79 | academic | [Effects of Installing Height-Adjustable Standing Desks on Daily and Do](https://doi.org/10.3389/fpubh.2020.00396) |
| 13 | 62.5 | 72 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 14 | 60.8 | 73 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 15 | 59.5 | 68 | 100 | 73 | academic | [Impacts of a Standing Desk Intervention within an English Primary Scho](https://doi.org/10.3390/ijerph17197048) |
| 16 | 58.9 | 68 | 97 | 72 | academic | [Effects of using standing desks for 45 minutes on the stress and execu](https://doi.org/10.1371/journal.pone.0272035) |
| 17 | 58.8 | 68 | 97 | 71 | academic | [Effect and process evaluation of implementing standing desks in primar](https://doi.org/10.1186/s12966-018-0726-9) |
| 18 | 57.7 | 82 | 69 | 50 | article | [Standing desks are bad for your health - new study](https://theconversation.com/standing-desks-are-bad-for-your-health-new-study-241687) |
| 19 | 55.8 | 67 | 93 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 20 | 55.8 | 73 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 21 | 55.5 | 77 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |
| 22 | 55.4 | 65 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 23 | 55.2 | 62 | 99 | 79 | academic | [Effects of Classroom Active Desks on Children and Adolescents’ Physica](https://doi.org/10.3390/ijerph18062828) |
| 24 | 55.2 | 93 | 59 | 19 | academic | [Ergonomics and the standing desk](https://doi.org/10.3233/wor-2736) |
| 25 | 55.2 | 89 | 53 | 40 | article | [Why standing desks aren't the solution to a sedentary lifestyle](https://www.msn.com/en-us/health/medical/why-standing-desks-aren-t-the-solution-to-a-sedentary-lifestyle/vi-AA1W33kk) |
| 26 | 55.1 | 68 | 89 | 66 | academic | [Can reducing sitting time in the university setting improve the cardio](https://doi.org/10.2147/dmso.s179590) |
| 27 | 54.7 | 68 | 85 | 70 | academic | [Novel standing desk intervention in Japanese elementary education: mix](https://pdfs.semanticscholar.org/f817/56817516897dae8c6ee3a22349db3f969d2f.pdf) |
| 28 | 54.6 | 65 | 93 | 74 | academic | [Effect of a 16-week multi-level classroom standing desk intervention o](https://doi.org/10.1038/s41598-022-18248-y) |
| 29 | 54.6 | 74 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 30 | 54.5 | 65 | 93 | 71 | academic | [To what extent does working from a standing desk affect working memory](https://hdl.handle.net/10652/3504) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 38 | 50.5 | 99 | 27 | 31 | forum | [Health effects of sit-stand desks, interventions aimed to ... - Reddit](https://www.reddit.com/r/science/comments/4aqktv/health_effects_of_sitstand_desks_interventions/) |
| 43 | 48.1 | 95 | 24 | 35 | article | [Ergonomic standing desks you'll love using](https://www.chicagotribune.com/2025/04/22/ergonomic-standing-desks-youll-love-using/) |
| 31 | 54.4 | 95 | 37 | 40 | forum | [Standing desks might genuinely be having a positive effect on ... - Re](https://www.reddit.com/r/Health/comments/1bwedr9/standing_desks_might_genuinely_be_having_a/) |
| 42 | 48.1 | 94 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |
| 24 | 55.2 | 93 | 59 | 19 | academic | [Ergonomics and the standing desk](https://doi.org/10.3233/wor-2736) |
| 32 | 52.8 | 90 | 59 | 19 | academic | [Standing Desk Effects and Process Evaluation Questionnaire](https://doi.org/10.1037/t74311-000) |
| 11 | 65.7 | 89 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 35 | 51.5 | 89 | 59 | 19 | academic | [Potential health effects of standing waves generated by low frequency ](https://doi.org/10.4103/1463-1741.113518) |
| 25 | 55.2 | 89 | 53 | 40 | article | [Why standing desks aren't the solution to a sedentary lifestyle](https://www.msn.com/en-us/health/medical/why-standing-desks-aren-t-the-solution-to-a-sedentary-lifestyle/vi-AA1W33kk) |
| 1 | 80.5 | 88 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 72.7 | 79 | 100 | 75 | academic | [Workplace Standing Desks and Arterial Stiffness](https://doi.org/10.37099/mtu.dc.etdr/582) |
| 6 | 66.7 | 75 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 15 | 59.5 | 68 | 100 | 73 | academic | [Impacts of a Standing Desk Intervention within an English Primary Scho](https://doi.org/10.3390/ijerph17197048) |
| 23 | 55.2 | 62 | 99 | 79 | academic | [Effects of Classroom Active Desks on Children and Adolescents’ Physica](https://doi.org/10.3390/ijerph18062828) |
| 22 | 55.4 | 65 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 1 | 80.5 | 88 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 3 | 75.2 | 81 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 4 | 73.5 | 82 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 8 | 66.6 | 74 | 97 | 79 | academic | [Learning to Stand: The Acceptability and Feasibility of Introducing St](https://doi.org/10.3390/ijerph13080823) |
| 16 | 58.9 | 68 | 97 | 72 | academic | [Effects of using standing desks for 45 minutes on the stress and execu](https://doi.org/10.1371/journal.pone.0272035) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 66.6 | 82 | 66 | 83 | article | [Standing desks and your health: facts, myths and what the research say](https://mebway.com/blog/standing-desk-facts-myths) |
| 14 | 60.8 | 73 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 3 | 75.2 | 81 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 8 | 66.6 | 74 | 97 | 79 | academic | [Learning to Stand: The Acceptability and Feasibility of Introducing St](https://doi.org/10.3390/ijerph13080823) |
| 12 | 64.4 | 72 | 95 | 79 | academic | [Effects of Installing Height-Adjustable Standing Desks on Daily and Do](https://doi.org/10.3389/fpubh.2020.00396) |
| 23 | 55.2 | 62 | 99 | 79 | academic | [Effects of Classroom Active Desks on Children and Adolescents’ Physica](https://doi.org/10.3390/ijerph18062828) |
| 34 | 51.6 | 67 | 68 | 79 | article | [Standing Desk Benefits: What Clinical Studies Prove (2026)](https://thedeskriser.com/blog/standing-desk-benefits-2026) |
| 64 | 41.9 | 62 | 50 | 77 | article | [Standing Desk Health Benefits Explained \| StandDeskGuide](https://standdeskguide.com/articles/standing-desk-health-benefits-explained/) |
| 37 | 51.3 | 60 | 97 | 77 | academic | [Teacher Perspectives on Standing Desks in the Classroom: A Community-E](https://doi.org/10.7759/cureus.106145) |
| 5 | 72.7 | 79 | 100 | 75 | academic | [Workplace Standing Desks and Arterial Stiffness](https://doi.org/10.37099/mtu.dc.etdr/582) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 80.5 | 88 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 2 | 76.2 | 85 | 97 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 3 | 75.2 | 81 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 4 | 73.5 | 82 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 5 | 72.7 | 79 | 100 | 75 | academic | [Workplace Standing Desks and Arterial Stiffness](https://doi.org/10.37099/mtu.dc.etdr/582) |
| 6 | 66.7 | 75 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 8 | 66.6 | 74 | 97 | 79 | academic | [Learning to Stand: The Acceptability and Feasibility of Introducing St](https://doi.org/10.3390/ijerph13080823) |
| 10 | 66.2 | 76 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 66.6 | 82 | 66 | 83 | article | [Standing desks and your health: facts, myths and what the research say](https://mebway.com/blog/standing-desk-facts-myths) |
| 9 | 66.5 | 87 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 11 | 65.7 | 89 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 14 | 60.8 | 73 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 18 | 57.7 | 82 | 69 | 50 | article | [Standing desks are bad for your health - new study](https://theconversation.com/standing-desks-are-bad-for-your-health-new-study-241687) |
| 20 | 55.8 | 73 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 25 | 55.2 | 89 | 53 | 40 | article | [Why standing desks aren't the solution to a sedentary lifestyle](https://www.msn.com/en-us/health/medical/why-standing-desks-aren-t-the-solution-to-a-sedentary-lifestyle/vi-AA1W33kk) |
| 33 | 52.3 | 81 | 55 | 51 | article | [Are standing desks helping or hurting our health?](https://www.observer-reporter.com/living/health_wellness/2025/mar/06/are-standing-desks-helping-or-hurting-our-health/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 21 | 55.5 | 77 | 75 | 53 | docs | [The truth behind standing desks - Harvard Health](https://www.health.harvard.edu/blog/the-truth-behind-standing-desks-2016092310264) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 31 | 54.4 | 95 | 37 | 40 | forum | [Standing desks might genuinely be having a positive effect on ... - Re](https://www.reddit.com/r/Health/comments/1bwedr9/standing_desks_might_genuinely_be_having_a/) |
| 38 | 50.5 | 99 | 27 | 31 | forum | [Health effects of sit-stand desks, interventions aimed to ... - Reddit](https://www.reddit.com/r/science/comments/4aqktv/health_effects_of_sitstand_desks_interventions/) |
| 40 | 49.3 | 80 | 58 | 40 | forum | [My thoughts after owning a standing desk for 3 months : r/StandingDesk](https://www.reddit.com/r/StandingDesk/comments/ntb5pn/my_thoughts_after_owning_a_standing_desk_for_3/) |
| 42 | 48.1 | 94 | 27 | 35 | forum | [Standing Desks - Reddit](https://www.reddit.com/r/StandingDesk/wiki/index/) |
| 55 | 43.6 | 85 | 34 | 34 | forum | [A year of PC gaming with a standing desk : r/pcgaming - Reddit](https://www.reddit.com/r/pcgaming/comments/3tx1fm/a_year_of_pc_gaming_with_a_standing_desk/) |
| 56 | 43.1 | 87 | 27 | 35 | forum | [What are your thoughts on standing desks? : r/productivity - Reddit](https://www.reddit.com/r/productivity/comments/zaouqd/what_are_your_thoughts_on_standing_desks/) |
| 61 | 42.5 | 87 | 27 | 34 | forum | [It's my 1 year Standing Desk anniversary! Thinking about it ... - Redd](https://www.reddit.com/r/Fitness/comments/4dmirq/its_my_1_year_standing_desk_anniversary_thinking/) |
| 63 | 42.1 | 75 | 47 | 40 | forum | [Study finds standing desks increase bodily pain and slow down people’s](https://www.reddit.com/r/science/comments/80pwee/study_finds_standing_desks_increase_bodily_pain/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 29 | 54.6 | 74 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 47 | 46.6 | 71 | 64 | 48 | news | [Study finds standing desks may not be the healthy alternative people t](https://medicalxpress.com/news/2024-11-desks-healthy-alternative-people.html) |
| 60 | 42.6 | 67 | 75 | 39 | news | [Health effects of sit-stand desks, interventions aimed to reduce sitti](https://medicalxpress.com/news/2016-03-health-effects-sit-stand-desks-interventions.html) |

### Subdirectia: cardiometabolic outcomes compared

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 62 | 42.2 | 70 | 59 | 40 | academic | [Sit‐To‐Stand Breaks to Optimize Cardiometabolic Health Effects Followi](https://oadoi.org/10.1111/sms.70336) |

### Subdirectia: desks actually

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 28 | 54.6 | 65 | 93 | 74 | academic | [Effect of a 16-week multi-level classroom standing desk intervention o](https://doi.org/10.1038/s41598-022-18248-y) |

### Subdirectia: reduce sitting

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 13 | 62.5 | 72 | 93 | 74 | academic | [Effects of Postural Changes Using a Standing Desk on the ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641771/) |
| 22 | 55.4 | 65 | 99 | 71 | academic | [Standing vs. Sitting-Office Ergonomics…A Study of the Health Benefits](https://oadoi.org/10.23880/eoij-16000335) |
| 30 | 54.5 | 65 | 93 | 71 | academic | [To what extent does working from a standing desk affect working memory](https://hdl.handle.net/10652/3504) |
| 39 | 49.5 | 74 | 58 | 58 | article | [7 shocking risks of using a standing desk all day at work, new study r](https://rollingout.com/2024/12/28/standing-desk-health-risks-study-2024/) |
| 55 | 43.6 | 85 | 34 | 34 | forum | [A year of PC gaming with a standing desk : r/pcgaming - Reddit](https://www.reddit.com/r/pcgaming/comments/3tx1fm/a_year_of_pc_gaming_with_a_standing_desk/) |
| 59 | 42.7 | 62 | 83 | 40 | academic | [Chronic Standing Desk Use and Arterial Stiffness](https://doi.org/10.1123/jpah.2018-0668) |
| 60 | 42.6 | 67 | 75 | 39 | news | [Health effects of sit-stand desks, interventions aimed to reduce sitti](https://medicalxpress.com/news/2016-03-health-effects-sit-stand-desks-interventions.html) |
| 69 | 40.1 | 62 | 50 | 70 | article | [Standing Desk Benefits: Health, Focus & Energy Explained](https://navoergonomics.com/blog/what-are-the-benefits-of-a-standing-desk-health-focus-and-energy-boosts-explained/) |

### Subdirectia: stand desks

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 14 | 60.8 | 73 | 79 | 81 | article | [Standing Desk Health Benefits: An Evidence-Based Guide](https://2727coworking.com/articles/standing-desk-health-benefits) |
| 19 | 55.8 | 67 | 93 | 70 | academic | [Effects of a Workplace Sit-Stand Desk Intervention on Health and ...](https://www.mdpi.com/1660-4601/18/21/11604) |
| 38 | 50.5 | 99 | 27 | 31 | forum | [Health effects of sit-stand desks, interventions aimed to ... - Reddit](https://www.reddit.com/r/science/comments/4aqktv/health_effects_of_sitstand_desks_interventions/) |
| 67 | 40.5 | 63 | 67 | 47 | academic | [HEALTH EFFECTS OF SIT-STAND DESKS AND INTERVENTIONS AIMED TO REDUCE SI](https://oadoi.org/10.17712/1658-3183.2241) |

### Subdirectia: standing desk health effects

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 66.7 | 75 | 100 | 72 | academic | [The impact and perceptions of standing desk interventions on movement ](https://oadoi.org/10.1186/s12889-025-22912-z) |
| 9 | 66.5 | 87 | 72 | 58 | article | [6 Benefits of a Standing Desk - Healthline](https://www.healthline.com/nutrition/7-benefits-of-a-standing-desk) |
| 11 | 65.7 | 89 | 59 | 65 | article | [Are Standing Desks Actually Better for Your Health?](https://www.verywellhealth.com/are-standing-desks-better-for-your-health-11963161) |
| 15 | 59.5 | 68 | 100 | 73 | academic | [Impacts of a Standing Desk Intervention within an English Primary Scho](https://doi.org/10.3390/ijerph17197048) |
| 18 | 57.7 | 82 | 69 | 50 | article | [Standing desks are bad for your health - new study](https://theconversation.com/standing-desks-are-bad-for-your-health-new-study-241687) |
| 20 | 55.8 | 73 | 71 | 69 | article | [Standing Desk Benefits and Risks: What the Research Says](https://www.obrienphysicaltherapy.net/blog/standing-desk-benefits-and-risks-what-the-research-says) |
| 29 | 54.6 | 74 | 77 | 55 | news | [Are standing desks good for you? The answer is getting clearer.](https://arstechnica.com/health/2024/11/a-standing-desk-wont-improve-your-heart-health-but-it-wont-hurt-it-either/) |
| 34 | 51.6 | 67 | 68 | 79 | article | [Standing Desk Benefits: What Clinical Studies Prove (2026)](https://thedeskriser.com/blog/standing-desk-benefits-2026) |

### Subdirectia: standing desks

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 80.5 | 88 | 97 | 73 | academic | [Standing Desks in a Grade 4 Classroom over the Full School Year](https://doi.org/10.3390/ijerph16193590) |
| 2 | 76.2 | 85 | 97 | 74 | academic | [Does a Classroom Standing Desk Intervention Modify Standing and Sittin](https://pdfs.semanticscholar.org/3f35/d6c0b0f609d2dbc92addc534da683b3b61da.pdf) |
| 3 | 75.2 | 81 | 97 | 79 | academic | [College Classroom Instructors Can Effectively Promote Standing among S](https://doi.org/10.3390/ijerph18094464) |
| 4 | 73.5 | 82 | 97 | 72 | academic | [Taking a Stand: The Effects of Standing Desks on Task Performance and ](https://doi.org/10.3390/ijerph14080939) |
| 5 | 72.7 | 79 | 100 | 75 | academic | [Workplace Standing Desks and Arterial Stiffness](https://doi.org/10.37099/mtu.dc.etdr/582) |
| 7 | 66.6 | 82 | 66 | 83 | article | [Standing desks and your health: facts, myths and what the research say](https://mebway.com/blog/standing-desk-facts-myths) |
| 8 | 66.6 | 74 | 97 | 79 | academic | [Learning to Stand: The Acceptability and Feasibility of Introducing St](https://doi.org/10.3390/ijerph13080823) |
| 10 | 66.2 | 76 | 95 | 71 | academic | [The standing study : participant experience and acceptability of using](https://hdl.handle.net/10652/3269) |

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

- Origine [S9]: [S9] derived_from [S69] (74% din text apare si in sursa mai veche); [S22] duplicate_of [S9] (text identic)
- Origine [S13]: [S13] derived_from [S128] (87% din text apare si in sursa mai veche)
- Origine [S30]: [S222] derived_from [S30] (89% din text apare si in sursa mai veche)
- Origine [S35]: [S43] semantic_duplicate_of [S35] (100% din pasaje au echivalent); [S138] semantic_duplicate_of [S35] (100% din pasaje au echivalent); [S164] semantic_duplicate_of [S35] (100% din pasaje au echivalent)
- Origine [S41]: [S197] duplicate_of [S41] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (34): standing desk health effects / privire generala, standing desk health effects / recomandari, standing desk health effects / opinii profesionale, standing desk health effects / critici, standing desk health effects / comparatii, standing desks / recomandari, standing desks / experiente directe, standing desks / opinii profesionale, stand desks / privire generala, stand desks / recomandari, stand desks / experiente directe, stand desks / opinii profesionale, stand desks / critici, stand desks / comparatii, reduce sitting / privire generala, reduce sitting / recomandari, reduce sitting / experiente directe, reduce sitting / opinii profesionale, health outcomes / privire generala, health outcomes / recomandari.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 3486 seconds before retrying this channel.\"}"}.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:github", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 2853 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (11x), duckduckgo (8x), bing news (3x), wikinews (2x), http_429 (2x)
- 141 din 215 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 60, 'text_scurt': 40, 'http_403': 23, 'fara_text': 12, 'robots_disallowed': 2, 'http_402': 1, 'timeout': 1, 'blocked_network': 1, 'http_404': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Relevanta conceptuala a folosit fallback-ul lexical (fara model de embeddings): mai aproape de potrivirea pe cuvinte.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
