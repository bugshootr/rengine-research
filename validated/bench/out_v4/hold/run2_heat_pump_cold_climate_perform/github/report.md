# Raport de cercetare #2: heat pump cold climate performance

- Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/136 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 659 |
|   din cautari | 659 |
|   din snowballing | 0 |
| surse distincte | 352 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 341 |
| extrase (complet / partial / esuat / omis) | 124 / 8 / 61 / 57 |
| analizate (evaluate pe grila) | 238 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 136 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:gunoi_fragment: 11, dedup:redundant_semantic: 3, content:gunoi_continut: 3, dedup:aproape_identic: 3, dedup:duplicat_exact: 3

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| heat pump cold climate performance | slab 1ind/1conc | LIPSA 0ind/0conc | slab 1ind/1conc | OK 3ind/3conc | OK 3ind/2conc | slab 2ind/2conc | LIPSA 0ind/0conc |
| climate heat pumps | OK 4ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | slab 2ind/2conc | OK 7ind/7conc | OK 4ind/4conc |
| cold climates | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| air source heat | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | slab 2ind/2conc | LIPSA 0ind/0conc |
| heating capacity | OK 14ind/5conc | slab 2ind/2conc | OK 4ind/4conc | OK 17ind/14conc | OK 15ind/10conc | OK 34ind/23conc | OK 14ind/10conc |
| outdoor temperatures | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | slab 1ind/1conc | OK 3ind/3conc | LIPSA 0ind/0conc |
| heat pump technology | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | slab 2ind/2conc | slab 2ind/2conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 85.8 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 2 | 83.7 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 3 | 81.4 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 4 | 81.2 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 5 | 78.6 | 88 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 6 | 77.1 | 99 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 7 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 8 | 73.8 | 92 | 81 | 79 | academic | [Cost-Optimized Cold Climate Heat Pump Development and Field Test](https://doi.org/10.2172/1814297) |
| 9 | 73.4 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 91 | 79 | 79 | academic | [High-efficiency Commercial Cold Climate Heat Pump](https://doi.org/10.2172/1213042) |
| 11 | 72.5 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |
| 12 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 13 | 72.3 | 86 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 14 | 71.8 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 16 | 70.9 | 85 | 93 | 79 | academic | [Integrated thermal management strategies for electric vehicles: a syst](https://oadoi.org/10.1007/s10973-026-15364-z) |
| 17 | 70.0 | 97 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 18 | 69.2 | 100 | 64 | 68 | article | [Do heat pumps work in cold climates? - EnergySage](https://www.energysage.com/heat-pumps/heat-pumps-cold-climates/) |
| 19 | 69.0 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 20 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 22 | 68.5 | 89 | 79 | 74 | report | [A Review of Recent Residential Heat Pump Systems and Applications in .](https://www.osti.gov/servlets/purl/1976056) |
| 23 | 67.5 | 83 | 93 | 76 | academic | [Energy-Optimal Thermal Management of Heat-Pump Battery Electric Vehicl](http://arxiv.org/abs/2605.29104v1) |
| 24 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 25 | 65.7 | 98 | 51 | 72 | article | [Heat Pumps: A Practical Solution for Cold Climates - RMI](https://rmi.org/resources/heat-pumps-a-practical-solution-for-cold-climates/) |
| 26 | 65.1 | 100 | 48 | 75 | article | [Cold Climate Heat Pumps: Everything You Need to Know](https://www.trane.com/residential/en/resources/blog/cold-climate-heat-pumps-everything-you-need-to-know/) |
| 27 | 64.7 | 95 | 80 | 59 | docs | [Field Validation of Innovative Air-Source Heat Pumps for Cold-Climate ](https://www.osti.gov/biblio/2000471) |
| 28 | 63.6 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 29 | 63.6 | 82 | 85 | 71 | academic | [Frost/Defrost Models for Air-Source Heat Pumps with Retained Water Ref](http://arxiv.org/abs/2412.00017v1) |
| 30 | 63.4 | 77 | 93 | 79 | academic | [Evaluation of Heat Pump Water Heater Performance and Optimization Stra](https://oadoi.org/10.22215/etd/2015-11056) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 12 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 18 | 69.2 | 100 | 64 | 68 | article | [Do heat pumps work in cold climates? - EnergySage](https://www.energysage.com/heat-pumps/heat-pumps-cold-climates/) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 24 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 36 | 61.9 | 100 | 37 | 77 | article | [Do Heat Pumps Work in Cold Climates? What Homeowners Need to Know](https://filterbuy.com/resources/heat-pumps/heat-pumps-basics/do-heat-pumps-work-in-cold-climates/) |
| 39 | 60.9 | 100 | 39 | 72 | article | [Best Cold Climate Heat Pumps of 2025: Top Models for Frigid Conditions](https://www.pump2save.com/articles/best-cold-climate-heat-pumps-of-2025-top-models-for-frigid-conditions/) |
| 42 | 60.4 | 100 | 51 | 57 | article | [Can Heat Pumps Actually Work in Cold Climates?](https://www.consumerreports.org/heat-pumps/can-heat-pumps-actually-work-in-cold-climates-a4929629430/) |
| 44 | 59.3 | 100 | 33 | 75 | article | [Cold Climate Heat Pump Systems \| Efficient Heating in Extreme Weather](https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/cold-climate-heat-pump/) |
| 45 | 59.0 | 100 | 36 | 71 | article | [Cold Climate Heat Pump vs Heat Pump: Which HVAC System Is Better?](https://hvaclaboratory.com/article/cold-climate-heat-pump-vs-heat-pump-which-hvac-system-is-better/) |
| 49 | 58.3 | 100 | 59 | 40 | academic | [Coming in from the cold: Heat pump efficiency at low temperatures ...](https://www.sciencedirect.com/science/article/pii/S2542435123003513) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 105 | 46.1 | 58 | 97 | 75 | academic | [Comparative Field Deployment of Reinforcement Learning and Model Predi](http://arxiv.org/abs/2510.01475v2) |
| 13 | 72.3 | 86 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 28 | 63.6 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 9 | 73.4 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 7 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 5 | 78.6 | 88 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 37 | 61.2 | 75 | 93 | 71 | academic | [Data-Driven Domestic Flexible Demand: Observations from experiments in](http://arxiv.org/abs/2407.16475v1) |
| 3 | 81.4 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 11 | 72.5 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |
| 16 | 70.9 | 85 | 93 | 79 | academic | [Integrated thermal management strategies for electric vehicles: a syst](https://oadoi.org/10.1007/s10973-026-15364-z) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 38 | 61.0 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 34 | 62.5 | 93 | 47 | 82 | article | [Cold Climate Heat Pump Performance Data 2026 \| EnergyBS](https://energybs.com/green-living/hvac/cold-climate-heat-pump-performance-data/) |
| 20 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 19 | 69.0 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 35 | 62.5 | 93 | 49 | 81 | article | [Heat Pumps in Cold Climates: What the 2026 Data Actually Shows](https://climate-build.com/blog/heat-pumps-in-cold-climates-what-the-2026-data-actually-shows/) |
| 5 | 78.6 | 88 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 8 | 73.8 | 92 | 81 | 79 | academic | [Cost-Optimized Cold Climate Heat Pump Development and Field Test](https://doi.org/10.2172/1814297) |
| 10 | 72.7 | 91 | 79 | 79 | academic | [High-efficiency Commercial Cold Climate Heat Pump](https://doi.org/10.2172/1213042) |
| 11 | 72.5 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 83.7 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 3 | 81.4 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 4 | 81.2 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 5 | 78.6 | 88 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 7 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 8 | 73.8 | 92 | 81 | 79 | academic | [Cost-Optimized Cold Climate Heat Pump Development and Field Test](https://doi.org/10.2172/1814297) |
| 9 | 73.4 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 91 | 79 | 79 | academic | [High-efficiency Commercial Cold Climate Heat Pump](https://doi.org/10.2172/1213042) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 17 | 70.0 | 97 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 18 | 69.2 | 100 | 64 | 68 | article | [Do heat pumps work in cold climates? - EnergySage](https://www.energysage.com/heat-pumps/heat-pumps-cold-climates/) |
| 19 | 69.0 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 20 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 24 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 25 | 65.7 | 98 | 51 | 72 | article | [Heat Pumps: A Practical Solution for Cold Climates - RMI](https://rmi.org/resources/heat-pumps-a-practical-solution-for-cold-climates/) |

### Categoria: code

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 75 | 52.6 | 80 | 45 | 75 | code | [LincStoel/Crop-Climates](https://github.com/LincStoel/Crop-Climates) |
| 93 | 47.7 | 75 | 48 | 75 | code | [adamjs83/hybrid-climate](https://github.com/adamjs83/hybrid-climate) |
| 111 | 45.3 | 74 | 60 | 59 | code | [jlfwong/hvac-sim-app](https://github.com/jlfwong/hvac-sim-app) |

### Categoria: commercial

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 101 | 46.9 | 100 | 20 | 67 | commercial | [Cold Climate Heat Pump \| Heating in Extreme Cold Weather - Carrier](https://www.carrier.com/residential/en/ca/products/heat-pumps/cold-climate-heat-pump/) |
| 110 | 45.5 | 95 | 17 | 62 | commercial | [Cold Climate Heat Pump Systems \| Efficient Heating in Freezing Weather](https://www.bryant.com/en/us/products/heat-pumps/cold-climate-heat-pump/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 85.8 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 12 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 27 | 64.7 | 95 | 80 | 59 | docs | [Field Validation of Innovative Air-Source Heat Pumps for Cold-Climate ](https://www.osti.gov/biblio/2000471) |
| 31 | 63.2 | 97 | 66 | 58 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge Field ..](https://www.pnnl.gov/publications/performance-results-doe-cold-climate-heat-pump-challenge-field-validation) |
| 32 | 63.1 | 85 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates 2021 ](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |
| 63 | 55.0 | 87 | 67 | 50 | docs | [Air-Source Heat Pumps - ENERGY STAR](https://www.energystar.gov/products/air_source_heat_pumps) |
| 78 | 52.0 | 90 | 71 | 52 | docs | [Cold Climate Air-Source Heat Pumps: An Innovative Technology to Stay .](https://www.energy.gov/cmei/buildings/articles/cold-climate-air-source-heat-pumps-innovative-technology-stay-warm-winter) |
| 100 | 46.9 | 73 | 74 | 65 | docs | [Heat Pump Equipment Key Product Criteria - ENERGY STAR](https://www.energystar.gov/products/air_source_heat_pumps/key-product-criteria) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 113 | 45.2 | 89 | 44 | 40 | forum | [How do Heat Pump systems perform in very cold climates (Boston)?](https://www.reddit.com/r/hvacadvice/comments/18iedbe/how_do_heat_pump_systems_perform_in_very_cold/) |
| 119 | 43.9 | 92 | 30 | 40 | forum | [Your take on cold climate heat pumps? : r/heatpumps - Reddit](https://www.reddit.com/r/heatpumps/comments/15d33vj/your_take_on_cold_climate_heat_pumps/) |
| 120 | 43.8 | 94 | 30 | 40 | forum | [I wrote a buyers guide to cold climate heat pumps - Reddit](https://www.reddit.com/r/heatpumps/comments/176bakp/i_wrote_a_buyers_guide_to_cold_climate_heat_pumps/) |
| 122 | 43.1 | 85 | 42 | 40 | forum | [Heat pumps and cold climate : r/heatpumps](https://www.reddit.com/r/heatpumps/comments/1nmuzv1/heat_pumps_and_cold_climate/) |
| 123 | 43.1 | 95 | 29 | 40 | forum | [SEEKING ADVICE Cold Climate Heat Pump 2024 models - Reddit](https://www.reddit.com/r/heatpumps/comments/1cb85cj/seeking_advice_cold_climate_heat_pump_2024_models/) |
| 125 | 43.0 | 95 | 29 | 40 | forum | [Air-source heat pump for harsh, cold climates. Carrier will ... - Redd](https://www.reddit.com/r/energy/comments/ynu0np/airsource_heat_pump_for_harsh_cold_climates/) |
| 128 | 41.4 | 93 | 29 | 40 | forum | [Heat pumps do work in the cold — Americans just don't know ... - Reddi](https://www.reddit.com/r/energy/comments/uls3gh/heat_pumps_do_work_in_the_cold_americans_just/) |
| 129 | 41.3 | 92 | 28 | 40 | forum | [Cold Climate Heat Pump vs 96% natural gas forced air](https://www.reddit.com/r/hvacadvice/comments/q6tppc/cold_climate_heat_pump_vs_96_natural_gas_forced/) |

### Categoria: news

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 61 | 55.5 | 92 | 43 | 71 | news | [Curious Nature: Heat pumps: They're cooler than you think](https://www.vaildaily.com/news/curious-nature-heat-pumps-theyre-cooler-than-you-think/) |
| 70 | 54.0 | 93 | 50 | 55 | news | [Don't Believe the Biggest Myth About Heat Pumps \| WIRED](https://www.wired.com/story/myth-heat-pumps-cold-weather-freezing-subzero/) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 77.1 | 99 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 14 | 71.8 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 22 | 68.5 | 89 | 79 | 74 | report | [A Review of Recent Residential Heat Pump Systems and Applications in .](https://www.osti.gov/servlets/purl/1976056) |
| 41 | 60.5 | 94 | 47 | 70 | report | [PDF NEEA Cold Climate DHP Specification and Recommendations 2](https://neea.org/wp-content/uploads/2025/03/NEEA-Cold-Climate-DHP-Spec-and-Recommendations.pdf) |
| 55 | 56.4 | 96 | 45 | 71 | report | [PDF Residential Cold- Climate Heat Pump Technology Challenge](https://www.energy.gov/sites/default/files/2021-10/DOE%20CCHP%20Tech%20Challenge%20Fact%20Sheet%2010-28-2021%20v2.pdf) |
| 73 | 53.0 | 84 | 55 | 70 | report | [PDF Performance Assessment of High Efficiency Variable Speed Air-Sourc](https://docs.nlr.gov/docs/fy22osti/80802.pdf) |
| 108 | 45.6 | 77 | 63 | 72 | report | [PDF DOE Cold Climate Heat Pump Challenge Field Validation](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-35724.pdf) |

### Subdirectia: air source heat

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 23 | 67.5 | 83 | 93 | 76 | academic | [Energy-Optimal Thermal Management of Heat-Pump Battery Electric Vehicl](http://arxiv.org/abs/2605.29104v1) |
| 46 | 58.7 | 93 | 38 | 79 | article | [Why Large Air-to-Water Heat Pumps Struggle in Cold Climates and How ..](https://apav.com/why-large-air-to-water-heat-pumps-struggle-in-cold-climates-and-how-trans-critical-co%E2%82%82-addresses-these-challenges/) |
| 69 | 54.1 | 92 | 59 | 19 | academic | [Enhancing dedicated outdoor air system heating performance in cold cli](https://oadoi.org/10.1016/j.enbuild.2025.116052) |
| 77 | 52.2 | 98 | 34 | 71 | article | [Cold Climate Heat Pumps (CCHPs) - Trane®](https://www.trane.com/residential/en/resources/glossary/cold-climate-heat-pump/) |
| 83 | 50.3 | 87 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |
| 87 | 49.4 | 86 | 59 | 19 | academic | [Evaluation of the performance of a ground-source heat-pump system with](https://doi.org/10.1016/j.energy.2010.03.054) |
| 90 | 48.6 | 74 | 73 | 61 | academic | [Combined building integrated photovoltaic-thermal collector with air s](https://doi.org/10.32920/ryerson.14640816) |
| 100 | 46.9 | 73 | 74 | 65 | docs | [Heat Pump Equipment Key Product Criteria - ENERGY STAR](https://www.energystar.gov/products/air_source_heat_pumps/key-product-criteria) |

### Subdirectia: climate heat pumps

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 35 | 62.5 | 93 | 49 | 81 | article | [Heat Pumps in Cold Climates: What the 2026 Data Actually Shows](https://climate-build.com/blog/heat-pumps-in-cold-climates-what-the-2026-data-actually-shows/) |
| 56 | 55.9 | 98 | 59 | 36 | academic | [Cold climate air source heat pumps: Industry progress and thermodynami](https://www.sciencedirect.com/science/article/abs/pii/S1364032123005968) |
| 68 | 54.2 | 85 | 64 | 58 | article | [Heat pump owners to get a break on electric rates to lower winter cost](https://www.bostonglobe.com/2025/08/01/business/heat-pumps-department-of-public-utilities-climate-mass-save-eversource-national-grip/) |
| 86 | 49.5 | 90 | 40 | 58 | article | [The US may be hitting a tipping point for heat pumps](https://grist.org/energy/the-us-may-be-hitting-a-tipping-point-for-heat-pumps/) |
| 115 | 44.5 | 88 | 61 | 56 | docs | [DOE to Partner with Heating Industry to Improve Performance and Energy](https://www.energy.gov/articles/doe-partner-heating-industry-improve-performance-and-energy-efficiency-cold-climate-heat) |
| 129 | 41.3 | 92 | 28 | 40 | forum | [Cold Climate Heat Pump vs 96% natural gas forced air](https://www.reddit.com/r/hvacadvice/comments/q6tppc/cold_climate_heat_pump_vs_96_natural_gas_forced/) |
| 130 | 41.0 | 89 | 30 | 40 | forum | [I wrote a buyers guide to cold climate heat pumps - Reddit](https://www.reddit.com/r/hvacadvice/comments/176jznr/i_wrote_a_buyers_guide_to_cold_climate_heat_pumps/) |

### Subdirectia: cold climates

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 114 | 44.6 | 80 | 59 | 19 | academic | [Cold Climate Heat Pump Evaluation](https://doi.org/10.2172/1905425) |

### Subdirectia: heat pump cold climate performance

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 85.8 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 2 | 83.7 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 3 | 81.4 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 6 | 77.1 | 99 | 85 | 63 | report | [PDF Assessing the Efficiency of Heat Pumps in Cold Climates: A Study .](https://espjeta.org/Volume1-Issue1/JETA-V1I1P108.pdf) |
| 8 | 73.8 | 92 | 81 | 79 | academic | [Cost-Optimized Cold Climate Heat Pump Development and Field Test](https://doi.org/10.2172/1814297) |
| 9 | 73.4 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 91 | 79 | 79 | academic | [High-efficiency Commercial Cold Climate Heat Pump](https://doi.org/10.2172/1213042) |
| 11 | 72.5 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |

### Subdirectia: heat pump technology

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 7 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 13 | 72.3 | 86 | 96 | 77 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates ... - ](https://www.mdpi.com/1996-1073/12/22/4331) |
| 54 | 56.4 | 88 | 56 | 63 | article | [Three-source heat pump system for cold climates](https://www.pv-magazine.com/2026/07/14/three-source-heat-pump-system-for-cold-climates/) |
| 62 | 55.0 | 78 | 77 | 61 | academic | [Impact of climate change on the cost-optimal mix of decentralised heat](http://arxiv.org/abs/1907.04067v4) |
| 73 | 53.0 | 84 | 55 | 70 | report | [PDF Performance Assessment of High Efficiency Variable Speed Air-Sourc](https://docs.nlr.gov/docs/fy22osti/80802.pdf) |
| 93 | 47.7 | 75 | 48 | 75 | code | [adamjs83/hybrid-climate](https://github.com/adamjs83/hybrid-climate) |
| 95 | 47.5 | 71 | 77 | 50 | academic | [Performance of discrete heat engines and heat pumps in finite time](http://arxiv.org/abs/physics/0003007v1) |
| 97 | 47.2 | 83 | 64 | 36 | academic | [Development, modeling, and optimization of ground source heat pump ...](https://www.sciencedirect.com/science/article/pii/S037877882400762X) |

### Subdirectia: heating capacity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 4 | 81.2 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 5 | 78.6 | 88 | 95 | 79 | academic | [High Performance Cold Climate Heat Pump (CCHP) – Final Report](https://doi.org/10.2172/1238262) |
| 14 | 71.8 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 30 | 63.4 | 77 | 93 | 79 | academic | [Evaluation of Heat Pump Water Heater Performance and Optimization Stra](https://oadoi.org/10.22215/etd/2015-11056) |
| 44 | 59.3 | 100 | 33 | 75 | article | [Cold Climate Heat Pump Systems \| Efficient Heating in Extreme Weather](https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/cold-climate-heat-pump/) |
| 50 | 57.6 | 99 | 40 | 65 | article | [Cold Climate Heat Pump Guide - Heat Pump Network](https://heatpumpnetwork.com/learn/cold-climate-heat-pump-guide) |
| 58 | 55.6 | 96 | 59 | 40 | academic | [Cold climate air source heat pumps: Industry progress and thermodynami](https://www.sciencedirect.com/science/article/pii/S1364032123005968) |
| 65 | 54.8 | 95 | 34 | 72 | article | [Cold Climate Heat Pump (CCHP) \| American Standard®](https://www.americanstandardair.com/resources/glossary/cold-climate-heat-pump-cchp/) |

### Subdirectia: outdoor temperatures

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 19 | 69.0 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 38 | 61.0 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 128 | 41.4 | 93 | 29 | 40 | forum | [Heat pumps do work in the cold — Americans just don't know ... - Reddi](https://www.reddit.com/r/energy/comments/uls3gh/heat_pumps_do_work_in_the_cold_americans_just/) |
| 136 | 40.2 | 89 | 29 | 40 | forum | [In cold climate, should I optimize for heat output at low ... - Reddit](https://www.reddit.com/r/heatpumps/comments/11rwp49/in_cold_climate_should_i_optimize_for_heat_output/) |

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

- Origine [S393]: [S396] semantic_duplicate_of [S393] (100% din pasaje au echivalent)
- Origine [S395]: [S395] derived_from [S481] (41% din text apare si in sursa mai veche)
- Origine [S428]: [S428] derived_from [S430] (98% din text apare si in sursa mai veche); [S428] derived_from [S464] (100% din text apare si in sursa mai veche); [S428] derived_from [S509] (88% din text apare si in sursa mai veche); [S464] near_duplicate_of [S430] (jaccard=0.88); [S509] derived_from [S430] (89% din text apare si in sursa mai veche); [S552] duplicate_of [S428] (text identic)
- Origine [S438]: [S523] near_duplicate_of [S438] (jaccard=0.98)
- Origine [S463]: [S503] derived_from [S463] (100% din text apare si in sursa mai veche)
- Origine [S639]: [S640] derived_from [S639] (81% din text apare si in sursa mai veche); [S720] derived_from [S639] (89% din text apare si in sursa mai veche); [S720] derived_from [S640] (86% din text apare si in sursa mai veche); [S723] derived_from [S639] (89% din text apare si in sursa mai veche); [S723] derived_from [S640] (86% din text apare si in sursa mai veche); [S723] near_duplicate_of [S720] (jaccard=0.91)
- Origine [S651]: [S652] duplicate_of [S651] (text identic)
- Origine [S662]: [S663] duplicate_of [S662] (text identic)
- Origine [S664]: [S665] semantic_duplicate_of [S664] (100% din pasaje au echivalent); [S668] semantic_duplicate_of [S664] (100% din pasaje au echivalent)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (36): heat pump cold climate performance / privire generala, heat pump cold climate performance / recomandari, heat pump cold climate performance / experiente directe, heat pump cold climate performance / comparatii, heat pump cold climate performance / dovezi/date, climate heat pumps / recomandari, climate heat pumps / experiente directe, climate heat pumps / opinii profesionale, climate heat pumps / critici, cold climates / privire generala, cold climates / recomandari, cold climates / experiente directe, cold climates / opinii profesionale, cold climates / critici, cold climates / comparatii, cold climates / dovezi/date, air source heat / privire generala, air source heat / recomandari, air source heat / experiente directe, air source heat / opinii profesionale.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:youtube", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 3443 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: google cse (13x), semantic scholar (12x), http_429 (5x), bing news (3x), duckduckgo (1x), blocked_network (1x)
- 126 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 57, 'http_403': 28, 'fara_text': 23, 'text_scurt': 8, 'robots_disallowed': 5, 'blocked_network': 2, 'http_451': 1, 'timeout': 1, 'too_large': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
