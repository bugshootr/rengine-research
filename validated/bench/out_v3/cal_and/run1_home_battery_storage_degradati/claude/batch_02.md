<research id="1" batch="2/2">
<objective>How fast do home lithium batteries lose capacity in real use, and what affects it?</objective>
<subdirections>home battery storage degradation; lithium ion batteries; batteries lose capacity; batteries; lithium; usable capacity; tesla powerwall</subdirections>
<instructions>Separa observatiile, opiniile, dovezile si concluziile. Citeaza sursele cu id. Semnaleaza contradictiile si limitarile.</instructions>
<source id="259" rank="38" type="academic" url="https://doi.org/10.3390/en14238072" score="52" relevance="61" credibility="93" information="76" extraction="complete" subdirection="lithium ion batteries">
<title>Degradation of Lithium-Ion Batteries in an Electric Transport Complex</title>
<text>energies
Review
Degradation of Lithium-Ion Batteries in an Electric
Transport Complex
Nickolay I. Shchurov 1, Sergey I. Dedov 1, Boris V. Malozyomov 1,*, Alexander A. Shtang 1,
Nikita V. Martyushev 2
 , Roman V. Klyuev 3 and Sergey N. Andriashin 1
/gid00030/gid00035/gid00032/gid00030/gid00038/gid00001/gid00033/gid00042/gid00045/gid00001
/gid00048/gid00043/gid00031/gid00028/gid00047/gid00032/gid00046
Citation: Shchurov, N.I.; Dedov, S.I.;
Malozyomov, B.V.; Shtang, A.A.;
Martyushev, N.V.; Klyuev, R.V.;
Andriashin, S.N. Degradation of
Lithium-Ion Batteries in an Electric
Transport Complex. Energies 2021, 14,
8072. https://doi.org/10.3390/
en14238072
Academic Editor: Muhammad Aziz
Received: 2 November 2021
Accepted: 25 November 2021
Published: 2 December 2021
Publisher’s Note: MDPI stays neutral
with regard to jurisdictional claims in
published maps and institutional afﬁl-
iations.
Copyright: © 2021 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
1 Faculty of Mechatronics and Automation, Novosibirsk State Technical University, 20 Karla Marksa Ave.,
630073 Novosibirsk, Russia; nischurov@mail.ru (N.I.S.); dedov_s.i@mail.ru (S.I.D.);
shtang@corp.nstu.ru (A.A.S.); andriyashin.2014@corp.nstu.ru (S.N.A.)
2 Department of Materials Science, Tomsk Polytechnic University, 30 Lenina Ave., 634050 Tomsk, Russia;
martjushev@tpu.ru
3 Department of Low Temperature Engineering, Moscow Polytechnic University, 33 B. Semenovskaya Str.,
107023 Moscow, Russia; kluev-roman@ramler.ru
* Correspondence: borisnovel@mail.ru
Abstract: The article provides an overview and comparative analysis of various types of batteries,
including the most modern type—lithium-ion batteries. Currently, lithium-ion batteries (LIB) are
widely used in electrical complexes and systems, including as a traction battery for electric vehicles.
Increasing the service life of the storage devices used today is an important scientiﬁc and technical
problem due to their rapid wear and tear and high cost. This article discusses the main approaches
and methods for researching the LIB resource. First of all, a detailed analysis of the causes of
degradation was carried out and the processes occurring in lithium-ion batteries during charging,
discharging, resting and difﬁcult operating conditions were established. Then, the main factors
inﬂuencing the service life are determined: charging and discharging currents, self-discharge current,
temperature, number of cycles, discharge depth, operating range of charge level, etc. when simulating
a real motion process. The work considers the battery management systems (BMS) that take into
account and compensate for the inﬂuence of the factors considered. In the conclusion, the positive and
negative characteristics of the presented methods of scientiﬁc research of the residual life of LIB are
given and recommendations are given for the choice of practical solutions to engineers and designers
of batteries. The work also analyzed various operating cycles of electric transport, including heavy
forced modes, extreme operating modes (when the amount of discharge and discharge of batteries is
greater than the nominal value) and their effect on the degradation of lithium-ion batteries.
Keywords: lithium-ion batteries; electric transport; battery degradation; cycling; load cycles; aging
model; residual life
1. Introduction
Modern trends in transport infrastructure are manifested in the fact that an increasing
number of vehicles are switching to the use of electric traction. Such cars are equipped
with an electric motor (EM) instead of an internal combustion engine, which receives
energy from storage batteries [1–3]. These rechargeable batteries can be charged from
the mains or other source of electrical energy. With improvements in battery technology,
increased energy intensity </text>
</source>
<source id="143" rank="39" type="article" url="https://www.tesla.com/powerwall" score="51" relevance="100" credibility="24" information="34" extraction="failed" subdirection="tesla powerwall">
<title>Powerwall - Home Battery Storage | Tesla</title>
<text>Powerwall is a home battery that provides whole-home backup and protection during an outage. See how to store solar energy and sell to the grid to earn credit.</text>
</source>
<source id="227" rank="40" type="academic" url="https://doi.org/10.66816/pr6084003" score="51" relevance="88" credibility="59" information="19" extraction="failed" subdirection="batteries lose capacity">
<title>Africa Battery Energy Storage Systems (BESS) Capacity Building Li-Ion Battery Degradation and Performance</title>
<text></text>
</source>
<source id="39" rank="41" type="article" url="https://www.fleetowner.com/emissions-efficiency/electric-vehicles/article/55353466/heres-what-fleet-managers-should-know-about-ev-battery-degradation" score="51" relevance="67" credibility="62" information="81" extraction="complete" subdirection="home battery storage degradation">
<title>EV battery degradation 101</title>
<text>Key takeaways
- Average EV battery degradation is about 2.3% per year, leading to roughly 81.6% capacity after eight years.
- Frequent use of high-power DC fast chargers increases degradation rates from 1.5% to 2.5% annually.
- Operating in hot climates accelerates battery degradation by approximately 0.4% annually due to increased thermal stress.
- Keeping the battery at extreme states of charge (below 20% or above 80%) for prolonged periods can negatively affect battery health, though operating at these extreme states are less harmful.
Electric vehicles have been on the market for quite some time. Yet their time in the industry doesn’t compare to internal combustion engines (ICE). This hasn’t given fleet owners or even consumers enough time to understand how to fully compare the two powertrains. Will an electric vehicle (EV) battery withstand the useful life cycle most owners and OEMs expect? Or will its degradation eat into any potential return on investment advertised by OEMs, offsetting fuel and maintenance savings?
Telematics provider Geotab recently conducted a study to understand the lifespan and performance of an electric vehicle battery. Its findings include annual battery degradation and what accelerates degradation the most.
A high-level view of Geotab battery health study results
Specifications of Geotab’s study
- Battery degradation is the measure of the gradual decline in a battery’s ability to store energy.
- Geotab based the "lifespan” of EVs on the industry standard life cycle warranty of eight years or 100,000 miles.
- This study analyzed more than 22,700 EVs consisting of 21 different models within Geotab’s network.
Geotab’s study sought to understand the annual battery degradation rates of electric vehicles of all shapes, sizes, and manufacturers. Because a vehicle’s degradation rate impacts its range, performance, and even resale value over the course of its lifetime, it’s important that fleet owners and potential EV buyers understand these rates when comparing an EV to an ICE vehicle.
The study found that the average annual battery degradation rate for electric vehicles is 2.3%, meaning that by the time an EV reaches its full lifespan (eight years), its battery’s performance will be about 81.6% of its original performance.
The study also found, unsurprisingly, that multiple factors affect an EV battery’s degradation rate, including climate, the use of direct current (DC) fast charging, and more.
Breaking down what impacts EV battery health
By far, the biggest contributing factor to EV battery degradation is DC fast charging; however, other factors, such as operating in hot climates and consistently keeping the battery charged between 80 and 100%, also play significant roles in battery degradation.
Fast charging fast-tracks the loss of battery performance
Geotab found that both the frequency of fast charging use and the higher the power flow when fast charging can degrade vehicle batteries at a higher rate. To determine this, Geotab split EVs into two groups: those that use fast chargers less than 12% of the time, and those that use fast chargers more than 12% of the time. The result found that EVs using fast chargers less frequently saw a battery degradation rate of 1.5% annually, while those that used fast chargers more frequently experienced a degradation rate of 2.5% annually.
Does this mean fleet owners should use fast chargers less often? That depends.
“After several years of operating, the [battery] capacity is always going to go down—that's just the nature of batteries,” Charlotte Argue, Geotab’s senior manager of sustainable mobility, told FleetOwner. “But if they start noticing that the drop is becoming faster all of a sudden, or that particular vehicle is dropping faster than similar vehicles in their fleet, that's when they probably want to pay attention.”
It’s worth noting that Geotab’s 2025 EV data on fast charging use has more than doubled since the company began collecting EV data in 2020.</text>
</source>
<source id="240" rank="42" type="academic" url="https://doi.org/10.1016/j.est.2022.106103" score="50" relevance="85" credibility="63" information="19" extraction="failed" subdirection="lithium ion batteries">
<title>Optimal planning of lithium ion battery energy storage for microgrid applications: Considering capacity degradation</title>
<text></text>
</source>
<source id="6" rank="43" type="article" url="https://www.sciencedaily.com/releases/2024/11/241113123528.htm" score="50" relevance="69" credibility="68" information="66" extraction="complete" subdirection="lithium ion batteries">
<title>Research reveals unseen factors behind lithium-ion battery degradation</title>
<text>Research reveals unseen factors behind lithium-ion battery degradation
- Date:
  November 13, 2024
- Source:
  Kaunas University of Technology
- Summary:
  An international team of scientists has identified a surprising factor that accelerates the degradation of lithium-ion batteries leading to a steady loss of charge. This discovery provides a new understanding of battery life and offers strategies to combat self-discharge, which could improve performance in various applications from smartphones to electric vehicles.
- Share:
An international team of scientists has identified a surprising factor that accelerates the degradation of lithium-ion batteries leading to a steady loss of charge. This discovery provides a new understanding of battery life and offers strategies to combat self-discharge, which could improve performance in various applications from smartphones to electric vehicles.
According to Art?ras Vailionis, a core lead of the X-ray and Surface Analysis group at Stanford University and a visiting professor at the Lithuanian Kaunas University of Technology (KTU), it has been (and still is) commonly believed that the self-discharge of a fully charged battery is due to the diffusion of lithium atoms from the electrolyte to the battery's cathode.
"However, our study has shown that it is the diffusion of protons (hydrogen ions) that is causing a battery's self-discharge. Based on the results of this study, it is possible to propose ways to extend the life of the battery by reducing self-discharge," says Vailionis.
These ways may include supplementing additives to the electrolyte that do not contain hydrogen molecules, such as CH2, or using a special coating to reduce the cathode surface's reaction with the electrolyte.
Longer battery life for greener and more cost-effective technologies
Prof. Vailionis explains that self-discharge shortens both the calendar and cyclic life of the battery, and over time it causes a decrease in its voltage and capacity. The limited lifespan of a lithium battery has environmental and economic impacts; therefore, it is important to understand and prevent this issue.
The discovery of an entirely new phenomenon behind the self-discharge of the batteries might pave the way to greener, more cost-effective and more reliable technology.
"The longer lifetime of lithium-ion batteries means that consumers need to change their batteries or electronic devices less often. Also, longer battery life helps to reduce the amount of electronic waste and prevents resource depletion -- lithium, cobalt, and nickel are finite resources -- thus contributing to more sustainable practices," says Vailionis, a visiting professor at KTU, Lithuania.
Devices with long-lasting batteries, such as smartphones, laptops and others, can be used for longer without the need to recharge them, and in industrial applications with large battery systems (e.g. electric vehicles or grid energy storage), longer battery life means a higher return on investment, making these technologies more economical. Besides, in renewable energy systems, such as solar and wind power, longer battery life increases the efficiency and reliability of energy storage, helps stabilise the energy supply and reduces dependence on fossil fuels.
As lithium-ion batteries are also used in medical devices, aerospace and defence systems, longer battery life reduces the risk of failure in critical situations.
"Overall, longer battery life improves sustainability, economy and productivity in a wide range of industrial applications," adds Vailionis.
The outcome of the large international group of scientists
Prof. Vailionis emphasises that the study results are the outcome of the work of a large international group of scientists from different fields. Vailionis's team at Stanford University used X-ray diffraction to identify two different structures in the cathode: one at the surface (the one affected by hydrogen ions) and one deeper inside the cathode. X-ray reflectome</text>
</source>
<source id="285" rank="44" type="academic" url="https://doi.org/10.3390/en17246279" score="50" relevance="59" credibility="93" information="79" extraction="complete" subdirection="lithium ion batteries">
<title>A Quantitative Assessment of the Economic Viability of Photovoltaic Battery Energy Storage Systems</title>
<text>Citation: Ahmad, A.S.; Chattopadhyay,
S.K.; Panigrahi, B.K. A Quantitative
Assessment of the Economic Viability
of Photovoltaic Battery Energy
Storage Systems. Energies 2024, 17,
6279. https://doi.org/10.3390/
en17246279
Academic Editor: Francesco Nocera
Received: 12 October 2024
Revised: 20 November 2024
Accepted: 28 November 2024
Published: 12 December 2024
Copyright: © 2024 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
Article
A Quantitative Assessment of the Economic Viability of
Photovoltaic Battery Energy Storage Systems
Aayesha S. Ahmad 1,*
 , Sumit K. Chattopadhyay 2 and B. K. Panigrahi 3
1 Centre for Sensors, Instrumentation and Cyber Physical System Engineering, Indian Institute of Technology
Delhi, New Delhi 110016, India
2 Department of Energy Science and Engineering, Indian Institute of Technology Delhi,
New Delhi 110016, India
3 Department of Electrical Engineering, Indian Institute of Technology Delhi, New Delhi 110016, India
* Correspondence: aayesha.sabih.ahmad@iddc.iitd.ac.in
Abstract: Rooftop PV-BESS installations often lose profitability despite policy support to accelerate
capacity growth. This paper performs techno-economic analysis to assess the effect of heterogeneity
in real-world conditions on the economic viability of residential rooftop PV-BESSs. The stochastic
nature of generation and consumption is modeled as multiple deterministic scenarios that vary in the
capacity rating of the PV system, climatic conditions (insolation and temperature), self-consumption
ratio (SCR), generation–demand concurrence, and the presence/absence of capacity and storage
subsidies. The results indicate that PV-BESSs are mostly profitable when operating at a capacity
factor ≥ 18%. Furthermore, higher daytime electricity consumption enables greater savings with
smaller storage capacities, thereby facilitating cost-effective installations at capacity factors ≥ 8%.
However, low-yielding PV-BESSs and prosumers exhibiting low generation–demand concurrence
require suitable subsidy allocations to become profitable.
Keywords: annual yield; capacity factor; climatic zones; DC-coupled PV-BESS; generation–demand
concurrence; global photovoltaic potential; net present value; self-consumption ratio; techno-economic
analysis
1. Introduction
Photovoltaic battery energy storage systems (PV-BESSs) are seen as the cornerstone
of distributed generation, as they play a crucial role in enabling energy production and
storage at the local level, reducing dependence on centralized power grids [1]. One-third of
globally installed photovoltaic generation originates from small-scale PV systems installed
on residential or commercial premises. The worldwide share of residential consumption
is 25% of the global energy demand [2]. Substantial efforts through extensive research,
government policies, and incentive programs have sparked a rapid consumer-to-prosumer
transition. Various policies have improved the economic feasibility of rooftop solar PV
systems, with feed-in tariffs (FiTs) being the primary incentive. Nonetheless, the recent
reductions in feed-in tariffs and escalating electricity rates have rendered self-consumption
a better option for prosumers [1,2]. The integration of solar PV with battery storage
enhances on-site self-consumption of PV energy, thereby possibly providing ancillary
services by peak shaving and load leveling [3]. Owners of rooftop PV-BESSs can lower their
electricity bills by reducing the amount of energy bought from utility companies through
self-consumption, thereby lowering demand charges and potentially generating a financial
return by exporting power to the grid [4]. The economic advantages of PV battery systems
vary due to heterogeneity in PV generation, load demand, and utility prices [5].
The majority of articles provide soluti</text>
</source>
<source id="191" rank="45" type="academic" url="https://dspace.mit.edu/handle/1721.1/179008" score="50" relevance="64" credibility="88" information="60" extraction="complete" subdirection="batteries">
<title>Operational Cycle Degradation Modeling for Improved Battery Storage Degradation Assessment</title>
<text>Operational Cycle Degradation Modeling for Improved Battery Storage Degradation Assessment
Name
 interiano-robint12-mba-mgt-2026-thesis.pdf 
