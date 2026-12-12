# Raport de cercetare #3: remote work productivity

- Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/170 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 859 |
|   din cautari | 859 |
|   din snowballing | 0 |
| surse distincte | 589 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 420 |
| extrase (complet / partial / esuat / omis) | 138 / 13 / 58 / 41 |
| analizate (evaluate pe grila) | 236 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 170 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 169, content:irelevant_continut: 13, dedup:duplicat_exact: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| remote work productivity | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc |
| working remotely | OK 9ind/9conc | slab 2ind/2conc | OK 5ind/5conc | OK 11ind/9conc | OK 29ind/29conc | OK 27ind/27conc | OK 41ind/38conc |
| remote work statistics | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc |
| employees | OK 4ind/4conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 11ind/11conc | OK 8ind/8conc | OK 20ind/20conc |
| productivity statistics | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc |
| workers | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 4ind/4conc | OK 11ind/10conc | OK 9ind/9conc |
| stay productive | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 4ind/4conc | OK 5ind/5conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.4 | 99 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 86.6 | 95 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 3 | 86.2 | 99 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 4 | 85.1 | 94 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 5 | 85.1 | 97 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 6 | 84.6 | 98 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 7 | 84.2 | 96 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 8 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 9 | 82.3 | 93 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 10 | 80.6 | 90 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 11 | 78.4 | 93 | 93 | 74 | academic | [Evaluating The Impact Of Remote Work On Employee Performance And Organ](https://doi.org/10.5281/zenodo.18205608) |
| 12 | 77.9 | 93 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 13 | 77.8 | 93 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 14 | 76.2 | 97 | 86 | 64 | academic | [Remote Work Management Strategies and Employee Productivity](https://crcltd.org/index.php/RIHRM/article/view/131) |
| 15 | 75.9 | 87 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 16 | 75.4 | 93 | 93 | 70 | academic | [A Systematic Review on the Impact of Remote Work on Employee Engagemen](https://doi.org/10.61506/01.00306) |
| 17 | 74.8 | 89 | 100 | 66 | academic | [Exploring the Impact of Micromanagement Leadership in Remote Work Envi](https://bmrajournal.columbiasouthern.edu/index.php/bmra/article/view/6703) |
| 18 | 74.5 | 87 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 19 | 74.1 | 96 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 20 | 74.1 | 90 | 96 | 70 | academic | [The Impact of Remote and Hybrid Work on Employee Productivity: A Syste](https://doi.org/10.67177/ncx9nk80) |
| 21 | 74.0 | 100 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 22 | 74.0 | 88 | 93 | 71 | academic | [The Impact of Work-from-Home on Employee Performance and Productivity:](https://doi.org/10.3390/su15054529) |
| 23 | 73.5 | 100 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 24 | 73.3 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 25 | 72.5 | 86 | 96 | 72 | academic | [Monitoring and Calibrating the Efficiency of the Remote and Hybrid Rem](https://doi.org/10.37394/23202.2023.22.48) |
| 26 | 72.4 | 100 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 27 | 71.1 | 91 | 85 | 70 | academic | [Remote Work and Work Efficiency](https://doi.org/10.35808/ersj/4051) |
| 28 | 70.5 | 89 | 88 | 71 | academic | [The impact of remote work practices on the productivity of public serv](https://doi.org/10.24052/bmr/v16nu03/art-07) |
| 29 | 70.5 | 87 | 97 | 70 | academic | [The Impact of Remote Work on Employee Engagement and Productivity: A S](https://doi.org/10.64388/irev9i10-1716494) |
| 30 | 70.3 | 86 | 95 | 74 | academic | [Investigating the Effectiveness of Digital Management Tools in Enhanci](https://doi.org/10.21203/rs.3.rs-8255931/v1) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 21 | 74.0 | 100 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 23 | 73.5 | 100 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 24 | 73.3 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 26 | 72.4 | 100 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 32 | 69.4 | 100 | 56 | 73 | article | [Remote Work Productivity: Strategies and Tips for Success [2024]](https://www.officernd.com/blog/remote-work-productivity/) |
| 34 | 69.2 | 100 | 60 | 71 | article | [Remote Work Productivity Statistics: 25+ Findings (2026)](https://www.currentware.com/blog/remote-work-productivity-statistics/) |
| 39 | 67.4 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 44 | 66.4 | 100 | 43 | 80 | article | [Remote Work Statistics By Region, Productivity, Challenges, Impact And](https://electroiq.com/stats/remote-work-statistics/) |
| 61 | 61.3 | 100 | 43 | 80 | article | [Working Remotely Statistics \| Verified 2026 Data](https://worldmetrics.org/working-remotely-statistics/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.4 | 99 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 5 | 85.1 | 97 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 6 | 84.6 | 98 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 7 | 84.2 | 96 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 9 | 82.3 | 93 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 13 | 77.8 | 93 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 17 | 74.8 | 89 | 100 | 66 | academic | [Exploring the Impact of Micromanagement Leadership in Remote Work Envi](https://bmrajournal.columbiasouthern.edu/index.php/bmra/article/view/6703) |
| 35 | 69.0 | 85 | 100 | 63 | academic | [The Importance of Trust in Cultivating Employee Loyalty and Productivi](https://doi.org/10.26668/businessreview/2023.v8i6.2159) |
| 36 | 68.1 | 80 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 47 | 65.6 | 80 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 19 | 74.1 | 96 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 45 | 66.0 | 92 | 59 | 83 | article | [Remote Work Statistics 2026: The Real Data](https://trulyremotework.com/blog/remote-work-statistics-2026/) |
| 24 | 73.3 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 53 | 62.8 | 90 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 31 | 70.0 | 87 | 80 | 82 | article | [80+ Remote Work Statistics for 2026: The Complete Data Guide](https://remotive.com/blog/remote-work-statistics-hiring-trends/) |
| 69 | 58.8 | 88 | 51 | 82 | article | [Remote Work Best Practices: Complete Guide 2026 \| Freelanly](https://freelanly.com/blog/remote-work-best-practices) |
| 41 | 66.9 | 92 | 61 | 81 | article | [The Latest Remote Work Statistics and Trends [2026]](https://archieapp.co/blog/remote-work-statistics/) |
| 26 | 72.4 | 100 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 61 | 61.3 | 100 | 43 | 80 | article | [Working Remotely Statistics \| Verified 2026 Data](https://worldmetrics.org/working-remotely-statistics/) |
| 44 | 66.4 | 100 | 43 | 80 | article | [Remote Work Statistics By Region, Productivity, Challenges, Impact And](https://electroiq.com/stats/remote-work-statistics/) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.4 | 99 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 86.6 | 95 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 3 | 86.2 | 99 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 4 | 85.1 | 94 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 5 | 85.1 | 97 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 6 | 84.6 | 98 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 7 | 84.2 | 96 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 8 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 19 | 74.1 | 96 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 21 | 74.0 | 100 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 23 | 73.5 | 100 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 24 | 73.3 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - E-Monitor](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 26 | 72.4 | 100 | 58 | 81 | article | [Remote work productivity statistics 2026: 40+ trends & data](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 31 | 70.0 | 87 | 80 | 82 | article | [80+ Remote Work Statistics for 2026: The Complete Data Guide](https://remotive.com/blog/remote-work-statistics-hiring-trends/) |
| 32 | 69.4 | 100 | 56 | 73 | article | [Remote Work Productivity: Strategies and Tips for Success [2024]](https://www.officernd.com/blog/remote-work-productivity/) |
| 34 | 69.2 | 100 | 60 | 71 | article | [Remote Work Productivity Statistics: 25+ Findings (2026)](https://www.currentware.com/blog/remote-work-productivity-statistics/) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 90 | 54.7 | 88 | 46 | 64 | code | [Avahag/Remote-Work-Productivity-EDA](https://github.com/Avahag/Remote-Work-Productivity-EDA) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 65 | 60.2 | 89 | 81 | 42 | docs | [Productivity and Remote Work - U.S. Bureau of Labor Statistics](https://www.bls.gov/productivity/notices/2024/productivity-and-remote-work.htm) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 63 | 61.0 | 94 | 49 | 73 | forum | [Remote Work: What It Is, Why It Works, and How to Do It Well](https://clickup.com/learn/topic/productivity/workspace/remote-work/) |
| 127 | 46.8 | 98 | 34 | 37 | forum | [Remote Work Productivity Scale? : r/IOPsychology - Reddit](https://www.reddit.com/r/IOPsychology/comments/j1hrjl/remote_work_productivity_scale/) |
| 129 | 46.4 | 100 | 27 | 36 | forum | [How do remote employers monitor their employees productivity](https://www.reddit.com/r/remotework/comments/1d4a9a6/how_do_remote_employers_monitor_their_employees/) |
| 137 | 45.6 | 88 | 45 | 40 | forum | [When time trackers measure activity instead of work, remote productivi](https://www.reddit.com/r/remotework/comments/1qg0v4j/when_time_trackers_measure_activity_instead_of/) |
| 138 | 45.6 | 94 | 34 | 33 | forum | [Study of Microsoft employees shows how remote work puts productivity .](https://www.reddit.com/r/economy/comments/pmsy33/study_of_microsoft_employees_shows_how_remote/) |
| 149 | 43.8 | 92 | 34 | 36 | forum | [Working from home - how does management gauge your productivity?](https://www.reddit.com/r/networking/comments/mmucxa/working_from_home_how_does_management_gauge_your/) |
| 151 | 43.5 | 100 | 27 | 33 | forum | [Does Remote Work Impact Productivity? Here's What Leaders Think](https://www.weforum.org/stories/forum-institutional/does-remote-work-hits-productivity/) |
| 153 | 42.8 | 91 | 30 | 40 | forum | [The Impact Remote Work Has on Productivity : r/productivity](https://www.reddit.com/r/productivity/comments/ej9uum/the_impact_remote_work_has_on_productivity/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 55 | 62.6 | 100 | 49 | 63 | news | [Remote Work Productivity Hacks: Quick Wins for Busy Professionals](https://www.onrec.com/news/news-archive/remote-work-productivity-hacks-quick-wins-for-busy-professionals) |
| 68 | 58.9 | 89 | 60 | 68 | news | [68% of Remote Workers in the USA Report Higher Productivity Despite Mi](https://finance.yahoo.com/news/68-remote-workers-usa-report-133000041.html) |
| 100 | 52.9 | 86 | 64 | 52 | news | [Return-to-office mandates hurt employee retention, productivity, surve](https://arstechnica.com/tech-policy/2024/08/remote-workers-are-27-percent-more-likely-to-look-forward-to-work/) |
| 112 | 50.6 | 76 | 68 | 64 | news | [More than 8 in 10 remote-friendly companies report high productivity](https://www.hrdive.com/news/remote-friendly-companies-report-high-productivity/801790/) |

### Subdirectia: employees

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 84.2 | 96 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 8 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 10 | 80.6 | 90 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 17 | 74.8 | 89 | 100 | 66 | academic | [Exploring the Impact of Micromanagement Leadership in Remote Work Envi](https://bmrajournal.columbiasouthern.edu/index.php/bmra/article/view/6703) |
| 23 | 73.5 | 100 | 58 | 78 | article | [The impact of remote work on productivity: Myths vs. Reality](https://talentblocks.com/blog/the-impact-of-remote-work-on-productivity-myths-vs-reality) |
| 37 | 68.1 | 84 | 93 | 71 | academic | [Remote Work - Transitioning to Remote Work in Times of Crisis](http://urn.kb.se/resolve?urn=urn%3Anbn%3Ase%3Aumu%3Adiva-172779) |
| 52 | 63.3 | 91 | 59 | 77 | article | [What a 4-Year Study Reveals About Remote Work - Great Place To Work®](https://www.greatplacetowork.com/resources/blog/remote-work-productivity-study-finds-surprising-reality-2-year-study) |
| 71 | 58.6 | 97 | 64 | 40 | academic | [Zoom or Bust?: An Exploration into Remote Work Productivity and Best P](https://nrs.harvard.edu/URN-3:HUL.INSTREPOS:37371742) |

### Subdirectia: productivity statistics

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 49 | 64.9 | 77 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |

### Subdirectia: remote work productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.4 | 99 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 3 | 86.2 | 99 | 93 | 71 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY IN POST-PANDEMIC ORGANIZATIONS I](https://doi.org/10.5281/zenodo.21339433) |
| 4 | 85.1 | 94 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 5 | 85.1 | 97 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 6 | 84.6 | 98 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 11 | 78.4 | 93 | 93 | 74 | academic | [Evaluating The Impact Of Remote Work On Employee Performance And Organ](https://doi.org/10.5281/zenodo.18205608) |
| 12 | 77.9 | 93 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 14 | 76.2 | 97 | 86 | 64 | academic | [Remote Work Management Strategies and Employee Productivity](https://crcltd.org/index.php/RIHRM/article/view/131) |

### Subdirectia: remote work statistics

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 126 | 46.9 | 92 | 46 | 33 | article | [Remote Work Productivity Statistics: Key Data & Trends](https://remoteteamer.com/remote-work/remote-work-productivity-statistics/) |
| 157 | 42.2 | 91 | 46 | 33 | article | [Remote Work Productivity Statistics Every Leader Should Know](https://www.activtrak.com/blog/remote-work-productivity-statistics/) |

### Subdirectia: stay productive

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 98 | 53.5 | 89 | 64 | 40 | academic | [Personality Traits, Remote Work and Productivity](https://doi.org/10.2139/ssrn.4188297) |
| 141 | 45.2 | 85 | 31 | 66 | article | [25 Top Tips for Work Productivity from Home in 2026 - Upwork](https://www.upwork.com/resources/productivity-tips-working-from-home) |
| 142 | 45.1 | 89 | 37 | 62 | article | [Stop Blaming Remote Work for Your Productivity Woes — 5 Signs of a Pro](https://www.entrepreneur.com/leadership/stop-blaming-remote-work-for-your-productivity-woes/483116) |
| 146 | 44.5 | 93 | 30 | 40 | article | [20 Tips for Working From Home: How To Be Productive Outside ... - Inde](https://www.indeed.com/career-advice/career-development/productivity-tips-working-from-home) |
| 149 | 43.8 | 92 | 34 | 36 | forum | [Working from home - how does management gauge your productivity?](https://www.reddit.com/r/networking/comments/mmucxa/working_from_home_how_does_management_gauge_your/) |
| 163 | 41.4 | 80 | 45 | 40 | forum | [How to stay focused and productive when you WFH? : r/productivity - Re](https://www.reddit.com/r/productivity/comments/xzqg7b/how_to_stay_focused_and_productive_when_you_wfh/) |
| 164 | 41.3 | 81 | 44 | 40 | forum | [Did anyone really lose productivity when going remote? Hear ... - Redd](https://www.reddit.com/r/engineering/comments/1b341l9/did_anyone_really_lose_productivity_when_going/) |
| 165 | 41.2 | 88 | 46 | 32 | article | [Does working from home damage productivity? Just look at the data.](https://thehill.com/opinion/technology/4228100-does-working-from-home-damage-productivity-just-look-at-the-data/) |

### Subdirectia: workers

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 67.4 | 100 | 45 | 80 | article | [Remote Working Productivity Statistics \| Verified 2026 Data](https://worldmetrics.org/remote-working-productivity-statistics/) |
| 48 | 65.2 | 89 | 63 | 80 | article | [30+ Remote Work Statistics in the U.S. & Globally (2025-2026)](https://high5test.com/remote-work-statistics/) |
| 51 | 63.3 | 83 | 82 | 70 | academic | [Exploring the Impact of Remote Work on Productivity: A Systematic Revi](https://doi.org/10.32725/acta.2024.008) |
| 53 | 62.8 | 90 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 54 | 62.8 | 89 | 63 | 74 | article | [Remote Work Productivity Guide: Systems That Last](https://goalsandprogress.com/remote-work-productivity-complete-guide/) |
| 61 | 61.3 | 100 | 43 | 80 | article | [Working Remotely Statistics \| Verified 2026 Data](https://worldmetrics.org/working-remotely-statistics/) |
| 63 | 61.0 | 94 | 49 | 73 | forum | [Remote Work: What It Is, Why It Works, and How to Do It Well](https://clickup.com/learn/topic/productivity/workspace/remote-work/) |
| 75 | 57.2 | 85 | 64 | 68 | article | [Work-from-home success might depend on home office setup](https://www.sciencedaily.com/releases/2024/08/240807225622.htm) |

### Subdirectia: working remotely

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 86.6 | 95 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 9 | 82.3 | 93 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 13 | 77.8 | 93 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 16 | 75.4 | 93 | 93 | 70 | academic | [A Systematic Review on the Impact of Remote Work on Employee Engagemen](https://doi.org/10.61506/01.00306) |
| 18 | 74.5 | 87 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 21 | 74.0 | 100 | 65 | 74 | article | [Remote work productivity: The verdict is in and it's surprising](https://www.businessmanagementdaily.com/72797/remote-work-productivity-the-verdict-is-in-and-its-surprising/) |
| 32 | 69.4 | 100 | 56 | 73 | article | [Remote Work Productivity: Strategies and Tips for Success [2024]](https://www.officernd.com/blog/remote-work-productivity/) |
| 34 | 69.2 | 100 | 60 | 71 | article | [Remote Work Productivity Statistics: 25+ Findings (2026)](https://www.currentware.com/blog/remote-work-productivity-statistics/) |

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

- Origine [S1381]: [S1382] duplicate_of [S1381] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (32): remote work productivity / privire generala, remote work productivity / recomandari, remote work productivity / experiente directe, remote work productivity / opinii profesionale, remote work productivity / critici, remote work productivity / comparatii, remote work productivity / dovezi/date, working remotely / recomandari, remote work statistics / privire generala, remote work statistics / recomandari, remote work statistics / experiente directe, remote work statistics / opinii profesionale, remote work statistics / critici, remote work statistics / comparatii, remote work statistics / dovezi/date, employees / recomandari, employees / experiente directe, productivity statistics / privire generala, productivity statistics / recomandari, productivity statistics / experiente directe.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 1143 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (12x), bing news (2x), openairepublications (2x), duckduckgo (1x), http_429 (1x)
- 112 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 41, 'http_403': 33, 'text_scurt': 13, 'robots_disallowed': 8, 'fara_text': 8, 'blocked_network': 2, 'timeout': 2, 'http_503': 2, 'http_404': 1, 'http_523': 1, 'http_500': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
