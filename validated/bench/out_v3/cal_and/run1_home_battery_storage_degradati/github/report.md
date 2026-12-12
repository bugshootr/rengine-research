# Raport de cercetare #1: home battery storage degradation

- Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/93 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 535 |
|   din cautari | 535 |
|   din snowballing | 0 |
| surse distincte | 305 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 244 |
| extrase (complet / partial / esuat / omis) | 124 / 20 / 61 / 39 |
| analizate (evaluate pe grila) | 212 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 93 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 61, content:irelevant_continut: 25, dedup:duplicat_exact: 3, dedup:redundant_semantic: 3, dedup:aproape_identic: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| home battery storage degradation | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc |
| lithium ion batteries | OK 9ind/9conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 8ind/8conc | OK 9ind/9conc | slab 2ind/2conc |
| batteries lose capacity | OK 3ind/3conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | slab 1ind/1conc |
| batteries | OK 4ind/4conc | slab 1ind/1conc | OK 3ind/3conc | slab 1ind/1conc | OK 5ind/5conc | OK 9ind/9conc | slab 1ind/1conc |
| lithium | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| usable capacity | OK 5ind/5conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc | OK 5ind/5conc | OK 5ind/5conc | slab 2ind/2conc |
| tesla powerwall | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc | LIPSA 0ind/0conc | OK 5ind/5conc | slab 1ind/1conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 79.2 | 88 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 2 | 70.0 | 97 | 46 | 71 | article | [Home Battery Lifespan & Degradation UK \| How Long Do They](https://premierelectricalrenewables.co.uk/blog/battery-storage-lifespan-degradation-uk) |
| 3 | 66.9 | 82 | 67 | 82 | article | [Battery Storage Statistics \| Fact-Checked 2026](https://worldmetrics.org/battery-storage-statistics/) |
| 4 | 66.5 | 90 | 49 | 78 | article | [Home Battery Storage 2026: Tesla Powerwall vs Alternatives](https://jouleio.com/blog/home-battery-storage-guide/) |
| 5 | 64.0 | 100 | 59 | 32 | academic | [Degradation of lithium-ion batteries: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S138589472601987X) |
| 6 | 63.9 | 92 | 71 | 37 | academic | [An Age-Dependent Battery Energy Storage Degradation Model for Power ..](https://ieeexplore.ieee.org/document/10721407) |
| 7 | 63.1 | 87 | 51 | 72 | report | [PDF Battery Storage in the United States: An Update on Market Trends](https://www.eia.gov/analysis/studies/electricity/batterystorage/pdf/battery_storage_2021.pdf) |
| 8 | 62.6 | 100 | 63 | 19 | academic | [Scheduling Battery Energy Storage Systems Under Battery Capacity Degra](https://doi.org/10.23919/acc53348.2022.9867461) |
| 9 | 62.6 | 100 | 63 | 19 | academic | [Active Battery Management System for Home Battery Energy Storage](https://doi.org/10.1109/epe51172.2020.9269172) |
| 10 | 62.0 | 78 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 11 | 61.4 | 77 | 87 | 57 | academic | [Embedding Lithium-ion Battery Scrapping Criterion and Degradation Mode](http://arxiv.org/abs/1910.04028v2) |
| 12 | 60.4 | 69 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 13 | 59.9 | 72 | 89 | 70 | academic | [Degradation Process and Energy Storage in Lithium-Ion Batteries - Spri](https://link.springer.com/article/10.1007/s11664-025-11891-x) |
| 14 | 59.2 | 85 | 75 | 38 | academic | [Novel Droop Control of Battery Energy Storage Systems Based on Battery](https://doi.org/10.1109/access.2020.3005158) |
| 15 | 59.0 | 86 | 40 | 74 | article | [» Advanced Home Battery Storage 2026: Lithium-Ion Alternatives & Futur](https://ecoenergystream.com/home-battery-storage-2026/) |
| 16 | 58.5 | 82 | 42 | 82 | article | [Home Battery Degradation Physics, C-Rates and Economics](https://www.netzerohomescheme.com/resources/blog/home-battery-degradation-physics-c-rates-economics) |
| 17 | 58.2 | 85 | 36 | 79 | article | [Best Home Battery Storage Systems 2026: Tesla Powerwall 3 vs Enphase I](https://www.techtimes.com/articles/314551/20260210/best-home-battery-storage-systems-2026-tesla-powerwall-3-vs-enphase-iq-battery-vs-lg-stackable.htm) |
| 18 | 57.6 | 84 | 43 | 74 | article | [Home Battery Degradation: Causes & Tips for Longevity - Anern](https://www.anernstore.com/blogs/diy-solar-guides/home-battery-storage-degradation) |
| 19 | 57.6 | 68 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 20 | 57.3 | 66 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 21 | 57.1 | 85 | 75 | 36 | academic | [Battery Energy Storage Models for Optimal Control](https://doi.org/10.1109/access.2019.2957698) |
| 22 | 57.0 | 85 | 40 | 70 | article | [What is battery degradation and how to prevent it - gridX](https://www.gridx.ai/knowledge/what-is-battery-degradation-and-how-to-prevent-it) |
| 23 | 56.9 | 89 | 30 | 69 | article | [Lithium-Ion Battery Degradation Rate (+What You Need to Know) - Zitara](https://www.zitara.com/resources/lithium-ion-battery-degradation) |
| 24 | 56.9 | 86 | 39 | 70 | article | [Battery Degradation Explained: Why Lithium-Ion Batteries Lose Capacity](https://greentechstock.com/battery-degradation-explained/) |
| 25 | 56.4 | 66 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 26 | 55.9 | 64 | 95 | 79 | academic | [Handbook on Battery Energy Storage System](https://doi.org/10.22617/tcs189791-2) |
| 27 | 55.9 | 92 | 63 | 19 | academic | [Optimal Scheduling of Hybrid Fuel Cell-Battery Storage in Microgrid Co](https://doi.org/10.1109/iyce60333.2024.10634952) |
| 28 | 55.9 | 81 | 37 | 83 | article | [Lithium-Ion Battery Degradation: The Complete Guide for 2026](https://chargie.org/lithium-ion-battery-degradation-guide/) |
| 29 | 55.9 | 92 | 63 | 19 | academic | [Fast charging station with battery storage system for EV: Grid service](https://doi.org/10.1109/energycon.2018.8398744) |
| 30 | 55.6 | 89 | 28 | 70 | article | [Battery Degradation: Causes, Prevention & Smart Energy Storage](https://energy.ecoflow.com/us/blog/battery-degradation) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 64.0 | 100 | 59 | 32 | academic | [Degradation of lithium-ion batteries: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S138589472601987X) |
| 8 | 62.6 | 100 | 63 | 19 | academic | [Scheduling Battery Energy Storage Systems Under Battery Capacity Degra](https://doi.org/10.23919/acc53348.2022.9867461) |
| 9 | 62.6 | 100 | 63 | 19 | academic | [Active Battery Management System for Home Battery Energy Storage](https://doi.org/10.1109/epe51172.2020.9269172) |
| 39 | 51.2 | 100 | 24 | 34 | article | [Powerwall - Home Battery Storage \| Tesla](https://www.tesla.com/powerwall) |
| 2 | 70.0 | 97 | 46 | 71 | article | [Home Battery Lifespan & Degradation UK \| How Long Do They](https://premierelectricalrenewables.co.uk/blog/battery-storage-lifespan-degradation-uk) |
| 67 | 45.7 | 93 | 24 | 33 | article | [Lithium-Ion Battery Degradation Explained: Why Do Batteries Become Les](https://batteryswapcabinet.com/lithium-ion-battery-degradation-explained/) |
| 27 | 55.9 | 92 | 63 | 19 | academic | [Optimal Scheduling of Hybrid Fuel Cell-Battery Storage in Microgrid Co](https://doi.org/10.1109/iyce60333.2024.10634952) |
| 29 | 55.9 | 92 | 63 | 19 | academic | [Fast charging station with battery storage system for EV: Grid service](https://doi.org/10.1109/energycon.2018.8398744) |
| 6 | 63.9 | 92 | 71 | 37 | academic | [An Age-Dependent Battery Energy Storage Degradation Model for Power ..](https://ieeexplore.ieee.org/document/10721407) |
| 4 | 66.5 | 90 | 49 | 78 | article | [Home Battery Storage 2026: Tesla Powerwall vs Alternatives](https://jouleio.com/blog/home-battery-storage-guide/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 60.4 | 69 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 53 | 48.0 | 56 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 25 | 56.4 | 66 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 52 | 48.0 | 62 | 96 | 48 | academic | [LITHIUM-ION BATTERY DEGRADATION EVALUATION THROUGH BAYESIAN NETWORK ME](https://doi.org/10.37099/mtu.dc.etdr/935) |
| 54 | 48.0 | 58 | 96 | 69 | academic | [An Analysis of Battery Degradation in the Integrated Energy Storage ..](https://www.mdpi.com/2079-9292/9/4/701) |
| 83 | 42.0 | 51 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 51 | 48.3 | 58 | 95 | 70 | academic | [Predictive expert assessments for large-scale battery storage system i](https://doi.org/10.1038/s41598-025-32750-z) |
| 71 | 45.0 | 57 | 95 | 59 | academic | [Lifecycle Analysis of Battery Storage Technologies: Environmental and ](https://doi.org/10.25163/energy.3110186) |
| 26 | 55.9 | 64 | 95 | 79 | academic | [Handbook on Battery Energy Storage System](https://doi.org/10.22617/tcs189791-2) |
| 82 | 42.4 | 51 | 95 | 79 | academic | [Energy Loss Savings Using Direct Current Distribution in a Residential](https://doi.org/10.3390/en16031131) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 36 | 53.0 | 70 | 60 | 85 | article | [Home Battery Industry Statistics \| Verified 2026 Data - Gitnux](https://gitnux.org/home-battery-industry-statistics/) |
| 79 | 43.8 | 59 | 62 | 84 | article | [Battery Degradation Statistics (2026): 46 Data Points on Cycle Aging .](https://voxbooster.com/blog/battery-degradation-statistics-2026/) |
| 28 | 55.9 | 81 | 37 | 83 | article | [Lithium-Ion Battery Degradation: The Complete Guide for 2026](https://chargie.org/lithium-ion-battery-degradation-guide/) |
| 69 | 45.3 | 66 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |
| 84 | 41.9 | 61 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 3 | 66.9 | 82 | 67 | 82 | article | [Battery Storage Statistics \| Fact-Checked 2026](https://worldmetrics.org/battery-storage-statistics/) |
| 89 | 41.2 | 62 | 41 | 82 | article | [The best home battery and backup systems of 2026: Expert tested for ..](https://www.zdnet.com/home-and-office/energy/best-home-battery/) |
| 16 | 58.5 | 82 | 42 | 82 | article | [Home Battery Degradation Physics, C-Rates and Economics](https://www.netzerohomescheme.com/resources/blog/home-battery-degradation-physics-c-rates-economics) |
| 41 | 50.5 | 67 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 20 | 57.3 | 66 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 79.2 | 88 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 5 | 64.0 | 100 | 59 | 32 | academic | [Degradation of lithium-ion batteries: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S138589472601987X) |
| 6 | 63.9 | 92 | 71 | 37 | academic | [An Age-Dependent Battery Energy Storage Degradation Model for Power ..](https://ieeexplore.ieee.org/document/10721407) |
| 8 | 62.6 | 100 | 63 | 19 | academic | [Scheduling Battery Energy Storage Systems Under Battery Capacity Degra](https://doi.org/10.23919/acc53348.2022.9867461) |
| 9 | 62.6 | 100 | 63 | 19 | academic | [Active Battery Management System for Home Battery Energy Storage](https://doi.org/10.1109/epe51172.2020.9269172) |
| 10 | 62.0 | 78 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 11 | 61.4 | 77 | 87 | 57 | academic | [Embedding Lithium-ion Battery Scrapping Criterion and Degradation Mode](http://arxiv.org/abs/1910.04028v2) |
| 12 | 60.4 | 69 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 70.0 | 97 | 46 | 71 | article | [Home Battery Lifespan & Degradation UK \| How Long Do They](https://premierelectricalrenewables.co.uk/blog/battery-storage-lifespan-degradation-uk) |
| 3 | 66.9 | 82 | 67 | 82 | article | [Battery Storage Statistics \| Fact-Checked 2026](https://worldmetrics.org/battery-storage-statistics/) |
| 4 | 66.5 | 90 | 49 | 78 | article | [Home Battery Storage 2026: Tesla Powerwall vs Alternatives](https://jouleio.com/blog/home-battery-storage-guide/) |
| 15 | 59.0 | 86 | 40 | 74 | article | [» Advanced Home Battery Storage 2026: Lithium-Ion Alternatives & Futur](https://ecoenergystream.com/home-battery-storage-2026/) |
| 16 | 58.5 | 82 | 42 | 82 | article | [Home Battery Degradation Physics, C-Rates and Economics](https://www.netzerohomescheme.com/resources/blog/home-battery-degradation-physics-c-rates-economics) |
| 17 | 58.2 | 85 | 36 | 79 | article | [Best Home Battery Storage Systems 2026: Tesla Powerwall 3 vs Enphase I](https://www.techtimes.com/articles/314551/20260210/best-home-battery-storage-systems-2026-tesla-powerwall-3-vs-enphase-iq-battery-vs-lg-stackable.htm) |
| 18 | 57.6 | 84 | 43 | 74 | article | [Home Battery Degradation: Causes & Tips for Longevity - Anern](https://www.anernstore.com/blogs/diy-solar-guides/home-battery-storage-degradation) |
| 22 | 57.0 | 85 | 40 | 70 | article | [What is battery degradation and how to prevent it - gridX](https://www.gridx.ai/knowledge/what-is-battery-degradation-and-how-to-prevent-it) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 34 | 54.2 | 82 | 39 | 68 | code | [mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY](https://github.com/mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 80 | 43.5 | 83 | 37 | 35 | docs | [(PDF) Analysis of degradation in residential battery energy storage ..](https://www.academia.edu/87521676/Analysis_of_degradation_in_residential_battery_energy_storage_systems_for_rate_based_use_cases) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 74 | 44.5 | 89 | 27 | 35 | forum | [Lithium ion battery degradation in extreme ambient temps (non ... - Re](https://www.reddit.com/r/AskEngineers/comments/dcucds/lithium_ion_battery_degradation_in_extreme/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 84 | 41.9 | 61 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 87 | 41.6 | 65 | 59 | 55 | news | [We rely heavily on lithium batteries - but there's a growing ... - BBC](https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries) |
| 91 | 40.8 | 67 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 63.1 | 87 | 51 | 72 | report | [PDF Battery Storage in the United States: An Update on Market Trends](https://www.eia.gov/analysis/studies/electricity/batterystorage/pdf/battery_storage_2021.pdf) |
| 50 | 48.6 | 62 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |

### Subdirectia: batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 63.9 | 92 | 71 | 37 | academic | [An Age-Dependent Battery Energy Storage Degradation Model for Power ..](https://ieeexplore.ieee.org/document/10721407) |
| 9 | 62.6 | 100 | 63 | 19 | academic | [Active Battery Management System for Home Battery Energy Storage](https://doi.org/10.1109/epe51172.2020.9269172) |
| 14 | 59.2 | 85 | 75 | 38 | academic | [Novel Droop Control of Battery Energy Storage Systems Based on Battery](https://doi.org/10.1109/access.2020.3005158) |
| 16 | 58.5 | 82 | 42 | 82 | article | [Home Battery Degradation Physics, C-Rates and Economics](https://www.netzerohomescheme.com/resources/blog/home-battery-degradation-physics-c-rates-economics) |
| 20 | 57.3 | 66 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 21 | 57.1 | 85 | 75 | 36 | academic | [Battery Energy Storage Models for Optimal Control](https://doi.org/10.1109/access.2019.2957698) |
| 26 | 55.9 | 64 | 95 | 79 | academic | [Handbook on Battery Energy Storage System](https://doi.org/10.22617/tcs189791-2) |
| 29 | 55.9 | 92 | 63 | 19 | academic | [Fast charging station with battery storage system for EV: Grid service](https://doi.org/10.1109/energycon.2018.8398744) |

### Subdirectia: batteries lose capacity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 62.6 | 100 | 63 | 19 | academic | [Scheduling Battery Energy Storage Systems Under Battery Capacity Degra](https://doi.org/10.23919/acc53348.2022.9867461) |
| 24 | 56.9 | 86 | 39 | 70 | article | [Battery Degradation Explained: Why Lithium-Ion Batteries Lose Capacity](https://greentechstock.com/battery-degradation-explained/) |
| 40 | 51.1 | 88 | 59 | 19 | academic | [Africa Battery Energy Storage Systems (BESS) Capacity Building Li-Ion ](https://doi.org/10.66816/pr6084003) |
| 76 | 44.2 | 85 | 24 | 47 | article | [Battery Degradation Explained - wattcharger.com](https://www.wattcharger.com/knowledge/battery-degradation-explained) |
| 79 | 43.8 | 59 | 62 | 84 | article | [Battery Degradation Statistics (2026): 46 Data Points on Cycle Aging .](https://voxbooster.com/blog/battery-degradation-statistics-2026/) |
| 84 | 41.9 | 61 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |

### Subdirectia: home battery storage degradation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 70.0 | 97 | 46 | 71 | article | [Home Battery Lifespan & Degradation UK \| How Long Do They](https://premierelectricalrenewables.co.uk/blog/battery-storage-lifespan-degradation-uk) |
| 31 | 55.3 | 78 | 57 | 68 | article | [A Leading Cause Of EV Battery Degradation Is Avoidable, But Is It Wort](https://jalopnik.com/2091204/fast-charging-ev-degrades-battery-worth-preventing/) |
| 41 | 50.5 | 67 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 62 | 46.6 | 77 | 34 | 66 | article | [Battery Degradation Explained: Meaning, Causes, Testing, and Preventio](https://www.whalebattery.com/blog-detail/battery-degradation) |
| 81 | 43.1 | 68 | 41 | 71 | article | [How Home Batteries Degrade Over Time (And Why Warranties Can Be Mislea](https://www.reinnovations.org/post/how-home-batteries-degrade-over-time-and-why-warranties-can-be-misleading) |
| 87 | 41.6 | 65 | 59 | 55 | news | [We rely heavily on lithium batteries - but there's a growing ... - BBC](https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries) |

### Subdirectia: lithium

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 25 | 56.4 | 66 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 69 | 45.3 | 66 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |

### Subdirectia: lithium ion batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 79.2 | 88 | 90 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 3 | 66.9 | 82 | 67 | 82 | article | [Battery Storage Statistics \| Fact-Checked 2026](https://worldmetrics.org/battery-storage-statistics/) |
| 5 | 64.0 | 100 | 59 | 32 | academic | [Degradation of lithium-ion batteries: A meta-analysis](https://www.sciencedirect.com/science/article/pii/S138589472601987X) |
| 10 | 62.0 | 78 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of ... - M](https://www.mdpi.com/2313-0105/10/7/220) |
| 11 | 61.4 | 77 | 87 | 57 | academic | [Embedding Lithium-ion Battery Scrapping Criterion and Degradation Mode](http://arxiv.org/abs/1910.04028v2) |
| 13 | 59.9 | 72 | 89 | 70 | academic | [Degradation Process and Energy Storage in Lithium-Ion Batteries - Spri](https://link.springer.com/article/10.1007/s11664-025-11891-x) |
| 15 | 59.0 | 86 | 40 | 74 | article | [» Advanced Home Battery Storage 2026: Lithium-Ion Alternatives & Futur](https://ecoenergystream.com/home-battery-storage-2026/) |
| 19 | 57.6 | 68 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |

### Subdirectia: tesla powerwall

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 66.5 | 90 | 49 | 78 | article | [Home Battery Storage 2026: Tesla Powerwall vs Alternatives](https://jouleio.com/blog/home-battery-storage-guide/) |
| 17 | 58.2 | 85 | 36 | 79 | article | [Best Home Battery Storage Systems 2026: Tesla Powerwall 3 vs Enphase I](https://www.techtimes.com/articles/314551/20260210/best-home-battery-storage-systems-2026-tesla-powerwall-3-vs-enphase-iq-battery-vs-lg-stackable.htm) |
| 39 | 51.2 | 100 | 24 | 34 | article | [Powerwall - Home Battery Storage \| Tesla](https://www.tesla.com/powerwall) |
| 65 | 45.9 | 68 | 45 | 76 | article | [Off-Grid Battery Storage Alternatives to Tesla Powerwall Explored](https://beyondtheurban.com/off-grid-battery-storage-alternatives/) |
| 89 | 41.2 | 62 | 41 | 82 | article | [The best home battery and backup systems of 2026: Expert tested for ..](https://www.zdnet.com/home-and-office/energy/best-home-battery/) |

### Subdirectia: usable capacity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 63.1 | 87 | 51 | 72 | report | [PDF Battery Storage in the United States: An Update on Market Trends](https://www.eia.gov/analysis/studies/electricity/batterystorage/pdf/battery_storage_2021.pdf) |
| 12 | 60.4 | 69 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 18 | 57.6 | 84 | 43 | 74 | article | [Home Battery Degradation: Causes & Tips for Longevity - Anern](https://www.anernstore.com/blogs/diy-solar-guides/home-battery-storage-degradation) |
| 27 | 55.9 | 92 | 63 | 19 | academic | [Optimal Scheduling of Hybrid Fuel Cell-Battery Storage in Microgrid Co](https://doi.org/10.1109/iyce60333.2024.10634952) |
| 51 | 48.3 | 58 | 95 | 70 | academic | [Predictive expert assessments for large-scale battery storage system i](https://doi.org/10.1038/s41598-025-32750-z) |
| 55 | 47.8 | 75 | 64 | 40 | academic | [What drives capacity degradation in utility-scale battery energy ...](https://www.sciencedirect.com/science/article/abs/pii/S2352152X21012147) |
| 58 | 47.3 | 69 | 51 | 74 | article | [Battery Degradation Explained: Causes, Rates & Prevention \| 2025](https://empowerit.tech/battery-degradation-explained-the-causes-rates-prevention-in-2025/) |
| 63 | 46.6 | 71 | 75 | 57 | academic | [Degradation-Aware Participation of Battery Storage in Frequency Regula](http://arxiv.org/abs/2611.12555v1) |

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

- Origine [S7]: [S7] derived_from [S80] (35% din text apare si in sursa mai veche); [S13] derived_from [S26] (37% din text apare si in sursa mai veche); [S13] derived_from [S42] (37% din text apare si in sursa mai veche); [S29] derived_from [S26] (35% din text apare si in sursa mai veche); [S29] derived_from [S34] (39% din text apare si in sursa mai veche); [S29] derived_from [S67] (39% din text apare si in sursa mai veche); [S29] derived_from [S69] (38% din text apare si in sursa mai veche); [S29] derived_from [S70] (43% din text apare si in sursa mai veche)
- Origine [S9]: [S91] semantic_duplicate_of [S9] (100% din pasaje au echivalent); [S206] semantic_duplicate_of [S9] (100% din pasaje au echivalent)
- Origine [S15]: [S44] duplicate_of [S15] (text identic)
- Origine [S31]: [S216] semantic_duplicate_of [S31] (100% din pasaje au echivalent)
- Origine [S89]: [S202] duplicate_of [S89] (text identic)
- Origine [S119]: [S177] derived_from [S119] (80% din text apare si in sursa mai veche)
- Origine [S142]: [S204] duplicate_of [S142] (text identic)
- Origine [S160]: [S279] near_duplicate_of [S160] (jaccard=0.93)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (35): home battery storage degradation / privire generala, home battery storage degradation / recomandari, home battery storage degradation / experiente directe, home battery storage degradation / opinii profesionale, home battery storage degradation / critici, home battery storage degradation / comparatii, home battery storage degradation / dovezi/date, lithium ion batteries / recomandari, lithium ion batteries / experiente directe, lithium ion batteries / opinii profesionale, lithium ion batteries / dovezi/date, batteries lose capacity / recomandari, batteries lose capacity / experiente directe, batteries lose capacity / opinii profesionale, batteries lose capacity / critici, batteries lose capacity / dovezi/date, batteries / recomandari, batteries / opinii profesionale, batteries / dovezi/date, lithium / privire generala.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 782 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (11x), semantic scholar (10x), bing news (3x), http_429 (1x)
- 120 din 244 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 44, 'politica_platformei': 39, 'text_scurt': 18, 'fara_text': 9, 'robots_disallowed': 7, 'paywall_probabil': 2, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Relevanta conceptuala a folosit fallback-ul lexical (fara model de embeddings): mai aproape de potrivirea pe cuvinte.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