Size
5.28 MB
Format
Adobe PDF
Checksum (MD5) a28c414ea5bc85f667901d93d130eeb5
Author(s)Interiano, Roberto Alejandro 
Advisor(s)Brushett, Fikile R. Sun, Andy 
Date Issued May 2026 
PublisherMassachusetts Institute of Technology 
AbstractAs battery energy storage system (BESS) portfolios scale, degradation uncertainty presents growing financial and operational risk, particularly when supplier degradation curves fail to reflect real-world dispatch behavior. This thesis develops an operationally feasible degradation monitoring and forecasting framework that integrates historical battery management system (BMS) data with periodic capacity test results to assess how observed operating conditions influence long-term capacity fade in utility-scale BESS.
The proposed framework leverages cycle-level operational indicators, such as state-of-charge distributions, depth-of-discharge patterns, and dispatch frequency, to contextualize degradation within site-specific usage rather than static assumptions. By linking degradation behavior to measurable operational metrics, the framework enables practical projection of remaining system capacity and supports asset-management decisions including augmentation planning, warranty interpretation, and operational strategy evaluation.
This research contributes a deployable methodology for aligning degradation analysis with real-world BESS operations, strengthening commercial battery asset-management capabilities across large and growing storage portfolios. Linear regression models incorporating cumulative throughput, depth-of-discharge, and daily-average state-of-charge reveal that operational stress indicators provide meaningful explanatory power for capacity fade. These results demonstrate that monitoring and quantifying key dispatch-driven metrics can materially improve degradation forecasting within a computationally simple, linear modeling framework, even in the inherently complex domain of BESS degradation. 
MIT DepartmentSloan School of Management Massachusetts Institute of Technology. Department of Civil and Environmental Engineering 
Terms of UseIn Copyright - Educational Use Permitted Copyright retained by author(s) 
Persistent DSpace Link</text>
</source>
<source id="124" rank="46" type="academic" url="https://www.researchgate.net/publication/381681019_Exploring_Lithium-Ion_Battery_Degradation_A_Concise_Review_of_Critical_Factors_Impacts_Data-Driven_Degradation_Estimation_Techniques_and_Sustainable_Directions_for_Energy_Storage_Systems" score="50" relevance="82" credibility="59" information="33" extraction="failed" subdirection="lithium ion batteries">
<title>(PDF) Exploring Lithium-Ion Battery Degradation: A ... - ResearchGate</title>
<text>This paper presents a comprehensive review aimed at investigating the intricate phenomenon of battery degradation within the realm of sustainable energy storage systems and electric vehicles (EVs).</text>
</source>
<source id="148" rank="47" type="academic" url="https://www.sciencedirect.com/science/article/abs/pii/S0306261920301446" score="49" relevance="81" credibility="59" information="35" extraction="failed" subdirection="lithium ion batteries">
<title>Analysis of degradation in residential battery energy storage systems ...</title>
<text>We present a techno-economic model of a solar-plus-second-life energy storage project in California, including a data-based model of lithium nickel manganese cobalt oxide battery degradation, to predict its capacity fade over time, and compare it to a project that uses a new lithium-ion battery.</text>
</source>
<source id="195" rank="48" type="academic" url="http://arxiv.org/abs/2606.16051v1" score="49" relevance="59" credibility="91" information="76" extraction="complete" subdirection="batteries">
<title>Hidden Degradation Costs in Energy-Cost-Only HEMS Optimisation: Study on Battery and PV Sensitivity</title>
<text>1 
 
Hidden Degradation Costs in Energy-Cost-Only HEMS 
Optimisation: Study on Battery and PV Sensitivity  
Dawood A Butt1, Nandor Verba*1 
1WMG, The University of Warwick, Coventry, United Kingdom 
*Corresponding author: nandor.verba@warwick.ac.uk
ABSTRACT 
Residential battery energy storage systems (BESS) are increasingly deployed alongside photovoltaic 
(PV) generation to reduce household energy costs under volatile time-of-use (TOU) tariRs. Model 
predictive control (MPC) is a widely adopted optimisation strategy for home energy management 
systems (HEMS), typically formulated to minimise net energy cost, subject to physical and operational 
constraints. However, battery degradation is rarely embedded in the optimisation objective, meaning 
its cost is unquantiﬁed and aggressive; high-cycle-count strategies could incur signiﬁcant losses once 
deployed to physical systems. This paper presents a receding-horizon mixed-integer linear 
programming (MILP) baseline for a UK residential HEMS, using demand data from the REFIT dataset. 
A 3 by 3 sensitivity study is conducted across three battery sizes and three PV array sizes, with post-
hoc degradation cost estimated using the Naumann stress model and rainﬂow cycle counting. Results 
show that degradation remains constant for each battery size and can exceed energy cost savings by 
up to 1,060 %. These results demonstrate that energy-cost-only optimisation systematically 
underestimates the true system cost, motivating a degradation-aware control formulation. 
Keywords: HEMS, Battery degradation, Mixed integer linear programming, Time-of-use tariR 
1. INTRODUCTION AND RELATED WORK 
UK household energy costs have risen signiﬁcantly in recent years, driven by highly volatile wholesale 
electricity prices. TariRs like Octopus Agile illustrate this, launching with an initial cap of 35p/kWh, 
subsequently raised to 100p/kWh in October 2022 [1]. As such, intelligent residential energy control 
strategies capable of reducing cost and grid dependence are attracting growing research interest. As 
PV and BESS installation costs are decreasing, adoption of these technologies is increasing. However, 
where battery degradation is considered, it is typically modelled as a simple cycle limit or a capacity 
constraint rather than a physically grounded economic cost embedded in the optimisation objective. 
This paper quantiﬁes the hidden degradation cost imposed by energy-cost-only MILP optimisation 
across a 3-by-3 battery and PV sizing sensitivity study, using UK residential demand data and TOU 
tariRs, demonstrating that naïve optimisation objectives underestimate the true system cost.  
MPC is widely used in HEMS  research due to its ability to coordinate PV, BESS and ﬂexible loads under 
explicit constraints [2]. The optimisation horizon is typically 24 hours (96 × 15-minute steps) with a 
rolling re-optimisation. Recent work has started to incorporate battery degradation, though this is 
typically a simple constraint, such as a daily cycle limit [3] rather than a physically grounded cost. 
Battery degradation modelling approaches in the literature include physics-based, empirical, and data-
driven methods. For this study, semi-empirical models are adopted due to compatibility with available 
household operational data, which lacks cell-level measurements by physics-based approaches. The 
DoD (depth of discharge) dependent cubic stress model [4] is validated on over two years of PV-BESS 
data. This is operationalised into a per-cycle degradation cost framework as a function of DoD and 
average SOC (state of charge) [5]. Finally, rainﬂow cycle counting [6] is used to extract cycles from the 
SOC proﬁle for cost estimation. While recent work has begun embedding cycle constraints to limit 
degradation [3], the magnitude of hidden degradation cost under unconstrained energy-cost-only 
optimisation has not been quantiﬁed in a UK residential context with real TOU tariR data. 
2 
 
2. METHODOLOGY 
</text>
</source>
<source id="228" rank="49" type="academic" url="https://doi.org/10.21203/rs.3.rs-2993839/v1" score="49" relevance="67" credibility="76" information="60" extraction="complete" subdirection="batteries">
<title>It starts at home: consumer acceptance of battery storage and response to prosumer models</title>
<text> 2.1 Battery storage, the prosumer and new business models
Consistent with government policy in many countries, battery storage is an energy storage technology that uses chemicals to absorb and release energy on demand (Australian Renewable Energy Agency (ARENA), 2022). Coupling energy storage with renewable energy generation allows that generated energy to be stored during times of low demand and released (or dispatched) at times of peak demand. Batteries are particularly valuable because they respond faster than other energy storage technologies, which can provide flexibility and help maintain grid stability (ARENA, 2022). As a result, there has been a trend towards lithium-ion battery technology, which have 5 to 15 lifetime years (Christiansen & Murray, 2015). Depending on the functionality that consumers are seeking, they could install small batteries to avoid consuming electricity during peak demand periods and lower total electricity bills; install medium-sized batteries to maximize the use of solar electricity, using the grid only for backup; or disconnect entirely from the grid (Agnew & Dargusch, 2017).
While the uptake of home battery storage is closely tied to the uptake of solar photovoltaic (PV) (Alipour et al., 2022), the high cost continues to impede uptake (Agnew & Dargusch, 2017). Small-scale batteries are not yet economical, and uptake has been slow in Australia. Of the 300,000 solar PV systems installed in the National Electricity Market (NEM) in 2020, less than 3% had an attached battery system, and it is estimated that only 30,000 customers had installed battery systems by April 2021 (AER, 2021). In Belgium, Milis (2018) shows that real-time energy pricing and capacity charges influence demand, but they are insufficient to drive uptake without additional incentives. Currently, the Australian market for rooftop solar is a mature one, with 30% of households partly meeting their electricity needs through rooftop solar (AER, 2022). Despite the high costs of battery storage, Australia is seen as an early-adopter market (Agnew & Dargusch, 2017). The preconditions for battery storage adoption are seen as favourable, including the rise in energy prices (Ludlow, 2022) and the rapid adoption of small-scale solar PV systems driven by government subsidies and attractive premium feed-in tariffs (FiTs) (Alipour et al., 2022a). Studies have reported low awareness of, but positive attitudes towards, domestic and community storage (Ambrosia-Albala, Upham, Bale, & Taylor, 2020).
Battery storage is seen as a disruptive technology, and scholars stress its benefits and costs. On the one hand, battery storage could result in a ‘death spiral’, where households with PV and storage go off-grid. As the use of the electricity network declines, existing households could be locked into a cycle of increasing electricity bills to pay for a capital-intensive network (Commonwealth Scientific and Industrial Research Organisation [CSIRO], 2013; Simhauser & Nelson, 2012); since the network is estimated to be worth more than $AU30 billion, any disruption has potentially negative economic, environmental and social impacts (Agnew, Smit, & Dargusch, 2018). Low-carbon technologies have energy justice issues related to accessibility, affordability and vulnerability, and they could inadvertently create or entrench societal inequalities (Sovacool et al., 2019). For example, renters, the elderly and the unemployed who do not own roof space or lack finance are excluded from the benefits of battery storage. Policies to drive rooftop solar adoption have been criticized for widening the social divide between consumers (Sommerfeld et al., 2017a). Calls for adequate policies to address the environmental and health hazards linked to the production and disposal of batteries have been made (Das & Bhat, 2021). On the other hand, customers who install batteries and remain on the grid can reduce their peak demand for electricity, which helps reduce network spend </text>
</source>
<source id="19" rank="50" type="report" url="https://www.osti.gov/servlets/purl/1603260" score="49" relevance="62" credibility="82" information="72" extraction="complete" subdirection="batteries">
<title>Analysis of Degradation in Residential Battery Energy Storage Systems ...</title>
<text>Analysis of Degradation in Residential Battery Energy 
Storage Systems for Rate-Based Use-Cases 
Partha Pratim Mishraa,∗ , Aadil Latifa , Michael Emmanuela , Ying Shia , 
Killian McKennaa , Kandler Smitha , Adarsh Nagarajana 
aNational Renewable Energy Laboratory, 
15013 Denver West Parkway, Golden, Colorado 80401 
Abstract 
This article examines the impact of residential battery energy storage (BES) 
systems’ operational modes on the life (i.e. usable energy capacity) of the 
battery under several climatic conditions and battery chemistries. The sharp 
increase in residential BES installations has been a result of decreasing costs 
of batteries, increase in rate structures motivated applications such as solar 
self-consumption and time-of-use energy management, and customers pur-
chasing these systems for backup power. While these diﬀerent modes of op-
erations provide a combination of increased bill savings, reliability of supply, 
and energy sustainability to the customer, their operational characteristics 
vary signiﬁcantly between use-cases. Functional life of BES systems is known 
to be strongly dependent on their operating conditions. In this article, we 
analyze the operation of residential BES systems under diﬀerent rate-based 
use-cases, for diﬀerent battery chemistries and cell designs, and under diﬀer-
ent environmental conditions. This is conducted by simulating the control of 
BES operations using rate-based cycling algorithms and analyzing the prog-
nosis of multiple battery lifetime models that consider complex nonlinear 
dependencies of operational stress factors such as state-of-charge, depth-of-
discharge, and temperature on degradation. Signiﬁcant variations in battery 
∗Corresponding author 
Email addresses: Partha.Mishra@nrel.gov (Partha Pratim Mishra ), 
Aadil.Latif@nrel.gov (Aadil Latif), Michael.Emmanuel@nrel.gov (Michael 
Emmanuel), Ying.Shi@nrel.gov (Ying Shi), Killian.McKenna@nrel.gov (Killian 
McKenna), Kandler.Smith@nrel.gov (Kandler Smith), Adarsh.Nagarajan@nrel.gov 
(Adarsh Nagarajan) 
Preprint submitted to Applied Energy January 17, 2020 
Pursuant to the DOE Public Access Plan, this document represents the authors' peer-reviewed, accepted manuscript. 
The published version of the article is available from the relevant publisher.
life are observed owing to the diﬀerences in characteristics of the uses-cases 
coupled with environmental conditions and battery chemistries. Such diﬀer-
ences lead to the conclusion that choice of residential BES technologies and 
chemistries should account for their intended use-cases. 
Keywords: Residential battery energy storage; Rate-based control 
algorithm; Battery life; Behind-the-meter application; Lithium-ion battery; 
Photovoltaic solar energy. 
1. Introduction 
Battery energy storage (BES) systems are being increasingly used for 
residential applications to provide a combination of bill savings, increased 
sustainability and reliability to the customer. The advent of battery storage 
in behind-the-meter (BTM) applications is due to several coinciding factors 
such as: increased utility roll-out of time-of-use pricing, increased penetration 
of solar photovoltaic (PV) systems, and decreased cost of battery energy 
storage technologies. These coinciding factors also lead to multiple customer 
use-cases of BES systems - each leading to a diﬀerent outcome in how the 
battery is operated and cycled. 
A combination of tax incentives, reduced utility bills, and environmental 
concerns is contributing to the increased adoption of residential solar and 
battery energy storage (BES) systems (1; 2). While the literature is not 
unanimous about the global energy storage market growth rate or projected 
market size, it is widely accepted that the market would grow rapidly in the 
coming years (3). Furthermore, advancements in control technology allow 
utilities to control residential BES systems in a decentralized fashion allowing 
customers to perform a number of servi</text>
</source>
<source id="281" rank="51" type="academic" url="https://doi.org/10.1038/s41598-025-32750-z" score="48" relevance="58" credibility="95" information="70" extraction="complete" subdirection="usable capacity">
<title>Predictive expert assessments for large-scale battery storage system investments with conditional multi-facet fuzzy logarithmic least-squares and orthogonal metric robust aggregation</title>
<text>Predictive expert assessments for 
large-scale battery storage system 
investments with conditional 
multi-facet fuzzy logarithmic least-
squares and orthogonal metric 
robust aggregation
Hasan Dinçer1,2, Serhat Yüksel1,2, Serkan Eti3,4 & Edanur Ergün1
The lack of systematic analysis of the most important criteria affecting the performance of large-
scale battery storage system investments creates uncertainty for decision-makers and reduces the 
effectiveness of investments. While there are limited studies addressing this issue in the literature, 
prioritizing performance-impacting criteria and evaluating alternative investment strategies stands 
out as a significant research gap. The primary objective of this study is to identify the most critical 
investment criteria affecting the performance of large-scale battery storage investments and to 
systematically evaluate the most suitable alternative investment strategies for these investments. 
To this end, expert opinions from senior executives at five international renewable energy companies 
are utilized, and the proposed decision-making model is constructed using this data. In the first stage 
of the model, the weights of the investment criteria are calculated using the logarithmic least squares 
method based on dynamic multi-facet fuzzy sets. Subsequently, alternative investment strategies are 
ranked using the robust aggregation technique based on orthogonal metrics, a rarely used technique in 
the literature, based on dynamic multi-facet fuzzy sets. This model better represents the multi-layered 
nature of uncertainty and integrates expert judgments more consistently compared to traditional 
fuzzy sets. The proposed hybrid fuzzy decision model identified energy density (0.318) and market 
volatility (0.274) as the two most influential criteria shaping investment priorities. Regarding strategic 
alternatives, maximizing renewable energy integration is identified as the most important strategy. 
These results reveal strategic orientations that have the potential to increase both technical efficiency 
and economic returns. This study, with its proposed model, not only strengthens the decision-support 
process but also fills a significant gap in the literature. It provides a guiding framework for policymakers 
and investors regarding which criteria to focus on and which strategies to prioritize in large-scale 
battery projects.
Keywords Energy storage, Large scale battery storage, Energy investments, Dynamic multi-facet fuzzy sets
Large-scale battery storage systems are technological infrastructures that store large amounts of electrical energy 
and make it available for reuse when needed. They are typically based on lithium-ion, flow-type, or sodium-
based battery technologies. They are used to balance the time difference between electricity production and 
consumption1. They ensure continuity by storing energy from variable renewable energy sources such as solar 
and wind. These projects play a vital role in the energy transition and combating the climate crisis2. From just 
under 0.5 terawatts (TW) in 2024, total capacity is expected to rise ninefold to over 4 TW by 2040, driven by 
battery energy storage systems3. They store excess energy generated during the day or during windy periods 
1School of Business, Istanbul Medipol University, Istanbul, Turkey. 2Department of Economics and Management, 
Khazar University, Baku, Azerbaijan. 3IMU Vocational School, Istanbul Medipol University, Istanbul, Turkey. 
4ARUCAD Research Centre, Arkin University of Creative Arts and Design, Northern Cyprus, Mersin 10, Turkey. 
email: seti@medipol.edu.tr
OPEN
Scientific Reports |         (2026) 16:2910 1| https://doi.org/10.1038/s41598-025-32750-z
www.nature.com/scientificreports

