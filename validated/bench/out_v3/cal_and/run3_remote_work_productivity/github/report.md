# Raport de cercetare #3: remote work productivity

- Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/134 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 867 |
|   din cautari | 867 |
|   din snowballing | 0 |
| surse distincte | 572 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 382 |
| extrase (complet / partial / esuat / omis) | 157 / 15 / 63 / 15 |
| analizate (evaluate pe grila) | 231 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 134 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 190, content:irelevant_continut: 16, dedup:duplicat_exact: 2, dedup:redundant_semantic: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| remote work productivity | OK 5ind/5conc | slab 1ind/1conc | slab 1ind/1conc | OK 9ind/9conc | OK 19ind/19conc | OK 20ind/20conc | OK 33ind/33conc |
| remote work statistics | OK 5ind/5conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 4ind/4conc | OK 3ind/3conc | OK 8ind/8conc |
| fully remote | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 2ind/2conc |
| employee | OK 7ind/7conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 7ind/7conc | OK 6ind/6conc | OK 15ind/15conc |
| remote employees | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | OK 3ind/3conc | OK 8ind/8conc |
| remote working | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | OK 7ind/7conc |
| remote workers | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 6ind/6conc | OK 15ind/15conc | OK 10ind/10conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.2 | 99 | 78 | 81 | article | [Remote Work Statistics 2026: Key Remote Work Trends and Data](https://www.timechamp.io/blogs/remote-work-statistics) |
| 2 | 79.3 | 88 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 3 | 79.1 | 88 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 4 | 76.2 | 83 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 5 | 76.0 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 6 | 75.3 | 93 | 61 | 81 | article | [The Latest Remote Work Statistics and Trends [2026]](https://archieapp.co/blog/remote-work-statistics/) |
| 7 | 73.8 | 84 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 8 | 73.6 | 88 | 71 | 82 | docs | [50 Eye-Opening Remote Work Statistics for 2024 - USCI](https://www.uscareerinstitute.edu/blog/50-eye-opening-remote-work-statistics-for-2024) |
| 9 | 73.2 | 92 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 10 | 72.9 | 91 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 11 | 72.3 | 92 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 12 | 71.2 | 92 | 56 | 77 | article | [Productivity in Remote Work: What You Need to Know \| Roon](https://www.takeroon.com/blog/productivity-in-remote-work-guide) |
| 13 | 71.2 | 93 | 60 | 71 | article | [Remote Work Productivity Statistics: 25+ Findings (2026)](https://www.currentware.com/blog/remote-work-productivity-statistics/) |
| 14 | 71.1 | 88 | 87 | 54 | docs | [Productivity and Remote Work - U.S. Bureau of Labor Statistics](https://www.bls.gov/productivity/articles-and-research/remote-work/productivity-and-remote-work.htm) |
| 15 | 71.1 | 80 | 96 | 70 | academic | [The Impact of Remote and Hybrid Work on Employee Productivity: A Syste](https://doi.org/10.67177/ncx9nk80) |
| 16 | 70.7 | 80 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 17 | 70.0 | 88 | 81 | 56 | academic | [Balancing Flexibility And Performance: A Study Of Remote Work, Employe](https://doi.org/10.58760/mairaj.v4i2.90) |
| 18 | 68.3 | 79 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 19 | 68.2 | 100 | 63 | 36 | academic | [The Impact of Remote Work on Employee Engagement and Productivity](https://doi.org/10.55248/gengpi.6.0325.1122) |
| 20 | 67.8 | 85 | 65 | 79 | article | [Remote Work Statistics in 2025: Including Productivity ... - Horizons](https://remotepeople.com/blog/remote-work-statistics/) |
| 21 | 67.3 | 76 | 97 | 70 | academic | [Productivity in Remote Work: A Holistic View at Remote Work by Investi](https://doi.org/10.20491/isarder.2026.2175) |
| 22 | 66.6 | 82 | 90 | 56 | academic | [The Impact of Microbreak on Employee Productivity and Mental Wellbeing](https://doi.org/10.63056/acad.004.03.1415) |
| 23 | 66.5 | 74 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 24 | 66.3 | 88 | 60 | 69 | article | [Remote Work Productivity Statistics Every Leader Should Know](https://www.activtrak.com/blog/remote-work-productivity-statistics/) |
| 25 | 66.2 | 78 | 97 | 60 | academic | [Remote Work Implications on Productivity of Workers in the Saudi Finan](https://doi.org/10.26668/businessreview/2023.v8i4.1064) |
| 26 | 66.1 | 90 | 43 | 80 | article | [Remote Work Statistics By Region, Productivity, Challenges, Impact And](https://electroiq.com/stats/remote-work-statistics/) |
| 27 | 65.8 | 85 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 28 | 65.4 | 84 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 29 | 65.2 | 78 | 88 | 68 | report | [PDF Working Paper 20-138 The Rise of Remote Work: Evidence on Producti](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 30 | 64.4 | 75 | 93 | 71 | academic | [The Long-Term Impact of Permanent Remote Work on Productivity, Creativ](https://oadoi.org/10.21275/sr26626203250) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 76.0 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 19 | 68.2 | 100 | 63 | 36 | academic | [The Impact of Remote Work on Employee Engagement and Productivity](https://doi.org/10.55248/gengpi.6.0325.1122) |
| 43 | 60.9 | 100 | 59 | 19 | academic | [Predicting The Employee Productivity In Remote Work Environments](https://doi.org/10.2139/ssrn.5678087) |
| 64 | 55.8 | 100 | 30 | 39 | article | [25 Remote Work Statistics 2026: Productivity & the Impact of COVID](https://www.cloudwards.net/remote-work-statistics/) |
| 74 | 52.3 | 100 | 27 | 33 | forum | [Does Remote Work Impact Productivity? Here's What Leaders Think](https://www.weforum.org/stories/forum-institutional/does-remote-work-hits-productivity/) |
| 1 | 88.2 | 99 | 78 | 81 | article | [Remote Work Statistics 2026: Key Remote Work Trends and Data](https://www.timechamp.io/blogs/remote-work-statistics) |
| 52 | 58.5 | 98 | 46 | 33 | article | [Remote Work Productivity Statistics: Key Data & Trends](https://remoteteamer.com/remote-work/remote-work-productivity-statistics/) |
| 35 | 62.6 | 96 | 56 | 40 | article | [The Productivity Problem With Remote Work - Forbes](https://www.forbes.com/sites/tracybrower/2023/08/06/the-productivity-problem-with-remote-work/) |
| 49 | 59.5 | 94 | 59 | 31 | academic | [The Impact of Remote Work on Employee Engagement and Productivity: A S](https://doi.org/10.6084/m9.figshare.32801997) |
| 70 | 54.0 | 94 | 27 | 53 | article | [What is remote work productivity? - Focuskeeper Glossary](https://focuskeeper.co/glossary/what-is-remote-work-productivity) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 79.3 | 88 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 23 | 66.5 | 74 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 41 | 61.6 | 71 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 45 | 60.5 | 68 | 100 | 77 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 63 | 56.1 | 66 | 100 | 63 | academic | [The Importance of Trust in Cultivating Employee Loyalty and Productivi](https://doi.org/10.26668/businessreview/2023.v8i6.2159) |
| 112 | 45.3 | 56 | 100 | 62 | academic | [REMOTE AND ON-SITE KNOWLEDGE WORKER PRODUCTIVITY AND ENGAGEMENT: A COM](http://rave.ohiolink.edu/etdc/view?acc_num=case1459176938) |
| 55 | 57.3 | 66 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 4 | 76.2 | 83 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 21 | 67.3 | 76 | 97 | 70 | academic | [Productivity in Remote Work: A Holistic View at Remote Work by Investi](https://doi.org/10.20491/isarder.2026.2175) |
| 25 | 66.2 | 78 | 97 | 60 | academic | [Remote Work Implications on Productivity of Workers in the Saudi Finan](https://doi.org/10.26668/businessreview/2023.v8i4.1064) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 28 | 65.4 | 84 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 9 | 73.2 | 92 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 7 | 73.8 | 84 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 77 | 51.6 | 68 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 48 | 59.7 | 71 | 80 | 82 | article | [80+ Remote Work Statistics for 2026: The Complete Data Guide](https://remotive.com/blog/remote-work-statistics-hiring-trends/) |
| 8 | 73.6 | 88 | 71 | 82 | docs | [50 Eye-Opening Remote Work Statistics for 2024 - USCI](https://www.uscareerinstitute.edu/blog/50-eye-opening-remote-work-statistics-for-2024) |
| 51 | 58.9 | 80 | 51 | 82 | article | [Remote Work Best Practices: Complete Guide 2026 \| Freelanly](https://freelanly.com/blog/remote-work-best-practices) |
| 6 | 75.3 | 93 | 61 | 81 | article | [The Latest Remote Work Statistics and Trends [2026]](https://archieapp.co/blog/remote-work-statistics/) |
| 27 | 65.8 | 85 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 1 | 88.2 | 99 | 78 | 81 | article | [Remote Work Statistics 2026: Key Remote Work Trends and Data](https://www.timechamp.io/blogs/remote-work-statistics) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 79.3 | 88 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 3 | 79.1 | 88 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 4 | 76.2 | 83 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 15 | 71.1 | 80 | 96 | 70 | academic | [The Impact of Remote and Hybrid Work on Employee Productivity: A Syste](https://doi.org/10.67177/ncx9nk80) |
| 16 | 70.7 | 80 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 17 | 70.0 | 88 | 81 | 56 | academic | [Balancing Flexibility And Performance: A Study Of Remote Work, Employe](https://doi.org/10.58760/mairaj.v4i2.90) |
| 18 | 68.3 | 79 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 19 | 68.2 | 100 | 63 | 36 | academic | [The Impact of Remote Work on Employee Engagement and Productivity](https://doi.org/10.55248/gengpi.6.0325.1122) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.2 | 99 | 78 | 81 | article | [Remote Work Statistics 2026: Key Remote Work Trends and Data](https://www.timechamp.io/blogs/remote-work-statistics) |
| 5 | 76.0 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 6 | 75.3 | 93 | 61 | 81 | article | [The Latest Remote Work Statistics and Trends [2026]](https://archieapp.co/blog/remote-work-statistics/) |
| 7 | 73.8 | 84 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 9 | 73.2 | 92 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 10 | 72.9 | 91 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 11 | 72.3 | 92 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 12 | 71.2 | 92 | 56 | 77 | article | [Productivity in Remote Work: What You Need to Know \| Roon](https://www.takeroon.com/blog/productivity-in-remote-work-guide) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 92 | 49.2 | 75 | 46 | 64 | code | [Avahag/Remote-Work-Productivity-EDA](https://github.com/Avahag/Remote-Work-Productivity-EDA) |
| 93 | 48.8 | 76 | 39 | 65 | code | [VPYokesh/Remote-Work-Productivity-Tools-Hackthon-Project](https://github.com/VPYokesh/Remote-Work-Productivity-Tools-Hackthon-Project) |
| 121 | 43.1 | 67 | 43 | 70 | code | [David9893-Data/Impact-of-Remote-Work-on-Mental-Health-and-Productivity](https://github.com/David9893-Data/Impact-of-Remote-Work-on-Mental-Health-and-Productivity) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 73.6 | 88 | 71 | 82 | docs | [50 Eye-Opening Remote Work Statistics for 2024 - USCI](https://www.uscareerinstitute.edu/blog/50-eye-opening-remote-work-statistics-for-2024) |
| 14 | 71.1 | 88 | 87 | 54 | docs | [Productivity and Remote Work - U.S. Bureau of Labor Statistics](https://www.bls.gov/productivity/articles-and-research/remote-work/productivity-and-remote-work.htm) |
| 44 | 60.8 | 93 | 78 | 42 | docs | [Productivity and Remote Work - U.S. Bureau of Labor Statistics](https://www.bls.gov/productivity/notices/2024/productivity-and-remote-work.htm) |
| 62 | 56.4 | 71 | 80 | 71 | docs | [The Fed - Decoding the Productivity Puzzle: A New Perspective on the .](https://www.federalreserve.gov/econres/notes/feds-notes/decoding-the-productivity-puzzle-a-new-perspective-on-the-relationship-between-remote-work-and-prod-20250825.html) |
| 127 | 42.2 | 63 | 82 | 62 | docs | [The rise in remote work since the pandemic and its impact on ...](https://www.bls.gov/opub/btn/volume-13/remote-work-productivity.htm) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 74 | 52.3 | 100 | 27 | 33 | forum | [Does Remote Work Impact Productivity? Here's What Leaders Think](https://www.weforum.org/stories/forum-institutional/does-remote-work-hits-productivity/) |
| 81 | 51.1 | 74 | 49 | 73 | forum | [Remote Work: What It Is, Why It Works, and How to Do It Well](https://clickup.com/learn/topic/productivity/workspace/remote-work/) |
| 116 | 43.9 | 86 | 34 | 33 | forum | [Study of Microsoft employees shows how remote work puts productivity .](https://www.reddit.com/r/economy/comments/pmsy33/study_of_microsoft_employees_shows_how_remote/) |
| 118 | 43.6 | 83 | 34 | 37 | forum | [Remote Work Productivity Scale? : r/IOPsychology - Reddit](https://www.reddit.com/r/IOPsychology/comments/j1hrjl/remote_work_productivity_scale/) |
| 132 | 40.7 | 83 | 27 | 36 | forum | [Remote work vs. in-office: Which is more productive? - Reddit](https://www.reddit.com/r/Recruitment/comments/192c2z0/remote_work_vs_inoffice_which_is_more_productive/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 107 | 45.9 | 71 | 49 | 63 | news | [Remote Work Productivity Hacks: Quick Wins for Busy Professionals](https://www.onrec.com/news/news-archive/remote-work-productivity-hacks-quick-wins-for-busy-professionals) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 29 | 65.2 | 78 | 88 | 68 | report | [PDF Working Paper 20-138 The Rise of Remote Work: Evidence on Producti](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 76 | 51.6 | 79 | 66 | 58 | report | [PDF Remote work and productivity growth 2019-2023](https://www.bls.gov/productivity/articles-and-research/remote-work/remote-work-and-productivity-growth-2019-2023-presentation-preliminary-research.pdf) |

### Subdirectia: employee

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 79.3 | 88 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 3 | 79.1 | 88 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 15 | 71.1 | 80 | 96 | 70 | academic | [The Impact of Remote and Hybrid Work on Employee Productivity: A Syste](https://doi.org/10.67177/ncx9nk80) |
| 17 | 70.0 | 88 | 81 | 56 | academic | [Balancing Flexibility And Performance: A Study Of Remote Work, Employe](https://doi.org/10.58760/mairaj.v4i2.90) |
| 22 | 66.6 | 82 | 90 | 56 | academic | [The Impact of Microbreak on Employee Productivity and Mental Wellbeing](https://doi.org/10.63056/acad.004.03.1415) |
| 30 | 64.4 | 75 | 93 | 71 | academic | [The Long-Term Impact of Permanent Remote Work on Productivity, Creativ](https://oadoi.org/10.21275/sr26626203250) |
| 33 | 63.2 | 74 | 93 | 70 | academic | [Remote Work and Its Impact on Employee Productivity and Organizational](https://doi.org/10.62019/p997xk71) |
| 34 | 62.8 | 81 | 84 | 51 | academic | [Review on Impact of Remote Work on Organizational Productivity](https://ijsci.com/index.php/home/article/view/428) |

### Subdirectia: fully remote

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 77 | 51.6 | 68 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 78 | 51.4 | 72 | 54 | 75 | article | [Remote work statistics and trends for 2026 - Robert Half](https://www.roberthalf.com/us/en/insights/research/remote-work-statistics-and-trends) |

### Subdirectia: remote employees

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 10 | 72.9 | 91 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 21 | 67.3 | 76 | 97 | 70 | academic | [Productivity in Remote Work: A Holistic View at Remote Work by Investi](https://doi.org/10.20491/isarder.2026.2175) |
| 24 | 66.3 | 88 | 60 | 69 | article | [Remote Work Productivity Statistics Every Leader Should Know](https://www.activtrak.com/blog/remote-work-productivity-statistics/) |
| 27 | 65.8 | 85 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 29 | 65.2 | 78 | 88 | 68 | report | [PDF Working Paper 20-138 The Rise of Remote Work: Evidence on Producti](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 41 | 61.6 | 71 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 58 | 56.9 | 88 | 47 | 53 | article | [Why Do Critics Challenge the Productivity of Remote Work?](https://circuitloops.com/why-do-critics-challenge-the-productivity-of-remote-work/) |
| 63 | 56.1 | 66 | 100 | 63 | academic | [The Importance of Trust in Cultivating Employee Loyalty and Productivi](https://doi.org/10.26668/businessreview/2023.v8i6.2159) |

### Subdirectia: remote work productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 61.7 | 71 | 93 | 74 | academic | [Evaluating The Impact Of Remote Work On Employee Performance And Organ](https://doi.org/10.5281/zenodo.18205608) |
| 45 | 60.5 | 68 | 100 | 77 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 82 | 51.0 | 88 | 59 | 19 | academic | [Remote and Hybrid Work and Productivity](https://doi.org/10.2139/ssrn.5790202) |
| 83 | 51.0 | 88 | 59 | 19 | academic | [Remote and Hybrid Work and Productivity](https://doi.org/10.2139/ssrn.5765602) |
| 91 | 49.2 | 63 | 93 | 57 | academic | [Embracing Flexibility: Exploring the Impact and Future of Remote Work,](https://doi.org/10.58905/athena.v2i4.355) |
| 131 | 41.1 | 65 | 41 | 74 | article | [Choosing the Right Laptop for Remote Work: Top Features for Productivi](https://www.techtimes.com/articles/312510/20251105/choosing-right-laptop-remote-work-top-features-productivity-comfort.htm) |

### Subdirectia: remote work statistics

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 88.2 | 99 | 78 | 81 | article | [Remote Work Statistics 2026: Key Remote Work Trends and Data](https://www.timechamp.io/blogs/remote-work-statistics) |
| 6 | 75.3 | 93 | 61 | 81 | article | [The Latest Remote Work Statistics and Trends [2026]](https://archieapp.co/blog/remote-work-statistics/) |
| 9 | 73.2 | 92 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 14 | 71.1 | 88 | 87 | 54 | docs | [Productivity and Remote Work - U.S. Bureau of Labor Statistics](https://www.bls.gov/productivity/articles-and-research/remote-work/productivity-and-remote-work.htm) |
| 20 | 67.8 | 85 | 65 | 79 | article | [Remote Work Statistics in 2025: Including Productivity ... - Horizons](https://remotepeople.com/blog/remote-work-statistics/) |
| 23 | 66.5 | 74 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 26 | 66.1 | 90 | 43 | 80 | article | [Remote Work Statistics By Region, Productivity, Challenges, Impact And](https://electroiq.com/stats/remote-work-statistics/) |
| 35 | 62.6 | 96 | 56 | 40 | article | [The Productivity Problem With Remote Work - Forbes](https://www.forbes.com/sites/tracybrower/2023/08/06/the-productivity-problem-with-remote-work/) |

### Subdirectia: remote workers

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 76.0 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 7 | 73.8 | 84 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 8 | 73.6 | 88 | 71 | 82 | docs | [50 Eye-Opening Remote Work Statistics for 2024 - USCI](https://www.uscareerinstitute.edu/blog/50-eye-opening-remote-work-statistics-for-2024) |
| 11 | 72.3 | 92 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 12 | 71.2 | 92 | 56 | 77 | article | [Productivity in Remote Work: What You Need to Know \| Roon](https://www.takeroon.com/blog/productivity-in-remote-work-guide) |
| 13 | 71.2 | 93 | 60 | 71 | article | [Remote Work Productivity Statistics: 25+ Findings (2026)](https://www.currentware.com/blog/remote-work-productivity-statistics/) |
| 25 | 66.2 | 78 | 97 | 60 | academic | [Remote Work Implications on Productivity of Workers in the Saudi Finan](https://doi.org/10.26668/businessreview/2023.v8i4.1064) |
| 28 | 65.4 | 84 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |

### Subdirectia: remote working

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 76.2 | 83 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 16 | 70.7 | 80 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 18 | 68.3 | 79 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 19 | 68.2 | 100 | 63 | 36 | academic | [The Impact of Remote Work on Employee Engagement and Productivity](https://doi.org/10.55248/gengpi.6.0325.1122) |
| 42 | 61.5 | 70 | 97 | 75 | academic | [Remote Work, Work Stress, and Work–Life during Pandemic Times: A Latin](https://doi.org/10.3390/ijerph18137069) |
| 46 | 60.3 | 74 | 82 | 70 | academic | [Exploring the Impact of Remote Work on Productivity: A Systematic Revi](https://doi.org/10.32725/acta.2024.008) |
| 50 | 59.1 | 70 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 55 | 57.3 | 66 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |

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

- Origine [S687]: [S820] semantic_duplicate_of [S687] (100% din pasaje au echivalent)
- Origine [S693]: [S1019] derived_from [S693] (100% din text apare si in sursa mai veche)
- Origine [S711]: [S1008] duplicate_of [S711] (text identic)
- Origine [S1106]: [S1107] duplicate_of [S1106] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (28): remote work productivity / recomandari, remote work productivity / experiente directe, remote work statistics / recomandari, remote work statistics / experiente directe, fully remote / privire generala, fully remote / recomandari, fully remote / experiente directe, fully remote / opinii profesionale, fully remote / critici, fully remote / comparatii, fully remote / dovezi/date, employee / recomandari, employee / experiente directe, remote employees / privire generala, remote employees / recomandari, remote employees / experiente directe, remote employees / opinii profesionale, remote employees / critici, remote working / privire generala, remote working / recomandari.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 248 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (12x), bing news (2x), wikinews (1x), http_429 (1x)
- 93 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 34, 'text_scurt': 15, 'fara_text': 15, 'politica_platformei': 15, 'robots_disallowed': 7, 'blocked_network': 3, 'timeout': 2, 'http_404': 1, 'http_522': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Relevanta conceptuala a folosit fallback-ul lexical (fara model de embeddings): mai aproape de potrivirea pe cuvinte.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
