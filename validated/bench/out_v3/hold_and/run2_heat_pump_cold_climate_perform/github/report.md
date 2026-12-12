# Raport de cercetare #2: heat pump cold climate performance

- Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/109 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 695 |
|   din cautari | 695 |
|   din snowballing | 0 |
| surse distincte | 349 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 282 |
| extrase (complet / partial / esuat / omis) | 106 / 8 / 80 / 56 |
| analizate (evaluate pe grila) | 239 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 109 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 67, content:irelevant_continut: 4, dedup:duplicat_exact: 3, dedup:aproape_identic: 2, dedup:redundant_semantic: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| heat pump cold climate performance | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 8ind/8conc | OK 3ind/3conc | OK 10ind/10conc | OK 3ind/3conc |
| heat pumps | OK 7ind/7conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 3ind/3conc | OK 9ind/9conc | OK 14ind/14conc | OK 6ind/6conc |
| air source | OK 3ind/3conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 4ind/4conc | LIPSA 0ind/0conc | OK 5ind/5conc | OK 3ind/3conc |
| cold climates | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| pumps perform | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc |
| efficiency | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 9ind/9conc | OK 5ind/5conc | OK 11ind/11conc | OK 4ind/4conc |
| pumps built | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 2 | 82.2 | 97 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 3 | 75.5 | 94 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 4 | 73.2 | 91 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 5 | 70.9 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 6 | 70.6 | 95 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 7 | 68.1 | 93 | 48 | 75 | article | [Cold Climate Heat Pumps: Everything You Need to Know](https://www.trane.com/residential/en/resources/blog/cold-climate-heat-pumps-everything-you-need-to-know/) |
| 8 | 67.5 | 75 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 9 | 67.3 | 91 | 66 | 58 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge Field ..](https://www.pnnl.gov/publications/performance-results-doe-cold-climate-heat-pump-challenge-field-validation) |
| 10 | 67.3 | 74 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 11 | 66.9 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 12 | 66.6 | 74 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 13 | 66.5 | 100 | 56 | 40 | article | [Cold-Climate Heat Pumps at 5°F and Below: Real Performance Expectation](https://nuwattenergy.com/en/heat-pump-guide/cold-climate-performance) |
| 14 | 66.3 | 86 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 15 | 66.2 | 94 | 71 | 37 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](http://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=11283818) |
| 16 | 65.4 | 93 | 69 | 40 | academic | [Performance and viability of air source heat pumps for residential hea](http://hdl.handle.net/11122/15988) |
| 17 | 64.8 | 85 | 65 | 68 | article | [Cold Climate Heat Pump Specifications and Performance Reporting ...](https://building-performance.org/bpa-journal/cold-climate-heat-pump-specifications-and-performance-reporting-forging-new-frontiers/) |
| 18 | 63.1 | 83 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 19 | 63.0 | 94 | 40 | 65 | article | [Cold Climate Heat Pump Guide - Heat Pump Network](https://heatpumpnetwork.com/learn/cold-climate-heat-pump-guide) |
| 20 | 62.2 | 99 | 63 | 19 | academic | [Evaluation of Cold Climate Heat Pump Performance in Commercial Buildin](https://doi.org/10.63044/w26kan116) |
| 21 | 62.0 | 77 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 22 | 60.9 | 100 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |
| 23 | 60.9 | 100 | 59 | 19 | academic | [Influence of control strategy on the energetic performance of an air s](https://oadoi.org/10.1016/j.renene.2025.122682) |
| 24 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Heat Pump Evaluation](https://doi.org/10.2172/1905425) |
| 25 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Ductless Heat Pump Performance](https://doi.org/10.1080/01998595.2013.10642764) |
| 26 | 60.6 | 80 | 73 | 61 | academic | [Combined building integrated photovoltaic-thermal collector with air s](https://doi.org/10.32920/ryerson.14640816) |
| 27 | 60.5 | 100 | 59 | 19 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](https://oadoi.org/10.1109/icrera66237.2025.11283818) |
| 28 | 60.0 | 77 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 29 | 59.9 | 99 | 59 | 19 | academic | [Performance Analysis of a Novel Solar Assisted Ground Source Heat Pump](https://doi.org/10.2139/ssrn.4763602) |
| 30 | 59.9 | 90 | 33 | 75 | article | [Cold Climate Heat Pump Systems \| Efficient Heating in Extreme Weather](https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/cold-climate-heat-pump/) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 13 | 66.5 | 100 | 56 | 40 | article | [Cold-Climate Heat Pumps at 5°F and Below: Real Performance Expectation](https://nuwattenergy.com/en/heat-pump-guide/cold-climate-performance) |
| 22 | 60.9 | 100 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |
| 23 | 60.9 | 100 | 59 | 19 | academic | [Influence of control strategy on the energetic performance of an air s](https://oadoi.org/10.1016/j.renene.2025.122682) |
| 24 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Heat Pump Evaluation](https://doi.org/10.2172/1905425) |
| 25 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Ductless Heat Pump Performance](https://doi.org/10.1080/01998595.2013.10642764) |
| 27 | 60.5 | 100 | 59 | 19 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](https://oadoi.org/10.1109/icrera66237.2025.11283818) |
| 20 | 62.2 | 99 | 63 | 19 | academic | [Evaluation of Cold Climate Heat Pump Performance in Commercial Buildin](https://doi.org/10.63044/w26kan116) |
| 29 | 59.9 | 99 | 59 | 19 | academic | [Performance Analysis of a Novel Solar Assisted Ground Source Heat Pump](https://doi.org/10.2139/ssrn.4763602) |
| 45 | 54.9 | 99 | 30 | 40 | forum | [US manufacturer releases cold climate heat pump. Rheem has ... - Reddi](https://www.reddit.com/r/energy/comments/12r2oik/us_manufacturer_releases_cold_climate_heat_pump/) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 10 | 67.3 | 74 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 5 | 70.9 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 12 | 66.6 | 74 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 34 | 58.9 | 70 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 66 | 49.6 | 58 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 8 | 67.5 | 75 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 53 | 52.4 | 61 | 93 | 79 | academic | [A Study on Electric Vehicle Heat Pump Systems in Cold Climates](https://doi.org/10.3390/en9110881) |
| 73 | 49.0 | 59 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 54 | 52.4 | 64 | 88 | 73 | academic | [Adaptation of Heat Pump Operation to Cold Climate Conditions](https://doi.org/10.29227/im-2024-02-17) |
| 32 | 59.4 | 74 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates 2021 ](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 11 | 66.9 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 52 | 53.2 | 80 | 32 | 84 | article | [Best Cold-Climate Heat Pumps (2026): 8 Models Compared With Real Costs](https://homeenergygeek.com/articles/best-cold-climate-heat-pumps-2026) |
| 56 | 52.3 | 74 | 47 | 82 | article | [Cold Climate Heat Pump Performance Data 2026 \| EnergyBS](https://energybs.com/green-living/hvac/cold-climate-heat-pump-performance-data/) |
| 14 | 66.3 | 86 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 4 | 73.2 | 91 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 18 | 63.1 | 83 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 41 | 57.1 | 79 | 49 | 81 | article | [Heat Pumps in Cold Climates: What the 2026 Data Actually Shows](https://climate-build.com/blog/heat-pumps-in-cold-climates-what-the-2026-data-actually-shows/) |
| 8 | 67.5 | 75 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 53 | 52.4 | 61 | 93 | 79 | academic | [A Study on Electric Vehicle Heat Pump Systems in Cold Climates](https://doi.org/10.3390/en9110881) |
| 75 | 48.3 | 64 | 81 | 79 | academic | [Cost-Optimized Cold Climate Heat Pump Development and Field Test](https://doi.org/10.2172/1814297) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 70.9 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 8 | 67.5 | 75 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 10 | 67.3 | 74 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 12 | 66.6 | 74 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 15 | 66.2 | 94 | 71 | 37 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](http://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=11283818) |
| 16 | 65.4 | 93 | 69 | 40 | academic | [Performance and viability of air source heat pumps for residential hea](http://hdl.handle.net/11122/15988) |
| 20 | 62.2 | 99 | 63 | 19 | academic | [Evaluation of Cold Climate Heat Pump Performance in Commercial Buildin](https://doi.org/10.63044/w26kan116) |
| 22 | 60.9 | 100 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 75.5 | 94 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 4 | 73.2 | 91 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 6 | 70.6 | 95 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 7 | 68.1 | 93 | 48 | 75 | article | [Cold Climate Heat Pumps: Everything You Need to Know](https://www.trane.com/residential/en/resources/blog/cold-climate-heat-pumps-everything-you-need-to-know/) |
| 11 | 66.9 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 13 | 66.5 | 100 | 56 | 40 | article | [Cold-Climate Heat Pumps at 5°F and Below: Real Performance Expectation](https://nuwattenergy.com/en/heat-pump-guide/cold-climate-performance) |
| 14 | 66.3 | 86 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 17 | 64.8 | 85 | 65 | 68 | article | [Cold Climate Heat Pump Specifications and Performance Reporting ...](https://building-performance.org/bpa-journal/cold-climate-heat-pump-specifications-and-performance-reporting-forging-new-frontiers/) |

### Categoria: commercial

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 50 | 53.9 | 94 | 17 | 62 | commercial | [Cold Climate Heat Pump Systems \| Efficient Heating in Freezing Weather](https://www.bryant.com/en/us/products/heat-pumps/cold-climate-heat-pump/) |
| 55 | 52.3 | 95 | 20 | 67 | commercial | [Cold Climate Heat Pump \| Heating in Extreme Cold Weather - Carrier](https://www.carrier.com/residential/en/ca/products/heat-pumps/cold-climate-heat-pump/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 9 | 67.3 | 91 | 66 | 58 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge Field ..](https://www.pnnl.gov/publications/performance-results-doe-cold-climate-heat-pump-challenge-field-validation) |
| 28 | 60.0 | 77 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 32 | 59.4 | 74 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates 2021 ](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |
| 39 | 57.2 | 75 | 80 | 59 | docs | [Field Validation of Innovative Air-Source Heat Pumps for Cold-Climate ](https://www.osti.gov/biblio/2000471) |
| 58 | 51.9 | 79 | 60 | 54 | docs | [Residential Cold Climate Heat Pump Challenge - Department of Energy](https://www.energy.gov/cmei/buildings/residential-cold-climate-heat-pump-challenge) |
| 63 | 50.1 | 68 | 74 | 65 | docs | [Heat Pump Equipment Key Product Criteria - ENERGY STAR](https://www.energystar.gov/products/air_source_heat_pumps/key-product-criteria) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 45 | 54.9 | 99 | 30 | 40 | forum | [US manufacturer releases cold climate heat pump. Rheem has ... - Reddi](https://www.reddit.com/r/energy/comments/12r2oik/us_manufacturer_releases_cold_climate_heat_pump/) |
| 71 | 49.1 | 92 | 29 | 40 | forum | [SEEKING ADVICE Cold Climate Heat Pump 2024 models - Reddit](https://www.reddit.com/r/heatpumps/comments/1cb85cj/seeking_advice_cold_climate_heat_pump_2024_models/) |
| 76 | 48.1 | 90 | 30 | 40 | forum | [I wrote a buyers guide to cold climate heat pumps - Reddit](https://www.reddit.com/r/heatpumps/comments/176bakp/i_wrote_a_buyers_guide_to_cold_climate_heat_pumps/) |
| 90 | 45.0 | 90 | 27 | 34 | forum | [Cold Climate Heat pump, Fujitsu Vs Mitsubishi Vs Carrier](https://www.reddit.com/r/heatpumps/comments/1ddmmss/cold_climate_heat_pump_fujitsu_vs_mitsubishi_vs/) |
| 91 | 43.8 | 85 | 29 | 40 | forum | [Air-source heat pump for harsh, cold climates. Carrier will ... - Redd](https://www.reddit.com/r/energy/comments/ynu0np/airsource_heat_pump_for_harsh_cold_climates/) |
| 92 | 43.8 | 88 | 27 | 34 | forum | [Heat pump performance in cold temperatures? : r/heatpumps - Reddit](https://www.reddit.com/r/heatpumps/comments/tttl4k/heat_pump_performance_in_cold_temperatures/) |
| 102 | 41.6 | 75 | 44 | 40 | forum | [How do Heat Pump systems perform in very cold climates (Boston)?](https://www.reddit.com/r/hvacadvice/comments/18iedbe/how_do_heat_pump_systems_perform_in_very_cold/) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 82.2 | 97 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 21 | 62.0 | 77 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 64 | 50.1 | 68 | 73 | 75 | report | [PDF Detailed Air-Source Heat Pump Evaluation for Very Cold Climates](https://www.energy.gov/sites/default/files/2024-11/bto-peer-2024_32264-detailed-air-source-hp-evaluation-for-very-cold-climates-munk.pdf) |
| 68 | 49.4 | 71 | 63 | 73 | report | [PDF Performance Results from DOE Cold Climate Heat Pump Challenge Fiel](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-37127.pdf) |
| 72 | 49.0 | 71 | 67 | 66 | report | [PDF Air Source Heat Pumps in Cold Climates - Department of Energy](https://www.energy.gov/sites/default/files/2021-09/2-Tom-ASHP.pdf) |
| 77 | 48.0 | 63 | 79 | 74 | report | [A Review of Recent Residential Heat Pump Systems and Applications in .](https://www.osti.gov/servlets/purl/1976056) |
| 78 | 47.9 | 78 | 45 | 71 | report | [PDF Residential Cold- Climate Heat Pump Technology Challenge](https://www.energy.gov/sites/default/files/2021-10/DOE%20CCHP%20Tech%20Challenge%20Fact%20Sheet%2010-28-2021%20v2.pdf) |
| 95 | 42.9 | 66 | 47 | 70 | report | [PDF NEEA Cold Climate DHP Specification and Recommendations 2](https://neea.org/wp-content/uploads/2025/03/NEEA-Cold-Climate-DHP-Spec-and-Recommendations.pdf) |

### Subdirectia: air source

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 73.2 | 91 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 10 | 67.3 | 74 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 15 | 66.2 | 94 | 71 | 37 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](http://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=11283818) |
| 22 | 60.9 | 100 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |
| 23 | 60.9 | 100 | 59 | 19 | academic | [Influence of control strategy on the energetic performance of an air s](https://oadoi.org/10.1016/j.renene.2025.122682) |
| 26 | 60.6 | 80 | 73 | 61 | academic | [Combined building integrated photovoltaic-thermal collector with air s](https://doi.org/10.32920/ryerson.14640816) |
| 27 | 60.5 | 100 | 59 | 19 | academic | [Performance Analysis of Enhanced Vapor Injection Air-Source Heat Pumps](https://oadoi.org/10.1109/icrera66237.2025.11283818) |
| 29 | 59.9 | 99 | 59 | 19 | academic | [Performance Analysis of a Novel Solar Assisted Ground Source Heat Pump](https://doi.org/10.2139/ssrn.4763602) |

### Subdirectia: cold climates

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 24 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Heat Pump Evaluation](https://doi.org/10.2172/1905425) |
| 40 | 57.1 | 96 | 59 | 19 | academic | [An analysis of solar assisted ground source heat pumps in cold climate](https://doi.org/10.1016/j.enconman.2015.10.016) |
| 43 | 56.1 | 94 | 59 | 19 | academic | [Cold Climate EcoSnap Heat Pump Evaluation: Laboratory Study](https://doi.org/10.66816/tp6530082) |
| 93 | 43.2 | 89 | 24 | 33 | article | [Your 2026 Cold Climate Heat Pump Buying Guide: Costs & Types - Moderni](https://modernize.com/hvac/heating-repair-installation/heat-pump/cold-climate) |

### Subdirectia: efficiency

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 25 | 60.9 | 100 | 59 | 19 | academic | [Cold Climate Ductless Heat Pump Performance](https://doi.org/10.1080/01998595.2013.10642764) |
| 34 | 58.9 | 70 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 55 | 52.3 | 95 | 20 | 67 | commercial | [Cold Climate Heat Pump \| Heating in Extreme Cold Weather - Carrier](https://www.carrier.com/residential/en/ca/products/heat-pumps/cold-climate-heat-pump/) |
| 74 | 48.4 | 85 | 59 | 19 | academic | [Thermal Performance of a Solar-Assisted Slinky Foundation Heat Exchang](https://doi.org/10.2139/ssrn.4888888) |
| 81 | 47.2 | 83 | 59 | 19 | academic | [Seasonal Performance Simulation of a Gas-Fired Chemisorption Heat Pump](https://oadoi.org/10.26868/25746308.2020.c041) |

### Subdirectia: heat pump cold climate performance

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 32 | 59.4 | 74 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates 2021 ](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |
| 37 | 58.3 | 87 | 51 | 57 | article | [Can Heat Pumps Actually Work in Cold Climates?](https://www.consumerreports.org/heat-pumps/can-heat-pumps-actually-work-in-cold-climates-a4929629430/) |
| 70 | 49.2 | 80 | 59 | 36 | academic | [Cold climate air source heat pumps: Industry progress and thermodynami](https://www.sciencedirect.com/science/article/pii/S1364032123005968) |
| 82 | 46.8 | 59 | 85 | 71 | academic | [Frost/Defrost Models for Air-Source Heat Pumps with Retained Water Ref](http://arxiv.org/abs/2412.00017v1) |
| 89 | 45.2 | 79 | 63 | 19 | academic | [Cold climate air source heat pumps: Industry progress and thermodynami](https://doi.org/10.1016/j.rser.2023.113739) |
| 106 | 41.2 | 80 | 59 | 36 | academic | [Cold climate air source heat pumps: Industry progress and thermodynami](https://www.sciencedirect.com/science/article/abs/pii/S1364032123005968) |

### Subdirectia: heat pumps

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 2 | 82.2 | 97 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 3 | 75.5 | 94 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 5 | 70.9 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 6 | 70.6 | 95 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 7 | 68.1 | 93 | 48 | 75 | article | [Cold Climate Heat Pumps: Everything You Need to Know](https://www.trane.com/residential/en/resources/blog/cold-climate-heat-pumps-everything-you-need-to-know/) |
| 8 | 67.5 | 75 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 9 | 67.3 | 91 | 66 | 58 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge Field ..](https://www.pnnl.gov/publications/performance-results-doe-cold-climate-heat-pump-challenge-field-validation) |

### Subdirectia: pumps perform

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 99 | 42.5 | 77 | 59 | 19 | academic | [Performance improvement of vapor-injection heat pump system by employi](https://doi.org/10.1016/j.energy.2020.119636) |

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

- Origine [S319]: [S319] derived_from [S354] (98% din text apare si in sursa mai veche); [S319] derived_from [S386] (100% din text apare si in sursa mai veche); [S319] derived_from [S437] (88% din text apare si in sursa mai veche); [S386] near_duplicate_of [S354] (jaccard=0.88); [S437] derived_from [S354] (89% din text apare si in sursa mai veche); [S481] duplicate_of [S319] (text identic)
- Origine [S385]: [S431] derived_from [S385] (100% din text apare si in sursa mai veche)
- Origine [S425]: [S556] duplicate_of [S425] (text identic)
- Origine [S435]: [S550] near_duplicate_of [S435] (jaccard=0.84)
- Origine [S599]: [S600] duplicate_of [S599] (text identic)
- Origine [S601]: [S602] semantic_duplicate_of [S601] (100% din pasaje au echivalent); [S605] semantic_duplicate_of [S601] (100% din pasaje au echivalent)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (32): heat pump cold climate performance / privire generala, heat pump cold climate performance / recomandari, heat pump cold climate performance / experiente directe, heat pumps / recomandari, heat pumps / experiente directe, air source / recomandari, air source / experiente directe, air source / critici, cold climates / privire generala, cold climates / recomandari, cold climates / experiente directe, cold climates / opinii profesionale, cold climates / critici, cold climates / comparatii, cold climates / dovezi/date, pumps perform / privire generala, pumps perform / recomandari, pumps perform / experiente directe, pumps perform / opinii profesionale, pumps perform / critici.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 3222 seconds before retrying this channel.\"}"}.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:github", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 2589 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (12x), semantic scholar (11x), http_429 (4x), bing news (2x)
- 144 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 56, 'http_403': 44, 'fara_text': 24, 'text_scurt': 8, 'robots_disallowed': 5, 'http_402': 2, 'http_451': 1, 'timeout': 1, 'blocked_network': 1, 'http_500': 1, 'too_large': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Relevanta conceptuala a folosit fallback-ul lexical (fara model de embeddings): mai aproape de potrivirea pe cuvinte.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