from sources such as solar panels or wind turbines and make it available for use at night or during calm weather 
conditions4. This significantly contributes to balancing energy supply and demand5. The greatest a</text>
</source>
<source id="231" rank="52" type="academic" url="https://doi.org/10.37099/mtu.dc.etdr/935" score="48" relevance="62" credibility="96" information="48" extraction="complete" subdirection="lithium ion batteries">
<title>LITHIUM-ION BATTERY DEGRADATION EVALUATION THROUGH BAYESIAN NETWORK METHOD FOR RESIDENTIAL ENERGY STORAGE SYSTEMS</title>
<text>Date of Award
2019
Document Type
Open Access Dissertation
Degree Name
Doctor of Philosophy in Electrical Engineering (PhD)
Administrative Home Department
Department of Electrical and Computer Engineering
Advisor 1
Lucia Gauchia
Advisor 2
Chee-Wooi Ten
Committee Member 1
Michael C. Roggemann
Committee Member 2
Wayne W. Weaver
Committee Member 3
Laura E. Brown
Abstract
Batteries continue to infiltrate in innovative applications with the technological advancements led by Li-ion chemistry in the past decade. Residential energy storage is one such example, made possible by increasing efficiency and decreasing the cost of solar PV. Residential energy storage, charged by rooftop solar PV is tied to the grid, provides household loads. This multi-operation role has a significant effect on battery degradation. These contributing factors especially solar irradiation and weather conditions are highly variable and can only be explained with probabilistic analysis. However, the effect of such external factors on battery degradation is approached in recent literature with mostly deterministic and some limited stochastic processes. Thus, a probabilistic degradation analysis of Li-ion batteries in residential energy storage is required to evaluate aging and relate to the external causal factors. The literature review revealed modified Arrhenius degradation model for Li-ion battery cells. Though originating from an empirical deterministic method, the modified Arrhenius equation relates battery degradation with all the major properties, i.e. state of charge, C-rate, temperature, and total amp-hour throughput.
These battery properties are correlated with external factors while evaluation of capacity fade of residential Li-ion battery using a proposed detailed hierarchical Bayesian Network (BN), a hierarchical probabilistic framework suitable to analyze battery degradation stochastically. The BN is developed considering all the uncertainties of the process including, solar irradiance, grid services, weather conditions, and EV schedule. It also includes hidden intermediate variables such as battery power and power generated by solar PV. Markov Chain Monte-Carlo analysis with Metropolis-Hastings algorithm is used to estimate capacity fade along with several other interesting posterior probability distributions from the BN. Various informative and promising results were obtained from multiple case scenarios that were developed to explore the effect of the aforementioned external factors on the battery. Furthermore, the methodologies involved to perform several characterizations and aging test that is essential to evaluate the estimation proposed by the hierarchical BN is explored. These experiments were conducted with conventional and low-cost hardware-in-the-loop systems that were developed and utilized to quantify the quality of estimation of degradation.
Recommended Citation
Khan, Khalid, "LITHIUM-ION BATTERY DEGRADATION EVALUATION THROUGH BAYESIAN NETWORK METHOD FOR RESIDENTIAL ENERGY STORAGE SYSTEMS", Open Access Dissertation, Michigan Technological University, 2019.</text>
</source>
<source id="255" rank="53" type="academic" url="https://doi.org/10.3390/en10070835" score="48" relevance="56" credibility="98" information="77" extraction="complete" subdirection="lithium ion batteries">
<title>Economic Optimization of Component Sizing for Residential Battery Storage Systems</title>
<text>energies
Article
Economic Optimization of Component Sizing for
Residential Battery Storage Systems
Holger C. Hesse 1,*, Rodrigo Martins 2, Petr Musilek 2,3, Maik Naumann 1, Cong Nam Truong 1
and Andreas Jossen 1
1 Department of Electrical and Computer Engineering, Technical University of Munich (TUM), 80333 Munich,
Germany; maik.naumann@tum.de (M.N.); nam.truong@tum.de (C.N.T.); andreas.jossen@tum.de (A.J.)
2 Electrical and Computer Engineering, University of Alberta, Edmonton, AB T6G 1H9, Canada;
rcmartin@ualberta.ca (R.M.); pmusilek@ualberta.ca (P.M.)
3 Electrical Engineering and Computer Science, VSB-Technical University Ostrava, 70800 Ostrava,
Czech Republic
* Correspondence: holger.hesse@tum.de; Tel.: +49-89-289-26964
Academic Editor: Haolin Tang
Received: 7 May 2017; Accepted: 12 June 2017; Published: 22 June 2017
Abstract: Battery energy storage systems (BESS) coupled with rooftop-mounted residential
photovoltaic (PV) generation, designated as PV-BESS, draw increasing attention and market
penetration as more and more such systems become available. The manifold BESS deployed to date
rely on a variety of different battery technologies, show a great variation of battery size, and power
electronics dimensioning. However, given today’s high investment costs of BESS, a well-matched
design and adequate sizing of the storage systems are prerequisites to allow proﬁtability for the
end-user. The economic viability of a PV-BESS depends also on the battery operation, storage
technology, and aging of the system. In this paper, a general method for comprehensive PV-BESS
techno-economic analysis and optimization is presented and applied to the state-of-art PV-BESS
to determine its optimal parameters. Using a linear optimization method, a cost-optimal sizing of
the battery and power electronics is derived based on solar energy availability and local demand.
At the same time, the power ﬂow optimization reveals the best storage operation patterns considering
a trade-off between energy purchase, feed-in remuneration, and battery aging. Using up to date
technology-speciﬁc aging information and the investment cost of battery and inverter systems, three
mature battery chemistries are compared; a lead-acid (PbA) system and two lithium-ion systems,
one with lithium-iron-phosphate (LFP) and another with lithium-nickel-manganese-cobalt (NMC)
cathode. The results show that different storage technology and component sizing provide the best
economic performances, depending on the scenario of load demand and PV generation.
Keywords: battery energy storage system; battery aging; linear programming; size optimization;
Lithium-Ion battery; cost analysis; photovoltaic panel; economic analysis; residential battery
1. Introduction and Related Work
Battery energy storage systems (BESS) are considered for a variety of applications in modern
power grids [1]. As these systems decline drastically in cost, commercial and customer interest for this
type of storage is growing. As a result, the combination of residential photovoltaic (PV) systems with
battery storage (“PV-battery energy storage systems”, PV-BESS) and grid connection (grid-connected
PV-BESS) have attained signiﬁcant growth rates [2–4].
Such systems enable customers to avoid the retail electricity tariff for all energy fostered by
surplus PV generation via buffering in the BESS, instead of selling surplus power at the feed-in tariff.
This is a potentially proﬁtable scenario in countries where the electricity retail tariff exceeds PV feed-in
Energies 2017, 10, 835; doi:10.3390/en10070835 www.mdpi.com/journal/energies
Energies 2017, 10, 835 2 of 19
tariffs, e.g., Australia, Canada, regions in the USA, and multiple countries in Europe. Academia has
analyzed the economic value of PV-BESS for various individual systems [5–7], and small but positive
business cases seem to be in reach for speciﬁc usage scenarios. In addition, several online tools are
available free of charge and are capable of analyzing th</text>
</source>
<source id="130" rank="54" type="academic" url="https://www.mdpi.com/2079-9292/9/4/701" score="48" relevance="58" credibility="96" information="69" extraction="complete" subdirection="batteries">
<title>An Analysis of Battery Degradation in the Integrated Energy Storage ...</title>
<text>Abstract
Renewable energy generation and energy storage systems are considered key technologies for reducing greenhouse gas emissions. Energy system planning and operation requires more accurate forecasts of intermittent renewable energy resources that consider the impact of battery degradation on the system caused by the accumulation of charging and discharging cycles. In this study, a statistical model is presented for forecasting a day-ahead photovoltaic (PV) generation considering solar radiation and weather parameters. In addition, the technical performance of energy storage systems (ESS) should be evaluated by considering battery degradation that occurs during the charge and discharge cycles of the battery. In this study, a battery degradation model based on the data-driven method is used. Based on a suitable forecasting model, ESS scheduling is performed to charge the maximum amount of PV generation and discharge for the self-consumption of the customer load when PV generation ends. Since the battery is highly dependent on operating conditions such as depth of discharge, state of charge and temperature, two different ESS charge and discharge modes are proposed. From the simulation with the battery degradation model using parameters derived from experiments, we show that the battery is degraded along with charging cycles during testing periods. Variations in state of health are observed owing to the different characteristics of the battery according to the ESS operation modes, which are divided into the low and high SOC. Through experimental validation, it is proved that the state of charge (SOC), 0.45 is the optimal threshold that can determine the low and high SOC. Finally, the simulation results lead to the conclusion that the battery degradation in different operation modes should be taken into account to extend the end of life efficiently.
1. Introduction
While an increase in fossil energy consumption contributes to global warming, countries are seeking pathways to reduce greenhouse gas emissions by substituting fossil energy with renewable energy after the Paris agreement in 2015 [1]. Because of increasing concerns on grid resiliency caused by volatile renewable electricity generation from solar and wind, secure grid management has risen as a crucial factor in energy transition for climate change mitigation. In particular, the energy storage system (ESS) is expected to play a pivotal role in the distributed energy system which comprises variable renewable energy resources [2,3].
ESS is one of the methods to transfer energy from the electrical power system into various applications [4]. The ESS has been expected to bring benefits to market and system while stabilizing the electric market price, freeing the volatility by renewable energy, avoiding transmission congestion charges, and allowing a market-driven electricity dispatch through customer’s market participation [5]. However, there are a few countries that have set specific regulations or operating rules of the ESS in the electricity markets.
Some reports discussed possible services of the ESS as power generation, transmission and distribution (T&D) assets [6,7,8]. The main applications of the ESS can be grouped as balancing variable renewable generation and increasing the reliability and asset utilization of the grid. From a large-scale bulk storage to a substation storage and a distributed energy storage, detailed applications and their relevant operational goals in the system were analyzed [5,6]. Those applications were assessed in terms of size, duration, cycles and lifetime considering requirements for their necessity in industry and market.
When the ESS has cost-effectiveness to replace some part of the conventional T&D infrastructure in order to meet growing peak demand and reserve margin, it will get more importance in a position to respond during periods of high prices and operate within seconds to minutes of a signal in electricity market [7,9,10]. Th</text>
</source>
<source id="120" rank="55" type="academic" url="https://www.sciencedirect.com/science/article/abs/pii/S2352152X21012147" score="48" relevance="75" credibility="64" information="40" extraction="failed" subdirection="usable capacity">
<title>What drives capacity degradation in utility-scale battery energy ...</title>
<text>Abstract Battery energy storage systems (BESS) find increasing application in power grids to stabilise the grid frequency and time-shift renewable energy production. In this study, we analyse a 7.2 MW / 7.12 MWh utility-scale BESS operating in the German frequency regulation market and model the degradation processes in a semi-empirical way.</text>
</source>
<source id="284" rank="56" type="academic" url="https://doi.org/10.3390/batteries9120571" score="48" relevance="58" credibility="93" information="72" extraction="complete" subdirection="lithium ion batteries">
<title>Second-Life Batteries: A Review on Power Grid Applications, Degradation Mechanisms, and Power Electronics Interface Architectures</title>
<text>Citation: Hassan, A.; Khan, S.A.; Li, R.;
Su, W.; Zhou, X.; Wang, M.; Wang, B.
Second-Life Batteries: A Review on
Power Grid Applications, Degradation
Mechanisms, and Power Electronics
Interface Architectures. Batteries 2023,
9, 571. https://doi.org/10.3390/
batteries9120571
Academic Editors: Pascal Venet and
Eduardo Redondo-Iglesias
Received: 21 October 2023
Revised: 22 November 2023
Accepted: 24 November 2023
Published: 27 November 2023
Copyright: © 2023 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
batteries
Review
Second-Life Batteries: A Review on Power Grid Applications,
Degradation Mechanisms, and Power Electronics
Interface Architectures
Ali Hassan 1,†
 , Shahid Aziz Khan 1,†
 , Rongheng Li 1,†
 , Wencong Su 1,*
 , Xuan Zhou 1
 , Mengqi Wang 1
