# Raport de cercetare #1: home battery storage degradation

- Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/164 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 765 |
|   din cautari | 765 |
|   din snowballing | 0 |
| surse distincte | 474 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 404 |
| extrase (complet / partial / esuat / omis) | 135 / 21 / 64 / 30 |
| analizate (evaluate pe grila) | 231 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 164 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 70, content:irelevant_continut: 17, dedup:duplicat_exact: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| home battery storage degradation | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| lithium ion batteries | OK 14ind/13conc | slab 1ind/1conc | slab 1ind/1conc | OK 3ind/3conc | OK 12ind/11conc | OK 22ind/18conc | OK 4ind/4conc |
| battery energy storage | OK 15ind/15conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 15ind/14conc | OK 19ind/16conc | OK 6ind/5conc |
| solar batteries | OK 6ind/5conc | OK 4ind/4conc | slab 1ind/1conc | OK 5ind/5conc | OK 6ind/6conc | OK 11ind/11conc | OK 3ind/3conc |
| batteries degrade | OK 6ind/6conc | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 9ind/9conc | OK 5ind/5conc | OK 5ind/5conc |
| home batteries | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc |
| lithium iron phosphate | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc | slab 2ind/2conc | LIPSA 0ind/0conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.8 | 99 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 2 | 91.4 | 99 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 3 | 87.9 | 100 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 4 | 84.4 | 94 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 5 | 84.3 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 6 | 82.0 | 95 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 7 | 82.0 | 96 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 8 | 80.3 | 92 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 9 | 80.3 | 90 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 10 | 78.2 | 92 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 11 | 77.8 | 88 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 12 | 76.6 | 92 | 78 | 77 | report | [Energy Storage System Performance Impact Evaluation - nyserda](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/PPSER/NYSERDA/2024-Energy-Storage-Impact-Evaluation-Report.pdf) |
| 13 | 74.8 | 92 | 93 | 72 | academic | [A Comprehensive Review on Lithium-Ion Battery Lifetime ... - MDPI](https://www.mdpi.com/2313-0105/11/4/127) |
| 14 | 74.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 15 | 73.4 | 86 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 16 | 71.4 | 87 | 93 | 70 | academic | [Lithium-ion battery performance and degradation in stationary energy s](https://pdfs.semanticscholar.org/34da/f5ea17cc014b05a79dd4244aad995e0e8e9d.pdf) |
| 17 | 71.0 | 86 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 18 | 70.4 | 82 | 100 | 81 | academic | [Impact of temperature and state-of-charge on long-term storage ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219620/) |
| 19 | 69.6 | 87 | 93 | 70 | academic | [Optimal Planning of Battery Energy Storage Systems by ... - MDPI](https://www.mdpi.com/2313-0105/8/12/290) |
| 20 | 68.8 | 85 | 92 | 71 | academic | [A survey of second-life batteries based on techno-economic ...](https://link.springer.com/article/10.1007/s43979-023-00049-5) |
| 21 | 68.5 | 100 | 50 | 74 | article | [Understanding battery degradation: how LFP cells age over time](https://fox-ess.tech/understanding-battery-degradation-how-lfp-cells-age-over-time/) |
| 22 | 67.3 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 23 | 67.1 | 94 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 24 | 67.0 | 84 | 96 | 69 | academic | [An Analysis of Battery Degradation in the Integrated Energy Storage ..](https://www.mdpi.com/2079-9292/9/4/701) |
| 25 | 65.9 | 81 | 93 | 72 | academic | [Empowering Electric Vehicles Batteries: A Comprehensive Look at the Ap](https://doi.org/10.3390/batteries10050161) |
| 26 | 65.3 | 93 | 68 | 66 | article | [Research reveals unseen factors behind lithium-ion battery degradation](https://www.sciencedaily.com/releases/2024/11/241113123528.htm) |
| 27 | 64.7 | 80 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 28 | 64.7 | 100 | 35 | 85 | article | [Solar Battery Degradation: How Much Capacity Do ... - Sunbritix](https://sunbritix.com/solar-battery-degradation-how-much-capacity-do-batteries-lose-over-time/) |
| 29 | 64.6 | 100 | 59 | 55 | news | [We rely heavily on lithium batteries - but there's a growing ... - BBC](https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries) |
| 30 | 64.1 | 95 | 57 | 68 | article | [A Leading Cause Of EV Battery Degradation Is Avoidable, But Is It Wort](https://jalopnik.com/2091204/fast-charging-ev-degrades-battery-worth-preventing/) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 87.9 | 100 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 21 | 68.5 | 100 | 50 | 74 | article | [Understanding battery degradation: how LFP cells age over time](https://fox-ess.tech/understanding-battery-degradation-how-lfp-cells-age-over-time/) |
| 22 | 67.3 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 28 | 64.7 | 100 | 35 | 85 | article | [Solar Battery Degradation: How Much Capacity Do ... - Sunbritix](https://sunbritix.com/solar-battery-degradation-how-much-capacity-do-batteries-lose-over-time/) |
| 29 | 64.6 | 100 | 59 | 55 | news | [We rely heavily on lithium batteries - but there's a growing ... - BBC](https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries) |
| 39 | 62.8 | 100 | 67 | 40 | academic | [Lead batteries for utility energy storage: A review](https://doi.org/10.1016/j.est.2017.11.008) |
| 44 | 61.5 | 100 | 42 | 68 | article | [Battery degradation: the Achilles Heel of batteries - Brill Power](https://brillpower.com/blog-battery-degradation-the-achilles-heel-of-batteries/) |
| 57 | 58.5 | 100 | 30 | 69 | article | [Lithium-Ion Battery Degradation Rate (+What You Need to Know) - Zitara](https://www.zitara.com/resources/lithium-ion-battery-degradation) |
| 61 | 57.7 | 100 | 59 | 32 | academic | [Degradation of lithium-ion batteries: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S138589472601987X) |
| 63 | 57.3 | 100 | 34 | 66 | article | [Battery Degradation Explained: Meaning, Causes, Testing, and Preventio](https://www.whalebattery.com/blog-detail/battery-degradation) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 84.4 | 94 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 11 | 77.8 | 88 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 14 | 74.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 15 | 73.4 | 86 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 18 | 70.4 | 82 | 100 | 81 | academic | [Impact of temperature and state-of-charge on long-term storage ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219620/) |
| 1 | 94.8 | 99 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 8 | 80.3 | 92 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 27 | 64.7 | 80 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 31 | 64.0 | 76 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 6 | 82.0 | 95 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 70 | 56.8 | 82 | 52 | 85 | article | [Solar Battery Storage Technology Explained for 2026](https://www.highflowenergy.com.au/solar-battery-storage-technology/) |
| 71 | 56.4 | 76 | 67 | 85 | article | [Data Center Battery Energy Storage Market Size & Share Analysis](https://www.mordorintelligence.com/industry-reports/data-center-battery-energy-storage-market) |
| 28 | 64.7 | 100 | 35 | 85 | article | [Solar Battery Degradation: How Much Capacity Do ... - Sunbritix](https://sunbritix.com/solar-battery-degradation-how-much-capacity-do-batteries-lose-over-time/) |
| 82 | 54.7 | 93 | 37 | 83 | article | [Lithium-Ion Battery Degradation: The Complete Guide for 2026](https://chargie.org/lithium-ion-battery-degradation-guide/) |
| 52 | 59.8 | 91 | 47 | 82 | article | [How Long Do Solar Batteries Last? Solar Battery Lifespan Guide](https://www.solaxpower.com/blogs/how-long-do-solar-batteries-last.html) |
| 18 | 70.4 | 82 | 100 | 81 | academic | [Impact of temperature and state-of-charge on long-term storage ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219620/) |
| 22 | 67.3 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 96 | 52.5 | 76 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 104 | 51.9 | 69 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |
| 139 | 45.6 | 82 | 41 | 80 | article | [Battery Cycle Life: How to Compare Real Longevity - SolaX Power](https://www.solaxpower.com/blogs/best-home-batteries-by-cycle-life-compare-real-longevity.html) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.8 | 99 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 2 | 91.4 | 99 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 3 | 87.9 | 100 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 4 | 84.4 | 94 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 5 | 84.3 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 6 | 82.0 | 95 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 7 | 82.0 | 96 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 8 | 80.3 | 92 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 21 | 68.5 | 100 | 50 | 74 | article | [Understanding battery degradation: how LFP cells age over time](https://fox-ess.tech/understanding-battery-degradation-how-lfp-cells-age-over-time/) |
| 22 | 67.3 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 23 | 67.1 | 94 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 26 | 65.3 | 93 | 68 | 66 | article | [Research reveals unseen factors behind lithium-ion battery degradation](https://www.sciencedaily.com/releases/2024/11/241113123528.htm) |
| 28 | 64.7 | 100 | 35 | 85 | article | [Solar Battery Degradation: How Much Capacity Do ... - Sunbritix](https://sunbritix.com/solar-battery-degradation-how-much-capacity-do-batteries-lose-over-time/) |
| 30 | 64.1 | 95 | 57 | 68 | article | [A Leading Cause Of EV Battery Degradation Is Avoidable, But Is It Wort](https://jalopnik.com/2091204/fast-charging-ev-degrades-battery-worth-preventing/) |
| 34 | 63.5 | 99 | 37 | 79 | article | [Home battery backup guide: Capacity, cost & benefits 2026](https://poweroutage.us/home-battery-backup/battery-guide) |
| 37 | 63.0 | 95 | 54 | 69 | article | [Study: Solar Battery Longevity and Reliability](https://www.solarinsure.com/solar-battery-longevity) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 73 | 56.2 | 84 | 66 | 59 | code | [hif2k1/battery_sim](https://github.com/hif2k1/battery_sim) |
| 97 | 52.4 | 82 | 39 | 64 | code | [api-evangelist/salient-energy](https://github.com/api-evangelist/salient-energy) |
| 102 | 52.0 | 84 | 39 | 68 | code | [mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY](https://github.com/mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY) |
| 104 | 51.9 | 69 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 43 | 61.9 | 81 | 84 | 68 | docs | [Li-ion Battery Aging Datasets - NASA Open Data Portal](https://data.nasa.gov/dataset/li-ion-battery-aging-datasets) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 83 | 54.5 | 97 | 45 | 40 | forum | [Anyone Had a Solar Battery Reach End of Life? What Was ... - Reddit](https://www.reddit.com/r/solar/comments/1g5wj8q/anyone_had_a_solar_battery_reach_end_of_life_what/) |
| 107 | 51.6 | 82 | 76 | 40 | forum | [Battery management settings : r/FranklinWH](https://www.reddit.com/r/FranklinWH/comments/1orq3wx/battery_management_settings/) |
| 120 | 49.0 | 89 | 45 | 40 | forum | [What percentage should I charge/discharge batteries to? : r/SolarUK](https://www.reddit.com/r/SolarUK/comments/130hoj1/what_percentage_should_i_chargedischarge/) |
| 127 | 47.9 | 88 | 45 | 40 | forum | [Say I leave my li-ion battery at 50% for years. Will it still degrade ](https://www.reddit.com/r/batteries/comments/z3y4ru/say_i_leave_my_liion_battery_at_50_for_years_will/) |
| 147 | 43.8 | 92 | 30 | 40 | forum | [The Most Ethical Batteries for Renewable Energy Systems : r/solar](https://www.reddit.com/r/solar/comments/8myh4f/the_most_ethical_batteries_for_renewable_energy/) |
| 149 | 43.5 | 88 | 30 | 40 | forum | [Why does keeping lithium-ion batteries at a 100% charge damage ...](https://www.reddit.com/r/batteries/comments/1bpvv4y/why_does_keeping_lithiumion_batteries_at_a_100/) |
| 150 | 43.3 | 85 | 30 | 40 | forum | [What are some alternatives to lithium-ion batteries for storing power ](https://www.quora.com/What-are-some-alternatives-to-lithium-ion-batteries-for-storing-power-at-the-grid-scale) |
| 153 | 42.9 | 82 | 45 | 40 | forum | [Why you probably need 64 kWh of battery capacity for your house.](https://www.reddit.com/r/SolarDIY/comments/1r1beth/why_you_probably_need_64_kwh_of_battery_capacity/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 29 | 64.6 | 100 | 59 | 55 | news | [We rely heavily on lithium batteries - but there's a growing ... - BBC](https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries) |
| 84 | 54.4 | 91 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 76.6 | 92 | 78 | 77 | report | [Energy Storage System Performance Impact Evaluation - nyserda](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/PPSER/NYSERDA/2024-Energy-Storage-Impact-Evaluation-Report.pdf) |
| 35 | 63.5 | 86 | 68 | 72 | report | [A Study on the Safety of Second-life Batteries in Battery Energy ...](https://assets.publishing.service.gov.uk/media/63d91ff0e90e0773da7fdb92/safety-of-second-life-batteries-in-bess.pdf) |
| 47 | 61.2 | 90 | 61 | 69 | report | [Grid-Scale Battery Storage: Frequently Asked Questions](https://docs.nlr.gov/docs/fy19osti/74426.pdf) |
| 53 | 59.1 | 92 | 53 | 69 | report | [PDF Why batteries fail and how to improve them: understanding degradat](https://faraday.ac.uk/wp-content/uploads/2021/04/Faraday_Insights_10_web_FINAL.pdf) |
| 148 | 43.7 | 82 | 54 | 33 | report | [Data-driven State of Health Modeling of Battery Energy Storage ...](https://orbit.dtu.dk/files/245342489/CE069.pdf) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 121 | 48.9 | 89 | 37 | 61 | video | [Why Gravity Batteries Could Replace Your Home Battery ... - YouTube](https://www.youtube.com/watch?v=A9XYREsFaHc) |

### Subdirectia: batteries degrade

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 87.9 | 100 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 57 | 58.5 | 100 | 30 | 69 | article | [Lithium-Ion Battery Degradation Rate (+What You Need to Know) - Zitara](https://www.zitara.com/resources/lithium-ion-battery-degradation) |
| 63 | 57.3 | 100 | 34 | 66 | article | [Battery Degradation Explained: Meaning, Causes, Testing, and Preventio](https://www.whalebattery.com/blog-detail/battery-degradation) |
| 84 | 54.4 | 91 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |
| 88 | 54.1 | 88 | 69 | 40 | academic | [Battery degradation: Impact on economic dispatch](https://doi.org/10.1002/est2.588) |
| 96 | 52.5 | 76 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 109 | 51.5 | 91 | 31 | 71 | article | [Can Battery Degradation Be Reversed? LFP Battery Fixes & Health ...](https://www.energydawnice.com/can-battery-degradation-be-reversed/) |
| 144 | 44.3 | 81 | 59 | 36 | academic | [Novel battery degradation cost formulation for optimal scheduling of .](https://www.sciencedirect.com/science/article/pii/S0142061521010140) |

### Subdirectia: battery energy storage

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 82.0 | 96 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 8 | 80.3 | 92 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 9 | 80.3 | 90 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 15 | 73.4 | 86 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 16 | 71.4 | 87 | 93 | 70 | academic | [Lithium-ion battery performance and degradation in stationary energy s](https://pdfs.semanticscholar.org/34da/f5ea17cc014b05a79dd4244aad995e0e8e9d.pdf) |
| 31 | 64.0 | 76 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 32 | 63.9 | 90 | 76 | 60 | academic | [It starts at home: consumer acceptance of battery storage and response](https://doi.org/10.21203/rs.3.rs-2993839/v1) |
| 33 | 63.6 | 77 | 93 | 75 | academic | [Electric Vehicle Battery Storage Concentric Intelligent Home Energy Ma](https://oadoi.org/10.3390/en15051619) |

### Subdirectia: home batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 153 | 42.9 | 82 | 45 | 40 | forum | [Why you probably need 64 kWh of battery capacity for your house.](https://www.reddit.com/r/SolarDIY/comments/1r1beth/why_you_probably_need_64_kwh_of_battery_capacity/) |

### Subdirectia: home battery storage degradation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 17 | 71.0 | 86 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 28 | 64.7 | 100 | 35 | 85 | article | [Solar Battery Degradation: How Much Capacity Do ... - Sunbritix](https://sunbritix.com/solar-battery-degradation-how-much-capacity-do-batteries-lose-over-time/) |
| 40 | 62.5 | 80 | 93 | 67 | academic | [A Semi Empirical Approach to a Physically Based Aging Model for Home E](http://arxiv.org/abs/2206.06158v1) |
| 60 | 57.8 | 70 | 95 | 76 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar Sto](https://doi.org/10.3390/en13030568) |
| 65 | 57.0 | 94 | 32 | 80 | article | [Solar Battery Degradation: Why It Happens and How to Slow It](https://voltxenergy.com.au/blogs/blog/solar-battery-degradation) |
| 83 | 54.5 | 97 | 45 | 40 | forum | [Anyone Had a Solar Battery Reach End of Life? What Was ... - Reddit](https://www.reddit.com/r/solar/comments/1g5wj8q/anyone_had_a_solar_battery_reach_end_of_life_what/) |
| 100 | 52.1 | 95 | 35 | 58 | article | [How Long Will a Home Battery Last, and Is It Worth It for You? - CNET](https://www.cnet.com/home/energy-and-utilities/how-long-does-a-home-battery-last-and-is-it-worth-the-investment/) |
| 115 | 50.0 | 85 | 36 | 79 | article | [Solar Battery Lifespan and Degradation Guide - Seplos](https://seplos.com/the-lifespan-and-degradation-of-solar-storage-batteries-how-long-can-your-home-energy-bank-last.html) |

### Subdirectia: lithium ion batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 94.8 | 99 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 2 | 91.4 | 99 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 4 | 84.4 | 94 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 5 | 84.3 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 6 | 82.0 | 95 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 10 | 78.2 | 92 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 11 | 77.8 | 88 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 12 | 76.6 | 92 | 78 | 77 | report | [Energy Storage System Performance Impact Evaluation - nyserda](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/PPSER/NYSERDA/2024-Energy-Storage-Impact-Evaluation-Report.pdf) |

### Subdirectia: lithium iron phosphate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 123 | 48.7 | 63 | 93 | 72 | academic | [Degradation mode estimation using reconstructed open circuit voltage c](https://arxiv.org/pdf/2411.08025.pdf) |

### Subdirectia: solar batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 22 | 67.3 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 23 | 67.1 | 94 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 37 | 63.0 | 95 | 54 | 69 | article | [Study: Solar Battery Longevity and Reliability](https://www.solarinsure.com/solar-battery-longevity) |
| 45 | 61.3 | 100 | 34 | 76 | article | [Solar Battery Durability in Australia - Payback Periods and ...](https://www.solar-secure.com.au/blog/solar-battery-durability-in-australia-payback-periods-and-maintenance-advice/) |
| 46 | 61.3 | 93 | 45 | 79 | article | [How Long Do Solar Batteries Last? Here's What to Expect - EcoFlow](https://www.ecoflow.com/uk/blog/how-long-do-solar-batteries-last) |
| 52 | 59.8 | 91 | 47 | 82 | article | [How Long Do Solar Batteries Last? Solar Battery Lifespan Guide](https://www.solaxpower.com/blogs/how-long-do-solar-batteries-last.html) |
| 54 | 58.9 | 94 | 58 | 53 | article | [New study questions economic benefit of home battery storage ...](https://www.solarpowerportal.co.uk/residential-solar/new-study-questions-economic-benefit-of-home-battery-storage-scrutinises-degradation-costs) |
| 56 | 58.6 | 95 | 40 | 74 | article | [How Long Do Solar Batteries Last?](https://solarcalculator.com.au/battery-storage/solar-battery-lifespan/) |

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

- Origine [S20]: [S20] derived_from [S43] (37% din text apare si in sursa mai veche); [S104] derived_from [S20] (38% din text apare si in sursa mai veche); [S104] derived_from [S43] (38% din text apare si in sursa mai veche); [S104] derived_from [S131] (49% din text apare si in sursa mai veche); [S104] derived_from [S279] (41% din text apare si in sursa mai veche); [S131] derived_from [S20] (40% din text apare si in sursa mai veche); [S131] derived_from [S43] (39% din text apare si in sursa mai veche); [S279] derived_from [S131] (40% din text apare si in sursa mai veche)
- Origine [S22]: [S45] duplicate_of [S22] (text identic)
- Origine [S109]: [S347] duplicate_of [S109] (text identic)
- Origine [S193]: [S329] derived_from [S193] (80% din text apare si in sursa mai veche)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (28): home battery storage degradation / privire generala, home battery storage degradation / recomandari, home battery storage degradation / experiente directe, home battery storage degradation / opinii profesionale, home battery storage degradation / critici, home battery storage degradation / comparatii, home battery storage degradation / dovezi/date, lithium ion batteries / recomandari, lithium ion batteries / experiente directe, battery energy storage / recomandari, battery energy storage / experiente directe, solar batteries / experiente directe, batteries degrade / recomandari, batteries degrade / experiente directe, batteries degrade / opinii profesionale, home batteries / privire generala, home batteries / recomandari, home batteries / experiente directe, home batteries / opinii profesionale, home batteries / critici.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 1655 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: duckduckgo (7x), semantic scholar (6x), bing news (4x), http_429 (2x)
- 115 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 42, 'politica_platformei': 30, 'text_scurt': 21, 'robots_disallowed': 12, 'fara_text': 8, 'pdf_invalid: cryptography>=3.1 is required for AES algorithm': 1, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
