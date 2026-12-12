# Raport de cercetare #1: home battery storage degradation

- Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 931 |
|   din cautari | 931 |
|   din snowballing | 0 |
| surse distincte | 504 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 252 |
| extrase (complet / partial / esuat / omis) | 139 / 18 / 61 / 32 |
| analizate (evaluate pe grila) | 218 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 208 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 252, content:irelevant_continut: 29, dedup:duplicat_exact: 3

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| home battery storage degradation | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| lithium ion batteries | OK 10ind/10conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 4ind/4conc | OK 11ind/9conc | OK 15ind/10conc | OK 33ind/28conc |
| battery energy storage | OK 9ind/9conc | slab 2ind/2conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 9ind/9conc | OK 10ind/9conc | OK 35ind/32conc |
| solar batteries | OK 8ind/7conc | OK 3ind/3conc | slab 1ind/1conc | OK 4ind/4conc | OK 3ind/3conc | OK 9ind/9conc | OK 19ind/17conc |
| batteries degrade | OK 5ind/5conc | slab 2ind/2conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 4ind/4conc | slab 2ind/2conc | OK 14ind/12conc |
| lithium iron phosphate | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| home batteries | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.4 | 97 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 2 | 94.0 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 3 | 93.0 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 4 | 91.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 5 | 90.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 6 | 89.6 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 7 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 8 | 87.7 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 9 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://pdfs.semanticscholar.org/95f9/782f235253679294adf311ea6a00c3c604b6.pdf) |
| 10 | 87.4 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 11 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 12 | 86.7 | 100 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 13 | 85.8 | 88 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 14 | 85.1 | 100 | 78 | 77 | report | [Energy Storage System Performance Impact Evaluation - nyserda](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/PPSER/NYSERDA/2024-Energy-Storage-Impact-Evaluation-Report.pdf) |
| 15 | 84.4 | 89 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 16 | 83.2 | 92 | 93 | 70 | academic | [Lithium-ion battery performance and degradation in stationary energy s](https://pdfs.semanticscholar.org/34da/f5ea17cc014b05a79dd4244aad995e0e8e9d.pdf) |
| 17 | 81.4 | 100 | 73 | 77 | report | [WRAP-techno-economic-analysis-viability-residential-photovoltaic ...](https://wrap.warwick.ac.uk/id/eprint/91708/1/WRAP-techno-economic-analysis-viability-residential-photovoltaic-systems-Uddin-2017.pdf) |
| 18 | 80.8 | 60 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 19 | 79.7 | 90 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |
| 20 | 79.5 | 100 | 82 | 68 | academic | [Energy management strategy that optimizes battery degradation for elec](https://oadoi.org/10.1007/s11431-024-2766-3) |
| 21 | 77.9 | 66 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 22 | 77.2 | 53 | 92 | 76 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar Sto](https://doi.org/10.3390/en13030568) |
| 23 | 76.8 | 52 | 93 | 74 | academic | [Optimized Strategy for Energy Management in an EV Fast Charging Microg](https://oadoi.org/10.3390/en18051060) |
| 24 | 76.2 | 44 | 95 | 79 | academic | [Energy Loss Savings Using Direct Current Distribution in a Residential](https://doi.org/10.3390/en16031131) |
| 25 | 76.1 | 53 | 93 | 75 | academic | [Degradation-Aware Derating of Lithium-Ion Battery Energy Storage Syste](https://oadoi.org/10.3390/electronics13193817) |
| 26 | 75.7 | 51 | 93 | 75 | academic | [Distributed Demand Side Management with Battery Storage for Smart Home](https://doi.org/10.3390/su9010120) |
| 27 | 75.0 | 67 | 93 | 67 | academic | [A Semi Empirical Approach to a Physically Based Aging Model for Home E](http://arxiv.org/abs/2206.06158v1) |
| 28 | 74.7 | 58 | 97 | 74 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar ...](https://www.mdpi.com/1996-1073/13/3/568) |
| 29 | 74.6 | 64 | 87 | 75 | academic | [Impact of temperature and state-of-charge on long-term storage degrada](https://pdfs.semanticscholar.org/8fab/6886daf3d721b26e7221affab181dcbf8904.pdf) |
| 30 | 74.5 | 38 | 93 | 79 | academic | [A Multi-Period MILP Framework for Home Energy Management with Battery ](https://doi.org/10.3390/su18199906) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 94.0 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 3 | 93.0 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 5 | 90.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 6 | 89.6 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 7 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 8 | 87.7 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 9 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://pdfs.semanticscholar.org/95f9/782f235253679294adf311ea6a00c3c604b6.pdf) |
| 10 | 87.4 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 11 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 12 | 86.7 | 100 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.4 | 97 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 4 | 91.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 5 | 90.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 13 | 85.8 | 88 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 6 | 89.6 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 3 | 93.0 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 18 | 80.8 | 60 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 21 | 77.9 | 66 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 28 | 74.7 | 58 | 97 | 74 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar ...](https://www.mdpi.com/1996-1073/13/3/568) |
| 11 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 51 | 66.7 | 80 | 44 | 83 | article | [Sigenergy Battery Review 2026 \| Installer Verdict - Lumos Energy](https://lumos-energy.co.uk/givenergy-battery-review/) |
| 45 | 68.5 | 98 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |
| 48 | 67.4 | 82 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 54 | 65.8 | 100 | 39 | 82 | article | [What is the disadvantage of a battery storage system? – JMBatteries](https://jmbatteries.com/blogs/blog/what-is-the-disadvantage-of-a-battery-storage-system) |
| 40 | 71.5 | 100 | 47 | 82 | article | [How Long Do Solar Batteries Last? Solar Battery Lifespan Guide](https://www.solaxpower.com/blogs/how-long-do-solar-batteries-last.html) |
| 47 | 67.7 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 150 | 51.6 | 55 | 38 | 81 | article | [Not sold on Tesla Powerwall? There are great battery alternatives out ](https://electrek.co/2026/11/28/not-sold-on-tesla-powerwall-there-are-some-great-home-battery-alternatives-out-there/) |
| 56 | 65.4 | 61 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 31 | 74.2 | 51 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |
| 96 | 59.2 | 100 | 37 | 80 | article | [How Battery Degradation Works – And How to Minimise It](https://www.energymatters.com.au/renewable-news/how-battery-degradation-works-minimise-it-australia/) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.4 | 97 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 2 | 94.0 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 3 | 93.0 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 4 | 91.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 5 | 90.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 6 | 89.6 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 7 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 8 | 87.7 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 34 | 73.6 | 100 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 38 | 72.3 | 100 | 68 | 66 | article | [Research reveals unseen factors behind lithium-ion battery degradation](https://www.sciencedaily.com/releases/2024/11/241113123528.htm) |
| 40 | 71.5 | 100 | 47 | 82 | article | [How Long Do Solar Batteries Last? Solar Battery Lifespan Guide](https://www.solaxpower.com/blogs/how-long-do-solar-batteries-last.html) |
| 44 | 69.1 | 100 | 57 | 68 | article | [A Leading Cause Of EV Battery Degradation Is Avoidable, But Is It Wort](https://jalopnik.com/2091204/fast-charging-ev-degrades-battery-worth-preventing/) |
| 45 | 68.5 | 98 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |
| 46 | 68.2 | 100 | 49 | 78 | article | [Home Battery Storage 2026: Tesla Powerwall vs Alternatives](https://jouleio.com/blog/home-battery-storage-guide/) |
| 47 | 67.7 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 49 | 67.3 | 100 | 54 | 69 | article | [Study: Solar Battery Longevity and Reliability](https://www.solarinsure.com/solar-battery-longevity) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 31 | 74.2 | 51 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |
| 68 | 63.6 | 47 | 76 | 64 | code | [GitHub - shiyunliu-battery/Iontech: Open-Source Battery Monitoring ...](https://github.com/shiyunliu-battery/Iontech) |
| 84 | 61.3 | 82 | 39 | 68 | code | [mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY](https://github.com/mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 35 | 73.5 | 68 | 84 | 68 | docs | [Li-ion Battery Aging Datasets - NASA Open Data Portal](https://data.nasa.gov/dataset/li-ion-battery-aging-datasets) |
| 42 | 69.9 | 76 | 75 | 62 | docs | [Battery Energy Storage Systems: Main Considerations for Safe ...](https://www.epa.gov/electronics-batteries-management/battery-energy-storage-systems-main-considerations-safe) |
| 43 | 69.8 | 100 | 80 | 56 | docs | [Analysis of degradation in residential battery energy storage systems ](https://www.osti.gov/biblio/1603260) |
| 165 | 49.9 | 100 | 37 | 35 | docs | [(PDF) Analysis of degradation in residential battery energy storage ..](https://www.academia.edu/87521676/Analysis_of_degradation_in_residential_battery_energy_storage_systems_for_rate_based_use_cases) |
| 188 | 45.9 | 100 | 37 | 36 | docs | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://research-hub.nlr.gov/en/publications/analysis-of-degradation-in-residential-battery-energy-storage-sys-4/) |
| 189 | 45.4 | 73 | 37 | 33 | docs | [Strategies to limit degradation and maximize Li-ion battery service ..](https://css.umich.edu/publications/research-publications/strategies-limit-degradation-and-maximize-li-ion-battery-service) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 88 | 60.7 | 71 | 76 | 40 | forum | [Battery management settings : r/FranklinWH](https://www.reddit.com/r/FranklinWH/comments/1orq3wx/battery_management_settings/) |
| 106 | 57.7 | 99 | 45 | 40 | forum | [Any views on Goodwe vs Sigenergy batteries? : r/SolarUK](https://www.reddit.com/r/SolarUK/comments/1tl9hqj/any_views_on_goodwe_vs_sigenergy_batteries/) |
| 110 | 57.4 | 99 | 45 | 40 | forum | [What percentage should I charge/discharge batteries to? : r/SolarUK](https://www.reddit.com/r/SolarUK/comments/130hoj1/what_percentage_should_i_chargedischarge/) |
| 121 | 55.6 | 100 | 45 | 40 | forum | [New battery tech could make home solar batteries safer and last for ..](https://www.reddit.com/r/gadgets/comments/1vv198c/new_battery_tech_could_make_home_solar_batteries/) |
| 133 | 53.6 | 99 | 30 | 40 | forum | [Why does keeping lithium-ion batteries at a 100% charge damage ...](https://www.reddit.com/r/batteries/comments/1bpvv4y/why_does_keeping_lithiumion_batteries_at_a_100/) |
| 146 | 52.0 | 75 | 45 | 40 | forum | [Is adding more battery storage worth it? : r/SolarUK - Reddit](https://www.reddit.com/r/SolarUK/comments/1xhir63/is_adding_more_battery_storage_worth_it/) |
| 155 | 51.1 | 85 | 30 | 40 | forum | [What are some alternatives to lithium-ion batteries for storing power ](https://www.quora.com/What-are-some-alternatives-to-lithium-ion-batteries-for-storing-power-at-the-grid-scale) |
| 159 | 50.6 | 100 | 30 | 40 | forum | [How come more residential solar systems don't have battery storage?](https://www.reddit.com/r/solar/comments/1akmvbf/how_come_more_residential_solar_systems_dont_have/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 48 | 67.4 | 82 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 82 | 61.8 | 100 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |
| 206 | 41.0 | 70 | 29 | 35 | news | [How long do solar batteries usually last?](https://www.msn.com/en-us/news/other/how-long-do-solar-batteries-usually-last/ar-AA2iXLpg?ocid=BingNewsVerp) |

### Categoria: qa

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 98 | 59.0 | 100 | 52 | 40 | qa | [How do batteries lose capacity in winter? - Physics Stack Exchange](https://physics.stackexchange.com/questions/762471/how-do-batteries-lose-capacity-in-winter) |
| 115 | 56.4 | 100 | 34 | 40 | qa | [How deep should we discharge lithium batteries to maximise their ...](https://electronics.stackexchange.com/questions/146623/how-deep-should-we-discharge-lithium-batteries-to-maximise-their-lifetime) |
| 130 | 53.7 | 100 | 34 | 40 | qa | [batteries - Do lithium cells degrade over time if not used?](https://electronics.stackexchange.com/questions/695663/do-lithium-cells-degrade-over-time-if-not-used) |
| 136 | 53.3 | 61 | 52 | 40 | qa | [Why are lithium-ion batteries stored at 50% voltage and not a lower ..](https://electronics.stackexchange.com/questions/491538/why-are-lithium-ion-batteries-stored-at-50-voltage-and-not-a-lower-voltage) |
| 138 | 53.3 | 100 | 34 | 40 | qa | [Shelf life of a lithium polymer battery](https://electronics.stackexchange.com/questions/150818/shelf-life-of-a-lithium-polymer-battery) |
| 142 | 52.7 | 100 | 34 | 40 | qa | [Wouldn't charging a lithium battery to 80% only defeat the purpose ...](https://electronics.stackexchange.com/questions/623358/wouldnt-charging-a-lithium-battery-to-80-only-defeat-the-purpose-of-putting-th) |
| 152 | 51.4 | 95 | 34 | 40 | qa | [Lifetime of Lithium-ion battery if kept at 80% and never cycled](https://electronics.stackexchange.com/questions/692578/lifetime-of-lithium-ion-battery-if-kept-at-80-and-never-cycled) |
| 160 | 50.3 | 85 | 34 | 40 | qa | [Would floating a Lithium battery indefinitely at a lower voltage than ](https://electronics.stackexchange.com/questions/482791/would-floating-a-lithium-battery-indefinitely-at-a-lower-voltage-than-max-voltag) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 14 | 85.1 | 100 | 78 | 77 | report | [Energy Storage System Performance Impact Evaluation - nyserda](https://www.nyserda.ny.gov/-/media/Project/Nyserda/Files/Publications/PPSER/NYSERDA/2024-Energy-Storage-Impact-Evaluation-Report.pdf) |
| 17 | 81.4 | 100 | 73 | 77 | report | [WRAP-techno-economic-analysis-viability-residential-photovoltaic ...](https://wrap.warwick.ac.uk/id/eprint/91708/1/WRAP-techno-economic-analysis-viability-residential-photovoltaic-systems-Uddin-2017.pdf) |
| 19 | 79.7 | 90 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |
| 32 | 74.2 | 88 | 68 | 72 | report | [A Study on the Safety of Second-life Batteries in Battery Energy ...](https://assets.publishing.service.gov.uk/media/63d91ff0e90e0773da7fdb92/safety-of-second-life-batteries-in-bess.pdf) |
| 41 | 70.8 | 100 | 61 | 69 | report | [Grid-Scale Battery Storage: Frequently Asked Questions](https://docs.nlr.gov/docs/fy19osti/74426.pdf) |
| 95 | 59.4 | 37 | 45 | 77 | report | [2024 Special Report on Battery Storage - May 29, 2025](https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 179 | 47.0 | 92 | 28 | 40 | social | [Battery researchers and energy companies are exploring ...](https://www.instagram.com/p/DgA4LGPGZcA/) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 141 | 52.9 | 80 | 35 | 66 | video | [How long do solar batteries actually last? - YouTube](https://www.youtube.com/watch?v=CIRCKRstvL8) |

### Subdirectia: batteries degrade

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://pdfs.semanticscholar.org/95f9/782f235253679294adf311ea6a00c3c604b6.pdf) |
| 56 | 65.4 | 61 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 65 | 64.0 | 96 | 69 | 40 | academic | [Battery degradation: Impact on economic dispatch](https://doi.org/10.1002/est2.588) |
| 80 | 62.1 | 100 | 40 | 70 | article | [What is battery degradation and how to prevent it - gridX](https://www.gridx.ai/knowledge/what-is-battery-degradation-and-how-to-prevent-it) |
| 82 | 61.8 | 100 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |
| 99 | 58.8 | 100 | 59 | 33 | academic | [Analysis of degradation in residential battery energy storage ...](https://www.sciencedirect.com/science/article/abs/pii/S0306261920301446) |
| 101 | 58.7 | 100 | 31 | 71 | article | [Can Battery Degradation Be Reversed? LFP Battery Fixes & Health ...](https://www.energydawnice.com/can-battery-degradation-be-reversed/) |
| 112 | 57.3 | 100 | 34 | 66 | article | [Battery Degradation Explained: Meaning, Causes, Testing, and Preventio](https://www.whalebattery.com/blog-detail/battery-degradation) |

### Subdirectia: battery energy storage

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 94.0 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 3 | 93.0 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 12 | 86.7 | 100 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 13 | 85.8 | 88 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 16 | 83.2 | 92 | 93 | 70 | academic | [Lithium-ion battery performance and degradation in stationary energy s](https://pdfs.semanticscholar.org/34da/f5ea17cc014b05a79dd4244aad995e0e8e9d.pdf) |
| 18 | 80.8 | 60 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 19 | 79.7 | 90 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |
| 20 | 79.5 | 100 | 82 | 68 | academic | [Energy management strategy that optimizes battery degradation for elec](https://oadoi.org/10.1007/s11431-024-2766-3) |

### Subdirectia: home batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 103 | 58.5 | 51 | 61 | 68 | article | [EV And Home Battery Health-Checks Encouraging - SolarQuotes](https://www.solarquotes.com.au/blog/ev-home-battery-health-mb3014/) |
| 162 | 50.0 | 75 | 45 | 40 | forum | [Why you probably need 64 kWh of battery capacity for your house.](https://www.reddit.com/r/SolarDIY/comments/1r1beth/why_you_probably_need_64_kwh_of_battery_capacity/) |
| 193 | 44.5 | 71 | 30 | 40 | forum | [How many years do whole house batteries last and should we be ...](https://www.reddit.com/r/solar/comments/qhl5y4/how_many_years_do_whole_house_batteries_last_and/) |

### Subdirectia: home battery storage degradation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 84.4 | 89 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 22 | 77.2 | 53 | 92 | 76 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar Sto](https://doi.org/10.3390/en13030568) |
| 27 | 75.0 | 67 | 93 | 67 | academic | [A Semi Empirical Approach to a Physically Based Aging Model for Home E](http://arxiv.org/abs/2206.06158v1) |
| 48 | 67.4 | 82 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 57 | 64.9 | 94 | 40 | 80 | article | [Mixing Old and New Batteries in Parallel: Risks and Alternatives](https://www.wattbuild.com/blog/mixing-old-new-batteries-parallel) |
| 71 | 63.3 | 100 | 32 | 80 | article | [Solar Battery Degradation: Why It Happens and How to Slow It](https://voltxenergy.com.au/blogs/blog/solar-battery-degradation) |
| 73 | 63.2 | 100 | 41 | 71 | article | [How Home Batteries Degrade Over Time (And Why Warranties Can Be Mislea](https://www.reinnovations.org/post/how-home-batteries-degrade-over-time-and-why-warranties-can-be-misleading) |
| 98 | 59.0 | 100 | 52 | 40 | qa | [How do batteries lose capacity in winter? - Physics Stack Exchange](https://physics.stackexchange.com/questions/762471/how-do-batteries-lose-capacity-in-winter) |

### Subdirectia: lithium ion batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 97.4 | 97 | 100 | 80 | academic | [Techno-economic optimization of battery storage technologies for off-g](https://oadoi.org/10.3389/fenrg.2025.1654615) |
| 4 | 91.4 | 85 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 5 | 90.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 6 | 89.6 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 7 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 8 | 87.7 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 10 | 87.4 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 11 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |

### Subdirectia: lithium iron phosphate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 37 | 72.3 | 43 | 93 | 72 | academic | [Degradation mode estimation using reconstructed open circuit voltage c](https://arxiv.org/pdf/2411.08025.pdf) |

### Subdirectia: solar batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 17 | 81.4 | 100 | 73 | 77 | report | [WRAP-techno-economic-analysis-viability-residential-photovoltaic ...](https://wrap.warwick.ac.uk/id/eprint/91708/1/WRAP-techno-economic-analysis-viability-residential-photovoltaic-systems-Uddin-2017.pdf) |
| 24 | 76.2 | 44 | 95 | 79 | academic | [Energy Loss Savings Using Direct Current Distribution in a Residential](https://doi.org/10.3390/en16031131) |
| 34 | 73.6 | 100 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 40 | 71.5 | 100 | 47 | 82 | article | [How Long Do Solar Batteries Last? Solar Battery Lifespan Guide](https://www.solaxpower.com/blogs/how-long-do-solar-batteries-last.html) |
| 47 | 67.7 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 49 | 67.3 | 100 | 54 | 69 | article | [Study: Solar Battery Longevity and Reliability](https://www.solarinsure.com/solar-battery-longevity) |
| 51 | 66.7 | 80 | 44 | 83 | article | [Sigenergy Battery Review 2026 \| Installer Verdict - Lumos Energy](https://lumos-energy.co.uk/givenergy-battery-review/) |
| 52 | 66.5 | 100 | 45 | 79 | article | [How Long Do Solar Batteries Last? Here's What to Expect - EcoFlow](https://www.ecoflow.com/uk/blog/how-long-do-solar-batteries-last) |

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

- Origine [S12]: [S203] derived_from [S12] (38% din text apare si in sursa mai veche); [S203] derived_from [S246] (41% din text apare si in sursa mai veche)
- Origine [S14]: [S53] duplicate_of [S14] (text identic)
- Origine [S94]: [S476] duplicate_of [S94] (text identic)
- Origine [S176]: [S310] duplicate_of [S176] (text identic)
- Origine [S226]: [S472] derived_from [S226] (80% din text apare si in sursa mai veche)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (30): home battery storage degradation / privire generala, home battery storage degradation / recomandari, home battery storage degradation / experiente directe, home battery storage degradation / opinii profesionale, home battery storage degradation / critici, home battery storage degradation / comparatii, home battery storage degradation / dovezi/date, lithium ion batteries / recomandari, lithium ion batteries / experiente directe, battery energy storage / recomandari, battery energy storage / experiente directe, solar batteries / experiente directe, batteries degrade / recomandari, batteries degrade / experiente directe, batteries degrade / opinii profesionale, batteries degrade / comparatii, lithium iron phosphate / privire generala, lithium iron phosphate / recomandari, lithium iron phosphate / experiente directe, lithium iron phosphate / opinii profesionale.
- Motoare/canale care au refuzat cereri: duckduckgo (12x), semantic scholar (11x), bing news (7x), http_429 (3x), blocked_network (1x)
- 111 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 44, 'politica_platformei': 32, 'text_scurt': 18, 'fara_text': 8, 'robots_disallowed': 8, 'pdf_invalid: cryptography>=3.1 is required for AES algorithm': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