and Bin Wang 2
1 Department of Electrical and Computer Engineering, University of Michigan-Dearborn,
Dearborn, MI 48126, USA; alihssn@umich.edu (A.H.); shahidkh@umich.edu (S.A.K.);
rongheng@umich.edu (R.L.); xuanzhou@umich.edu (X.Z.); mengqiw@umich.edu (M.W.)
2 Sustainable Energy and Environmental Systems, Lawrence Berkeley National Laboratory,
Berkeley, CA 94720, USA; wangbin@lbl.gov
* Correspondence: wencong@umich.edu
† These authors contributed equally to this work.
Abstract: The adoption of electric vehicles (EVs) is increasing due to governmental policies focused
on curbing climate change. EV batteries are retired when they are no longer suitable for energy-
intensive EV operations. A large number of EV batteries are expected to be retired in the next
5–10 years. These retired batteries have 70–80% average capacity left. Second-life use of these battery
packs has the potential to address the increasing energy storage system (ESS) demand for the grid
and also to create a circular economy for EV batteries. The needs of modern grids for frequency
regulation, power smoothing, and peak shaving can be met using retired batteries. Moreover, these
batteries can also be employed for revenue generation for energy arbitrage (EA). While there are
articles reviewing the general applications of retired batteries, this paper presents a comprehensive
review of the research work on applications of the second-life batteries (SLBs) speciﬁc to the power
grid and SLB degradation. The power electronics interface and battery management systems for the
SLB are also thoroughly reviewed.
Keywords: second-life batteries; retired battery power grid applications; battery degradation; power
electronics interface; battery management system
1. Introduction
Electric vehicles (EVs) are replacing internal combustion engine (ICE) vehicles due
to the calls for CO2 emissions reduction and ﬁghting climate change. The number of
EVs around the globe is set to increase from 30 million in 2022 to 240 million in 2030 [1].
Moreover, total EV sales are expected to reach 25 million in 2025 and over 40 million in
2030 [1]. The battery packs used in the EVs are retired after the loss of 20% or 30% of
capacity (Ah) because they are no longer suitable for the energy-intensive EV operation.
Globally, the combined capacity of these retired batteries is expected to increase to an
excess of 200 GWh by 2030 [2]. On the other hand, the demand for the battery energy
storage system (BESS) for the grid is expected to grow to 183 GWh by 2030 [3]. The majority
of retired EV batteries are lithium-ion (Li-ion) batteries that can be either disposed of,
recycled, or repurposed. Disposing of huge quantities of battery packs is harmful to the
environment and also results in the loss of chemical elements. Recycling Li-ion batteries
is still a developing industry facing economic, logistical, and regulatory challenges to its
economic viability [4,5]. Repurposing the battery packs for second-life applications is a
viable and sustainable option.
Various terms t</text>
</source>
<source id="131" rank="57" type="article" url="https://chargie.org/battery-degradation-impact-of-temperature-and-charging-rates-on-lithium-ion-cell/" score="47" relevance="72" credibility="49" information="73" extraction="complete" subdirection="lithium ion batteries">
<title>Battery Degradation Explained: Temperature & Charging Rate Impact on ...</title>
<text>Lithium-ion batteries, the cornerstone of modern mobile devices and electric vehicles (EVs), are subject to a variety of factors that influence their lifespan. Among these, temperature and charging rates play a pivotal role in determining how quickly a battery degrades. Understanding these factors is essential for optimizing battery life and ensuring the longevity of devices powered by these batteries.
Read more about battery degradation in this comprehensive study.
The Role of Temperature in Battery Degradation
Temperature has a significant impact on the rate at which lithium-ion batteries degrade. Higher temperatures accelerate the chemical reactions inside the battery, leading to faster degradation. As shown in the chart below, the remaining capacity of a battery decreases significantly as the temperature increases, particularly after multiple charge cycles, a pattern also confirmed by NREL’s battery life degradation model.
In a real-world scenario, batteries exposed to temperatures as high as 45°C (113°F) can experience more than double the degradation compared to those kept at 25°C (77°F). For instance, after 200 charge cycles, a battery at 45°C may lose around 6.7% of its capacity, compared to only 3.3% at 25°C. This accelerated degradation is due to the growth of the solid-electrolyte interphase (SEI) layer and lithium plating, which reduce the battery’s effective capacity.
Chargie reduces heat buildup and keeps your battery in the safe zone.
Learn about Chargie →
The Impact of C-Rate on Battery Longevity
Charging speed, measured in C-rates, is another critical factor in battery degradation. The C-rate indicates how quickly a battery is charged relative to its capacity. Higher C-rates lead to increased stress on the battery’s internal components, accelerating degradation, especially when coupled with high temperatures.
At a 1C charge rate, the degradation is moderate, but as the C-rate increases to 2C and 4C, the remaining capacity drops sharply. For example, at 4C, the capacity loss is significantly greater, particularly at higher temperatures. This highlights the importance of managing both charging speed and temperature to preserve battery health.
The Detrimental Effect of Wireless Charging
Wireless charging, while convenient, can exacerbate battery degradation due to the heat it generates. Unlike wired charging, where heat dissipation is more efficient, wireless charging induces more heat in the battery, increasing the risk of thermal damage. This heat can accelerate the same degradation processes seen with high temperatures and high C-rates, leading to a shortened battery lifespan.
To mitigate these effects, it is recommended to use wireless chargers equipped with thermoelectric coolers. These coolers help manage the temperature during charging, reducing the thermal stress on the battery and thereby extending its life.
Mitigating Battery Degradation with Smart Charging Solutions
Given the detrimental effects of high temperatures and fast charging on battery life, products like Chargie offer an effective solution. Chargie is a charging limiter designed for phones and laptops that mitigates the effects of temperature and high charging rates (see Battery University BU-808 for detailed guidance) by:
- Limiting Charging Speed: By throttling the charging speed, Chargie reduces the stress on the battery, particularly at higher temperatures.
- Stopping the Charge Earlier: Instead of charging to 100%, Chargie allows users to set a lower maximum charge percentage, which can significantly extend battery life.
- Temperature Control: Chargie also monitors and limits the maximum battery temperature, preventing overheating and the associated accelerated degradation.
By using such smart charging solutions, users can significantly prolong the life of their devices, ensuring that their batteries maintain a higher capacity for a longer period.
Conclusion
Temperature and charging rates are two of the most significant factors influenci</text>
</source>
<source id="133" rank="58" type="article" url="https://empowerit.tech/battery-degradation-explained-the-causes-rates-prevention-in-2025/" score="47" relevance="69" credibility="51" information="74" extraction="complete" subdirection="usable capacity">
<title>Battery Degradation Explained: Causes, Rates & Prevention | 2025</title>
<text>What Is Battery Degradation and How Can You Prevent It?
Battery degradation is the gradual, irreversible loss of a battery’s capacity and performance over time, caused by chemical reactions, physical changes, and operational stress. Lead acid batteries degrade through sulfation and plate corrosion, losing 20-50% capacity within 3-5 years. Lithium-ion batteries degrade through SEI layer growth and lithium plating, typically reaching 80% capacity after 500-2,000 cycles. Graphene-based solid-state technology fundamentally eliminates these degradation mechanisms, delivering 500,000+ cycles with greater than 95% capacity retention over a 25-year lifespan—representing a paradigm shift in energy storage longevity. Empower IT provides energy storage solutions across all technology tiers, from conventional lead acid to advanced solid-state systems that virtually eliminate degradation concerns.
―
What Causes Battery Degradation?
Battery degradation occurs through multiple interconnected mechanisms that reduce a battery’s ability to store and deliver energy over time. Every rechargeable battery chemistry experiences degradation—the question is how quickly and through what processes. Understanding these mechanisms is essential for predicting battery lifespan, calculating total cost of ownership, and selecting the right technology for specific applications.
Degradation falls into two primary categories: calendar aging (degradation that occurs simply from time passing, even when the battery is not in use) and cycle aging (degradation caused by charging and discharging). Both processes are accelerated by temperature extremes, improper charging, and deep discharge cycles. The rate of degradation varies dramatically between battery chemistries, with some technologies losing significant capacity within months while others maintain performance for decades.
| Degradation Type | Mechanism | Primary Cause | 
|---|---|---|
| SEI Layer Growth | Solid electrolyte interphase film thickens on anode, consuming lithium ions | Calendar aging, high temperatures | 
| Sulfation | Lead sulfate crystals form on plates, blocking active material | Undercharging, storage at partial charge | 
| Lithium Plating | Metallic lithium deposits on anode surface | Fast charging, low temperatures | 
| Active Material Loss | Electrode material physically detaches or becomes inactive | Deep cycling, mechanical stress | 
| Electrolyte Decomposition | Chemical breakdown of electrolyte reduces ion transport | High voltage, elevated temperature | 
| Corrosion | Grid and plate materials oxidize and deteriorate | Overcharging, high temperatures | 
Research from CU Boulder published in Science (2024) revealed a previously unknown degradation mechanism: hydrogen molecules from battery electrolyte migrate to the cathode and occupy binding sites normally used by lithium ions. This discovery explains why even properly maintained batteries experience self-discharge and capacity loss over time—and highlights the fundamental limitations of liquid electrolyte battery designs.
How Fast Do Lead Acid Batteries Degrade?
Lead acid batteries—the oldest rechargeable battery technology, dating to 1859—degrade through several well-understood but largely unavoidable mechanisms. The primary degradation process is sulfation: during discharge, lead sulfate crystals form on the battery plates as a normal part of the chemical reaction. In a healthy battery, these crystals dissolve during recharging. However, if a battery remains in a discharged or partially charged state, the crystals grow larger and harden, permanently blocking active plate material.
According to Battery University, a properly maintained deep-cycle lead acid battery delivers 100-200 cycles before gradual decline begins, with replacement recommended when capacity drops to 70-80%. Starter batteries may last longer in cycle count but are not designed for deep discharge applications. The primary causes of premature lead acid failure include </text>
</source>
<source id="258" rank="59" type="academic" url="https://doi.org/10.3390/en15093227" score="47" relevance="57" credibility="93" information="74" extraction="complete" subdirection="batteries">
<title>A Review of EV Battery Utilization in Demand Response Considering Battery Degradation in Non-Residential Vehicle-to-Grid Scenarios</title>
<text>Citation: Leippi, A.; Fleschutz, M.;
Murphy, M.D. A Review of EV
Battery Utilization in Demand
Response Considering Battery
Degradation in Non-Residential
Vehicle-to-Grid Scenarios. Energies
2022, 15, 3227. https://doi.org/
10.3390/en15093227
Academic Editor: Enrique
Romero-Cadaval
Received: 16 March 2022
Accepted: 25 April 2022
Published: 28 April 2022
Publisher’s Note: MDPI stays neutral
with regard to jurisdictional claims in
published maps and institutional afﬁl-
iations.
Copyright: © 2022 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
energies
Review
A Review of EV Battery Utilization in Demand Response
Considering Battery Degradation in Non-Residential
Vehicle-to-Grid Scenarios
Andre Leippi 1,2, Markus Fleschutz 1,2
 and Michael D. Murphy 1,*
1 Department of Process, Energy and Transport Engineering, Munster Technological University,
T12 P928 Cork, Ireland; andre.leippi@mycit.ie (A.L.); markus.ﬂeschutz@mycit.ie (M.F.)
2 Institute of Refrigeration, Air-Conditioning, and Environmental Engineering, Karlsruhe University of
Applied Sciences, 76133 Karlsruhe, Germany
* Correspondence: michaeld.murphy@mtu.ie
Abstract: Integrating ﬂeets of electric vehicles (EVs) into industrial applications with smart grids is
an emerging ﬁeld of important research. It is necessary to get a comprehensive overview of current
approaches and proposed solutions regarding EVs with vehicle-to-grid and smart charging. In
this paper, various approaches to battery modeling and demand response (DR) of EV charging in
different decentralized optimization scenarios are reviewed. Modeling parameters of EVs and battery
degradation models are summarized and discussed. Finally, optimization approaches to simulate
and optimize demand response, taking into account battery degradation, are investigated to examine
the feasibility of adapting the charging process, which may bring economic and environmental
beneﬁts and help to alleviate the increasing demand for ﬂexibility. There is a lack of studies that
comprehensively consider battery degradation for EV ﬂeets in DR charging scenarios where corre-
sponding ﬁnancial compensation for the EV owners is considered. Therefore, models are required
for estimating the level of battery degradation endured when EVs are utilized for DR. The level of
degradation should be offset by providing the EV owner with subsidized or free electricity provided
by the company which is partaking in the DR. This trade-off should be optimized in such a manner
that the company makes cost savings while the EV owners are compensated to a level that is at least
commensurate with the level of battery degradation. Additionally, there is a lack of studies that have
examined DR in smart grids considering larger EV ﬂeets and battery degradation in multi-criteria
approaches to provide economic and environmental beneﬁts.
Keywords: multi-objective optimization; electric vehicle ﬂeet; electric vehicle charging; industrial
demand response; vehicle-to-grid; smart grid; battery degradation
1. Introduction
In an effort to achieve climate neutrality by 2050, the European Commission has
decided to design the European climate, energy, land use, transport, and taxation policies
in such a way that net greenhouse gas emissions can be reduced by at least 55% by 2030
compared to 1990 levels. For this purpose, the Climate Change Regulation formulates the
objectives in the transport sector that complement emissions trading. A key milestone
in the development of the transport sector will be stricter CO2 emission standards for
passenger cars and light commercial vehicles, which will accelerate the transition to zero-
emission mobility, as the average annual emissions of new vehicles will have to be 55%
lower from 2030 and 100% lower from 2035 compared to 2021 levels [1]. Therefore, all n</text>
</source>
<source id="17" rank="60" type="academic" url="https://www.sciencedirect.com/science/article/pii/S0306261920301446" score="47" relevance="78" credibility="59" information="32" extraction="failed" subdirection="batteries">
<title>Analysis of degradation in residential battery energy storage systems ...</title>
<text>This article examines the impact of residential battery energy storage (BES) systems' operational modes on the life (i.e. usable energy capacity) of t…</text>
</source>
<source id="235" rank="61" type="academic" url="https://doi.org/10.1016/j.est.2024.113208" score="47" relevance="81" credibility="63" information="19" extraction="failed" subdirection="batteries">
<title>Optimal scheduling strategy for hybrid energy storage systems of battery and flywheel combined multi-stress battery degradation model</title>
<text></text>
</source>
<source id="61" rank="62" type="article" url="https://www.whalebattery.com/blog-detail/battery-degradation" score="47" relevance="77" credibility="34" information="66" extraction="complete" subdirection="home battery storage degradation">
<title>Battery Degradation Explained: Meaning, Causes, Testing, and Prevention</title>
<text>✅ Battery Degradation Meaning and Causes✅ Battery Degradation Over Time✅ Effects of Usage, Charging, and Storage✅ Do Batteries Degrade If Not Used✅ Battery Health Checking✅ Battery Health Calculation Formula✅ Battery Degradation Rpairing and Prevention✅ Conclusion✅ FAQ
Battery degradation refers to the gradual and irreversible decline in a battery’s ability to store and deliver energy. It affects all rechargeable batteries and begins from the moment a battery is first manufactured. Over time, chemical and structural changes inside the battery reduce capacity, increase internal resistance, and limit overall performance. Understanding battery degradation is essential for evaluating battery health, estimating remaining lifespan, and managing long-term device reliability.
Battery Degradation Meaning and Causes
Battery degradation is caused by permanent chemical aging processes inside the battery. Unlike temporary performance loss due to cold temperatures or heavy load, degradation does not recover once it occurs.
The main causes include:
•
 Electrode material aging, where active materials slowly lose their ability to store ions
•
 Electrolyte decomposition, which reduces ion transport efficiency
•
 Growth of internal resistance, leading to greater heat generation and voltage drop
These changes accumulate with time and usage, making degradation an unavoidable aspect of battery life.
Battery Degradation Over Time
Battery degradation progresses both with usage and calendar time.
•
 Degradation Rate (How Fast Batteries Degrade)
The degradation rate describes how quickly a battery loses capacity. This rate depends on factors such as temperature, charge and discharge current, depth of discharge, and battery chemistry. High heat and heavy cycling accelerate degradation, while moderate operating conditions slow it.
•
 Degradation Timeline (How Long It Takes to Notice Degradation)
Battery degradation begins immediately, but noticeable performance loss typically appears after hundreds of cycles or several years of use. In high-demand applications, degradation becomes apparent sooner due to frequent cycling and higher operating temperatures.
Effects of Usage, Charging, and Storage
Does Fast Charging or Supercharging Degrade Batteries? Fast charging and supercharging increase internal heat and electrical stress. While modern battery management systems reduce immediate damage, frequent high-current charging accelerates long-term degradation compared to slower charging methods.
Do Batteries Degrade If Not Used
Batteries degrade even when not in use. This process, known as calendar aging, occurs because internal chemical reactions continue during storage. High storage temperatures and extreme states of charge further increase degradation risk.
Battery Degradation in Real-World Applications, Battery degradation affects all applications, but its impact varies by usage pattern. 
•
 Electric vehicles experience gradual range reduction as degradation progresses
•
 Smartphones, including modern phone batteries, show shorter daily runtime over time
•
 Lithium-based systems, such as lithium-ion and lithium iron phosphate (LiFePO4), generally degrade more slowly when operated within recommended limits
Although degradation mechanisms vary slightly between chemistries, capacity loss and resistance growth are common across most battery types.
Battery Health Checking
Battery health reflects the extent of degradation and can be assessed through performance-based measurements. Common indicators of degradation include:
•
 Reduced usable capacity
•
 Increased charging frequency
•
 Shorter runtime under similar conditions
•
 Greater voltage drop under load
•
 Some devices provide built-in health indicators, but real-world performance remains a reliable measure.
Battery Health Calculation Formula
Battery health can be calculated by comparing current capacity to original capacity:
•
 Battery Health (%) = (Measured Capacity ÷ Original Capacity) × 100
