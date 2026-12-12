# Raport de cercetare #3: remote work productivity

- Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 1190 |
|   din cautari | 1190 |
|   din snowballing | 0 |
| surse distincte | 695 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 289 |
| extrase (complet / partial / esuat / omis) | 146 / 16 / 58 / 30 |
| analizate (evaluate pe grila) | 227 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 206 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 406, content:irelevant_continut: 22, dedup:aproape_identic: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| remote work productivity | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc |
| working remotely | OK 11ind/10conc | slab 1ind/1conc | slab 2ind/2conc | OK 6ind/6conc | OK 18ind/18conc | OK 27ind/23conc | OK 58ind/54conc |
| remote workers | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 10ind/10conc |
| employee productivity | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 5ind/5conc |
| employees | OK 3ind/3conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 5ind/4conc | OK 18ind/17conc |
| employee engagement | OK 11ind/11conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 13ind/9conc | OK 23ind/23conc | OK 21ind/20conc | OK 50ind/43conc |
| productive | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 8ind/7conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 95.6 | 100 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 3 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 4 | 92.6 | 100 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 5 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 6 | 91.3 | 100 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 7 | 91.3 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 8 | 91.3 | 100 | 99 | 71 | academic | [How Remote Work Changes the World of Work](https://doi.org/10.1146/annurev-orgpsych-091922-015852) |
| 9 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 10 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 11 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 12 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 13 | 89.1 | 100 | 97 | 70 | academic | [Work-Life Balance Experiences of Business Process Outsourcing Employee](https://doi.org/10.32996/jbms.2024.6.1.4) |
| 14 | 88.8 | 100 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 15 | 88.3 | 100 | 97 | 75 | academic | [Remote work transition amidst COVID-19: Impacts on presenteeism, absen](https://doi.org/10.1371/journal.pone.0307087) |
| 16 | 88.1 | 100 | 97 | 76 | academic | [Organisational support, work–life balance, and mental well-being in re](https://doi.org/10.1007/s43545-026-01997-2) |
| 17 | 88.0 | 100 | 100 | 70 | academic | [The Rise of Remote Work and Its Impact on Small Businesses](https://doi.org/10.4236/ajibm.2024.146044) |
| 18 | 87.9 | 100 | 96 | 72 | academic | [Monitoring and Calibrating the Efficiency of the Remote and Hybrid Rem](https://doi.org/10.37394/23202.2023.22.48) |
| 19 | 87.8 | 100 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 20 | 87.7 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 21 | 87.5 | 97 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 22 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 23 | 86.8 | 100 | 96 | 70 | academic | [Employee Engagement and Remote Work Productivity Metrics: An Empirical](https://pdfs.semanticscholar.org/5192/2fca0da4d0655115cfd86cd3e61b449be2c6.pdf) |
| 24 | 86.5 | 100 | 100 | 66 | academic | [Exploring the Impact of Micromanagement Leadership in Remote Work Envi](https://bmrajournal.columbiasouthern.edu/index.php/bmra/article/view/6703) |
| 25 | 86.3 | 100 | 91 | 72 | academic | [The Effects of Social Isolation, Remote Work Satisfaction, and Stress ](https://oadoi.org/10.67730/bbahvv26) |
| 26 | 86.3 | 100 | 93 | 71 | academic | [The Impact of Work-from-Home on Employee Performance and Productivity:](https://doi.org/10.3390/su15054529) |
| 27 | 86.2 | 100 | 97 | 70 | academic | [The Impact of Remote Work on Employee Engagement and Productivity: A S](https://doi.org/10.64388/irev9i10-1716494) |
| 28 | 86.1 | 100 | 100 | 63 | academic | [Exploring the Theoretical Landscape: Implications of Remote Work on Em](https://doi.org/10.55927/esa.v3i3.8954) |
| 29 | 85.9 | 100 | 93 | 71 | academic | [Remote Work - Transitioning to Remote Work in Times of Crisis](http://urn.kb.se/resolve?urn=urn%3Anbn%3Ase%3Aumu%3Adiva-172779) |
| 30 | 85.9 | 100 | 93 | 74 | academic | [Evaluating The Impact Of Remote Work On Employee Performance And Organ](https://doi.org/10.5281/zenodo.18205608) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 95.6 | 100 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 3 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 4 | 92.6 | 100 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 5 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 6 | 91.3 | 100 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 7 | 91.3 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 8 | 91.3 | 100 | 99 | 71 | academic | [How Remote Work Changes the World of Work](https://doi.org/10.1146/annurev-orgpsych-091922-015852) |
| 9 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 10 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 95.6 | 100 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 9 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 10 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 11 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 12 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 14 | 88.8 | 100 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 19 | 87.8 | 100 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 21 | 87.5 | 97 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 22 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 65 | 74.6 | 100 | 56 | 84 | article | [Latest Work-at-Home/Hybrid/Remote Work Statistics](https://globalworkplaceanalytics.com/telecommuting-statistics) |
| 59 | 77.0 | 100 | 64 | 84 | article | [Remote work productivity statistics (2026): what the studies found](https://www.breeze.pm/articles/remote-work-productivity-statistics) |
| 62 | 75.5 | 100 | 59 | 83 | article | [Remote Work Statistics 2026: The Real Data](https://trulyremotework.com/blog/remote-work-statistics-2026/) |
| 66 | 74.3 | 100 | 56 | 83 | article | [Hybrid Work and Productivity: What the Data Show - Gallup](https://www.gallup.com/workplace/713093/hybrid-work-productivity.aspx) |
| 68 | 73.8 | 100 | 58 | 83 | article | [Remote Work Productivity Study 2026: 50+ Studies \| E-Monitor](https://www.employee-monitoring.net/blog/remote-work-productivity-research-meta-analysis) |
| 88 | 68.9 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - Employee monitoring software](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 55 | 79.8 | 100 | 71 | 83 | article | [Remote Work Productivity Statistics 2026: Output Gains, Isolation ...](https://speakwiseapp.com/blog/remote-work-productivity-statistics) |
| 40 | 85.1 | 100 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 71 | 73.0 | 100 | 58 | 81 | article | [40+ remote work productivity statistics, trends & data for 2026](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |
| 76 | 71.9 | 100 | 55 | 80 | article | [Remote Work Productivity – Studies, Facts & Practical Tips for HR](https://www.aivy.app/en/lexicon/remote-work-productivity) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 95.6 | 100 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 3 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 4 | 92.6 | 100 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 5 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 6 | 91.3 | 100 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 7 | 91.3 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 8 | 91.3 | 100 | 99 | 71 | academic | [How Remote Work Changes the World of Work](https://doi.org/10.1146/annurev-orgpsych-091922-015852) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 40 | 85.1 | 100 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |
| 50 | 83.0 | 100 | 80 | 72 | article | [Personality traits, remote work and productivity](https://en.ilr-rit.org/article/pubid/18853/) |
| 55 | 79.8 | 100 | 71 | 83 | article | [Remote Work Productivity Statistics 2026: Output Gains, Isolation ...](https://speakwiseapp.com/blog/remote-work-productivity-statistics) |
| 59 | 77.0 | 100 | 64 | 84 | article | [Remote work productivity statistics (2026): what the studies found](https://www.breeze.pm/articles/remote-work-productivity-statistics) |
| 62 | 75.5 | 100 | 59 | 83 | article | [Remote Work Statistics 2026: The Real Data](https://trulyremotework.com/blog/remote-work-statistics-2026/) |
| 64 | 75.1 | 100 | 70 | 72 | article | [Remote Work Productivity Research: Does WFH Help? (2026)](https://emailanalytics.com/does-working-from-home-increase-productivity/) |
| 65 | 74.6 | 100 | 56 | 84 | article | [Latest Work-at-Home/Hybrid/Remote Work Statistics](https://globalworkplaceanalytics.com/telecommuting-statistics) |
| 66 | 74.3 | 100 | 56 | 83 | article | [Hybrid Work and Productivity: What the Data Show - Gallup](https://www.gallup.com/workplace/713093/hybrid-work-productivity.aspx) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 112 | 63.1 | 81 | 50 | 55 | code | [narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform](https://github.com/narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform) |
| 117 | 62.9 | 50 | 76 | 62 | code | [KOSASIH/Worklink](https://github.com/KOSASIH/Worklink) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 53 | 80.0 | 100 | 85 | 67 | docs | [The Rise of Remote Work Evidence on Productivity and Preferences ...](https://www.hks.harvard.edu/centers/mrcbg/programs/growthpolicy/rise-remote-work-evidence-productivity-and-preferences-firm-and) |
| 56 | 79.0 | 100 | 80 | 71 | docs | [The Fed - Decoding the Productivity Puzzle: A New Perspective on ...](https://www.federalreserve.gov/econres/notes/feds-notes/decoding-the-productivity-puzzle-a-new-perspective-on-the-relationship-between-remote-work-and-prod-20250825.html) |
| 75 | 72.1 | 100 | 66 | 61 | docs | [Types of Flexible Work Arrangements - Working at Cornell](https://hr.cornell.edu/understand-your-benefits/flexible-work/types-flexible-work-arrangements) |
| 77 | 71.9 | 100 | 77 | 56 | docs | [The Evolution of Working from Home](https://siepr.stanford.edu/publications/working-paper/evolution-working-home) |
| 82 | 70.3 | 100 | 69 | 62 | docs | [Remote Work: Boosting Productivity in Organizations \| ACE Blog](https://ace.edu/blog/how-remote-work-boosts-productivity-and-strengthens-leadership-skills/) |
| 95 | 67.2 | 100 | 61 | 59 | docs | [The rise of remote work: challenges and opportunities for businesses](https://lpsonline.sas.upenn.edu/features/rise-remote-work-challenges-and-opportunities-businesses) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 138 | 60.5 | 100 | 52 | 40 | forum | [Remote work vs. in-office: Which is more productive? - Reddit](https://www.reddit.com/r/Recruitment/comments/192c2z0/remote_work_vs_inoffice_which_is_more_productive/) |
| 159 | 57.0 | 91 | 52 | 40 | forum | [Study finds work from home associated with increased hours worked, sli](https://www.reddit.com/r/science/comments/11qp98k/study_finds_work_from_home_associated_with/) |
| 161 | 56.2 | 100 | 37 | 40 | forum | [How has remote work actually affected productivity in your business?](https://www.reddit.com/r/business/comments/1rp3k79/how_has_remote_work_actually_affected/) |
| 164 | 56.0 | 100 | 44 | 40 | forum | [Did anyone really lose productivity when going remote? Hear the BS of ](https://www.reddit.com/r/engineering/comments/1b341l9/did_anyone_really_lose_productivity_when_going/) |
| 166 | 55.4 | 100 | 45 | 40 | forum | [When time trackers measure activity instead of work, remote productivi](https://www.reddit.com/r/remotework/comments/1qg0v4j/when_time_trackers_measure_activity_instead_of/) |
| 169 | 54.7 | 97 | 37 | 40 | forum | [Are remote workers actually being more productive, or has working ...](https://www.reddit.com/r/NoStupidQuestions/comments/1xgwvjj/are_remote_workers_actually_being_more_productive/) |
| 171 | 54.4 | 100 | 37 | 40 | forum | [Remote Work Productivity Studies : r/remotework - Reddit](https://www.reddit.com/r/remotework/comments/1ivhctv/remote_work_productivity_studies/) |
| 176 | 52.8 | 93 | 30 | 40 | forum | [Do you feel more productive with work from home or work from office?](https://www.reddit.com/r/office/comments/1vkah3q/do_you_feel_more_productive_with_work_from_home/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 85 | 69.2 | 100 | 60 | 68 | news | [68% of Remote Workers in the USA Report Higher Productivity Despite Mi](https://finance.yahoo.com/news/68-remote-workers-usa-report-133000041.html) |
| 91 | 67.8 | 79 | 68 | 64 | news | [More than 8 in 10 remote-friendly companies report high productivity](https://www.hrdive.com/news/remote-friendly-companies-report-high-productivity/801790/) |
| 101 | 65.6 | 100 | 64 | 52 | news | [Return-to-office mandates hurt employee retention, productivity, surve](https://arstechnica.com/tech-policy/2024/08/remote-workers-are-27-percent-more-likely-to-look-forward-to-work/) |
| 102 | 65.0 | 100 | 51 | 63 | news | [Remote work pays off when companies invest in staff training and forma](https://www.lse.ac.uk/news/latest-news-from-lse/remote-work-companies-invest-training-management) |
| 118 | 62.8 | 100 | 49 | 63 | news | [Remote Work Productivity Hacks: Quick Wins for Busy Professionals](https://www.onrec.com/news/news-archive/remote-work-productivity-hacks-quick-wins-for-busy-professionals) |
| 198 | 44.5 | 100 | 29 | 35 | news | [Does working from home save companies money?](https://www.msn.com/en-us/news/other/does-working-from-home-save-companies-money/ar-AA1Q1JiD?ocid=BingNewsVerp) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 44 | 84.3 | 100 | 88 | 68 | report | [The Rise of Remote Work: Evidence on Productivity and ...](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 158 | 57.0 | 100 | 51 | 40 | social | [Effects of Remote Work on Productivity - LinkedIn](https://www.linkedin.com/top-content/productivity/remote-work-productivity/effects-of-remote-work-on-productivity/) |

### Subdirectia: employee engagement

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 95.6 | 100 | 100 | 71 | academic | [Impact Of Hybrid And Remote Work On Employee Engagement And Productivi](https://doi.org/10.53555/kuey.v30i5.10782) |
| 5 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 7 | 91.3 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 10 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 11 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 16 | 88.1 | 100 | 97 | 76 | academic | [Organisational support, work–life balance, and mental well-being in re](https://doi.org/10.1007/s43545-026-01997-2) |
| 17 | 88.0 | 100 | 100 | 70 | academic | [The Rise of Remote Work and Its Impact on Small Businesses](https://doi.org/10.4236/ajibm.2024.146044) |
| 18 | 87.9 | 100 | 96 | 72 | academic | [Monitoring and Calibrating the Efficiency of the Remote and Hybrid Rem](https://doi.org/10.37394/23202.2023.22.48) |

### Subdirectia: employee productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 74 | 72.2 | 100 | 59 | 77 | article | [What a 4-Year Study Reveals About Remote Work](https://www.greatplacetowork.com/resources/blog/remote-work-productivity-study-finds-surprising-reality-2-year-study) |
| 110 | 63.5 | 100 | 67 | 40 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY AFTER COVID-19 IN THE IT SECTOR ](https://doi.org/10.2139/ssrn.6517778) |
| 113 | 63.1 | 100 | 59 | 40 | academic | [(PDF) The Impact of Remote Work on Organizational Productivity](https://www.researchgate.net/publication/391198661_The_Impact_of_Remote_Work_on_Organizational_Productivity_Evidence_from_the_Post-Pandemic_Era) |
| 118 | 62.8 | 100 | 49 | 63 | news | [Remote Work Productivity Hacks: Quick Wins for Busy Professionals](https://www.onrec.com/news/news-archive/remote-work-productivity-hacks-quick-wins-for-busy-professionals) |
| 121 | 62.4 | 100 | 64 | 40 | academic | [Personality Traits, Remote Work and Productivity](https://doi.org/10.2139/ssrn.4188297) |
| 125 | 61.9 | 100 | 64 | 40 | academic | [An Analysis of Productivity Differences Among Women in Office-Based an](https://doi.org/10.2139/ssrn.6423318) |
| 152 | 58.8 | 100 | 59 | 40 | academic | [REMOTE WORK AND HUMAN RESOURCE MANAGEMENT: A SYSTEMATIC REVIEW OF EMPL](https://doi.org/10.17605/osf.io/83q5e) |
| 174 | 53.1 | 94 | 46 | 35 | article | [Cancel the commute: We need new ways to measure productivity at work](https://thehill.com/opinion/technology/6006258-remote-work-productivity-measurement/) |

### Subdirectia: employees

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 13 | 89.1 | 100 | 97 | 70 | academic | [Work-Life Balance Experiences of Business Process Outsourcing Employee](https://doi.org/10.32996/jbms.2024.6.1.4) |
| 29 | 85.9 | 100 | 93 | 71 | academic | [Remote Work - Transitioning to Remote Work in Times of Crisis](http://urn.kb.se/resolve?urn=urn%3Anbn%3Ase%3Aumu%3Adiva-172779) |
| 44 | 84.3 | 100 | 88 | 68 | report | [The Rise of Remote Work: Evidence on Productivity and ...](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 45 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 87 | 68.9 | 100 | 60 | 64 | article | [Are remote workers more productive? That's the wrong question.](https://stackoverflow.blog/2023/11/27/are-remote-workers-more-productive-that-s-the-wrong-question/) |
| 103 | 64.9 | 100 | 52 | 65 | article | [Is remote work better than office work for employee productivity?](https://www.assignmentexperts.co.uk/remote-work-vs-office-work-for-employee-productivity/) |
| 106 | 64.5 | 100 | 45 | 74 | article | [Comparing Productivity for Remote Work vs. In-Office Employees](https://www.activtrak.com/blog/remote-work-vs-office-productivity/) |
| 128 | 61.4 | 100 | 64 | 40 | academic | [Zoom or Bust?: An Exploration into Remote Work Productivity and Best P](https://nrs.harvard.edu/URN-3:HUL.INSTREPOS:37371742) |

### Subdirectia: productive

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 25 | 86.3 | 100 | 91 | 72 | academic | [The Effects of Social Isolation, Remote Work Satisfaction, and Stress ](https://oadoi.org/10.67730/bbahvv26) |
| 164 | 56.0 | 100 | 44 | 40 | forum | [Did anyone really lose productivity when going remote? Hear the BS of ](https://www.reddit.com/r/engineering/comments/1b341l9/did_anyone_really_lose_productivity_when_going/) |
| 169 | 54.7 | 97 | 37 | 40 | forum | [Are remote workers actually being more productive, or has working ...](https://www.reddit.com/r/NoStupidQuestions/comments/1xgwvjj/are_remote_workers_actually_being_more_productive/) |
| 181 | 51.8 | 84 | 36 | 58 | article | [7 must-have productivity tools for remote workers](https://www.xda-developers.com/must-have-productivity-tools-remote-workers/) |
| 188 | 50.1 | 100 | 30 | 40 | forum | [What are the most effective strategies you use to stay productive ...](https://www.reddit.com/r/remotework/comments/1o41zot/what_are_the_most_effective_strategies_you_use_to/) |
| 200 | 43.2 | 82 | 28 | 34 | article | [Science-backed benefits of remote work: How it boosts health, balance ](https://www.moneycontrol.com/health-and-fitness/science-backed-benefits-of-remote-work-how-it-boosts-health-balance-and-productivity-article-13611502.html) |

### Subdirectia: remote work productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 6 | 91.3 | 100 | 93 | 70 | academic | [COVID-19 Remote Work : Body Stress, Self-Efficacy, Teamwork, and Perce](http://urn.fi/URN:NBN:fi:jyu-202109234961) |
| 14 | 88.8 | 100 | 100 | 68 | academic | [The Effect of Remote Work on Creativity and Productivity in Creative A](https://doi.org/10.38035/dijms.v6i4.4386) |
| 15 | 88.3 | 100 | 97 | 75 | academic | [Remote work transition amidst COVID-19: Impacts on presenteeism, absen](https://doi.org/10.1371/journal.pone.0307087) |
| 22 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 36 | 85.6 | 100 | 95 | 74 | academic | [Investigating the Effectiveness of Digital Management Tools in Enhanci](https://doi.org/10.21203/rs.3.rs-8255931/v1) |
| 39 | 85.2 | 100 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 40 | 85.1 | 100 | 83 | 82 | article | [25 Working From Home Productivity Statistics (2026 Data)](https://www.apollotechnical.com/working-from-home-productivity-statistics/) |

### Subdirectia: remote workers

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 101 | 65.6 | 100 | 64 | 52 | news | [Return-to-office mandates hurt employee retention, productivity, surve](https://arstechnica.com/tech-policy/2024/08/remote-workers-are-27-percent-more-likely-to-look-forward-to-work/) |
| 179 | 52.0 | 89 | 46 | 35 | article | [Opinion: Why employers are so biased against remote work for family re](https://www.msn.com/en-au/money/general/opinion-why-employers-are-so-biased-against-remote-work-for-family-reasons/ar-AA29QDD2) |
| 180 | 52.0 | 70 | 52 | 40 | forum | [Every study proves remote workers are more productive, so ... - Reddit](https://www.reddit.com/r/remotework/comments/1nxurdd/every_study_proves_remote_workers_are_more/) |
| 192 | 48.6 | 49 | 59 | 40 | academic | [Remote Work and the Productivity of Care Time: A Household-Production ](https://doi.org/10.2139/ssrn.6954378) |

### Subdirectia: working remotely

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 4 | 92.6 | 100 | 98 | 74 | academic | [Effects of the residential built environment on remote work productivi](https://doi.org/10.1016/j.buildenv.2022.109234) |
| 8 | 91.3 | 100 | 99 | 71 | academic | [How Remote Work Changes the World of Work](https://doi.org/10.1146/annurev-orgpsych-091922-015852) |
| 9 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 12 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 20 | 87.7 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 21 | 87.5 | 97 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 33 | 85.7 | 100 | 93 | 76 | academic | [Not All Remote Workers Are Similar: Technology Acceptance ... - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8623028/) |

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

- Origine [S1177]: [S1439] near_duplicate_of [S1177] (jaccard=0.87)
- Origine [S1656]: [S1703] derived_from [S1656] (37% din text apare si in sursa mai veche)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (32): remote work productivity / privire generala, remote work productivity / recomandari, remote work productivity / experiente directe, remote work productivity / opinii profesionale, remote work productivity / critici, remote work productivity / comparatii, remote work productivity / dovezi/date, working remotely / recomandari, working remotely / experiente directe, remote workers / privire generala, remote workers / recomandari, remote workers / experiente directe, remote workers / opinii profesionale, remote workers / critici, employee productivity / privire generala, employee productivity / recomandari, employee productivity / experiente directe, employee productivity / opinii profesionale, employee productivity / critici, employee productivity / comparatii.
- Motoare/canale care au refuzat cereri: duckduckgo (18x), semantic scholar (17x), google cse (11x), bing news (4x), http_429 (3x)
- 104 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 36, 'politica_platformei': 30, 'text_scurt': 16, 'fara_text': 10, 'robots_disallowed': 8, 'http_404': 1, 'http_522': 1, 'timeout': 1, 'http_500': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
