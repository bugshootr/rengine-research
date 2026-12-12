# Raport de cercetare #2: heat pump cold climate performance

- Obiectiv: How well do air-source heat pumps perform in cold climates, and what limits their efficiency?
- Stare: **OPRITA (buget): limita de query-uri**
- Finalizata: **NU** (motiv: `budget_queries`, iteratii: 1)
- Validare: **PRELIMINAR: lipseste evaluarea LLM (pasul final de validare). Ruleaza llm-export --task review, apoi llm-import; apoi --task synthesis. — review LLM pe 0/159 surse selectate, 0 concluzii, 0 afirmatii cu citat verificat**
- Motor: research-pipeline 2.0.0, profil `default`

## 1. Palnia rezultatelor

| etapa | numar |
|---|---|
| rezultate brute (total) | 853 |
|   din cautari | 853 |
|   din snowballing | 0 |
| surse distincte | 479 |
|   importate / reutilizate | 0 / 0 |
| trecute de pre-filtrare | 432 |
| extrase (complet / partial / esuat / omis) | 124 / 5 / 78 / 43 |
| analizate (evaluate pe grila) | 240 |
|   evaluate si de LLM | 0 |
| retinute (peste prag) | 159 |
| retinute sub prag (min_retained) | 0 |

Respinse, pe etapa si motiv: pre:irelevant_fragment: 47, content:irelevant_continut: 5, dedup:duplicat_exact: 3, dedup:aproape_identic: 2

## 2. Matricea de acoperire

OK = acoperit; slab = surse putine/neindependente; LIPSA = nimic. `ind` = origini independente, `conc` = grupuri conceptuale distincte. O celula conteaza doar prin pasaje din text care o demonstreaza (sau afirmatii cu citat verificat); pasajele-dovada sunt in `coverage_evidence.csv`.

| subdirectie | privire generala | recomandari | experiente directe | opinii profesionale | critici | comparatii | dovezi/date |
|---|---|---|---|---|---|---|---|
| heat pump cold climate performance | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 4ind/4conc | slab 3ind/1conc | OK 3ind/3conc | LIPSA 0ind/0conc |
| climate heat pumps | OK 5ind/4conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 2ind/2conc | OK 4ind/4conc | OK 11ind/10conc | OK 7ind/7conc |
| air source heat | slab 1ind/1conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | slab 1ind/1conc | LIPSA 0ind/0conc | OK 3ind/3conc | slab 1ind/1conc |
| cold climates | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc |
| heating capacity | OK 13ind/5conc | slab 1ind/1conc | OK 3ind/3conc | OK 16ind/15conc | OK 20ind/16conc | OK 37ind/27conc | OK 15ind/12conc |
| outdoor temperatures | slab 2ind/2conc | LIPSA 0ind/0conc | LIPSA 0ind/0conc | OK 3ind/3conc | slab 2ind/1conc | OK 7ind/7conc | slab 1ind/1conc |
| pumps | slab 2ind/2conc | slab 2ind/2conc | LIPSA 0ind/0conc | OK 3ind/2conc | slab 2ind/2conc | OK 4ind/3conc | LIPSA 0ind/0conc |

## 3. Clasamente