•
 Example (Lit</text>
</source>
<source id="73" rank="63" type="academic" url="http://arxiv.org/abs/2611.12555v1" score="47" relevance="71" credibility="75" information="57" extraction="complete" subdirection="usable capacity">
<title>Degradation-Aware Participation of Battery Storage in Frequency Regulation Markets</title>
<text>Electrical Engineering and Systems Science > Systems and Control
  [Submitted on 9 Nov 2026]
Title:Degradation-Aware Participation of Battery Storage in Frequency Regulation Markets
View PDF HTML (experimental)
            Abstract:As data centers make the load on the power grid fluctuate faster, frequency regulation grows more valuable. Battery energy storage systems (BESSs) are well suited to provide frequency regulation, but providing this service speeds up aging, especially during operation at extreme state of charge (SoC). In the PJM interconnection, the grid operator supplies a regulation signal that a participating BESS is expected to follow, within a capacity that it must bid before the signal is known. Accordingly, we decompose the degradation-aware frequency regulation problem into a bidding layer and an operations layer. For bidding, we propose an adaptive strategy, assuming perfect tracking in which the bid depends on the SoC expected at the start of the bid period by means of choosing basepoints. For operation, the BESS further protects its battery by deliberately giving up a perfect performance score, to keep its SoC away from the extremes. On the PJM regulation signal and prices of 2023, adaptive bids lengthen the battery life by $31\%$ against bidding full capacity, for $2.2\%$ of the revenue. Giving up a perfect score in operation lengthens the battery life of constant bids by $10\%$ to $27\%$, at a change in revenue of at most $0.2\%$.
    
Current browse context:
eess.SY
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.</text>
</source>
<source id="171" rank="64" type="academic" url="https://doi.org/10.3390/en10122107" score="46" relevance="57" credibility="93" information="71" extraction="complete" subdirection="lithium ion batteries">
<title>Lithium-Ion Battery Storage for the Grid—A Review of Stationary Battery Storage System Design Tailored for Applications in Modern Power Grids</title>
<text>energies
Review
Lithium-Ion Battery Storage for the Grid—A Review
of Stationary Battery Storage System Design Tailored
for Applications in Modern Power Grids
Holger C. Hesse * ID , Michael Schimpe † ID , Daniel Kucevic † ID and Andreas Jossen ID
Department of Electrical and Computer Engineering, Technical University of Munich (TUM),
80333 Munich, Germany; Michael.Schimpe@tum.de (M.S.); Dnaiel.Kucevic@tum.de (D.K.);
Andreas.Jossen@tum.de (A.J.)
* Correspondence: holger.hesse@tum.de; Tel.: +49-89-289-26964
† These authors contributed equally to this work.
Received: 18 November 2017; Accepted: 1 December 2017; Published: 11 December 2017
Abstract: Battery energy storage systems have gained increasing interest for serving grid support
in various application tasks. In particular, systems based on lithium-ion batteries have evolved
rapidly with a wide range of cell technologies and system architectures available on the market.
On the application side, different tasks for storage deployment demand distinct properties of the
storage system. This review aims to serve as a guideline for best choice of battery technology,
system design and operation for lithium-ion based storage systems to match a speciﬁc system
application. Starting with an overview to lithium-ion battery technologies and their characteristics
with respect to performance and aging, the storage system design is analyzed in detail based on an
evaluation of real-world projects. Typical storage system applications are grouped and classiﬁed
with respect to the challenges posed to the battery system. Publicly available modeling tools for
technical and economic analysis are presented. A brief analysis of optimization approaches aims to
point out challenges and potential solution techniques for system sizing, positioning and dispatch
operation. For all areas reviewed herein, expected improvements and possible future developments
are highlighted. In order to extract the full potential of stationary battery storage systems and
to enable increased proﬁtability of systems, future research should aim to a holistic system level
approach combining not only performance tuning on a battery cell level and careful analysis of the
application requirements, but also consider a proper selection of storage sub-components as well as
an optimized system operation strategy.
Keywords: battery energy storage; lithium ion; storage system design; grid connection; stationary
application; operation strategy; techno-economic analysis; battery aging; storage modelling; optimization
1. Introduction
In academia, it is common sense, that an intensiﬁed deployment of Renewable Energy Sources
(RES) is the most promising strategy to pave a way towards a highly desired more sustainable electricity
supply [1]. The analysis of recent developments clearly shows an ongoing success of increasing RES
penetration and allows a projection towards RES having a crucial role of energy supply in a future
sustainable energy system [2]. With higher shares of Photovoltaic (PV) and wind-turbine electric
generators installed in modern power grids, the task of balancing electricity demand and power
supply over time for all demand points connected to the grid becomes increasingly challenging [3].
It is necessary to match distributed and intermittent power generation with load demand for all
times within the entire grid. While measures taken in power grid expansion and ﬂexible demand
allow for improved relocation and balancing of electricity ﬂows, Energy Storage Systems (ESS) are
Energies 2017, 10, 2107; doi:10.3390/en10122107 www.mdpi.com/journal/energies
Energies 2017, 10, 2107 2 of 42
capable to effectively equalize ﬂuctuations and can compensate a mismatch of power generation and
consumption via a coordinated power supply and energy time-shift.
Comprehensive overview to the manifold ESS technologies and their suitability to grid relieving
applications have been given in various contributions [4–7]. Therein individual strength a</text>
</source>
<source id="103" rank="65" type="article" url="https://beyondtheurban.com/off-grid-battery-storage-alternatives/" score="46" relevance="68" credibility="45" information="76" extraction="complete" subdirection="tesla powerwall">
<title>Off-Grid Battery Storage Alternatives to Tesla Powerwall Explored</title>
<text>When we talk about home energy storage, Tesla’s Powerwall often dominates the headlines. Yet today, it is safe to say, several off-grid battery storage alternatives to Tesla Powerwall are proving just as reliable, often with better value for money. For those building off-grid homes or seeking energy independence, exploring alternatives can lead to smarter, more affordable solutions.
This guide explores the best-performing options, comparing price, lifespan, and integration with smart living. Whether you’re considering a minimalist cabin or a fully equipped prefab home, these insights will help you make an informed and future-proof choice.
Table of Contents
Why Look Beyond Tesla for Off-Grid Storage?
Tesla Powerwall is popular, but it isn’t always the most practical choice. The upfront cost, installation requirements, and availability issues can deter rural or off-grid homeowners. Moreover, not all homes need Tesla’s premium features; they need reliable storage tailored to specific conditions and budgets.
The “best” battery depends on your context budget, installation preferences, and energy needs rather than brand recognition alone. According to IRENA’s 2023 battery storage outlook, costs continue to decline for lithium iron phosphate (LFP) systems, making them highly competitive.
Top Off-Grid Battery Storage Alternatives in 2025
Each manufacturer offers its own strengths, whether that’s price, modularity, or integration with solar systems. Below we’ll explore five of the most popular non-Tesla options shaping today’s off-grid storage market.
Enphase IQ Batteries: Smart Integration at Scale
Enphase has become a serious contender by combining storage with its microinverter technology. For homeowners already using Enphase solar, the IQ Battery integrates seamlessly.
- Capacity & Modularity: IQ Battery 10C offers 10 kWh capacity with modular expansion
- Lifespan: 15-year warranty with 6,000+ cycles
- Price: Around $1,300 per kWh installed
- Best For: Homes with existing Enphase microinverter systems wanting seamless integration
Enphase’s design philosophy makes it a natural fit for those pursuing smart prefab homes with integrated tech.
LG Chem RESU: Compact and Reliable
The LG Chem RESU series remains a favourite for homeowners needing compact, wall-mounted batteries. Known for reliability and strong warranties, RESU offers solid performance in limited space.
- Capacity: 6.5–16 kWh options
- Warranty: 10 years with 60–70% capacity retention
- Price: $9,000–$15,000 installed
- Best For: Homes with limited indoor space requiring reliable performance
This makes LG Chem an attractive option for those considering insurance for prefab homes where warranties and guarantees play a big role.
EG4 Lithium Batteries: Affordable, DIY-Friendly Storage
EG4 is gaining momentum among off-grid enthusiasts. These batteries are competitively priced, offer modular setups, and are particularly attractive to homeowners managing DIY installations themselves or working with local installers.
- Chemistry: Lithium Iron Phosphate (LFP)
- Cycle Life: 7,000+ cycles at 80% discharge depth
- Price: Around $786 per kWh
- Best For: Budget-conscious off-grid households needing flexibility and expandability
In the US, going off-grid to reduce bills is one of the main drivers behind EG4 adoption. A case reported in CleanTechnica highlighted households saving 20% on installation by opting for modular EG4 packs over Powerwall.
BYD Battery-Box Premium: Scalable European Solution
BYD, a Chinese manufacturer with strong European presence, offers proven off-grid performance. The Battery-Box Premium provides both high-voltage and low-voltage options, making it adaptable for different system sizes.
- Capacity: 3.8 kWh modules, stackable up to 66 kWh
- Chemistry: LFP with high safety record
- Warranty: 10 years
- Best For: Larger off-grid projects needing substantial, scalable storage
The Battery-Box Premium is often used in rural solar installations according to SolarPower</text>
</source>
<source id="67" rank="66" type="academic" url="http://arxiv.org/abs/2211.12481v1" score="46" relevance="72" credibility="82" information="44" extraction="complete" subdirection="usable capacity">
<title>Quality Analysis of Battery Degradation Models with Real Battery Aging Experiment Data</title>
<text>Electrical Engineering and Systems Science > Systems and Control
  [Submitted on 22 Nov 2022]
Title:Quality Analysis of Battery Degradation Models with Real Battery Aging Experiment Data
View PDF
            Abstract:The installation capacity of energy storage system, especially the battery energy storage system (BESS), has increased significantly in recent years, which is mainly applied to mitigate the fluctuation caused by renewable energy sources (RES) due to the fast response and high round-trip energy efficiency of BESS. The main components of majority of BESSs are lithium-ion batteries, which will degrade during the BESS daily operation. Heuristic battery degradation models are proposed to consider the battery degradation in the operations of energy systems to optimize the scheduling. However, those heuristic models are not evaluated or demonstrated with real battery degradation data. Thus, this paper will perform a quality analysis on the popular heuristic battery degradation models using the real battery aging experiment data to evaluate their performance. A benchmark model is also proposed to represent the real battery degradation value based on the averaged cycle value of the experimental data.
    
Current browse context:
eess.SY
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.</text>
</source>
<source id="135" rank="67" type="article" url="https://batteryswapcabinet.com/lithium-ion-battery-degradation-explained/" score="46" relevance="93" credibility="24" information="33" extraction="failed" subdirection="lithium ion batteries">
<title>Lithium-Ion Battery Degradation Explained: Why Do Batteries Become Less ...</title>
<text>Why does lithium-ion battery degradation occur over time? Learn the real causes of capacity fade and proven strategies to extend battery life.</text>
</source>
<source id="198" rank="68" type="academic" url="https://doi.org/10.1109/ICCUBEA69821.2026.11701959" score="45" relevance="69" credibility="75" information="38" extraction="partial" subdirection="lithium ion batteries">
<title>Machine Learning Approaches for State of Health Estimation in Lithium-Ion Batteries: An Exploratory Analysis of the NASA Battery Dataset</title>
<text>Machine Learning Approaches for State of Health Estimation in Lithium-Ion Batteries: An Exploratory Analysis of the NASA Battery Dataset | IEEE Conference Publication | IEEE Xplore</text>
</source>
<source id="18" rank="69" type="article" url="https://www.powelab.org/guides/residential-battery-storage-lifespan-and-degradation-guide" score="45" relevance="66" credibility="46" information="82" extraction="complete" subdirection="lithium">
<title>Residential Battery Storage Lifespan & Degradation Guide | PowerLab</title>
<text>Battery Energy Storage & Electrochemistry Guide
Residential Battery Storage Lifespan, Cycle Degradation & Thermal Loss Guide
An engineering guide to stationary battery storage degradation. Learn how to model cycle-life fade, calendar aging, depth-of-discharge kinetics, and ambient temperature derating across lithium iron phosphate (LiFePO4) and nickel-manganese-cobalt (NMC) chemistries.
Battery Capacity & Usable Energy Sizing Engine
Calculate nominal and usable battery energy across voltage baselines, depth-of-discharge boundaries, and amp-hour ratings, and test multi-year State of Health (SoH %) retention derating.
Convert battery capacity
1. Electrochemistry Foundations: LiFePO4 vs. NMC Degradation Mechanics
Residential stationary battery energy storage systems (BESS) experience two concurrent, irreversible degradation phenomena: Cycle-Life Fade (mechanical and chemical wear from active lithium-ion movement) and Calendar Aging (passive thermodynamic degradation occurring over elapsed time).
The rates and mechanisms of degradation are governed by electrode materials, electrolyte stability, and operating conditions:
- Lithium Iron Phosphate (LiFePO4 / LFP): Features an olivine crystal lattice with high structural stability during lithium insertion and extraction. Volumetric expansion during full charge/discharge is modest (~6.5% in typical cell studies), reducing micro-cracking of active particles. LFP exhibits high thermal runaway onset temperatures (>270°C in standard adiabatic tests) and commonly delivers approximately 3,500 to 6,000+ equivalent full cycles (EFC) under 25°C laboratory conditions before reaching 80% capacity retention.
- Nickel Manganese Cobalt (NMC): Utilizes a layered oxide crystal structure providing higher gravimetric energy density (typically 180–250 Wh/kg at pack level vs. 120–160 Wh/kg for LFP). However, repeated lithium de-intercalation induces anisotropic lattice strain (~8%–10% volumetric swing). At elevated states of charge (>80%–90% SoC) and temperatures, transition metal dissolution into the electrolyte accelerates Solid Electrolyte Interphase (SEI) growth, typically resulting in 1,500 to 3,000 cycles under comparable laboratory conditions.
2. Depth of Discharge (DoD) & Equivalent Full Cycle (EFC) Kinetics
Battery warranties and sizing analyses quantify usage in terms of Equivalent Full Cycles (EFC). One EFC represents cumulative energy throughput equal to 100% of nameplate battery capacity:
Illustrative Linear Battery Degradation Screening Model
An illustrative engineering screening model that approximates retained nominal battery capacity from cumulative cycling throughput and elapsed calendar time under moderate operating conditions. Not a substitute for manufacturer warranty specifications or multi-physics electrochemical modeling.
Variable Definitions
- Q_rem(t)Retained Nominal Capacity(kWh)
  Remaining nameplate capacity at year t
- Q_0Initial Nameplate Capacity(kWh)
  Beginning-of-life nameplate rated capacity
- EFCEquivalent Full Cycles(Cycles)
  Cumulative throughput normalized to full nameplate cycles (Cycles × DoD)
- δ_cycleCycle Fade Coefficient(% / EFC)
  Illustrative capacity fade per EFC (e.g., ~0.0035%/EFC for LFP at 80% DoD, 25°C)
- t_yrCalendar Elapsed Time(Years)
  Operating life duration
- δ_calCalendar Aging Coefficient(% / Year)
  Illustrative annual calendar capacity loss (e.g., ~1.05%/year at 25°C, 50% SoC)
- k_tempTemperature Factor(Dimensionless (1.0 @ 25°C))
  Arrhenius thermal acceleration factor for non-standard temperatures
- DoDOperational Depth of Discharge(Fraction)
  Programmed daily cycling window (e.g., 80% = 0.80)
Calculation Notes
- Retained nominal capacity is the total cell capacity at year t. Daily usable energy requires multiplying by the operational DoD window (e.g., 10.70 kWh nominal × 80% DoD = 8.56 kWh usable).
- Real-world calendar aging exhibits non-linear kinetics (often approximating square-root-of-time √t in stable SEI regimes), and high tempera</text>
</source>
<source id="200" rank="70" type="academic" url="https://doi.org/10.1039/d5ya00065c" score="45" relevance="76" credibility="59" information="33" extraction="failed" subdirection="lithium ion batteries">
<title>A Comprehensive Review of Lithium-Ion Battery Components Degradation and Operational Considerations: A Safety Perspective</title>
<text>As the demand for sustainable energy storage solutions grows, lithium-ion batteries (LIBs) remain at the forefront of modern energy technologies, widely adopted in electric vehicles and energy storage systems. Although...</text>
</source>
<source id="208" rank="71" type="academic" url="https://doi.org/10.25163/energy.3110186" score="45" relevance="57" credibility="95" information="59" extraction="complete" subdirection="lithium ion batteries">
<title>Lifecycle Analysis of Battery Storage Technologies: Environmental and Economic Perspectives</title>
<text>Energy Environment and Economy
Lifecycle Analysis of Battery Storage Technologies: Environmental and Economic Perspectives
Bereket Tsegai Habte 1*, Ahmed Mohmed Dafalla 1*
Energy Environment and Economy 3 (1) 1-8 https://doi.org/10.25163/energy.3110186
Submitted: 08 January 2024 Revised: 14 March 2024 Published: 20 March 2024
Abstract
Battery storage technologies play a vital role in modern energy systems by enhancing grid stability and supporting the transition to renewable energy. However, the full lifecycle of these technologies, from raw material extraction to end-of-life disposal, presents significant environmental and economic challenges. This review examines the lifecycle of battery storage technologies, focusing on lithium-ion, lead-acid, sodium-ion, and emerging solid-state batteries. It explores the ecological footprint of mining critical materials, the energy-intensive manufacturing process, the performance and longevity of batteries during use, and the challenges of disposal and recycling.The environmental impact of battery storage technologies is substantial. Mining operations for lithium, cobalt, and nickel result in habitat destruction, water pollution, and carbon emissions. The manufacturing phase is energy-intensive, contributing to greenhouse gas emissions, while battery degradation and energy losses during use further affect sustainability. End-of-life management remains a challenge, with recycling technologies struggling to recover valuable materials efficiently. Economically, battery storage remains costly despite recent advancements. The declining cost of lithium-ion batteries has driven widespread adoption, but price fluctuations in raw materials and geopolitical risks continue to impact affordability. Lead-acid batteries offer a lower-cost alternative but suffer from shorter lifespans and environmental concerns. Sodium-ion and solid-state batteries present promising alternatives but require further technological improvements to become commercially viable.A comprehensive lifecycle analysis is essential for making informed decisions about battery adoption and sustainability strategies. Government policies, technological innovations, and improved recycling methods can mitigate the negative environmental and economic impacts of battery storage technologies. By evaluating the full lifecycle of these technologies, this review provides insights into sustainable energy storage solutions that balance efficiency, cost, and environmental responsibility.
Keywords: Battery storage, lifecycle analysis, environmental impact, economic feasibility, lithium-ion batteries, sustainability, energy storage
References
Ahmed, S., Nelson, P. A., & Gallagher, K. G. (2016). Cost and energy demand of producing lithium battery cathode materials. Journal of Power Sources, 320, 1–17. https://doi.org/10.1016/j.jpowsour.2016.04.095
Ambrose, H., & Kendall, A. (2019). Understanding the future of lithium-ion battery waste in the United States. Environmental Science & Technology, 53(13), 7982–7990. https://doi.org/10.1021/acs.est.9b01639
BloombergNEF. (2020). Battery pack prices fall as market ramps up with EV growth. Retrieved from https://about.bnef.com/blog/battery-pack-prices
Chiri?a, D., Istriteanu, S., Gheorghe, I., & Bajenaru, V.-D. (2021). Aspects Related to Current Recycling Methods and Trends in Implementing the Principles of the Circular Economy for Lithium-Ion Batteries. Materials Science Forum, 1014, 403-410.
Ciez, R. E., & Whitacre, J. F. (2019). Examining different recycling processes for lithium-ion batteries. Nature Sustainability, 2(2), 148–156. https://doi.org/10.1038/s41893-019-0222-5
Dunn, J. B., Gaines, L., Kelly, J. C., James, C., & Gallagher, K. G. (2015). The significance of Li-ion batteries in electric vehicle life-cycle energy and emissions and recycling’s role in its reduction. Energy & Environmental Science, 8(1), 158–168. https://doi.org/10.1039/C4EE03029J
Ellingsen, L. A. W., Hung, C. R., Majeau-Bettez, G., S</text>
</source>
<source id="26" rank="72" type="academic" url="http://arxiv.org/abs/1703.07968v2" score="45" relevance="70" credibility="77" information="50" extraction="complete" subdirection="batteries">
<title>A Convex Cycle-based Degradation Model for Battery Energy Storage Planning and Operation</title>
<text>Mathematics > Optimization and Control
  [Submitted on 23 Mar 2017 (v1), last revised 5 Apr 2017 (this version, v2)]
Title:A Convex Cycle-based Degradation Model for Battery Energy Storage Planning and Operation
View PDF HTML (experimental)
            Abstract:A vital aspect in energy storage planning and operation is to accurately model its operational cost, which mainly comes from the battery cell degradation. Battery degradation can be viewed as a complex material fatigue process that based on stress cycles. Rainflow algorithm is a popular way for cycle identification in material fatigue process, and has been extensively used in battery degradation assessment. However, the rainflow algorithm does not have a closed form, which makes the major difficulty to include it in optimization. In this paper, we prove the rainflow cycle-based cost is convex. Convexity enables the proposed degradation model to be incorporated in different battery optimization problems and guarantees the solution quality. We provide a subgradient algorithm to solve the problem. A case study on PJM regulation market demonstrates the effectiveness of the proposed degradation model in maximizing the battery operating profits as well as extending its lifetime.
    
Submission history
From: Yuanyuan Shi [view email]
[v1] Thu, 23 Mar 2017 08:53:47 UTC (374 KB)
[v2] Wed, 5 Apr 2017 19:19:14 UTC (375 KB)
Current browse context:
math.OC
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.</text>
</source>
<source id="262" rank="73" type="academic" url="https://doi.org/10.1149/2.1181714jes" score="45" relevance="55" credibility="92" information="72" extraction="complete" subdirection="usable capacity">
<title>Comprehensive Modeling of Temperature-Dependent Degradation Mechanisms in Lithium Iron Phosphate Batteries</title>
<text>Abstract
For reliable lifetime predictions of lithium-ion batteries, models for cell degradation are required. A comprehensive semi-empirical model based on a reduced set of internal cell parameters and physically justified degradation functions for the capacity loss is developed and presented for a commercial lithium iron phosphate/graphite cell. One calendar and several cycle aging effects are modeled separately. Emphasis is placed on the varying degradation at different temperatures. Degradation mechanisms for cycle aging at high and low temperatures as well as the increased cycling degradation at high state of charge are calculated separately. For parameterization, a lifetime test study is conducted including storage and cycle tests. Additionally, the model is validated through a dynamic current profile based on real-world application in a stationary energy storage system revealing the accuracy. Tests for validation are continued for up to 114 days after the longest parametrization tests. The model error for the cell capacity loss in the application-based tests is at the end of testing below 1% of the original cell capacity and the maximum relative model error is below 21%.
This is an open access article distributed under the terms of the Creative Commons Attribution 4.0 License (CC BY, http://creativecommons.org/licenses/by/4.0/), which permits unrestricted reuse of the work in any medium, provided the original work is properly cited.
Today, stationary energy storage systems utilizing lithium-ion batteries account for the majority of new storage capacity installed.1 In order to meet technical and economic requirements, the specified system lifetime has to be ensured.
For reliable lifetime predictions, cell degradation models are necessary. Physicochemical models that include aging mechanisms are based on a detailed set of parameters which are often not readily available, computationally costly and require experimental parameterization of degradation rates.2–4 Instead, purely empirical models can be parameterized without knowledge of internal cell setup through extensive testing. Several purely empirical studies capture calendar aging5,6 or cycle aging7,8 without evaluating interdependencies. Through superposition, some empirical model approaches combine calendar and cycle aging9–12 but tend to neglect the temperature dependence of the cycle aging mechanisms and are prone to extrapolation errors due to the utilized mathematical functions.
Due to the limited knowledge about degradation mechanisms, empirically based models conventionally lump multiple degradation effects into single functions. This leads to the aforementioned prediction errors when deviating from the parameterization test conditions. E.g. for cycle aging, Waldmann et al. reported a transition of dominating aging mechanisms at 25°C.13 The aging for temperatures above 25°C was attributed to the solid-electrolyte interface (SEI) growth and cathode degradation, while below 25°C the aging was attributed to lithium plating. In fact, for an improved understanding of cell internal degradation, model development should aim for a separation of the degradation mechanisms wherever possible. The respective mechanisms can then be modeled through functions that are suitable for the degradation driving factors.
In this work, a comprehensive semi-empirical capacity loss model for lithium-ion cells is introduced. A novelty of the approach is that a reduced set of internal cell data, i.e. electrode half-cell potential curves, is integrated into the model development. Further, various capacity loss mechanisms for calendar and cycle aging are captured separately in an empirical, yet physically supported approach.
For parameterization through experimental data, a lifetime test study is conducted. Cell type and experimental parameters are in accordance with an application in stationary systems. Stationary systems require a long lifetime in terms of cycles (e.g. thousands of cycles</text>
</source>
<source id="55" rank="74" type="forum" url="https://www.reddit.com/r/AskEngineers/comments/dcucds/lithium_ion_battery_degradation_in_extreme/" score="44" relevance="89" credibility="27" information="35" extraction="skipped" subdirection="lithium ion batteries">
<title>Lithium ion battery degradation in extreme ambient temps (non ... - Reddit</title>
<text>Lithium ion battery degradation in extreme ambient temps (non-operational) I'm familiar with how being overcharged or undercharged or overheating while in use can degrade lithium ion batteries. How sensitive are they to being stored in extreme temperatures, though? While turned off.</text>
</source>
<source id="174" rank="75" type="academic" url="https://doi.org/10.1016/j.est.2022.105634" score="44" relevance="67" credibility="73" information="40" extraction="failed" subdirection="lithium ion batteries">
<title>Aging aware operation of lithium-ion battery energy storage systems: A review</title>
<text>The amount of deployed battery energy storage systems (BESS) has been increasing steadily in recent years. For newly commissioned systems, lithium-ion batteries have emerged as the most frequently used technology due to their decreasing cost, high efficiency, and high cycle life. As a result of a multitude of cell internal aging mechanisms, lithium-ion batteries are subject to degradation. The effects of degradation, in particular decreasing capacity, increasing resistance, and safety implications, can have significant impact on the economics of a BESS. Influenced by aging stress factors such as the state of charge , charge–discharge rate, cycle count, and temperature, the extent of degradation is directly affected by the operating conditions. Significant amount of literature can be found that focuses on aging aware operation of BESSs. In this review, we provide an overview of relevant aging mechanisms as well as degradation modeling approaches, and deduce the key aspects from the state of the art in those topics for BESS operation. Following that, we review and categorize methods that aim to increase BESS lifetime by accounting for battery degradation effects in the operation strategy. The literature shows that using empirical or semi-empirical degradation models as well as the exact solution approach of mixed integer linear programming are particularly common for that purpose, as is the method of defining aging costs for the objective function. Furthermore, through a simula</text>
</source>
<source id="60" rank="76" type="article" url="https://www.wattcharger.com/knowledge/battery-degradation-explained" score="44" relevance="85" credibility="24" information="47" extraction="complete" subdirection="batteries lose capacity">
<title>Battery Degradation Explained - wattcharger.com</title>
<text>Battery Degradation Explained
All batteries gradually lose capacity over time. This is normal and factored into how home battery systems are designed.
Battery degradation refers to the slow and gradual reduction in how much energy a battery can store over its lifetime. This process is normal and happens with all battery technologies, including those used in home energy storage systems.
Degradation occurs as the battery is charged and discharged over time. Each cycle causes a very small amount of wear on the battery cells. Modern home batteries are designed to manage this carefully, spreading usage in a way that helps protect long-term performance.
Most manufacturers provide warranties that guarantee a minimum level of capacity after a certain number of years or cycles. This reflects the expected, predictable nature of degradation rather than sudden failure.
How quickly degradation occurs depends on several factors. These include how often the battery is used, how deeply it is discharged, temperature conditions, and how the system is configured. Built-in management systems automatically limit extreme charging and discharging to protect battery health.
It is normal for a battery to lose a small percentage of capacity each year. This usually happens gradually and is not noticeable in day-to-day use. The battery continues to operate normally, just with slightly reduced storage capacity over time.
Even as capacity reduces, a battery can still provide meaningful benefits such as reducing grid usage, supporting solar self-consumption, and providing backup power if configured to do so.
In most cases, battery degradation does not affect system reliability. It simply reflects the natural ageing of the technology.</text>
</source>
<source id="48" rank="77" type="article" url="https://modoenergy.com/research/en/battery-energy-storage-degradation-cycling-warranty" score="44" relevance="79" credibility="30" information="55" extraction="complete" subdirection="lithium ion batteries">
<title>Degradation and cycling: how it affects your battery</title>
<text>Degradation and cycling: how it affects your battery
How will degradation affect your battery? Well, all lithium-ion batteries degrade with use. We know this from our mobile phones - after a few years of use, the length of time that they hold their charge reduces.
The same is true for stationary battery energy storage applications. Over time, the system will degrade. This reduces the total energy that the system can hold. But what causes this degradation?
To understand degradation, we need to go back to basics. Time for a quick chemistry lesson!
Chemistry 101: How does a lithium-ion battery work?
Lithium-ion batteries are made of an anode (typically graphite), a lithium-based cathode (commonly lithium-iron-phosphate (LFP) or lithium-nickel-manganese-cobalt (NMC)), and a liquid electrolyte that separates the two.
When the battery discharges, positively-charged lithium ions move from the negative anode toward the positive cathode via the electrolyte. This movement of ions causes a flow of electrons in the other direction, which produces a current - and electricity. Charging the battery works in reverse, with ions flowing from the cathode to the anode.
Why does this cause degradation?
This chemical process happens every time the battery charges or discharges. This process causes physical changes to the battery, which cause degradation.
To start, a solid-electrolyte interphase (SEI) layer forms on the surface of the anode. This is caused by the liquid electrolyte solidifying when reacting with the anode.
This layer traps lithium ions, restricting them from flowing between the anode and cathode. This ultimately reduces the energy the battery can store and discharge.
A further cause of degradation is lithium plating. This is where metallic lithium forms on the surface of the anode when it can’t be absorbed. This captures more lithium ions and can cause the SEI to grow, further reducing energy capacity.
Excessive lithium plating can also cause the creation of dendrites. These excessive build-ups of metallic lithium can cause physical damage to the battery itself and even more catastrophic failures.
How does degradation change with use?
To some extent, batteries are degrading all the time. However, it gets worse every time the battery charges or discharges.
Charging and discharging can be measured in cycles - one cycle is equal to one full discharge of a battery's energy capacity.
This can either be done in one go (such as when wholesale trading), or in smaller bursts across a longer period of time (such as when providing frequency response).
The more cycles a battery does, the more degraded the battery becomes. Figure 2 (below) shows an example degradation curve for a battery energy storage system - based on different cycling rates.
It is common for the most severe degradation to occur at the beginning of the system's use - with degradation of up to 10% occurring in just the first year of use. The cell chemistry, the materials used, and the manufacturing quality will determine the amount of degradation.
Do certain actions worsen degradation?
Degradation occurs, to a small extent, passively - but worsens every time the system is used. Because of the nature of degradation, however, some actions will cause worse effects than others:
- High-power activities (i.e. actions at maximum power output).
- High depth of discharge activities (i.e. discharging from full to empty).
- Operation at extreme levels of state of charge.
- Operation at extreme temperatures.
Avoiding these activities will reduce the impact of degradation on the battery. However, it's common for safeguards to be in place to protect the most damaging actions (e.g. limits to the state of charge that can be reached).
How does this impact revenues?
It is important to understand how degradation will impact the business case for battery storage.
Wholesale trading
Degradation will reduce the system's energy capacity over time, reducing the amount of energy that can be discharged. </text>
</source>
<source id="184" rank="78" type="academic" url="https://doi.org/10.1016/j.apenergy.2020.114632" score="44" relevance="79" credibility="59" information="19" extraction="failed" subdirection="batteries">
<title>Analysis of degradation in residential battery energy storage systems for rate-based use-cases</title>
<text></text>
</source>
<source id="115" rank="79" type="article" url="https://voxbooster.com/blog/battery-degradation-statistics-2026/" score="44" relevance="59" credibility="62" information="84" extraction="complete" subdirection="batteries lose capacity">
<title>Battery Degradation Statistics (2026): 46 Data Points on Cycle Aging ...</title>
<text>Lithium-ion cells in consumer smartphones and portable computers typically forfeit 20% of their original chemical capacity within 500 to 1,000 charge cycles, establishing battery degradation as the primary physical driver of consumer hardware obsolescence worldwide. While silicon-carbon anode innovations and advanced battery health software have extended useful cell lifetimes over the past three product generations, thermal stress and aggressive fast-charging protocols continue to accelerate electrochemical wear. The data points below are drawn from official hardware service disclosures by Apple, Samsung, and Google, laboratory stress analyses by the IEEE, Battery University technical documentation, and tear-down benchmarks from iFixit.
For complementary insights into charging infrastructure and hardware lifecycles, review our research on USB-C adoption statistics 2026, smart home security statistics 2026, and 5G adoption statistics 2026.
TL;DR
- Modern flagship smartphone batteries retain 80% capacity after 1,000 full charge cycles, up from 500 cycles on legacy models (Apple Hardware Disclosures).
- Continuous ultra-fast charging (>65W) accelerates electrochemical capacity decay by 21.4% compared to standard charging (IEEE Transactions).
- Over 68% of consumers upgrade smartphones primarily due to perceived battery health degradation (Assurant Consumer Survey).
- Maintaining batteries between 20% and 80% state of charge reduces long-term degradation rates by roughly 42% (Battery University).
- Ambient charging temperatures above 35°C increase solid-electrolyte interphase growth rates by 115% (Journal of Power Sources).
- Laptop lithium-polymer battery packs exhibit an average annual capacity loss of 7.2% under hybrid work usage patterns (PCMark Battery Benchmark).
- Dynamic performance throttling initiates automatically on major smartphone operating systems when battery health dips below 80% (Apple Support).
- Only 16.4% of smartphone owners replace the internal battery rather than purchasing a replacement device (Consumer Reports).
- Lithium-iron-phosphate (LFP) alternative consumer cells achieve 2,500+ cycles before reaching 80% health (U.S. Department of Energy).
- Wireless charging induces on average 3.2°C to 5.8°C higher operating temperatures than wired USB-C connections (iFixit Thermal Lab).
- Global battery replacement service market reached $8.4 billion in annual revenue in 2026 (Counterpoint Research).
- Unregulated third-party replacement cells fail safety compliance standards at a rate of 28.6% upon independent laboratory testing (EU Product Safety).
1. Electrochemical Aging and Cycle Life Thresholds
Lithium-ion battery degradation stems from structural changes at the microscopic level: solid-electrolyte interphase (SEI) layer thickening, lithium plating on anodes, and micro-cracking of cathode active materials during repeated ion intercalation.
+-------------------------------------------------------------------------+
|                  BATTERY HEALTH DEGRADATION OVER CHARGE CYCLES          |
|                                                                         |
| 100% |==============================                                    |
|      |                              \                                   |
|  90% |                               \==========                        |
|      |                                          \                       |
|  80% |-------------------------------------------\======== [Critical 80%|
|      |                                            (Replacement Threshold|
|  70% |                                                    \====         |
|      +---------------------------------------------------------         |
|       0 Cycles        300 Cycles        600 Cycles      1,000 Cycles    |
+-------------------------------------------------------------------------+
Manufacturers rate consumer hardware cycle lifespans against the standard 80% retained capacity miles</text>
</source>
<source id="90" rank="80" type="docs" url="https://www.academia.edu/87521676/Analysis_of_degradation_in_residential_battery_energy_storage_systems_for_rate_based_use_cases" score="44" relevance="83" credibility="37" information="35" extraction="failed" subdirection="batteries">
<title>(PDF) Analysis of degradation in residential battery energy storage ...</title>
<text>Analysis of degradation in residential battery energy storage systems for rate-based use-cases — • Residential battery energy storage's life degradation analysis framework developed. • Framework integrates rate-based controls, climate, and battery chemistries/designs. • Cycling characteristics of batteries with rate-based use-cases vary</text>
</source>
<source id="86" rank="81" type="article" url="https://www.reinnovations.org/post/how-home-batteries-degrade-over-time-and-why-warranties-can-be-misleading" score="43" relevance="68" credibility="41" information="71" extraction="complete" subdirection="home battery storage degradation">
<title>How Home Batteries Degrade Over Time (And Why Warranties Can Be Misleading)</title>
<text>How Home Batteries Degrade Over Time (And Why Warranties Can Be Misleading)
Battery degradation is one of those topics that can sound alarming when viewed only through warranty language. Much like solar panel warranties, battery warranties are conservative guarantees, not predictions of when a battery stops being useful. A warranty defines the minimum performance a manufacturer is willing to stand behind, not the real world lifespan of the product.
To make this easier to understand, it helps to look at battery degradation through two lenses. One is the strict interpretation of warranty language. The other is what long term lithium battery data from stationary storage and electric vehicles actually shows. Using the FranklinWH aPower 2 as a reference point provides a clear, real world example because it uses modern lithium iron phosphate chemistry and is designed specifically for long term home energy storage.
Battery degradation simply means a gradual reduction in usable energy capacity over time. A battery does not suddenly fail at the end of its warranty. Instead, it slowly holds a bit less energy than it did when it was new. A 15 kilowatt hour battery may eventually behave like a 14 kilowatt hour battery, then a 13 kilowatt hour battery, and so on. This process is driven by normal chemical aging inside lithium cells. Every charge and discharge causes tiny internal changes, and over many years those changes accumulate. Heat, depth of discharge, and how frequently the battery cycles all influence the rate, but the key point is that degradation is slow and predictable.
The FranklinWH aPower 2 has a usable capacity of 15 kilowatt hours and uses lithium iron phosphate chemistry. LFP batteries are known for long cycle life, thermal stability, and gradual degradation, which is why they are increasingly favored for stationary energy storage. Like all manufacturers, FranklinWH structures its warranty around conservative assumptions to protect against extreme usage patterns rather than typical household operation.
To understand how conservative warranty language can be, consider a scenario where the battery is guaranteed to retain 70 percent of its capacity at year 15. The following chart assumes a linear degradation model that reaches 70 percent at year 15 and then continues degrading at the same rate beyond the warranty period. This is intentionally pessimistic and represents a worst case interpretation rather than expected behavior.
Chart 1: Warranty Based Degradation (Conservative Scenario) Starting capacity: 15 kWh
| Year | Remaining Capacity | Percent Capacity | 
| 1 | 14.7 kWh | 98% | 
| 5 | 13.9 kWh | 93% | 
| 10 | 12.8 kWh | 85% | 
| 15 | 10.5 kWh | 70% | 
| 20 | 9.3 kWh | 62% | 
| 25 | 8.2 kWh | 55% | 
| 30 | 7.0 kWh | 47% | 
| 40 | 4.7 kWh | 31% | 
| 50 | 2.3 kWh | 15% | 
This model assumes the battery continues degrading at an aggressive rate forever, which is not how lithium batteries behave in real world conditions. Warranties are written this way to account for edge cases such as heavy cycling, high ambient temperatures, and unfavorable operating conditions.
Real world data from lithium batteries, especially LFP chemistry, shows a very different pattern. After a small amount of early aging, degradation slows dramatically and becomes very gradual over long periods of time. The following chart reflects a more realistic long term trajectory based on observed lithium battery behavior in both stationary storage and electric vehicles.
Chart 2: More Realistic Long Term Degradation (Likely Scenario) Starting capacity: 15 kWh
| Year | Remaining Capacity | Percent Capacity | 
| 1 | 14.9 kWh | 99% | 
| 5 | 14.4 kWh | 96% | 
| 10 | 14.0 kWh | 93% | 
| 15 | 13.5 kWh | 90% | 
| 20 | 13.1 kWh | 87% | 
| 25 | 12.6 kWh | 84% | 
| 30 | 12.0 kWh | 80% | 
| 40 | 10.5 kWh | 70% | 
| 50 | 9.0 kWh | 60% | 
Even at 30 or 40 years, the battery is still providing meaningful energy. At that stage, it may no longer power an entire home overnight, </text>
</source>
<source id="299" rank="82" type="academic" url="https://doi.org/10.3390/en16031131" score="42" relevance="51" credibility="95" information="79" extraction="complete" subdirection="usable capacity">
<title>Energy Loss Savings Using Direct Current Distribution in a Residential Building with Solar Photovoltaic and Battery Storage</title>
<text>Citation: Ollas, P.; Thiringer, T.;
Persson, M.; Markusson, C. Energy
Loss Savings Using Direct Current
Distribution in a Residential Building
with Solar Photovoltaic and Battery
Storage. Energies 2023, 16, 1131.
https://doi.org/10.3390/en16031131
Academic Editor: Marco Merlo
Received: 2 January 2023
Revised: 13 January 2023
Accepted: 16 January 2023
Published: 19 January 2023
Copyright: © 2023 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
energies
Article
Energy Loss Savings Using Direct Current Distribution in a
Residential Building with Solar Photovoltaic and
Battery Storage
Patrik Ollas 1,2,*
 , Torbjörn Thiringer 2
 , Mattias Persson 3
 and Caroline Markusson 1
1 Department of Energy and Resources, RISE Research Institutes of Sweden, 504 62 Borås, Sweden
2 Department of Electrical Engineering, Chalmers University of Technology, 412 96 Göteborg, Sweden
3 Department of Measurement Science and Technology, RISE Research Institutes of Sweden,
412 58 Göteborg, Sweden
* Correspondence: patrik.ollas@ri.se; Tel.: +46-10-516-55-56
Abstract: This work presents a comparison of alternating current (AC) and direct current (DC)
distribution systems for a residential building equipped with solar photovoltaic (PV) generation
and battery storage. Using measured PV and load data from a residential building in Sweden, the
study evaluated the annual losses, PV utilization, and energy savings of the two topologies. The
analysis considered the load-dependent efﬁciency characteristics of power electronic converters
(PECs) and battery storage to account for variations in operating conditions. The results show that
DC distribution, coupled with PV generation and battery storage, offered signiﬁcant loss savings due
to lower conversion losses than the AC case. Assuming ﬁxed efﬁciency for conversion gave a 34%
yearly loss discrepancy compared with the case of implementing load-dependent losses. The results
also highlight the effect on annual system losses of adding PV and battery storage of varying sizes. A
yearly loss reduction of 15.8% was achieved with DC operation for the studied residential building
when adding PV and battery storage. Additionally, the analysis of daily and seasonal variations in
performance revealed under what circumstances DC could outperform AC and how the magnitude
of the savings could vary with time.
Keywords: direct current; solar photovoltaic; battery storage; building energy system; energy savings;
power electronic converter
1. Introduction
The solar photovoltaic (PV) and battery markets have seen rapid price reduction and
exponential growth in recent years [1,2]. The interest in direct current (DC) systems has
also gained more momentum following the latest technological development in power
electronics [3] and the increased penetration of PV and battery storage [4]. As PV modules
generate DC and batteries operate with DC, a DC topology enables efﬁcient interaction
between the two, with fewer power semiconductors in the current path for voltage con-
version. Furthermore, almost all electronic loads in buildings are DC-operated [5]. Lastly,
the expected growth in electric vehicles, which are also DC-operated, is an additional moti-
vator for DC in and adjacent to buildings [6]. Today’s conventional alternating current (AC)
topologies require conversions between AC and DC before the ﬁnal user stage, generating
losses. Adopting DC distribution reduces or even avoids some conversion losses, thereby
increasing the system performance. In an expert survey among market stakeholders [7],
the top priority identiﬁed for further DC market penetration was the need for more research
on this topic.
Many attempts have been made to estimate the energy savings when switching from
AC to DC distribution in buildings. The reported ﬁndings differ substantia</text>
</source>
<source id="280" rank="83" type="academic" url="https://doi.org/10.3390/electronics15030690" score="42" relevance="51" credibility="96" information="72" extraction="complete" subdirection="batteries">
<title>Advances in Battery Technologies for Next-Generation Energy Storage Systems</title>
<text>Academic Editor: Fabio Corti
Received: 26 December 2025
Revised: 23 January 2026
Accepted: 27 January 2026
Published: 5 February 2026
Copyright: © 2026 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license.
Review
Advances in Battery Technologies for Next-Generation Energy
Storage Systems
Toufik Sebbagh 1,*
 , Theodore Azemtsop Manfo 2
 and Mustafa Ergin ¸Sahin 3
1 LGMM Laboratory, Faculty of Technology, University of Skikda, Skikda 21000, Algeria
2 Department of Electrical Engineering, School of Technology and Innovations, University of Vaasa,
65200 Vaasa, Finland; theodore.azemtsopmanfo@uwasa.fi
3 Department of Electrical and Electronics Engineering, Recep Tayyip Erdo˘gan University, 53100 Rize, Türkiye;
mustafa.sahin@erdogan.edu.tr
* Correspondence: t.sebbagh@univ-skikda.dz
Abstract
Advancements in energy storage systems (ESS) are important to attaining a sustainable and
resilient energy future. Despite significant advancements in battery technologies, including
lithium-ion, sodium-ion, and redox flow batteries, numerous problems remain. These
include low energy density, thermal instability, resource scarcity, high lifecycle costs, and
ineffective recycling methods. Furthermore, the complexity of connecting battery systems
to the grid while maintaining operational safety creates further impediments to imple-
mentation. Recent advancements, such as hybrid energy storage systems (HESS), better
battery chemistries, and intelligent modeling tools based on MATLAB/Simulink R2025b,
have shown promise in terms of performance, cost reduction, and more effective energy
management. However, the scalability, recyclability, and real-world applicability of these
systems require further exploration. The goal here is to provide a comprehensive overview
of current and emerging battery technologies, focusing on technical performance, envi-
ronmental sustainability, lifecycle cost modeling, and grid compatibility. This comprises a
techno-economic study that employs process-based cost modeling (PBCM) and leveled cost
of storage (LCOS), a thorough examination of green battery chemistries, and system-level
modeling of battery and hybrid configurations. The study seeks to provide academics and
stakeholders with a comprehensive framework that considers both the innovations and
limitations of current ESS technologies in the context of global decarbonization targets.
Keywords: energy storage systems; battery technologies; green batteries; grid integration;
scalability; and cost
1. Introduction
Global electricity demand is projected to rise by one-third by 2040, driven by urban-
ization and economic growth [1]. Meeting this demand sustainably is a major challenge, as
reliance on fossil fuels has already led to resource depletion, pollution, and climate risks [2].
In response, renewable energy sources—particularly photovoltaics (PV)—are increasingly
adopted as clean alternatives [3]. However, their intermittent nature makes efficient energy
storage systems (ESSs) essential to ensure stable power supply [4].
As seen in Figure 1, ESS technologies vary in form, function, and application, ranging
from flywheels and pumped hydro storage (PHS) to batteries and supercapacitors. Each
has advantages and drawbacks: flywheels offer fast response but high self-discharge [5],
while PHS provides large-scale, low-cost storage but is limited by geography. Among
Electronics 2026, 15, 690 https://doi.org/10.3390/electronics15030690
Electronics 2026, 15, 690 2 of 25
electrochemical solutions, batteries remain the most widely used. Lead–acid batteries were
the earliest breakthrough, enabling electric vehicles more than a century ago, and lithium-
ion batteries (LIBs) now dominate due to their high energy and power density. Traditional
ESS, such as batteries, have limitations such as slow charging and short life duration [6].
Battery technolog</text>
</source>
<source id="22" rank="84" type="news" url="https://www.bsl-battery.com/news/why-is-my-home-battery-losing-capacity" score="42" relevance="61" credibility="49" information="82" extraction="complete" subdirection="batteries lose capacity">
<title>Why Does My Home Battery Lose Capacity So Fast?</title>
<text>Quick Answer
A home battery losing capacity faster than normal is almost always caused by operating conditions, system configuration, or battery quality. The battery chemistry itself is rarely the problem.
The 8 most common causes:
1. Installation location with excessive heat
2. Undersized battery bank causing repeated deep discharge
3. Inverter or charge controller not configured for LiFePO4
4. Extended time at 100% state of charge
5. High peak discharge rates exceeding battery limits
6. Mixing old and new batteries during expansion
7. Ignored monitoring alerts and missed firmware updates
8. Poor cell quality or inconsistent BMS protection
A LiFePO4 home battery should retain at least 80% capacity after 3,000 cycles or 10 years of normal use. If you are seeing noticeable decline within 1–3 years, one or more of the causes below applies to your system.
Why Batteries Lose Capacity: The Root Causes
All lithium battery degradation comes down to four underlying mechanisms: heat accumulation, overcharge or over-discharge stress, high cycle depth, and calendar aging. In modern home energy storage systems with a built-in BMS, outright overcharging is rare. Even so, these same mechanisms appear through everyday installation and configuration choices.
Normal vs. abnormal degradation at a glance:
| Timeframe | Normal Capacity Retention | Warning Sign | 
|---|---|---|
| Year 1 | ≥ 97% | < 95% | 
| Year 2 | ≥ 95% | < 90% | 
| Year 5 | ≥ 90% | < 80% | 
| Year 10 | ≥ 80% | < 70% | 
Values apply to LiFePO4 chemistry under recommended operating conditions.
Cause 1: Installation Location Is Too Hot
Heat is the single biggest accelerant of battery degradation.
LiFePO4 batteries operate optimally between 15°C and 35°C. Every 10°C above this range roughly doubles the rate of internal chemical side reactions.
Real-world impact:
A battery stored at 40°C while fully charged can lose approximately 35% of its capacity within one year. In Queensland, Western Australia, and South Australia, unventilated garages routinely exceed 45°C in summer.
Signs your installation is too hot:
- Battery case feels warm to the touch after several hours of inactivity
- System throttles charge or discharge rate during afternoon heat
- BMS logs show repeated high-temperature warnings
Fix:
- Install in a shaded, ventilated indoor location (utility room, shaded wall)
- Ensure minimum 20 cm clearance around the unit for airflow
- Avoid south-facing outdoor walls and uninsulated rooftop enclosures
- Add a temperature sensor if your system supports it
Cause 2: Battery Capacity Is Too Small for Your Daily Usage
An undersized battery gets discharged to near 0% every day. This is called a deep cycle, and it puts significantly more stress on battery cells than a shallow cycle.
The math:
A LiFePO4 battery rated for 6,000 cycles at 80% depth of discharge (DoD) may only deliver 2,000–3,000 cycles if regularly discharged to 95–100% DoD. That shortens a 15-year system life to 5–7 years.
Signs your battery is undersized:
- Battery reaches 0% or low-voltage cutoff most nights
- BMS triggers low-voltage protection regularly
- Backup duration has shortened noticeably within 12–18 months
Fix:
- Compare your average nightly consumption (kWh) against usable battery capacity
- Target a maximum daily DoD of 80% under normal conditions
- If consistently exceeding 85% DoD, consider expanding battery capacity
Cause 3: Inverter or Charge Controller Not Configured for LiFePO4
LiFePO4 batteries require a specific charging profile. Using incorrect settings, particularly those designed for lead-acid batteries, causes the battery to be repeatedly stressed at the voltage boundary, triggering BMS cutoffs that would not occur with correct parameters.
This problem is common in:
- Systems where solar panels were installed first and batteries added later
- Installations using multi-chemistry inverters left on default settings
- Off-grid setups using MPPT controllers without a dedicated LiFePO4 profile
Correct</text>
</source>
<source id="34" rank="85" type="academic" url="http://arxiv.org/abs/2406.07301v1" score="42" relevance="63" credibility="82" information="60" extraction="complete" subdirection="batteries">
<title>Optimal Scheduling of Battery Storage Systems in the Swedish Multi-FCR Market Incorporating Battery Degradation and Technical Requirements</title>
<text>Electrical Engineering and Systems Science > Systems and Control
  [Submitted on 11 Jun 2024]
Title:Optimal Scheduling of Battery Storage Systems in the Swedish Multi-FCR Market Incorporating Battery Degradation and Technical Requirements
View PDF HTML (experimental)
            Abstract:This paper develops a novel mixed-integer linear programming (MILP) model for optimal participation of battery energy storage systems (BESSs) in the Swedish frequency containment reserve (FCR) markets. The developed model aims to maximize the battery owner's potential profit by considering battery degradation and participation in multiple FCR markets, i.e., FCR in normal operation (FCR-N), and FCR in disturbances (FCR-D) for up- and down-regulations. Accordingly, a precise formulation of a detailed battery degradation model and adherence to the technical requirements of the Swedish FCR markets are incorporated into the developed model. To achieve more practical results, simulations are conducted based on one minute time step realistic data for the whole year 2022. The results show a potential profit of 708 thousand Euros for a 1MW/1MWh BESS by participating in multi-FCR market. Analyzing the impact of considering degradation in the optimization problem has shown that the annual battery aging cost could decrease by 5%-29% without a significant effect on profit. The proposed model can be practically used by flexibility asset owners to achieve profitable and sustainable operation strategies that reduce battery degradation.
    
Submission history
From: Nima Mirzaei Alavijeh [view email]
[v1] Tue, 11 Jun 2024 14:29:58 UTC (507 KB)
Current browse context:
eess.SY
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.</text>
</source>
<source id="201" rank="86" type="academic" url="https://doi.org/10.1109/ETFG61999.2025.11400915" score="42" relevance="64" credibility="75" information="37" extraction="partial" subdirection="lithium ion batteries">
<title>Residential Battery Storage Technologies: Comparative Review of Lithium-Ion Chemistries, Sodium-Ion Alternatives, and Integration with Photovoltaic Systems</title>
<text>Residential Battery Storage Technologies: Comparative Review of Lithium-Ion Chemistries, Sodium-Ion Alternatives, and Integration with Photovoltaic Systems | IEEE Conference Publication | IEEE Xplore</text>
</source>
<source id="146" rank="87" type="news" url="https://www.bbc.com/future/article/20240319-the-most-sustainable-alternatives-to-lithium-batteries" score="42" relevance="65" credibility="59" information="55" extraction="complete" subdirection="home battery storage degradation">
<title>We rely heavily on lithium batteries - but there's a growing ... - BBC</title>
<text>We rely heavily on lithium batteries – but there's a growing array of alternatives
Lithium batteries are very difficult to recycle and require huge amounts of water and energy to produce. Emerging alternatives could be cheaper and greener.
In Australia's Yarra Valley, new battery technology is helping power the country's residential buildings and commercial ventures – without using lithium. These batteries rely on sodium – an element found in table salt – and they could be another step in the quest for a truly sustainable battery.
The global demand for batteries is surging as the world looks to rapidly electrify vehicles and store renewable energy. Lithium ion batteries, which are typically used in EVs, are difficult to recycle and require huge amounts of energy and water to extract. Companies are frantically looking for more sustainable alternatives that can help power the world's transition to green energy.
"Sodium is a much more sustainable source for batteries [than lithium]," says James Quinn, chief executive of Faradion, the UK-based battery technology company that manufactures the sodium-ion batteries for Yarra Valley utility company Nation Energie. "It's widely available around the world, meaning it's cheaper to source, and less water intensive to extract," says Quinn. "It takes 682 times more water to extract one tonne of lithium versus one tonne of sodium. That is a significant amount."
Faradion's sodium-ion batteries are already being used by energy companies around the world to store renewable electricity. And they are just one alternative to our heavy and growing reliance on lithium, which was listed by the European Union as a "critical raw material" in 2020. The market size for the lithium battery is predicted to grow from $57bn (£45bn) in 2023, to $187bn (£150bn) by 2032.
To find promising alternatives to lithium batteries, it helps to consider what has made the lithium battery so popular in the first place. Some of the factors that make a good battery are lifespan, power, energy density, safety and affordability.
The downsides are also plentiful: at the end of their lifespan, recycling these batteries is still a complicated process. Extracting individual metals in the battery for recycling involves shedding the metal, then separating them in liquid to extract the desired metal.
"Recycling a lithium-ion battery consumes more energy and resources than producing a new battery, explaining why only a small amount of lithium-ion batteries are recycled," says Aqsa Nazir, a postdoctoral research scholar at Florida International University's battery research laboratory.
Lithium extraction using evaporation ponds, as is done in countries such as Chile, comes with a high water footprint. Studies show that contaminants may be released into the environment during the evaporation process, potentially affecting nearby communities. Water scarcity caused by mining could also threaten the livelihoods of indigenous communities. The overlap of mining sites with indigenous living areas has also led to forced migration and the abandonment of ancestral villages.
An alternative to the evaporation method is hard rock mining, such as is done in Australia. But this has its own drawbacks. For every tonne of lithium mined during hard rock mining, approximately 15 tonnes of CO2 is emitted into the atmosphere.
So, are there viable alternatives to the lithium-ion battery?
Sodium-ion batteries
In sodium-ion batteries, sodium directly replaces lithium. Not unlike lithium-ion batteries, sodium batteries contain four main components – the anode, the cathode, an electrolyte and a separator. The state of the electrolyte varies depending on the manufacturer.
The sodium to lithium ratio in the earth's crust is 23,600 parts per million (ppm) to 20 ppm. The natural abundance of sodium leads to a much lower cost of extraction. Another factor for the sodium battery is that it can make use of other lower cost materials, replacing copper foils with aluminu</text>
</source>
<source id="13" rank="88" type="academic" url="http://arxiv.org/abs/1904.07771v3" score="41" relevance="68" credibility="71" information="50" extraction="complete" subdirection="batteries">
<title>Power System Dispatch with Marginal Degradation Cost of Battery Storage</title>
<text>Mathematics > Optimization and Control
  [Submitted on 16 Apr 2019 (v1), last revised 9 Jun 2020 (this version, v3)]
Title:Power System Dispatch with Marginal Degradation Cost of Battery Storage
View PDF HTML (experimental)
            Abstract:Battery storage is essential for the future smart grid. The inevitable cell degradation renders the battery lifetime volatile and highly dependent on battery dispatch, and thus incurs opportunity cost. This paper rigorously derives the marginal degradation cost of battery for power system dispatch. The derived optimal marginal degradation cost is time-variant to reflect the time value of money and the functionality fade of battery and takes the form of a constant value divided by a discount factor plus a term related to battery state of health. In case studies, we demonstrate the evolution of the optimal marginal costs of degradation that corresponds to the optimal long-term dispatch outcome. We also show that the optimal marginal cost of degradation depends on the marginal cost of generation in the grid.
    
Submission history
From: Guannan He [view email]
[v1] Tue, 16 Apr 2019 15:41:53 UTC (625 KB)
[v2] Fri, 22 Nov 2019 07:09:41 UTC (255 KB)
[v3] Tue, 9 Jun 2020 09:41:52 UTC (1,444 KB)
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.</text>
</source>
<source id="95" rank="89" type="article" url="https://www.zdnet.com/home-and-office/energy/best-home-battery/" score="41" relevance="62" credibility="41" information="82" extraction="complete" subdirection="tesla powerwall">
<title>The best home battery and backup systems of 2026: Expert tested for ...</title>
<text>As someone who experiences regular power outages due to storms and random occurrences, I’ve learned that having a backup plan for electric outages is essential for my home. While you can always use a gasoline- or propane-powered generator, a battery system can be a renewable, zero-emissions way to provide your home with an efficient backup solution.
Our Picks
Bottom Line
Pros & Cons
- 10-year warranty
- Stack up to 10
- Dedicated app for power management
- Great power distribution
- Very expensive
Bottom Line
Pros & Cons
- Expandable to up to 90kWh
- Seamless 20ms transfer
- Consumption insights in EcoFlow app
- Heavy for transporting at 186 lbs
- Can become an expensive solution
Bottom Line
Pros & Cons
- Modular design
- Intuitive app and control unit
- 10-year warranty
- Storm Guard
- Must be purchased via a sales representative
Bottom Line
Pros & Cons
- Perfect for most homes
- Automatic remote updates
- Great warranty
- Extended warranty costs extra
Bottom Line
Pros & Cons
- Scalable power
- Solar options
- More affordable than some other systems
- Easy DIY setup
- Not as robust as other systems
Bottom Line
Also: The best portable power stations you can buy
A set of backup batteries can offer a long-term solution to power outages, especially as you can connect your battery storage system to a solar panel system.
Interestingly, while portable power stations have dropped in price, larger home systems are holding their value well.
What is the best home battery and backup system right now?
Our top pick for the best home battery and backup system is the Tesla Powerall 3 due to its 10-year warranty, great power distribution, and energy capacity of 13.5kWh. However, the Tesla Powerall 3 is quite expensive, and different systems may better suit your needs, so we’ve included a variety of picks to fit all types of needs and budgets.
The best home battery and backup systems of 2026
Best home battery and backup system overall
Tesla Powerwall 3
			
				Pros & Cons			
- 10-year warranty
- Stack up to 10
- Dedicated app for power management
- Great power distribution
- Very expensive
Get it now
			
				Expert Take			
Why we like it: The Tesla Powerwall is a leading battery backup system that simplifies your switch to backup battery power. It can be recharged using solar panels, so you can rely on stored solar energy during power outages.
The Powerwall 3 has an energy capacity of 13.5 kWh and can deliver continuous power of 11.5 kW. It has a 10-year guarantee and can be monitored and managed through its app. You can order a Tesla Powerwall directly from Tesla or through certified installers without buying Tesla solar panels.
Also: The best home EV chargers you can buy, according to experts
Who it’s for: You can connect up to 4 Powerwall 3 to ensure you have the right-sized backup batteries for your home. For optimal results, it’s best to use the Tesla Powerwall with a solar panel system, especially if you’d like to go off the grid or save some money on your utility bills. Additionally, you can recoup up to 30% of the cost of installing a solar power system with a 2024 solar tax credit.
Who should look elsewhere: The Tesla Powerwall is by far the most expensive choice on the market. So if you’re looking for something a bit more manageable, there are plenty of options to choose from with brands like Anker.
Tesla Powerwall 3 features: Estimated cost per kWh: About $680-$700 | Capacity: 13.5kWh | Battery type: Lithium-iron phosphate (LFP) | Scalability: Up to 4 units | IP Rating: IP67
Best backup system with a portable battery
EcoFlow Delta Pro Ultra and Smart Home Panel 2
			
				Pros & Cons			
- Expandable to up to 90kWh
- Seamless 20ms transfer
- Consumption insights in EcoFlow app
- Heavy for transporting at 186 lbs
- Can become an expensive solution
Get it now
			
				Expert Take			
Why we like it: The Delta Pro Ultra is EcoFlow’s latest portable battery unit. Its true beauty lies in combination with the new EcoFlow Smart Home Panel 2 to</text>
</source>
<source id="282" rank="90" type="academic" url="https://doi.org/10.3390/en18246578" score="41" relevance="51" credibility="95" information="70" extraction="complete" subdirection="lithium ion batteries">
<title>Modeling Battery Degradation in Home Energy Management Systems Based on Physical Modeling and Swarm Intelligence Algorithms</title>
<text>Academic Editor: King Jet Tseng
Received: 15 November 2025
Revised: 7 December 2025
Accepted: 13 December 2025
Published: 16 December 2025
Citation: Riyahi, M.; Papadimitriou,
C.; Gutiérrez Martín, Á. Modeling
Battery Degradation in Home Energy
Management Systems Based on
Physical Modeling and Swarm
Intelligence Algorithms. Energies 2025,
18, 6578. https://doi.org/10.3390/
en18246578
Copyright: © 2025 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed under the terms and
conditions of the Creative Commons
Attribution (CC BY) license
(https://creativecommons.org/lice
nses/by/4.0/).
Article
Modeling Battery Degradation in Home Energy Management
Systems Based on Physical Modeling and Swarm
Intelligence Algorithms
Milad Riyahi 1,*
 , Christina Papadimitriou 2
 and Álvaro Gutiérrez Martín 1
1 Higher Technical School of Engineers in Telecommunication, Universidad Politécnica de Madrid,
28040 Madrid, Spain; a.gutierrez@upm.es
2 Electrical Engineering, Electrical Energy Systems, Eindhoven University of Technology, 5612 Eindhoven,
The Netherlands; c.papadimitriou@tue.nl
* Correspondence: milad.riyahi@alumnos.upm.es
Abstract
Home energy management systems have emerged as a crucial solution for enhancing
energy efficiency, reducing carbon emissions, and facilitating the integration of renewable
energy sources into homes. To fully realize their potential, these systems’ performance
must be optimized, which involves addressing multiple objectives, such as minimizing
costs and environmental impact. The Pareto frontier is a tool widely adopted in multi-
objective optimization within home energy management systems’ operation, where a
range of optimal solutions are produced. This study uses the Pareto curve to optimize
the operational performance of home energy management systems, considering the state
health of the battery to determine the best answer among the optimal solutions in the
curve. The main reason for considering the state of health is the effects of the battery’s
operation on the performance of energy systems, especially for long-term optimization
outcomes. In this study, the performance of the battery is measured through a physical
model named PyBaMM that is tuned based on swarm intelligence techniques, including
the Whale Optimization Algorithm, Grey Wolf Optimization, Particle Swarm Optimization,
and the Gravitational Search Algorithm. The proposed framework automatically identifies
the optimal solution out of the ones in the Pareto curve by comparing the performance of
the battery through the tuned physical model. The effectiveness of the proposed algorithm
is demonstrated for a home, including four distinct energy carriers along with a 12 V 128 Ah
LFP chemistry Li-ion battery module, where the overall cost and carbon emissions are
the metrics for comparisons. Implementation results show that tuning the physical model
based on the Whale Optimization Algorithm reaches the highest accuracy compared to
the other methods. Moreover, considering the state of health of the battery as the selecting
criterion will improve home energy management systems’ performance, particularly in
long-term operation models, because it guarantees a longer battery lifespan.
Keywords: multi-objective optimization; home energy management systems; Pareto curve;
battery degradation; state of health; swarm intelligence
1. Introduction
Energy systems are essential tools for supporting energy planners and decision makers
because they model long-term scenarios, particularly in the context of fluctuating and
evolving energy policies [1]. Home energy management systems (HEMSs) are energy
Energies 2025, 18, 6578 https://doi.org/10.3390/en18246578
Energies 2025, 18, 6578 2 of 23
systems typically used to schedule and manage technologies in a smart home. Managing
the energy sources in response to dynamic prices and carbon dioxide (CO2) limitation
signals from the power grid is the primary responsibility of HEMSs [2</text>
</source>
<source id="36" rank="91" type="news" url="https://www.greencarreports.com/news/1144490_study-never-mind-degradation-batteries-will-outlast-evs-in-most-cases" score="41" relevance="67" credibility="62" information="41" extraction="failed" subdirection="batteries">
<title>Study: Never mind degradation, batteries will outlast EVs in most cases</title>
<text>A study found the average EV battery degrades 1.8% per year That means EV batteries could last over 20 years, or longer than the EV itself Further reduction in degradation could help assure more second uses Battery degradation can be a concern for ...</text>
</source>
<source id="236" rank="92" type="academic" url="https://doi.org/10.32657/10356/210660" score="41" relevance="59" credibility="73" information="56" extraction="complete" subdirection="batteries">
<title>Robust day-ahead scheduling of virtual power plants with degradation-aware battery energy storage under extreme weather conditions</title>
<text>Robust day-ahead scheduling of virtual power plants with degradation-aware battery energy storage under extreme weather conditions
The optimal operation of a virtual power plant (VPP) with battery energy storage systems (BESS) is critical to economic performance and system reliability under high renewable penetration. Considering battery degradation and extreme weather impacts, a two-stage robust optimization model is developed for day-ahead market operation. The VPP is modeled on an IEEE 33-bus distribution network with wind power, photovoltaic generation, flexible loads, and distributed batteries. A detailed battery model is formulated that accounts for state of charge, state of health, internal resistance, and both cycling and calendar aging. Uncertainty in renewable generation, load demand, and electricity prices is addressed using a Wasserstein-based robust framework, while battery failures under extreme weather are simulated through Monte Carlo methods. DC power flow and network losses are included to ensure operational feasibility. Simulation results under normal, uncertainty, and battery failure scenarios show that battery degradation and extreme events increase operational losses, while robust scheduling improves system resilience and reduces load shedding.
Robust Day-Ahead Scheduling of Virtual Power Plants with Degradation-Aware Battery Energy Storage Under Extreme Weather Conditions.pdf
open.access
4.19 MB
Adobe PDF
c5d3b4aee30c09e53b06062802750e86</text>
</source>
<source id="246" rank="93" type="academic" url="https://doi.org/10.2139/ssrn.4910174" score="40" relevance="64" credibility="69" information="40" extraction="failed" subdirection="lithium ion batteries">
<title>Adaptive Large Language Model for Predicting Lithium-Ion Battery Degradation in Energy Storage Systems</title>
<text>The core component of a charging station is its energy storage element, primarily constituted by lithium-ion batteries. Accurate prediction of the maximum available capacity of these batteries is essential to understand their aging condition and ensure the reliability of energy storage systems. Traditional data-driven methods mainly use univariate inputs for prediction, often ignoring the potential impact of environmental conditions on battery aging. This paper introduces the Ada-LLM model, an extension of the pre-trained GPT2-Small, incorporating multivariate inputs to enhance prediction accuracy. Key innovations include the introduction of Frequency Adapter and Bottleneck Structure Adapter, allowing the model to capture both temporal and channel correlation information. The model utilizes both online and offline training modes to adapt to the diverse needs of different charging stations. Results demonstrate that the Ada-LLM model significantly improves prediction accuracy compared to common deep learning models, showcasing its potential for real-time and precise prediction of lithium-ion battery capacity degradation.Thel model&amp;apos;s prediction error is 1.2e-02 (RMSE), which shows a significant improvement over common deep learning models such as LSTM and Bi-LSTM, with a two-order magnitude increase in prediction accuracy. Compared to some recently proposed optimized deep learning models, such as Ada-SA-LSTM (2023), hybrid GPR (2022), ES-EDM-DCM (2024), and Improved PF </text>
</source>
</research>
