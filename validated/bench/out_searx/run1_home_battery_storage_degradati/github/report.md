# Raport de cercetare #1: home battery storage degradation

- Obiectiv: How fast do home lithium batteries lose capacity in real use, and what affects it?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 905 |
|   din cautari | 905 |
|   din snowballing | 0 |
| surse distincte | 504 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 489 |
| extrase (complet / partial / esuat / omis) | 141 / 16 / 64 / 29 |
| analizate (evaluate pe grila) | 245 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 245 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 15, dedup:duplicat_exact: 4, content:irelevant_continut: 1

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| home battery storage degradation | OK 11ind/11conc | slab 2ind/2conc | slab 1ind/1conc | OK 7ind/7conc | OK 14ind/14conc | OK 9ind/9conc | OK 34ind/33conc |
| lithium ion batteries | OK 10ind/10conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 4ind/4conc | OK 10ind/9conc | OK 18ind/12conc | OK 21ind/20conc |
| battery energy storage | OK 41ind/37conc | OK 5ind/5conc | slab 2ind/2conc | OK 14ind/14conc | OK 37ind/34conc | OK 42ind/38conc | OK 70ind/69conc |
| lithium iron phosphate | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | slab 1ind/1conc |
| solar batteries | OK 11ind/9conc | slab 2ind/2conc | LIPSA 0ind/0conc | OK 7ind/6conc | slab 2ind/2conc | OK 12ind/12conc | OK 11ind/11conc |
| batteries degrade | OK 6ind/6conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 12ind/12conc | OK 12ind/12conc | OK 21ind/20conc |
| home batteries | LIPSA 0ind/0conc | slab 2ind/2conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | OK 3ind/3conc | slab 2ind/2conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 2 | 94.5 | 100 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 3 | 93.2 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 4 | 91.7 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 5 | 91.5 | 94 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 6 | 90.3 | 98 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 7 | 90.2 | 100 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 8 | 89.6 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 9 | 89.2 | 96 | 95 | 76 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar Sto](https://doi.org/10.3390/en13030568) |
| 10 | 88.6 | 93 | 95 | 79 | academic | [Energy Loss Savings Using Direct Current Distribution in a Residential](https://doi.org/10.3390/en16031131) |
| 11 | 88.4 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 12 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 13 | 87.9 | 92 | 93 | 79 | academic | [A Multi-Period MILP Framework for Home Energy Management with Battery ](https://doi.org/10.3390/su18199906) |
| 14 | 87.5 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 15 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 16 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 17 | 87.2 | 100 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 18 | 87.0 | 100 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 19 | 86.8 | 95 | 93 | 75 | academic | [Distributed Demand Side Management with Battery Storage for Smart Home](https://doi.org/10.3390/su9010120) |
| 20 | 86.5 | 100 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 21 | 85.7 | 95 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |
| 22 | 85.4 | 92 | 95 | 73 | academic | [Modeling Battery Degradation in Home Energy Management ... - MDPI](https://www.mdpi.com/1996-1073/18/24/6578) |
| 23 | 84.8 | 93 | 93 | 72 | academic | [Degradation mode estimation using reconstructed open circuit voltage c](https://arxiv.org/pdf/2411.08025.pdf) |
| 24 | 84.8 | 96 | 81 | 77 | report | [Techno-economic evaluation of stationary battery energy storage ...](https://mediatum.ub.tum.de/doc/1434981/1434981.pdf) |
| 25 | 84.5 | 94 | 91 | 76 | academic | [Hidden Degradation Costs in Energy-Cost-Only HEMS Optimisation: Study ](http://arxiv.org/abs/2606.16051v1) |
| 26 | 84.0 | 100 | 93 | 70 | academic | [Optimal Planning of Battery Energy Storage Systems by Considering Batt](https://doi.org/10.3390/batteries8120290) |
| 27 | 83.6 | 87 | 93 | 75 | academic | [Comparison of Energy Storage Management Techniques for a Grid-Connecte](https://doi.org/10.3390/electronics13010087) |
| 28 | 83.5 | 90 | 93 | 77 | academic | [AI-Enabled Battery Storage and Electric Vehicle Flexibility for Power-](https://doi.org/10.3390/batteries12110456) |
| 29 | 83.1 | 100 | 93 | 67 | academic | [A Semi Empirical Approach to a Physically Based Aging Model for Home E](http://arxiv.org/abs/2206.06158v1) |
| 30 | 82.8 | 89 | 93 | 72 | academic | [Comparative Analysis of Battery and Thermal Energy Storage for Residen](https://doi.org/10.3390/su17219497) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 2 | 94.5 | 100 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 3 | 93.2 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 4 | 91.7 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 7 | 90.2 | 100 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 8 | 89.6 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 11 | 88.4 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 12 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 14 | 87.5 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 15 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 2 | 94.5 | 100 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 5 | 91.5 | 94 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 7 | 90.2 | 100 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 11 | 88.4 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 4 | 91.7 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 6 | 90.3 | 98 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 17 | 87.2 | 100 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |
| 16 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 8 | 89.6 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 55 | 69.5 | 99 | 41 | 86 | article | [8 Best Tesla Powerwall Alternatives in 2026 - Avepower](https://avebattery.com/blog/power-wall-alternative/) |
| 39 | 75.6 | 100 | 52 | 85 | article | [Solar Battery Storage Technology Explained for 2026](https://www.highflowenergy.com.au/solar-battery-storage-technology/) |
| 47 | 72.0 | 100 | 44 | 83 | article | [Sigenergy Battery Review 2026 \| Installer Verdict - Lumos Energy](https://lumos-energy.co.uk/givenergy-battery-review/) |
| 51 | 70.4 | 100 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |
| 46 | 72.2 | 100 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 74 | 65.8 | 100 | 39 | 82 | article | [What is the disadvantage of a battery storage system? – JMBatteries](https://jmbatteries.com/blogs/blog/what-is-the-disadvantage-of-a-battery-storage-system?srsltid=AY6E962H1oV8VfrSh0FIQCBAubvnGTYL8s3xZlgujUdV2PHY2c9W1jGg) |
| 49 | 71.2 | 100 | 50 | 81 | article | [Home battery backup without solar: Is it worth it? - EnergySage](https://www.energysage.com/energy-storage/home-battery-backup-without-solar-is-it-worth-it/) |
| 66 | 67.5 | 100 | 44 | 81 | article | [Solar Battery Degradation: How Much Capacity Do You Lose Each ...](https://thinkrenewable.com.au/solar-news/solar-battery-degradation-how-much-capacity-do-you-lose-each-year/) |
| 79 | 64.9 | 97 | 38 | 81 | article | [Not sold on Tesla Powerwall? There are great battery alternatives out ](https://electrek.co/2026/11/28/not-sold-on-tesla-powerwall-there-are-some-great-home-battery-alternatives-out-there/) |
| 37 | 76.1 | 98 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 2 | 94.5 | 100 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 3 | 93.2 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 4 | 91.7 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 5 | 91.5 | 94 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 6 | 90.3 | 98 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 7 | 90.2 | 100 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 8 | 89.6 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 37 | 76.1 | 98 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 39 | 75.6 | 100 | 52 | 85 | article | [Solar Battery Storage Technology Explained for 2026](https://www.highflowenergy.com.au/solar-battery-storage-technology/) |
| 43 | 73.6 | 100 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 45 | 72.3 | 100 | 68 | 66 | article | [Research reveals unseen factors behind lithium-ion battery degradation](https://www.sciencedaily.com/releases/2024/11/241113123528.htm) |
| 47 | 72.0 | 100 | 44 | 83 | article | [Sigenergy Battery Review 2026 \| Installer Verdict - Lumos Energy](https://lumos-energy.co.uk/givenergy-battery-review/) |
| 49 | 71.2 | 100 | 50 | 81 | article | [Home battery backup without solar: Is it worth it? - EnergySage](https://www.energysage.com/energy-storage/home-battery-backup-without-solar-is-it-worth-it/) |
| 51 | 70.4 | 100 | 46 | 82 | article | [Residential Battery Storage Lifespan & Degradation Guide \| PowerLab](https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide) |
| 54 | 69.6 | 95 | 61 | 68 | article | [EV And Home Battery Health-Checks Encouraging - SolarQuotes](https://www.solarquotes.com.au/blog/ev-home-battery-health-mb3014/) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 21 | 85.7 | 95 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |
| 38 | 75.8 | 94 | 76 | 64 | code | [GitHub - shiyunliu-battery/Iontech: Open-Source Battery Monitoring ...](https://github.com/shiyunliu-battery/Iontech) |
| 75 | 65.7 | 100 | 39 | 68 | code | [mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY](https://github.com/mohamedidris0429/SMART-SECOND-LIFE-EV-BATTERY) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 35 | 81.4 | 100 | 84 | 68 | docs | [Li-ion Battery Aging Datasets - NASA Open Data Portal](https://data.nasa.gov/dataset/li-ion-battery-aging-datasets) |
| 40 | 75.2 | 100 | 75 | 62 | docs | [Battery Energy Storage Systems: Main Considerations for Safe ...](https://www.epa.gov/electronics-batteries-management/battery-energy-storage-systems-main-considerations-safe) |
| 52 | 70.0 | 100 | 80 | 56 | docs | [Analysis of degradation in residential battery energy storage systems ](https://www.osti.gov/biblio/1603260) |
| 224 | 49.9 | 100 | 37 | 35 | docs | [(PDF) Analysis of degradation in residential battery energy storage ..](https://www.academia.edu/87521676/Analysis_of_degradation_in_residential_battery_energy_storage_systems_for_rate_based_use_cases) |
| 237 | 45.9 | 100 | 37 | 36 | docs | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://research-hub.nlr.gov/en/publications/analysis-of-degradation-in-residential-battery-energy-storage-sys-4/) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 58 | 69.0 | 100 | 76 | 40 | forum | [Battery management settings : r/FranklinWH](https://www.reddit.com/r/FranklinWH/comments/1orq3wx/battery_management_settings/) |
| 145 | 58.5 | 100 | 45 | 40 | forum | [Is adding more battery storage worth it? : r/SolarUK - Reddit](https://www.reddit.com/r/SolarUK/comments/1xhir63/is_adding_more_battery_storage_worth_it/) |
| 159 | 57.0 | 89 | 45 | 40 | forum | [It's okay to “drain” your Powerwall(s) every night. They just charge .](https://www.reddit.com/r/Powerwall/comments/1ekm9ub/psa_its_okay_to_drain_your_powerwalls_every_night/) |
| 160 | 57.0 | 100 | 45 | 40 | forum | [Approximate Shelf life of a LiFePO4 battery if barely being used?](https://www.reddit.com/r/prepping/comments/ukmifw/approximate_shelf_life_of_a_lifepo4_battery_if/) |
| 166 | 55.9 | 87 | 45 | 40 | forum | [Do all batteries for solar systems have a 15% tare/parasitic loss? For](https://www.reddit.com/r/solar/comments/1ctl2ia/do_all_batteries_for_solar_systems_have_a_15/) |
| 170 | 55.7 | 95 | 44 | 40 | forum | [Say I leave my li-ion battery at 50% for years. Will it still ... - Re](https://www.reddit.com/r/batteries/comments/z3y4ru/say_i_leave_my_liion_battery_at_50_for_years_will/) |
| 172 | 55.6 | 100 | 45 | 40 | forum | [New battery tech could make home solar batteries safer and last for ..](https://www.reddit.com/r/gadgets/comments/1vv198c/new_battery_tech_could_make_home_solar_batteries/) |
| 173 | 55.6 | 100 | 45 | 40 | forum | [What are the best alternatives to Tesla Powerwall for home battery bac](https://www.reddit.com/r/SolarDIY/comments/1x5hl75/what_are_the_best_alternatives_to_tesla_powerwall/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 46 | 72.2 | 100 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 116 | 61.8 | 100 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |
| 181 | 54.9 | 100 | 36 | 58 | news | [Top 7 Energy Storage Solutions Powering the Future](https://energy-oil-gas.com/news/top-7-energy-storage-solutions-powering-the-future/) |
| 231 | 48.0 | 100 | 29 | 35 | news | [How long do solar batteries usually last?](https://www.msn.com/en-us/news/other/how-long-do-solar-batteries-usually-last/ar-AA2iXLpg?ocid=BingNewsVerp) |

### Categoria: qa

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 103 | 62.6 | 99 | 52 | 40 | qa | [Why are lithium-ion batteries stored at 50% voltage and not a lower ..](https://electronics.stackexchange.com/questions/491538/why-are-lithium-ion-batteries-stored-at-50-voltage-and-not-a-lower-voltage) |
| 138 | 59.0 | 100 | 52 | 40 | qa | [How do batteries lose capacity in winter? - Physics Stack Exchange](https://physics.stackexchange.com/questions/762471/how-do-batteries-lose-capacity-in-winter) |
| 164 | 56.4 | 100 | 34 | 40 | qa | [How deep should we discharge lithium batteries to maximise their ...](https://electronics.stackexchange.com/questions/146623/how-deep-should-we-discharge-lithium-batteries-to-maximise-their-lifetime) |
| 183 | 54.4 | 96 | 34 | 40 | qa | [Preserving lithium-ion battery vs cycle count: Greatest influence ...](https://electronics.stackexchange.com/questions/607597/preserving-lithium-ion-battery-vs-cycle-count-greatest-influence-between-depth) |
| 185 | 54.0 | 100 | 34 | 40 | qa | [Would floating a Lithium battery indefinitely at a lower voltage than ](https://electronics.stackexchange.com/questions/482791/would-floating-a-lithium-battery-indefinitely-at-a-lower-voltage-than-max-voltag) |
| 191 | 53.7 | 100 | 34 | 40 | qa | [batteries - Do lithium cells degrade over time if not used?](https://electronics.stackexchange.com/questions/695663/do-lithium-cells-degrade-over-time-if-not-used) |
| 192 | 53.7 | 100 | 34 | 40 | qa | [Why charging Li-Ion batteries in cold temperatures would harm them?](https://electronics.stackexchange.com/questions/263036/why-charging-li-ion-batteries-in-cold-temperatures-would-harm-them) |
| 195 | 53.5 | 95 | 34 | 40 | qa | [Can lead-acid batteries be stored by removing the liquid from them?](https://electronics.stackexchange.com/questions/641522/can-lead-acid-batteries-be-stored-by-removing-the-liquid-from-them) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 24 | 84.8 | 96 | 81 | 77 | report | [Techno-economic evaluation of stationary battery energy storage ...](https://mediatum.ub.tum.de/doc/1434981/1434981.pdf) |
| 31 | 82.8 | 100 | 82 | 72 | report | [Analysis of Degradation in Residential Battery Energy Storage Systems ](https://www.osti.gov/servlets/purl/1603260) |
| 32 | 82.7 | 100 | 83 | 69 | report | [Battery Aging Models for Residential Battery Energy Storage Systems](https://kth.diva-portal.org/smash/get/diva2:2111988/FULLTEXT01.pdf) |
| 34 | 81.4 | 100 | 73 | 77 | report | [WRAP-techno-economic-analysis-viability-residential-photovoltaic ...](https://wrap.warwick.ac.uk/id/eprint/91708/1/WRAP-techno-economic-analysis-viability-residential-photovoltaic-systems-Uddin-2017.pdf) |
| 36 | 77.2 | 100 | 68 | 72 | report | [A Study on the Safety of Second-life Batteries in Battery Energy ...](https://assets.publishing.service.gov.uk/media/63d91ff0e90e0773da7fdb92/safety-of-second-life-batteries-in-bess.pdf) |
| 44 | 72.9 | 91 | 45 | 77 | report | [2024 Special Report on Battery Storage - May 29, 2025](https://www.caiso.com/documents/2024-special-report-on-battery-storage-may-29-2025.pdf) |
| 50 | 70.8 | 100 | 61 | 69 | report | [Grid-Scale Battery Storage: Frequently Asked Questions](https://docs.nlr.gov/docs/fy19osti/74426.pdf) |
| 147 | 58.1 | 100 | 54 | 33 | report | [Data-driven State of Health Modeling of Battery Energy Storage ...](https://orbit.dtu.dk/files/245342489/CE069.pdf) |

### Categoria: social

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 221 | 50.3 | 100 | 28 | 40 | social | [How does excess cycling affect battery degradation in home solar ...](https://www.facebook.com/groups/MyEfficientElectricHome/posts/28217217881229287/) |
| 229 | 48.4 | 93 | 28 | 40 | social | [What Sigenergy battery degradation can I expect after 10 years?](https://www.facebook.com/groups/sigenergy/posts/1194507059585040/) |

### Subdirectia: batteries degrade

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 87.5 | 100 | 93 | 75 | academic | [Exploring Lithium-Ion Battery Degradation: A Concise Review of Critica](https://doi.org/10.3390/batteries10070220) |
| 37 | 76.1 | 98 | 62 | 81 | article | [EV battery degradation 101](https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation) |
| 42 | 73.8 | 92 | 77 | 50 | academic | [Power System Dispatch with Marginal Degradation Cost of Battery Storag](http://arxiv.org/abs/1904.07771v3) |
| 80 | 64.9 | 100 | 69 | 40 | academic | [Battery degradation: Impact on economic dispatch](https://doi.org/10.1002/est2.588) |
| 111 | 62.1 | 100 | 40 | 70 | article | [What is battery degradation and how to prevent it - gridX](https://www.gridx.ai/knowledge/what-is-battery-degradation-and-how-to-prevent-it) |
| 116 | 61.8 | 100 | 62 | 41 | news | [Study: Never mind degradation, batteries will outlast EVs in most case](https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases) |
| 126 | 60.8 | 92 | 66 | 40 | academic | [Storage Systems Modeling in Microgrids with Renewables Considering Bat](https://doi.org/10.2139/ssrn.4288117) |
| 141 | 58.8 | 100 | 59 | 33 | academic | [Analysis of degradation in residential battery energy storage ...](https://www.sciencedirect.com/science/article/abs/pii/S0306261920301446) |

### Subdirectia: battery energy storage

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 93.2 | 100 | 93 | 76 | academic | [Degradation of Lithium-Ion Batteries in an Electric Transport Complex](https://doi.org/10.3390/en14238072) |
| 4 | 91.7 | 100 | 98 | 77 | academic | [Economic Optimization of Component Sizing for Residential Battery Stor](https://doi.org/10.3390/en10070835) |
| 6 | 90.3 | 98 | 97 | 79 | academic | [Integrated Home Energy Management with Hybrid Backup Storage and Vehic](https://doi.org/10.3390/app14177747) |
| 7 | 90.2 | 100 | 100 | 71 | academic | [Review of Battery Energy Storage Systems Modeling in Microgrids with R](https://doi.org/10.3390/en15196967) |
| 13 | 87.9 | 92 | 93 | 79 | academic | [A Multi-Period MILP Framework for Home Energy Management with Battery ](https://doi.org/10.3390/su18199906) |
| 19 | 86.8 | 95 | 93 | 75 | academic | [Distributed Demand Side Management with Battery Storage for Smart Home](https://doi.org/10.3390/su9010120) |
| 20 | 86.5 | 100 | 93 | 71 | academic | [A Review of Battery Energy Storage Optimization in the Built Environme](https://doi.org/10.3390/batteries11050179) |
| 21 | 85.7 | 95 | 73 | 81 | code | [Roving-Ronin/BatteryLedger](https://github.com/Roving-Ronin/BatteryLedger) |

### Subdirectia: home batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 54 | 69.6 | 95 | 61 | 68 | article | [EV And Home Battery Health-Checks Encouraging - SolarQuotes](https://www.solarquotes.com.au/blog/ev-home-battery-health-mb3014/) |
| 159 | 57.0 | 89 | 45 | 40 | forum | [It's okay to “drain” your Powerwall(s) every night. They just charge .](https://www.reddit.com/r/Powerwall/comments/1ekm9ub/psa_its_okay_to_drain_your_powerwalls_every_night/) |
| 212 | 51.8 | 100 | 30 | 40 | forum | [How many years do whole house batteries last and should we be ...](https://www.reddit.com/r/solar/comments/qhl5y4/how_many_years_do_whole_house_batteries_last_and/) |
| 217 | 50.8 | 91 | 30 | 40 | forum | [How risky are home storage batteries? : r/SolarDIY - Reddit](https://www.reddit.com/r/SolarDIY/comments/1w327uq/how_risky_are_home_storage_batteries/) |

### Subdirectia: home battery storage degradation

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 9 | 89.2 | 96 | 95 | 76 | academic | [Lifetime Expectancy of Li-Ion Batteries used for Residential Solar Sto](https://doi.org/10.3390/en13030568) |
| 18 | 87.0 | 100 | 93 | 80 | academic | [Review of Degradation Models of Battery Energy Storage for ... - MDPI](https://www.mdpi.com/1996-1073/19/6/1425) |
| 29 | 83.1 | 100 | 93 | 67 | academic | [A Semi Empirical Approach to a Physically Based Aging Model for Home E](http://arxiv.org/abs/2206.06158v1) |
| 46 | 72.2 | 100 | 49 | 82 | news | [Why Does My Home Battery Lose Capacity So Fast?](https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity) |
| 71 | 66.5 | 92 | 77 | 46 | academic | [Coherently Driven Quantum Harmonic Oscillator Battery](http://arxiv.org/abs/2401.07238v1) |
| 72 | 66.5 | 100 | 40 | 80 | article | [Mixing Old and New Batteries in Parallel: Risks and Alternatives](https://www.wattbuild.com/blog/mixing-old-new-batteries-parallel) |
| 93 | 63.3 | 100 | 32 | 80 | article | [Solar Battery Degradation: Why It Happens and How to Slow It](https://voltxenergy.com.au/blogs/blog/solar-battery-degradation?srsltid=AY6E9638YFU8vR4kIb89AQs4uWOH3tgpX6Z2WAMHBLoVTTuy2RLfRHM4) |
| 96 | 63.2 | 100 | 41 | 71 | article | [How Home Batteries Degrade Over Time (And Why Warranties Can Be Mislea](https://www.reinnovations.org/post/how-home-batteries-degrade-over-time-and-why-warranties-can-be-misleading) |

### Subdirectia: lithium ion batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 96.9 | 100 | 100 | 75 | academic | [Battery Technologies for Grid-Level Large-Scale Electrical Energy Stor](https://doi.org/10.1007/s12209-019-00231-w) |
| 2 | 94.5 | 100 | 100 | 75 | academic | [Second-Life Electric Vehicle Batteries for Home Photovoltaic Systems: ](https://doi.org/10.3390/en17102345) |
| 8 | 89.6 | 100 | 96 | 73 | academic | [Cost of Battery Storage: A Catalyst for Electric Vehicle (EV) Adoption](https://doi.org/10.36838/v6i8.15) |
| 11 | 88.4 | 100 | 99 | 72 | academic | [Physics-informed neural network for lithium-ion battery degradation st](https://doi.org/10.1038/s41467-024-48779-z) |
| 12 | 88.3 | 100 | 93 | 71 | academic | [Powering the Future: A Comprehensive Review of Battery Energy Storage ](https://doi.org/10.3390/en16176344) |
| 14 | 87.5 | 100 | 93 | 72 | academic | [Second-Life Batteries: A Review on Power Grid Applications, Degradatio](https://doi.org/10.3390/batteries9120571) |
| 16 | 87.2 | 100 | 96 | 72 | academic | [Advances in Battery Technologies for Next-Generation Energy Storage Sy](https://doi.org/10.3390/electronics15030690) |
| 17 | 87.2 | 100 | 97 | 71 | academic | [Degradation in lithium ion battery current collectors](https://doi.org/10.1088/2515-7655/ac0c04) |

### Subdirectia: lithium iron phosphate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 23 | 84.8 | 93 | 93 | 72 | academic | [Degradation mode estimation using reconstructed open circuit voltage c](https://arxiv.org/pdf/2411.08025.pdf) |
| 65 | 67.8 | 80 | 87 | 47 | academic | [Degradation mode estimation using reconstructed open circuit voltage c](https://doi.org/10.48550/arXiv.2411.08025) |

### Subdirectia: solar batteries

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 91.5 | 94 | 100 | 77 | academic | [Comparative Analysis of Degradation Assessment of Battery Energy ...](https://www.mdpi.com/1996-1073/14/12/3600) |
| 10 | 88.6 | 93 | 95 | 79 | academic | [Energy Loss Savings Using Direct Current Distribution in a Residential](https://doi.org/10.3390/en16031131) |
| 34 | 81.4 | 100 | 73 | 77 | report | [WRAP-techno-economic-analysis-viability-residential-photovoltaic ...](https://wrap.warwick.ac.uk/id/eprint/91708/1/WRAP-techno-economic-analysis-viability-residential-photovoltaic-systems-Uddin-2017.pdf) |
| 43 | 73.6 | 100 | 63 | 76 | article | [The Battery Storage Delusion: Utility-Scale Batteries Are No Silver ..](https://energyanalytics.org/research/the-battery-storage-delusion) |
| 47 | 72.0 | 100 | 44 | 83 | article | [Sigenergy Battery Review 2026 \| Installer Verdict - Lumos Energy](https://lumos-energy.co.uk/givenergy-battery-review/) |
| 49 | 71.2 | 100 | 50 | 81 | article | [Home battery backup without solar: Is it worth it? - EnergySage](https://www.energysage.com/energy-storage/home-battery-backup-without-solar-is-it-worth-it/) |
| 56 | 69.5 | 95 | 46 | 79 | article | [How Home Battery Storage Works: UK Solar Context — STS](https://solar-tech-support.co.uk/guides/how-battery-storage-works/) |
| 57 | 69.3 | 100 | 45 | 79 | article | [How Long Do Solar Batteries Last? Here's What to Expect - EcoFlow](https://www.ecoflow.com/uk/blog/how-long-do-solar-batteries-last) |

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

- Origine [S12]: [S186] derived_from [S12] (38% din text apare si in sursa mai veche); [S186] derived_from [S202] (49% din text apare si in sursa mai veche); [S186] derived_from [S229] (41% din text apare si in sursa mai veche); [S202] derived_from [S12] (40% din text apare si in sursa mai veche); [S229] derived_from [S202] (40% din text apare si in sursa mai veche); [S326] derived_from [S51] (36% din text apare si in sursa mai veche); [S326] derived_from [S186] (38% din text apare si in sursa mai veche); [S326] derived_from [S202] (42% din text apare si in sursa mai veche)
- Origine [S14]: [S53] duplicate_of [S14] (text identic)
- Origine [S61]: [S70] duplicate_of [S61] (text identic); [S373] duplicate_of [S61] (text identic)
- Origine [S93]: [S315] duplicate_of [S93] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (23): home battery storage degradation / recomandari, home battery storage degradation / experiente directe, lithium ion batteries / recomandari, lithium ion batteries / experiente directe, battery energy storage / experiente directe, lithium iron phosphate / privire generala, lithium iron phosphate / recomandari, lithium iron phosphate / experiente directe, lithium iron phosphate / opinii profesionale, lithium iron phosphate / critici, lithium iron phosphate / comparatii, lithium iron phosphate / dovezi/date, solar batteries / recomandari, solar batteries / experiente directe, solar batteries / critici, batteries degrade / recomandari, batteries degrade / experiente directe, home batteries / privire generala, home batteries / recomandari, home batteries / experiente directe.
- Motoare/canale care au refuzat cereri: semantic scholar (16x), duckduckgo (12x), bing news (7x), http_429 (3x)
- 109 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'http_403': 41, 'politica_platformei': 29, 'text_scurt': 16, 'robots_disallowed': 15, 'fara_text': 6, 'pdf_invalid: cryptography>=3.1 is required for AES algorithm': 1, 'blocked_network': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
