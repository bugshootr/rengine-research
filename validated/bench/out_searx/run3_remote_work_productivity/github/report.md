# Raport de cercetare #3: remote work productivity

- Obiectiv: Does fully remote work increase or decrease employee productivity, and under what conditions?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 1491 |
|   din cautari | 1491 |
|   din snowballing | 0 |
| surse distincte | 996 |
|   importate / reutilizate | 0 / 75 |
| trecute de pre-filtrare | 903 |
| extrase (complet / partial / esuat / omis) | 175 / 13 / 63 / 35 |
| analizate (evaluate pe grila) | 276 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 267 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 93, content:irelevant_continut: 5, dedup:duplicat_exact: 4, dedup:redundant_semantic: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| remote work productivity | OK 26ind/23conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 10ind/10conc | OK 24ind/23conc | OK 27ind/22conc | OK 87ind/64conc |
| remote workers | OK 3ind/3conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 2ind/2conc | OK 6ind/6conc | OK 20ind/19conc |
| employee productivity | OK 12ind/12conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 6ind/6conc | OK 13ind/13conc | OK 11ind/11conc | OK 65ind/59conc |
| working remotely | OK 28ind/27conc | OK 5ind/5conc | OK 7ind/7conc | OK 14ind/14conc | OK 42ind/41conc | OK 33ind/33conc | OK 102ind/99conc |
| employees | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | slab 1ind/1conc | OK 13ind/13conc |
| productive | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| office | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 3 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 4 | 91.7 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 5 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 6 | 91.0 | 100 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |
| 7 | 90.5 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 8 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 9 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 10 | 89.5 | 100 | 97 | 70 | academic | [Work-Life Balance Experiences of Business Process Outsourcing Employee](https://doi.org/10.32996/jbms.2024.6.1.4) |
| 11 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 12 | 88.2 | 100 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 13 | 88.0 | 100 | 100 | 70 | academic | [The Rise of Remote Work and Its Impact on Small Businesses](https://doi.org/10.4236/ajibm.2024.146044) |
| 14 | 87.9 | 100 | 96 | 72 | academic | [Monitoring and Calibrating the Efficiency of the Remote and Hybrid Rem](https://doi.org/10.37394/23202.2023.22.48) |
| 15 | 87.8 | 100 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 16 | 87.4 | 65 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 17 | 87.0 | 100 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 18 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |
| 19 | 86.8 | 100 | 96 | 70 | academic | [Employee Engagement and Remote Work Productivity Metrics: An Empirical](https://pdfs.semanticscholar.org/5192/2fca0da4d0655115cfd86cd3e61b449be2c6.pdf) |
| 20 | 86.3 | 100 | 91 | 72 | academic | [The Effects of Social Isolation, Remote Work Satisfaction, and Stress ](https://oadoi.org/10.67730/bbahvv26) |
| 21 | 86.2 | 100 | 97 | 70 | academic | [The Impact of Remote Work on Employee Engagement and Productivity: A S](https://doi.org/10.64388/irev9i10-1716494) |
| 22 | 86.1 | 100 | 100 | 63 | academic | [Exploring the Theoretical Landscape: Implications of Remote Work on Em](https://doi.org/10.55927/esa.v3i3.8954) |
| 23 | 86.0 | 100 | 96 | 70 | academic | [Remote and Hybrid Work as Digital Management Systems: An Integrative R](https://doi.org/10.68159/e912534934) |
| 24 | 86.0 | 100 | 93 | 71 | academic | [Remote Work - Transitioning to Remote Work in Times of Crisis](http://urn.kb.se/resolve?urn=urn%3Anbn%3Ase%3Aumu%3Adiva-172779) |
| 25 | 85.9 | 100 | 93 | 74 | academic | [Evaluating The Impact Of Remote Work On Employee Performance And Organ](https://doi.org/10.5281/zenodo.18205608) |
| 26 | 85.6 | 100 | 96 | 71 | academic | [BALANCING ACT: SELF-LEADERSHIP AND THE HOME WORK ENVIRONMENT IN REMOTE](https://doi.org/10.3176/tr.2025.4.05) |
| 27 | 85.6 | 100 | 95 | 74 | academic | [Investigating the Effectiveness of Digital Management Tools in Enhanci](https://doi.org/10.21203/rs.3.rs-8255931/v1) |
| 28 | 85.2 | 100 | 89 | 79 | academic | [Exploring the Effectiveness of Remote Work Arrangements on Productivit](https://doi.org/10.52783/eel.v14i3.1922) |
| 29 | 84.4 | 100 | 96 | 70 | academic | [The Impact of Remote and Hybrid Work on Employee Productivity: A Syste](https://doi.org/10.67177/ncx9nk80) |
| 30 | 84.3 | 100 | 95 | 59 | academic | [An Ergonomic Work Space to Boost Productivity](https://doi.org/10.55927/ajabm.v5i2.40) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 3 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 4 | 91.7 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 5 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 6 | 91.0 | 100 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |
| 7 | 90.5 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 8 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 9 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 10 | 89.5 | 100 | 97 | 70 | academic | [Work-Life Balance Experiences of Business Process Outsourcing Employee](https://doi.org/10.32996/jbms.2024.6.1.4) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 5 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 6 | 91.0 | 100 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |
| 8 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 9 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 11 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 12 | 88.2 | 100 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 15 | 87.8 | 100 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 17 | 87.0 | 100 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 18 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 50 | 76.6 | 97 | 60 | 85 | article | [Top 10 Cons of Working from Home (WFH) in 2026](https://projectmanagers.net/top-10-cons-disadvantages-of-working-from-home-wfh/) |
| 58 | 74.4 | 100 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity (2026)](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 47 | 77.9 | 100 | 64 | 84 | article | [Remote work productivity statistics (2026): what the studies found](https://www.breeze.pm/articles/remote-work-productivity-statistics) |
| 59 | 74.3 | 100 | 59 | 83 | article | [Remote Work Statistics (2026) \| Review42](https://resources.review42.com/remote-work-statistics/) |
| 60 | 73.8 | 100 | 58 | 83 | article | [Remote Work Productivity Study 2026: 50+ Studies \| E-Monitor](https://www.employee-monitoring.net/blog/remote-work-productivity-research-meta-analysis) |
| 87 | 68.5 | 100 | 56 | 83 | article | [Remote Work Productivity Stats 2026 - Employee monitoring software](https://www.employee-monitoring.net/resources/remote-work-productivity-statistics-2026) |
| 56 | 74.8 | 100 | 61 | 83 | article | [Remote vs Office Productivity: What Research Shows](https://www.we360.ai/blog/remote-work-vs-office-productivity-are-remote-workers-more-productive/) |
| 148 | 59.7 | 44 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 44 | 79.6 | 100 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 88 | 68.5 | 100 | 58 | 81 | article | [40+ remote work productivity statistics, trends & data for 2026](https://www.worktime.com/blog/statistics/remote-work-productivity-statistics-trends-data) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 2 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 3 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 4 | 91.7 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 5 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 6 | 91.0 | 100 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |
| 7 | 90.5 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 8 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 37 | 81.7 | 100 | 74 | 75 | article | [Productivity in Remote Work: Real Stats That Matter [2026]](https://fmcgroup.com/productivity-remote-work-data/) |
| 44 | 79.6 | 100 | 69 | 82 | article | [Remote work statistics 2026: Trends, data & sources \| WorkTime](https://www.worktime.com/blog/statistics/remote-work-statistics) |
| 47 | 77.9 | 100 | 64 | 84 | article | [Remote work productivity statistics (2026): what the studies found](https://www.breeze.pm/articles/remote-work-productivity-statistics) |
| 50 | 76.6 | 97 | 60 | 85 | article | [Top 10 Cons of Working from Home (WFH) in 2026](https://projectmanagers.net/top-10-cons-disadvantages-of-working-from-home-wfh/) |
| 52 | 75.8 | 100 | 70 | 72 | article | [Remote Work Productivity Research: Does WFH Help? (2026)](https://emailanalytics.com/does-working-from-home-increase-productivity/) |
| 56 | 74.8 | 100 | 61 | 83 | article | [Remote vs Office Productivity: What Research Shows](https://www.we360.ai/blog/remote-work-vs-office-productivity-are-remote-workers-more-productive/) |
| 58 | 74.4 | 100 | 56 | 85 | article | [Remote Work Statistics: Latest Data, Trends & Productivity (2026)](https://statisticsfundamentals.com/blog/business/remote-work-statistics/) |
| 59 | 74.3 | 100 | 59 | 83 | article | [Remote Work Statistics (2026) \| Review42](https://resources.review42.com/remote-work-statistics/) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 65 | 72.7 | 89 | 76 | 62 | code | [KOSASIH/Worklink](https://github.com/KOSASIH/Worklink) |
| 113 | 64.0 | 91 | 50 | 55 | code | [narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform](https://github.com/narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform) |
| 250 | 47.9 | 38 | 39 | 52 | code | [brandonresearch/holistic-evaluation-of-remote-work-productivity-across](https://github.com/brandonresearch/holistic-evaluation-of-remote-work-productivity-across-geographic-contexts) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 38 | 81.5 | 100 | 84 | 73 | docs | [Is Productivity Paranoia and Lack ofCenter for Hybrid and Virtual ...](https://chvo.nu.edu/is-productivity-paranoia-and-lack-of-trust-the-real-obstacles-to-hybrid-and-remote-work) |
| 48 | 77.3 | 100 | 92 | 55 | docs | [Charting the Value of Remote Work: Would You Take a Pay Cut?](https://www.library.hbs.edu/working-knowledge/charting-remote-works-value-would-you-take-pay-cut) |
| 51 | 76.2 | 100 | 82 | 62 | docs | [The rise in remote work since the pandemic and its impact on ...](https://www.bls.gov/opub/btn/volume-13/remote-work-productivity.htm) |
| 68 | 72.0 | 100 | 77 | 56 | docs | [The Evolution of Working from Home](https://siepr.stanford.edu/publications/working-paper/evolution-working-home) |
| 95 | 66.8 | 100 | 61 | 59 | docs | [The rise of remote work: challenges and opportunities for businesses](https://lpsonline.sas.upenn.edu/features/rise-remote-work-challenges-and-opportunities-businesses) |
| 98 | 66.3 | 99 | 71 | 54 | docs | [The bright future of working from home](https://siepr.stanford.edu/publications/essay/bright-future-working-home) |
| 167 | 58.3 | 100 | 47 | 40 | docs | [Work from Home and Productivity: Evidence from Personnel and ...](https://www.journals.uchicago.edu/doi/10.1086/721803) |
| 179 | 56.4 | 46 | 80 | 56 | docs | [Analysis of degradation in residential battery energy storage systems ](https://www.osti.gov/biblio/1603260) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 100 | 66.0 | 100 | 49 | 73 | forum | [Remote Work: What It Is, Why It Works, and How to Do It Well](https://clickup.com/learn/topic/productivity/workspace/remote-work/) |
| 143 | 60.4 | 100 | 52 | 40 | forum | [Scientists have studied remote work for 4 years and have reached a ...](https://www.reddit.com/r/CAStateWorkers/comments/1lcv9ms/scientists_have_studied_remote_work_for_4_years/) |
| 150 | 59.5 | 100 | 52 | 40 | forum | [I believe working from the office is more productive than remote work ](https://www.reddit.com/r/office/comments/1jezfvc/i_believe_working_from_the_office_is_more/) |
| 153 | 59.3 | 100 | 52 | 40 | forum | [Study finds work from home associated with increased hours worked, sli](https://www.reddit.com/r/science/comments/11qp98k/study_finds_work_from_home_associated_with/) |
| 181 | 55.8 | 100 | 44 | 40 | forum | [Did anyone really lose productivity when going remote? Hear ... - Redd](https://www.reddit.com/r/engineering/comments/1b341l9/did_anyone_really_lose_productivity_when_going/) |
| 182 | 55.5 | 100 | 37 | 40 | forum | [How has remote work actually affected productivity in your business?](https://www.reddit.com/r/business/comments/1rp3k79/how_has_remote_work_actually_affected/) |
| 183 | 55.2 | 100 | 45 | 40 | forum | [When time trackers measure activity instead of work, remote productivi](https://www.reddit.com/r/remotework/comments/1qg0v4j/when_time_trackers_measure_activity_instead_of/) |
| 185 | 54.9 | 100 | 37 | 40 | forum | [Are remote workers actually being more productive, or has working ...](https://www.reddit.com/r/NoStupidQuestions/comments/1xgwvjj/are_remote_workers_actually_being_more_productive/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 63 | 73.0 | 100 | 61 | 73 | news | [The Great RTO Gamble: Why Forcing Employees Back to the Office ...](https://www.workways.com/en/news/the-great-rto-gamble-why-forcing-employees-back-to-the-office-can-backfire) |
| 114 | 63.9 | 47 | 80 | 65 | news | [How Intermittent Fasting Affects Muscle Gains - BarBend](https://barbend.com/news/intermittent-fasting-muscle-gains/) |
| 124 | 62.3 | 100 | 49 | 63 | news | [Remote Work Productivity Hacks: Quick Wins for Busy Professionals](https://www.onrec.com/news/news-archive/remote-work-productivity-hacks-quick-wins-for-busy-professionals) |
| 148 | 59.7 | 44 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 186 | 54.8 | 100 | 39 | 41 | news | [From 'We' to 'Me': How Remote Work Reshapes Workplace Culture](https://www.wsj.com/lifestyle/careers/remote-work-workplace-culture-impact-ec0f4c19) |
| 259 | 44.5 | 100 | 29 | 35 | news | [Does working from home save companies money?](https://www.msn.com/en-us/news/other/does-working-from-home-save-companies-money/ar-AA1Q1JiD?ocid=BingNewsVerp) |

### Categoria: qa

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 142 | 60.5 | 100 | 52 | 40 | qa | [Applying to full-time remote work positions when I 'only' work 30 ...](https://workplace.stackexchange.com/questions/200824/applying-to-full-time-remote-work-positions-when-i-only-work-30-hours-a-week) |
| 193 | 54.4 | 99 | 34 | 40 | qa | [How does a salaried worker stop overtime without seeming ...](https://workplace.stackexchange.com/questions/177625/how-does-a-salaried-worker-stop-overtime-without-seeming-unproductive-in-a-wfh-e) |
| 203 | 53.5 | 100 | 34 | 40 | qa | [How to convince HR to let my star employee work from home?](https://workplace.stackexchange.com/questions/128981/how-to-convince-hr-to-let-my-star-employee-work-from-home) |
| 207 | 52.9 | 100 | 34 | 40 | qa | [Remote work as a freelancer or with EOR. What are downsides for ...](https://workplace.stackexchange.com/questions/193201/remote-work-as-a-freelancer-or-with-eor-what-are-downsides-for-the-employer) |
| 211 | 52.5 | 100 | 34 | 40 | qa | [Is there peer-reviewed, scientific research that compares productivity](https://workplace.stackexchange.com/questions/188979/is-there-peer-reviewed-scientific-research-that-compares-productivity-of-employ) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 31 | 84.3 | 100 | 88 | 68 | report | [The Rise of Remote Work: Evidence on Productivity and ...](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 32 | 84.0 | 100 | 88 | 69 | report | [Mitigating the Impact of Remote Work Challenges on Employee ...](https://scholarworks.waldenu.edu/cgi/viewcontent.cgi?article=18195&context=dissertations) |
| 36 | 82.4 | 100 | 83 | 68 | report | [Impact of remote work on employee productivity and job satisfaction](https://procedia-esem.eu/pdf/issues/2025/no3/72_Furaijl_25.pdf) |
| 40 | 81.1 | 100 | 73 | 76 | report | [Telecommuting and Remote Work Revolution - LUMEN Publishing](https://www.lumenpublishing.com/journals/index.php/lumenss/article/download/6123/4317) |
| 64 | 72.9 | 60 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |
| 136 | 60.9 | 59 | 61 | 69 | report | [Grid-Scale Battery Storage: Frequently Asked Questions](https://docs.nlr.gov/docs/fy19osti/74426.pdf) |
| 252 | 47.5 | 100 | 31 | 33 | report | [The role of telework for productivity during and post-COVID-19 (EN)](https://www.oecd.org/content/dam/oecd/en/publications/reports/2021/12/the-role-of-telework-for-productivity-during-and-post-covid-19_dbbfb20e/7fe47de2-en.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 170 | 57.8 | 100 | 51 | 40 | social | [Remote Work Productivity Secrets: 71% of Remote Workers Report ...](https://www.linkedin.com/pulse/remote-work-productivity-secrets-71-workers-report-higher-output-z7uie) |
| 175 | 57.0 | 100 | 51 | 40 | social | [Remote work doesn't thwart productivity. \| Adam Grant - LinkedIn](https://www.linkedin.com/posts/adammgrant_remote-work-doesnt-thwart-productivity-activity-7299460139458179072-0tR9) |
| 176 | 57.0 | 100 | 47 | 40 | social | [Effects of Remote Work on Productivity - LinkedIn](https://www.linkedin.com/top-content/productivity/remote-work-productivity/effects-of-remote-work-on-productivity/) |
| 209 | 52.6 | 100 | 28 | 40 | social | [Remote workers are 9% more productive and value flexibility, even ...](https://www.linkedin.com/posts/dr-gleb-tsipursky_remote-workers-are-9-more-productive-and-activity-7288239134140153856--U0H) |
| 265 | 42.3 | 100 | 18 | 32 | social | [How Remote Work Boosted My Productivity: My Personal Experience - Link](https://www.linkedin.com/pulse/how-remote-work-boosted-my-productivity-personal-delos-santos-cuekc) |

### Subdirectia: employee productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 39 | 81.2 | 100 | 97 | 55 | academic | [Industrial Ergonomics Approach to Avoid Work Delays and Increase Work ](https://doi.org/10.55927/ijsmr.v1i9.6304) |
| 53 | 75.5 | 100 | 81 | 57 | academic | [Impact of Remote Work on Employee Productivity and Job Satisfaction](https://doi.org/10.65460/vol2_iss1_a4) |
| 67 | 72.4 | 100 | 59 | 77 | article | [What a 4-Year Study Reveals About Remote Work - Great Place To Work®](https://www.greatplacetowork.com/resources/blog/remote-work-productivity-study-finds-surprising-reality-2-year-study) |
| 81 | 69.1 | 93 | 69 | 56 | academic | [A Systematic and Conceptual Review of the Impact of Remote Work on Emp](https://doi.org/10.55041/ijsrem.ibfe120) |
| 90 | 67.9 | 100 | 53 | 63 | article | [Alternative Work Schedules: A Quick Guide - OnTheClock](https://www.ontheclock.com/blog/alternative-work-schedules) |
| 113 | 64.0 | 91 | 50 | 55 | code | [narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform](https://github.com/narender-rk10/MyRemoteDesk-Complete-Workspace-Integrated-Platform) |
| 116 | 63.2 | 100 | 67 | 40 | academic | [REMOTE WORK AND EMPLOYEE PRODUCTIVITY AFTER COVID-19 IN THE IT SECTOR ](https://doi.org/10.2139/ssrn.6517778) |
| 117 | 63.1 | 100 | 59 | 40 | academic | [(PDF) The Impact of Remote Work on Organizational Productivity](https://www.researchgate.net/publication/391198661_The_Impact_of_Remote_Work_on_Organizational_Productivity_Evidence_from_the_Post-Pandemic_Era) |

### Subdirectia: employees

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 92.2 | 100 | 93 | 70 | academic | [Examine the Impact of Remote Work on Employee Productivity in MTN](https://hdl.handle.net/20.500.12311/2868) |
| 9 | 90.1 | 100 | 100 | 76 | academic | [Employees’ and Managers’ Perceptions on Work Performance in Remote and](https://doi.org/10.2478/raft-2025-0058) |
| 10 | 89.5 | 100 | 97 | 70 | academic | [Work-Life Balance Experiences of Business Process Outsourcing Employee](https://doi.org/10.32996/jbms.2024.6.1.4) |
| 15 | 87.8 | 100 | 100 | 69 | academic | [Remote Work and Productivity: Analyzing the Mediating Effect of Work-L](https://doi.org/10.58578/ijemt.v3i1.4797) |
| 19 | 86.8 | 100 | 96 | 70 | academic | [Employee Engagement and Remote Work Productivity Metrics: An Empirical](https://pdfs.semanticscholar.org/5192/2fca0da4d0655115cfd86cd3e61b449be2c6.pdf) |
| 31 | 84.3 | 100 | 88 | 68 | report | [The Rise of Remote Work: Evidence on Productivity and ...](https://www.hbs.edu/ris/Publication%20Files/20-138_eca954c7-dde8-4154-8d7b-5688fd5caf94.pdf) |
| 33 | 83.9 | 100 | 96 | 66 | academic | [The Effect of Supportive Leadership and Remote Working on Employee Pro](https://oadoi.org/10.37641/jimkes.v14i2.5154) |
| 41 | 80.5 | 66 | 90 | 64 | academic | [Flexible work format and Labor productivity of employees](https://doi.org/10.55896/2298-0202/2023/43-55) |

### Subdirectia: office

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 24 | 86.0 | 100 | 93 | 71 | academic | [Remote Work - Transitioning to Remote Work in Times of Crisis](http://urn.kb.se/resolve?urn=urn%3Anbn%3Ase%3Aumu%3Adiva-172779) |
| 30 | 84.3 | 100 | 95 | 59 | academic | [An Ergonomic Work Space to Boost Productivity](https://doi.org/10.55927/ajabm.v5i2.40) |
| 129 | 61.6 | 100 | 64 | 40 | academic | [Zoom or Bust?: An Exploration into Remote Work Productivity and Best P](https://nrs.harvard.edu/URN-3:HUL.INSTREPOS:37371742) |
| 150 | 59.5 | 100 | 52 | 40 | forum | [I believe working from the office is more productive than remote work ](https://www.reddit.com/r/office/comments/1jezfvc/i_believe_working_from_the_office_is_more/) |
| 161 | 58.7 | 100 | 53 | 40 | article | [Remote Work vs. RTO: What 14 Studies Actually Say - Forbes](https://www.forbes.com/advisor/business/remote-work-vs-rto-statistics/) |
| 164 | 58.5 | 100 | 34 | 64 | article | [Office vs. Remote Work: A Productivity Analysis - tl;dv](https://tldv.io/blog/office-vs-remote-work-productivity-analysis/) |
| 190 | 54.7 | 100 | 46 | 35 | article | [Cancel the commute: We need new ways to measure productivity at work](https://thehill.com/opinion/technology/6006258-remote-work-productivity-measurement/) |
| 191 | 54.5 | 100 | 30 | 40 | forum | [Do you feel more productive with work from home or work from office?](https://www.reddit.com/r/office/comments/1vkah3q/do_you_feel_more_productive_with_work_from_home/) |

### Subdirectia: productive

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 20 | 86.3 | 100 | 91 | 72 | academic | [The Effects of Social Isolation, Remote Work Satisfaction, and Stress ](https://oadoi.org/10.67730/bbahvv26) |
| 175 | 57.0 | 100 | 51 | 40 | social | [Remote work doesn't thwart productivity. \| Adam Grant - LinkedIn](https://www.linkedin.com/posts/adammgrant_remote-work-doesnt-thwart-productivity-activity-7299460139458179072-0tR9) |
| 181 | 55.8 | 100 | 44 | 40 | forum | [Did anyone really lose productivity when going remote? Hear ... - Redd](https://www.reddit.com/r/engineering/comments/1b341l9/did_anyone_really_lose_productivity_when_going/) |
| 185 | 54.9 | 100 | 37 | 40 | forum | [Are remote workers actually being more productive, or has working ...](https://www.reddit.com/r/NoStupidQuestions/comments/1xgwvjj/are_remote_workers_actually_being_more_productive/) |
| 202 | 53.9 | 100 | 30 | 40 | forum | [Monitor productivity in a small remote team - Microsoft or others](https://www.reddit.com/r/sysadmin/comments/1oeea42/monitor_productivity_in_a_small_remote_team/) |
| 206 | 52.9 | 100 | 46 | 33 | article | [Remote Work Productivity Statistics: Key Data & Trends](https://remoteteamer.com/remote-work/remote-work-productivity-statistics/) |
| 209 | 52.6 | 100 | 28 | 40 | social | [Remote workers are 9% more productive and value flexibility, even ...](https://www.linkedin.com/posts/dr-gleb-tsipursky_remote-workers-are-9-more-productive-and-activity-7288239134140153856--U0H) |
| 211 | 52.5 | 100 | 34 | 40 | qa | [Is there peer-reviewed, scientific research that compares productivity](https://workplace.stackexchange.com/questions/188979/is-there-peer-reviewed-scientific-research-that-compares-productivity-of-employ) |

### Subdirectia: remote work productivity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.2 | 100 | 100 | 76 | academic | [IMPACT OF REMOTE WORK ON EMPLOYEE PRODUCTIVITY AND JOB SATISFACTION](https://ijdim.com/journal/index.php/ijdim/article/view/385) |
| 4 | 91.7 | 100 | 99 | 73 | academic | [Remote work – review of international research on work environment and](https://doi.org/10.5281/zenodo.17909756) |
| 6 | 91.0 | 100 | 100 | 70 | academic | [Personality traits, remote work and productivity](https://doi.org/10.16995/ilr.18853) |
| 8 | 90.3 | 100 | 100 | 75 | academic | [Work from home and employee well-being: a double-edged sword](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333122/) |
| 13 | 88.0 | 100 | 100 | 70 | academic | [The Rise of Remote Work and Its Impact on Small Businesses](https://doi.org/10.4236/ajibm.2024.146044) |
| 14 | 87.9 | 100 | 96 | 72 | academic | [Monitoring and Calibrating the Efficiency of the Remote and Hybrid Rem](https://doi.org/10.37394/23202.2023.22.48) |
| 16 | 87.4 | 65 | 96 | 79 | academic | [Effects of intermittent fasting (time-restricted eating) for 30 days o](https://oadoi.org/10.52225/narra.v6i3.3120) |
| 18 | 86.9 | 100 | 100 | 71 | academic | [Remote Work and Employee Productivity: Mediating the Effect of Work-Li](https://rjsaonline.org/index.php/JAFBI/article/view/8) |

### Subdirectia: remote workers

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 40 | 81.1 | 100 | 73 | 76 | report | [Telecommuting and Remote Work Revolution - LUMEN Publishing](https://www.lumenpublishing.com/journals/index.php/lumenss/article/download/6123/4317) |
| 71 | 71.7 | 79 | 84 | 52 | academic | [Remote work and team productivity](https://doi.org/10.1257/rct.12002) |
| 75 | 70.6 | 100 | 56 | 77 | article | [Productivity in Remote Work: What You Need to Know \| Roon](https://www.takeroon.com/blog/productivity-in-remote-work-guide) |
| 122 | 62.4 | 99 | 59 | 40 | academic | [Am I Productive? Exploring the Experience of Remote Workerswith ...](https://dl.acm.org/doi/10.1145/3750069.3750107) |
| 163 | 58.5 | 48 | 71 | 36 | academic | [Electrical Infrastructure and Remote Work Productivity after Post-Pand](http://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10714611) |
| 170 | 57.8 | 100 | 51 | 40 | social | [Remote Work Productivity Secrets: 71% of Remote Workers Report ...](https://www.linkedin.com/pulse/remote-work-productivity-secrets-71-workers-report-higher-output-z7uie) |
| 189 | 54.8 | 100 | 46 | 35 | article | [Opinion: Why employers are so biased against remote work for family re](https://www.msn.com/en-au/money/general/opinion-why-employers-are-so-biased-against-remote-work-for-family-reasons/ar-AA29QDD2) |
| 213 | 52.4 | 53 | 59 | 29 | academic | [Impact Of Leadership on Productivity in Remote Work Setting: A scoping](https://nva.sikt.no/registration/019fdbfc970e-57e2ee64-723c-4312-a978-99dd14d8da04) |

### Subdirectia: working remotely

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 93.0 | 100 | 96 | 74 | academic | [Large Scale Analysis of Multitasking Behavior During Remote Meetings](http://arxiv.org/abs/2101.11865v1) |
| 5 | 91.0 | 100 | 100 | 75 | academic | [Experienced teammates increase productivity in remote work: Evidence f](https://doi.org/10.1371/journal.pone.0342730) |
| 7 | 90.5 | 100 | 95 | 70 | academic | [Remote work optimization: Reducing environmental impact while enhancin](https://oadoi.org/10.22271/27084515.2025.v6.i2sc.715) |
| 11 | 89.3 | 100 | 100 | 74 | academic | [A Comparative Analysis of Onsite and Remote Work Productivity: Evidenc](https://pdfs.semanticscholar.org/90e0/f1e2a08e3613eaafedbcb858c2dc5b2b6749.pdf) |
| 12 | 88.2 | 100 | 100 | 72 | academic | [The Impact of Remote Work on Productivity in Engineering Projects](https://journal.ijprse.com/index.php/ijprse/article/view/1210) |
| 17 | 87.0 | 100 | 100 | 66 | academic | [The Dark Side of Remote Work: A Critical Review of Productivity, Emplo](https://journals.smarcons.com/index.php/jeba/article/view/461) |
| 23 | 86.0 | 100 | 96 | 70 | academic | [Remote and Hybrid Work as Digital Management Systems: An Integrative R](https://doi.org/10.68159/e912534934) |
| 35 | 83.2 | 100 | 93 | 70 | academic | [A Systematic Review on the Impact of Remote Work on Employee Engagemen](https://doi.org/10.61506/01.00306) |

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

- Origine [S512]: [S608] derived_from [S512] (75% din text apare si in sursa mai veche); [S608] semantic_duplicate_of [S512] (100% din pasaje au echivalent)
- Origine [S521]: [S527] duplicate_of [S521] (text identic); [S860] duplicate_of [S521] (text identic)
- Origine [S1603]: [S1604] duplicate_of [S1603] (text identic)
- Origine [S1754]: [S1787] duplicate_of [S1754] (text identic)
- Origine [S1939]: [S1982] derived_from [S1939] (37% din text apare si in sursa mai veche)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (28): remote work productivity / recomandari, remote work productivity / experiente directe, remote workers / recomandari, remote workers / experiente directe, remote workers / opinii profesionale, remote workers / critici, employee productivity / recomandari, employee productivity / experiente directe, employees / privire generala, employees / recomandari, employees / experiente directe, employees / opinii profesionale, employees / critici, employees / comparatii, productive / privire generala, productive / recomandari, productive / experiente directe, productive / opinii profesionale, productive / critici, productive / comparatii.
- Motoare/canale care au refuzat cereri: semantic scholar (17x), wikinews (8x), duckduckgo (7x), bing news (4x), http_429 (3x)
- 111 din 286 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 36, 'politica_platformei': 35, 'text_scurt': 13, 'robots_disallowed': 13, 'fara_text': 11, 'blocked_network': 2, 'http_404': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