### General (scor final, cu diversitate)

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 87.4 | 91 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 2 | 83.6 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 3 | 81.1 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 4 | 81.0 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 5 | 78.5 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 6 | 77.5 | 98 | 79 | 63 | report | [PDF Air Source Heat Pumps in Very Cold Climates - ashrae.org](https://www.ashrae.org/File%20Library/Conferences/Specialty%20Conferences/Cold%20Climate%202023%20-%20Papers/ASHRAE-D-CCC23-21.pdf) |
| 7 | 75.5 | 92 | 88 | 73 | academic | [Adaptation of Heat Pump Operation to Cold Climate Conditions](https://doi.org/10.29227/im-2024-02-17) |
| 8 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 9 | 73.1 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |
| 11 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 12 | 72.3 | 85 | 97 | 79 | academic | [Integrated thermal management strategies for electric vehicles: a syst](https://oadoi.org/10.1007/s10973-026-15364-z) |
| 13 | 72.0 | 84 | 91 | 79 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates: Evide](https://doi.org/10.3390/en12224331) |
| 14 | 71.9 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 16 | 70.9 | 79 | 96 | 75 | academic | [FEASIBILITY OF GAS ABSORPTION HEAT PUMPS IN COLD CLIMATES](https://hdl.handle.net/10388/17656) |
| 17 | 70.3 | 84 | 91 | 77 | academic | [Performance Analysis of Heat Pump Dryer with Unit-Room in Cold Climate](https://doi.org/10.3390/en12163125) |
| 18 | 70.0 | 97 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 19 | 68.9 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 20 | 68.6 | 95 | 80 | 59 | docs | [Field Validation of Innovative Air-Source Heat Pumps for Cold-Climate ](https://www.osti.gov/biblio/2000471) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 22 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 23 | 68.1 | 100 | 55 | 74 | article | [Best Cold Weather Heat Pumps for Efficient Heating in 2026](https://heaterguides.com/wht-kind-of-heat-pump-works-best-for-cold-weather/) |
| 24 | 67.4 | 83 | 93 | 76 | academic | [Energy-Optimal Thermal Management of Heat-Pump Battery Electric Vehicl](http://arxiv.org/abs/2605.29104v1) |
| 25 | 65.9 | 98 | 51 | 72 | article | [Heat Pumps: A Practical Solution for Cold Climates - RMI.org](http://rmi.org/resources/heat-pumps-a-practical-solution-for-cold-climates/) |
| 26 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 27 | 65.4 | 79 | 93 | 79 | academic | [A Study on Electric Vehicle Heat Pump Systems in Cold Climates](https://doi.org/10.3390/en9110881) |
| 28 | 65.0 | 100 | 48 | 75 | article | [Cold Climate Heat Pumps: Everything You Need to Know - Trane®](https://www.trane.com/residential/en/resources/blog/cold-climate-heat-pumps-everything-you-need-to-know/) |
| 29 | 64.9 | 87 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates ...](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |
| 30 | 64.9 | 100 | 52 | 67 | article | [Can modern heat pumps work efficiently in cold climates?](https://www.isthereconsensus.org/consensus/energy-and-infrastructure/can-modern-heat-pumps-work-efficiently-in-cold-climates) |

### Dupa relevanta

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 11 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 26 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |
| 30 | 64.9 | 100 | 52 | 67 | article | [Can modern heat pumps work efficiently in cold climates?](https://www.isthereconsensus.org/consensus/energy-and-infrastructure/can-modern-heat-pumps-work-efficiently-in-cold-climates) |
| 42 | 61.9 | 100 | 37 | 77 | article | [Do Heat Pumps Work in Cold Climates? What Homeowners Need to Know](https://filterbuy.com/resources/heat-pumps/heat-pumps-basics/do-heat-pumps-work-in-cold-climates/) |
| 46 | 60.9 | 100 | 39 | 72 | article | [Best Cold Climate Heat Pumps of 2025: Top Models for Frigid Conditions](https://www.pump2save.com/articles/best-cold-climate-heat-pumps-of-2025-top-models-for-frigid-conditions/) |
| 48 | 60.6 | 100 | 41 | 69 | article | [Choosing Heat Pumps for Cold Climates: Models and Performance](https://theecoshift.com/cold-climate-heat-pump-models-explained/) |
| 50 | 60.4 | 100 | 51 | 57 | article | [Can Heat Pumps Actually Work in Cold Climates?](https://www.consumerreports.org/heat-pumps/can-heat-pumps-actually-work-in-cold-climates-a4929629430/) |
| 56 | 59.3 | 100 | 33 | 75 | article | [Cold Climate Heat Pump Systems \| Efficient Heating in Extreme Weather](https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/cold-climate-heat-pump/) |
| 61 | 58.3 | 100 | 35 | 70 | article | [How Does a Heat Pump Work in Winter? - Switch Together](https://switchtogether.com/en-us/resource-hub/blog/how-does-a-heat-pump-work-in-winter) |

### Dupa credibilitate

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 87.4 | 91 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 12 | 72.3 | 85 | 97 | 79 | academic | [Integrated thermal management strategies for electric vehicles: a syst](https://oadoi.org/10.1007/s10973-026-15364-z) |
| 16 | 70.9 | 79 | 96 | 75 | academic | [FEASIBILITY OF GAS ABSORPTION HEAT PUMPS IN COLD CLIMATES](https://hdl.handle.net/10388/17656) |
| 34 | 63.6 | 80 | 96 | 69 | academic | [MODELING AND PERFORMANCE EVALUATION OF COLD CLIMATE HEAT PUMP SYSTEMS ](https://oadoi.org/10.13016/yjqd-nzby) |
| 9 | 73.1 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 8 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 44 | 61.2 | 75 | 93 | 71 | academic | [Data-Driven Domestic Flexible Demand: Observations from experiments in](http://arxiv.org/abs/2407.16475v1) |
| 4 | 81.0 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 10 | 72.7 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |
| 24 | 67.4 | 83 | 93 | 76 | academic | [Energy-Optimal Thermal Management of Heat-Pump Battery Electric Vehicl](http://arxiv.org/abs/2605.29104v1) |

### Dupa valoare informationala

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 45 | 60.9 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 54 | 59.4 | 90 | 48 | 82 | article | [Cold Climate Heat Pump Performance Data 2026 \| EnergyBS](https://energybs.com/green-living/hvac/cold-climate-heat-pump-performance-data/) |
| 22 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 31 | 64.2 | 95 | 49 | 82 | article | [Cold Climate Heat Pumps: Mitsubishi Hyper-Heat 100% at 5°F](https://pacificpeakmech.com/insights/heat-pump-cold-weather-performance/) |
| 19 | 68.9 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 39 | 62.5 | 93 | 49 | 81 | article | [Heat Pumps in Cold Climates: What the 2026 Data Actually Shows](https://climate-build.com/blog/heat-pumps-in-cold-climates-what-the-2026-data-actually-shows/) |
| 41 | 62.0 | 91 | 53 | 81 | article | [Cold-Climate Heat Pump Performance — Real Winter Data](https://heatpumpinstallationcanada.ca/learn/cold-climate-heat-pump-performance/) |
| 37 | 63.4 | 93 | 50 | 81 | article | [Cold-Climate Heat Pump Performance: Real Maine Data](https://horizonmaine.com/guides/heat-pump-cold-climate-performance-data/) |
| 67 | 56.7 | 92 | 49 | 81 | article | [Do Mini Splits Work in Cold Weather? Winter Performance Guide (2026)](https://filterbuy.com/heating-cooling/mini-splits/guides/mini-split-in-cold-weather/) |

### Categoria: academic

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 87.4 | 91 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 2 | 83.6 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 3 | 81.1 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 4 | 81.0 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 7 | 75.5 | 92 | 88 | 73 | academic | [Adaptation of Heat Pump Operation to Cold Climate Conditions](https://doi.org/10.29227/im-2024-02-17) |
| 8 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 9 | 73.1 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |

### Categoria: article

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 15 | 71.1 | 100 | 58 | 81 | article | [Cold-Climate Heat Pumps: Winter Performance Guide](https://homeenergyguidehub.com/guides/cold-climate-heat-pumps/) |
| 18 | 70.0 | 97 | 62 | 77 | article | [Cold Climate Heat Pump: Winter Performance \| WattWallet](https://www.watt-wallet.com/guides/cold-climate-heat-pump) |
| 19 | 68.9 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 21 | 68.6 | 100 | 56 | 74 | article | [Heat Pumps in Cold Weather: Performance, Costs, and Winter Strategies](https://www.pickhvac.com/heat-pumps-cold-weather-performance-costs-winter-strategies/) |
| 22 | 68.6 | 98 | 54 | 82 | article | [Do Heat Pumps Work in Cold Weather? (Below Freezing Guide)](https://www.hvacbase.org/heat-pump-in-cold-weather) |
| 23 | 68.1 | 100 | 55 | 74 | article | [Best Cold Weather Heat Pumps for Efficient Heating in 2026](https://heaterguides.com/wht-kind-of-heat-pump-works-best-for-cold-weather/) |
| 25 | 65.9 | 98 | 51 | 72 | article | [Heat Pumps: A Practical Solution for Cold Climates - RMI.org](http://rmi.org/resources/heat-pumps-a-practical-solution-for-cold-climates/) |
| 26 | 65.9 | 100 | 46 | 78 | article | [Heat Pumps in Cold Climates: Winter Performance Guide 2026](https://a1solarstore.com/blog/heat-pumps-in-cold-climates-breaking-the-ice-on-winter-performance.html) |

### Categoria: commercial

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 121 | 46.9 | 100 | 20 | 67 | commercial | [Cold Climate Heat Pump \| Heating in Extreme Cold Weather - Carrier](https://www.carrier.com/residential/en/ca/products/heat-pumps/cold-climate-heat-pump/) |
| 128 | 45.5 | 95 | 17 | 62 | commercial | [Cold Climate Heat Pump Systems \| Efficient Heating in Freezing Weather](https://www.bryant.com/en/us/products/heat-pumps/cold-climate-heat-pump/) |

### Categoria: docs

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 5 | 78.5 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 11 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |
| 20 | 68.6 | 95 | 80 | 59 | docs | [Field Validation of Innovative Air-Source Heat Pumps for Cold-Climate ](https://www.osti.gov/biblio/2000471) |
| 29 | 64.9 | 87 | 87 | 62 | docs | [NREL Field Validation of Air-Source Heat Pumps for Cold Climates ...](https://heatpumpdata.energy.gov/data/studies/nrel-field-validation-air-source-heat-pumps-cold-climates-2021-2023) |
| 51 | 60.2 | 97 | 63 | 58 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge ...](https://www.pnnl.gov/publications/performance-results-doe-cold-climate-heat-pump-challenge-field-validation) |
| 76 | 55.3 | 90 | 71 | 52 | docs | [Cold Climate Air-Source Heat Pumps: An Innovative Technology to Stay .](https://www.energy.gov/cmei/buildings/articles/cold-climate-air-source-heat-pumps-innovative-technology-stay-warm-winter) |
| 80 | 54.9 | 87 | 67 | 50 | docs | [Air-Source Heat Pumps - ENERGY STAR](https://www.energystar.gov/products/air_source_heat_pumps) |
| 88 | 53.3 | 87 | 78 | 60 | docs | [Performance Results from DOE Cold Climate Heat Pump Challenge Field ..](https://www.osti.gov/biblio/2503488) |

### Categoria: forum

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 131 | 45.0 | 89 | 44 | 40 | forum | [How do Heat Pump systems perform in very cold climates (Boston)?](https://www.reddit.com/r/hvacadvice/comments/18iedbe/how_do_heat_pump_systems_perform_in_very_cold/) |
| 134 | 43.9 | 92 | 30 | 40 | forum | [Your take on cold climate heat pumps? : r/heatpumps - Reddit](https://www.reddit.com/r/heatpumps/comments/15d33vj/your_take_on_cold_climate_heat_pumps/) |
| 135 | 43.9 | 94 | 30 | 40 | forum | [I wrote a buyers guide to cold climate heat pumps - Reddit](https://www.reddit.com/r/heatpumps/comments/176bakp/i_wrote_a_buyers_guide_to_cold_climate_heat_pumps/) |
| 140 | 43.4 | 84 | 45 | 40 | forum | [Do heat pumps actually work in cold weather? Expert reveals how ...](https://www.reddit.com/r/climate/comments/1y5yeyx/do_heat_pumps_actually_work_in_cold_weather/) |
| 143 | 43.0 | 95 | 29 | 40 | forum | [Air-source heat pump for harsh, cold climates. Carrier will ... - Redd](https://www.reddit.com/r/energy/comments/ynu0np/airsource_heat_pump_for_harsh_cold_climates/) |
| 144 | 42.9 | 95 | 29 | 40 | forum | [SEEKING ADVICE Cold Climate Heat Pump 2024 models - Reddit](https://www.reddit.com/r/heatpumps/comments/1cb85cj/seeking_advice_cold_climate_heat_pump_2024_models/) |
| 145 | 42.0 | 91 | 30 | 40 | forum | [Cold Climate Heat Pump - when would I use the heating aspect?](https://www.reddit.com/r/heatpumps/comments/1fq3boe/cold_climate_heat_pump_when_would_i_use_the/) |
| 148 | 41.4 | 93 | 29 | 40 | forum | [Heat pumps do work in the cold — Americans just don't know ... - Reddi](https://www.reddit.com/r/energy/comments/uls3gh/heat_pumps_do_work_in_the_cold_americans_just/) |

### Categoria: report

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 6 | 77.5 | 98 | 79 | 63 | report | [PDF Air Source Heat Pumps in Very Cold Climates - ashrae.org](https://www.ashrae.org/File%20Library/Conferences/Specialty%20Conferences/Cold%20Climate%202023%20-%20Papers/ASHRAE-D-CCC23-21.pdf) |
| 14 | 71.9 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 32 | 63.8 | 91 | 64 | 75 | report | [Field Assessment of Cold Climate Air Source Heat Pumps](https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2016/1_700.pdf) |
| 33 | 63.7 | 89 | 79 | 74 | report | [A Review of Recent Residential Heat Pump Systems and Applications in .](https://www.osti.gov/servlets/purl/1976056) |
| 49 | 60.5 | 94 | 47 | 70 | report | [PDF NEEA Cold Climate DHP Specification and Recommendations 2](https://neea.org/wp-content/uploads/2025/03/NEEA-Cold-Climate-DHP-Spec-and-Recommendations.pdf) |
| 133 | 44.3 | 77 | 63 | 72 | report | [PDF DOE Cold Climate Heat Pump Challenge Field Validation](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-35724.pdf) |

### Categoria: video

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 40 | 62.3 | 89 | 65 | 54 | video | [Cold Climate Heat Pumps: Performance & Installation Considerations](https://www.youtube.com/watch?v=P5s21aNRbt8) |
| 68 | 56.6 | 87 | 57 | 70 | video | [The 9 Best Heat Pumps for Cold Climates (They Keep Heating at –13°F)](https://www.youtube.com/watch?v=dkIcA-xGgXU) |
| 136 | 43.8 | 76 | 47 | 62 | video | [Heat Pump at –3°C: The Truth No One Tells You](https://www.youtube.com/watch?v=vb3Om2ZY_ZA) |

### Subdirectia: air source heat

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 8 | 75.2 | 89 | 95 | 77 | academic | [Field demonstration of predictive heating control for an all-electric ](http://arxiv.org/abs/2402.07032v1) |
| 13 | 72.0 | 84 | 91 | 79 | academic | [A Review of Heat Pump Systems and Applications in Cold Climates: Evide](https://doi.org/10.3390/en12224331) |
| 24 | 67.4 | 83 | 93 | 76 | academic | [Energy-Optimal Thermal Management of Heat-Pump Battery Electric Vehicl](http://arxiv.org/abs/2605.29104v1) |
| 58 | 58.5 | 97 | 64 | 40 | academic | [Influence of Control Strategy on the Energetic Performance of an Air S](https://oadoi.org/10.1016/j.renene.2025.122682) |
| 71 | 56.4 | 88 | 56 | 63 | article | [Three-source heat pump system for cold climates](https://www.pv-magazine.com/2026/07/14/three-source-heat-pump-system-for-cold-climates/) |
| 85 | 54.1 | 92 | 59 | 19 | academic | [Enhancing dedicated outdoor air system heating performance in cold cli](https://oadoi.org/10.1016/j.enbuild.2025.116052) |
| 91 | 52.8 | 93 | 58 | 40 | academic | [Solar Assisted Ground Source Heat Pump in Cold Climates](https://doi.org/10.1016/j.egypro.2015.12.010) |
| 103 | 50.2 | 87 | 59 | 19 | academic | [Thermodynamic performance of an air source heat pump integrated with a](https://oadoi.org/10.1016/j.jobe.2026.116167) |

### Subdirectia: climate heat pumps

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 1 | 87.4 | 91 | 99 | 79 | academic | [Integrated Heat Pump and Seasonal Thermal Energy Storage Systems for C](https://doi.org/10.55938/ijgasr.v5i4.470) |
| 39 | 62.5 | 93 | 49 | 81 | article | [Heat Pumps in Cold Climates: What the 2026 Data Actually Shows](https://climate-build.com/blog/heat-pumps-in-cold-climates-what-the-2026-data-actually-shows/) |
| 84 | 54.2 | 85 | 64 | 58 | article | [Heat pump owners to get a break on electric rates to lower winter cost](https://www.bostonglobe.com/2025/08/01/business/heat-pumps-department-of-public-utilities-climate-mass-save-eversource-national-grip/) |
| 90 | 53.0 | 76 | 77 | 61 | academic | [Impact of climate change on the cost-optimal mix of decentralised heat](http://arxiv.org/abs/1907.04067v4) |
| 97 | 51.9 | 91 | 59 | 40 | academic | [Current status of heat pumps in Norway and analysis of their performan](https://doi.org/10.1016/j.seta.2022.102829) |
| 109 | 49.5 | 90 | 40 | 58 | article | [The US may be hitting a tipping point for heat pumps](https://grist.org/energy/the-us-may-be-hitting-a-tipping-point-for-heat-pumps/) |
| 113 | 47.7 | 88 | 61 | 56 | docs | [DOE to Partner with Heating Industry to Improve Performance and Energy](https://www.energy.gov/articles/doe-partner-heating-industry-improve-performance-and-energy-efficiency-cold-climate-heat) |
| 147 | 41.4 | 85 | 60 | 54 | docs | [Residential Cold Climate Heat Pump Challenge - Department of Energy](https://www.energy.gov/cmei/buildings/residential-cold-climate-heat-pump-challenge) |

### Subdirectia: heat pump cold climate performance

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 2 | 83.6 | 94 | 85 | 77 | academic | [Cold Climate Air-Source Heat Pump Demonstration and Analysis: Experime](https://oadoi.org/10.2172/2352707) |
| 4 | 81.0 | 93 | 93 | 71 | academic | [Performance Evaluation of Three Types of Air-to-Water Cascade Heat Pum](https://oadoi.org/10.26577/ijmph.202617111) |
| 5 | 78.5 | 100 | 79 | 70 | docs | [Cold Climate Heat Pump Sizing and Selection - Building America Solutio](https://basc.pnnl.gov/resource-guides/cold-climate-heat-pump-sizing-and-selection) |
| 6 | 77.5 | 98 | 79 | 63 | report | [PDF Air Source Heat Pumps in Very Cold Climates - ashrae.org](https://www.ashrae.org/File%20Library/Conferences/Specialty%20Conferences/Cold%20Climate%202023%20-%20Papers/ASHRAE-D-CCC23-21.pdf) |
| 7 | 75.5 | 92 | 88 | 73 | academic | [Adaptation of Heat Pump Operation to Cold Climate Conditions](https://doi.org/10.29227/im-2024-02-17) |
| 9 | 73.1 | 91 | 96 | 64 | academic | [Performance Evaluation of Heat Pump Systems for Cold Climate Regions](https://oadoi.org/10.48175/ijarsct-12386) |
| 10 | 72.7 | 85 | 93 | 79 | academic | [Residential Air Source Heat Pump Water Heater Performance Testing and ](https://oadoi.org/10.3390/su17052234) |
| 11 | 72.5 | 100 | 67 | 73 | docs | [Cold Climate Heat Pumps Work! - EnergySense \| The EnergySense ...](https://energysense.uillinois.edu/cold-climate-heat-pumps-work/) |

### Subdirectia: heating capacity

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 3 | 81.1 | 94 | 79 | 75 | academic | [Performance Results from DOE Cold Climate Heat Pump Challenge Field Va](https://oadoi.org/10.2172/2503488) |
| 14 | 71.9 | 94 | 73 | 77 | report | [PDF IEA HPP ANNEX 41 COLD CLIMATE HEAT PUMPS: Task 1 Report Literature](https://info.ornl.gov/sites/publications/Files/Pub46296.pdf) |
| 16 | 70.9 | 79 | 96 | 75 | academic | [FEASIBILITY OF GAS ABSORPTION HEAT PUMPS IN COLD CLIMATES](https://hdl.handle.net/10388/17656) |
| 17 | 70.3 | 84 | 91 | 77 | academic | [Performance Analysis of Heat Pump Dryer with Unit-Room in Cold Climate](https://doi.org/10.3390/en12163125) |
| 31 | 64.2 | 95 | 49 | 82 | article | [Cold Climate Heat Pumps: Mitsubishi Hyper-Heat 100% at 5°F](https://pacificpeakmech.com/insights/heat-pump-cold-weather-performance/) |
| 36 | 63.4 | 77 | 93 | 79 | academic | [Evaluation of Heat Pump Water Heater Performance and Optimization Stra](https://oadoi.org/10.22215/etd/2015-11056) |
| 37 | 63.4 | 93 | 50 | 81 | article | [Cold-Climate Heat Pump Performance: Real Maine Data](https://horizonmaine.com/guides/heat-pump-cold-climate-performance-data/) |
| 56 | 59.3 | 100 | 33 | 75 | article | [Cold Climate Heat Pump Systems \| Efficient Heating in Extreme Weather](https://www.carrier.com/us/en/residential/hvac-resources/heat-pumps/cold-climate-heat-pump/) |

### Subdirectia: outdoor temperatures

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 19 | 68.9 | 96 | 59 | 81 | article | [Cold-Climate Heat Pump (2027): ENERGY STAR Criteria Explained](https://hyrehvac.com/glossary/cold-climate-heat-pump/) |
| 45 | 60.9 | 80 | 71 | 85 | article | [Cold Climate Heat Pump Statistics (2026): By Brand and Type \| The HVAC](https://www.thehvacbrief.com/cold-climate-heat-pump-statistics/) |
| 148 | 41.4 | 93 | 29 | 40 | forum | [Heat pumps do work in the cold — Americans just don't know ... - Reddi](https://www.reddit.com/r/energy/comments/uls3gh/heat_pumps_do_work_in_the_cold_americans_just/) |
| 158 | 40.2 | 89 | 29 | 40 | forum | [In cold climate, should I optimize for heat output at low ... - Reddit](https://www.reddit.com/r/heatpumps/comments/11rwp49/in_cold_climate_should_i_optimize_for_heat_output/) |

### Subdirectia: pumps

| # | scor | relev. | credib. | inform. | tip | sursa |
|---|---|---|---|---|---|---|
| 149 | 41.4 | 81 | 30 | 40 | forum | [Best cold climate hyper heat pumps? : r/heatpumps - Reddit](https://www.reddit.com/r/heatpumps/comments/1gscbdk/best_cold_climate_hyper_heat_pumps/) |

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

- Origine [S568]: [S568] derived_from [S693] (41% din text apare si in sursa mai veche)
- Origine [S599]: [S664] near_duplicate_of [S599] (jaccard=0.88); [S719] derived_from [S599] (89% din text apare si in sursa mai veche); [S755] derived_from [S599] (98% din text apare si in sursa mai veche); [S755] derived_from [S719] (88% din text apare si in sursa mai veche)
- Origine [S609]: [S732] near_duplicate_of [S609] (jaccard=0.98)
- Origine [S616]: [S616] derived_from [S795] (94% din text apare si in sursa mai veche)
- Origine [S663]: [S713] derived_from [S663] (100% din text apare si in sursa mai veche)
- Origine [S665]: [S745] duplicate_of [S665] (text identic)
- Origine [S706]: [S824] duplicate_of [S706] (text identic)
- Origine [S835]: [S836] duplicate_of [S835] (text identic)

## 8. Limitari

- Cercetarea NU este finalizata: OPRITA (buget): limita de query-uri.
- Celule de acoperire ramase slabe sau goale (32): heat pump cold climate performance / privire generala, heat pump cold climate performance / recomandari, heat pump cold climate performance / experiente directe, heat pump cold climate performance / critici, heat pump cold climate performance / dovezi/date, climate heat pumps / recomandari, climate heat pumps / experiente directe, climate heat pumps / opinii profesionale, air source heat / privire generala, air source heat / recomandari, air source heat / experiente directe, air source heat / opinii profesionale, air source heat / critici, air source heat / dovezi/date, cold climates / privire generala, cold climates / recomandari, cold climates / experiente directe, cold climates / opinii profesionale, cold climates / critici, cold climates / comparatii.
- Sursa dezactivata in timpul rularii: {"provider": "agentreach:github", "last_error": "{\"code\": \"RATE_LIMITED\", \"message\": \"Platform reported a rate limit\", \"hint\": \"Wait 3141 seconds before retrying this channel.\"}"}.
- Motoare/canale care au refuzat cereri: semantic scholar (12x), google cse (10x), bing news (3x), http_429 (2x), duckduckgo (1x)
- 126 din 250 surse au continut incomplet (partial/esuat/omis); motive: {'politica_platformei': 43, 'http_403': 35, 'fara_text': 24, 'cooldown': 8, 'robots_disallowed': 6, 'text_scurt': 5, 'http_451': 1, 'timeout': 1, 'blocked_network': 1, 'http_500': 1, 'http_429': 1}.
- Unele surse retinute sunt evaluate doar pe fragmentul din motorul de cautare (ex. Reddit, unde accesul direct nu e permis). Scorurile lor sunt plafonate.
- Fara evaluare LLM: dovezile/expertiza sunt estimate euristic, iar afirmatiile nu sunt clasificate in observatii/opinii/dovezi.
