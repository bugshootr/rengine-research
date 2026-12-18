# Evidence pack: confounder identification in observational data, process tracing versus Pearl causal inference

[088.md:24497-25888] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Because time zones differences may be unavailable for control due to being unmeasured, researchers would need to find a way to control for peer interaction, as this would also block this back-door path from transmitting non-causal association, intervention ← time zone differences → [peer interaction] → student learning. In this case, a causal effect of the intervention on student learning could be obtained by finding a valid measure of peer interaction and statistically controlling for it.
The most significant difference between DAGs and SEMs, however, is the premium placed on explicit causal inference. However, as we will show, this difference is somewhat resolved upon closer inspection. Because many SEM studies rely on observational data, researchers are hesitant to claim causality from their estimates, despite the array of directional arrows populating the model and the causal foundations of SEM (Bollen & Pearl, 2013; Pearl, 2012). This speaks to the broader hesitancy of quantitative researchers to speak causally through non-experimental data (Hernán, 2018).
For example, many technology acceptance studies working with SEM use terms like “predict” to interpret estimates between what are clearly seen as independent variables (i.e., expectancies and conditions) on the intention to use a technology (e.g., Islamoglu et al., 2021; Leow et al., 2021; Rahman et al., 2021).

[139.md:128-1504] Front-Door vs Back-Door Adjustment in Causal Inference | https://metricgate.com/blogs/front-door-vs-back-door-adjustment/
Front-Door vs Back-Door Adjustment in Causal Inference
When you want to estimate the causal effect of a treatment on an outcome from observational data, the central obstacle is confounding. Two formal tools from Judea Pearl's causal framework tell you exactly which variables to adjust for: back-door adjustment and front-door adjustment. The choice between them hinges on a single question - are your confounders measured or hidden? This guide compares front-door vs back-door adjustment, shows the assumptions behind each, and demonstrates with an R simulation how the front-door criterion can recover a causal effect even when a confounder is completely unobserved. To experiment interactively, try our Front-Door Adjustment Calculator.
Both criteria are read directly off a directed acyclic graph (DAG) that encodes your assumptions about how variables cause one another. If you are new to building these graphs, our DAG epidemiologic analysis reference is a good companion, and the broader causal inference for data scientists primer sets the stage.
Back-door adjustment requires you to measure and control every confounder. Front-door adjustment sidesteps that by routing the effect through a mediator, so it can identify causal effects even when the confounder is unobserved - provided the mediator assumptions hold.
The Back-Door Criterion: Blocking Confounding Paths

[107.md:33162-34333] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model and, in turn, a query. While the apparatus that we present is formal, the approach – in asking how pieces of evidence drawn from different parts of a process map onto a base of theoretical knowledge – is arguably most closely connected to process tracing in its core logic.
6
A small number of exceptions stand out. In the approach suggested by Gordon and Smith (2004), for instance, available expert (possibly imperfect) knowledge regarding the operative causal mechanisms for a small number of cases can be used to anchor the statistical estimation procedure in a large-N study. Western and Jackman (1994) propose a Bayesian approach in which qualitative information shapes subjective priors that in turn affect inferences from quantitative data.

[029.md:130934-132328] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
The approach to inference that we describe here is quite general. We have focused our
discussion on inferences in single cases, as is common in accounts and the practice of
process tracing, yet the logic extends to multiple cases, mixed data, and population or
super-population inference. For extension to multiple cases, some nodes in a causal model
can be interpreted as vectors, with an entry for each case. For mixed-methods inference,
some vectors can contain data sought for only subsets of cases while other nodes contain
complete data: for example, the researcher might collect data on dependent and independent
variables for all cases, but data on other parts of the causal network for just a subsample. For
superpopulation estimates, nodes can include population and superpopulation parameters
feeding into the causal network.
While we have focused on inference from single clues, the approach accommodates multiple
clues in a simple way. Proposition 1 is a statement about the ﬂow of information between
sets of random variables, and so covers both a situation in which estimands are formed
from statements about multiple nodes and a situation in which the within-case data involves
observations of multiple nodes. Moreover, the assessment of gains from clues always conditions
on existing data, which opens up strategies for assessing gains from the sequencing of clue
information.

[049.md:20717-22218] https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf | https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf
identified by a distinct set of characteristics, For example, given that
Joe’s salary is Y = y, and that he went X = x years to college, what
would Joe’s salary be had he had one more year of education.
One of the crowning achievements of modern work on causality
has been to formalize counterfactual reasoning within the graphical
representation, the very representation researchers use to encode
scientific knowledge. Every structural equation model determines
the truth value of every counterfactual sentence. Therefore, we can
determine analytically if the probability of the sentence is estimable
4Economists, for example, having chosen algebraic over graphical representations, are
deprived of elementary testability-detecting features [Pearl 2015b].
from experimental or observational studies, or combination thereof
[Balke and Pearl 1994; Pearl 2000, Chapter 7].
Of special interest in causal discourse are counterfactual questions
concerning “causes of effects,” as opposed to “effects of causes.”
For example, how likely it is that Joe’s swimming exercise was a
necessary (or sufficient) cause of Joe’s death [Halpern and Pearl
2005; Pearl 2015a].
Tool 4: Mediation Analysis and the Assessment of Direct
and Indirect Effects
Mediation analysis concerns the mechanisms that transmit changes
from a cause to its effects. The identification of such intermediate
mechanism is essential for generating explanations and counter-
factual analysis must be invoked to facilitate this identification.

[042.md:313996-315532] and Contemporary Political Science | https://www.qmmrpublication.com/_files/ugd/7e043e_0cfb20e039a04476a423fbd1766f00db.pdf
regularity theory of  causality. I place some of  the blame 
for this misunderstanding on Hempel’s (1942) covering 
law model of  explanation, which does not require any 
spatiotemporal connection between cause and outcome.
The conflation of  a regularity theory of  causality with the 
covering law model of  explanation is unfortunate.
In his commentary, Soifer raises important questions 
about the relationship between the specification of  causal 
chains and the use of  specific observations for evaluating 
propositions.  He points out that methodologists who work 
on process tracing are pulling in two separate directions: 
(1) the study of  causal chains, intermediary mechanisms, 
and causal flow processes; and (2) the identification of  
specific observations that carry substantial weight in 
the assessment of  explanations—regardless of  whether 
these observations are intermediary mechanisms.  Soifer 
is correct that earlier discussions of  process tracing 
often focused on (1) (e.g., George and Bennett 2005), 
whereas more recent discussions of  process-tracing tests 
often emphasize (2) (e.g., Fairfield and Charman 2017). 
Soifer inquires about the relationship between these two 
directions, asking whether they are competing, separate, 
complementary, or even essential for each other.
To answer Soifer, I believe that the two kinds of  
process tracing are complementary and must be joined 
together to adequately assess causal arguments (see also 
Beach and Pedersen 2013).  When using a regularity theory

[125.md:10856-12441] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
These considerations imply that the slogan “correlation does not imply cau-
sation” can be translated into a useful principle: one cannot substantiate causal
claims from associations alone, even at the population level—behind every
causal conclusion there must lie some causal assumption that is not testable
in observational studies.1
2.2. Formulating the basic distinction
A useful demarcation line that makes the distinction between associational and
causal concepts crisp and easy to apply, can be formulated as follows. An as-
sociational concept is any relationship that can be deﬁned in terms of a joint
distribution of observed variables, and a causal concept is any relationship that
cannot be deﬁned from the distribution alone. Examples of associational con-
cepts are: correlation, regression, dependence, conditional independence, like-
lihood, collapsibility, propensity score, risk ratio, odds ratio, marginalization,
1The methodology of “causal discovery” (Spirtes et al. 2000; Pearl 2000a, Chapter 2) is
likewise based on the causal assumption of “faithfulness” or “stability,” a problem-independent
assumption that concerns relationships between the structure of a model and the data it
generates.
J. Pearl/Causal inference in statistics 100
conditionalization, “controlling for,” and so on. Examples of causal concepts are:
randomization, inﬂuence, eﬀect, confounding, “holding constant,” disturbance,
spurious correlation, faithfulness/stability, instrumental variables, intervention,
explanation, attribution, and so on. The former can, while the latter cannot be

[006.md:35757-37878] Process Tracing—Towards a New Research Agenda | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/APSAAnnualConvention-CheckelPaper.0921.pdf
Page | 16  
 
are the days when leading methodology texts considered it little more than journalistic 
‘soaking and poking’ (Gerring 2006, chapter 7). 
 Process tracing today is focused on the data analysis part of the method.  Tools such 
as set theory and, especially, Bayesian logic allow us ‘to process’ all that process-tracing data 
in a much more systematic way that enhances the validity of our causal claims.  As a result, 
we tell better, more rigorous causal stories. 
 In all this teaching and research, process tracers – in two ways - are following and 
contributing to broader trends in political science.  First, like proponents of experimental 
designs and causal identification strategies (Keele 2015; Samii 2016), students of process 
tracing have focused their efforts on designs and tools that allow us to nail the causal story.  
Second, like those experimentalists in the broader discipline, there are opportunity costs and 
roads not taken because of the emphasis on the data analysis part of process tracing. 
 With experiments, there are multiple opportunity costs.  Theoretically, they force a 
scholar to zoom in and test a small bit of theory, with the unfortunate effect of generating 
insights that are at times rather obvious (Hangartner, Dinas, Marbach, Matakos and Xefteris, 
2019, for example).  Ethically, there are often quite serious issues, but they are not addressed 
(Carlson, 2020). In terms of validity, experimental designs and their findings do not travel. 
Finally, while experiments may look (relatively) easy to execute, they in fact are often 
parasitic on a prior qualitative/process-tracing component to verify that ‘as if random’ is 
indeed ‘as if random’ – as Dunning has brilliantly argued (Dunning, 2015). 
 In a similar manner, there are opportunity costs at work and roads not taken if process 
tracing emphasizes Bayesian analysis and formalization.  We get a more rigorous and 
transparent process tracing, one that excels in data analysis.  Yet, we have consequently 
neglected inductive and interpretive forms of the method, the front-end techniques needed for

[048.md:22477-23872] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
(and alas, less likely to become best-sellers) than those of historians (see also Evangelista, this 
volume, for analysis of works that focus their process tracing as much on explaining an 
important historical case – the end of the Cold War – as on developing and testing general 
theories). 
Our concept of process tracing differs even more sharply with time series cross sectional 
analysis, which involves the correlational study of data across a variety of units (often, annual 
data across a range of countries). Although this form of analysis might be confused with process 
tracing because it involves temporal data from within cases over time, it is still a form of cross-
case and correlational inference, rather than the study of hypothesized processes within 
individual cases, and it is thus fundamentally different from process tracing. 
In sum, process tracing is a key technique for capturing causal mechanisms in action. It is 
not simply glorified historiography, nor does it proceed by the logic of frequentist statistics. And 
– as we argue below – there are metrics and standards available that allow one to distinguish 
good process tracing from bad. However, since standards in some important sense flow from 
underlying philosophical positions, it is important first to clarify the meta-theory of process 
tracing. 
III. Philosophy of Social Science and Process Tracing

[139.md:10539-11371] Front-Door vs Back-Door Adjustment in Causal Inference | https://metricgate.com/blogs/front-door-vs-back-door-adjustment/
- Front-door adjustment identifies the effect through a mediator, even when the confounder is unobserved.
- Never adjust for a mediator as if it were a confounder - it blocks the very effect you want.
- Both criteria are read off a DAG, so the credibility of your estimate is only as strong as the graph you draw.
- Pair any identification claim with a sensitivity analysis to quantify robustness to hidden bias.
Try It Yourself
Apply these criteria to your own study with our Front-Door Adjustment Calculator, or build and audit your causal graph using the DAG epidemiologic analysis documentation. For the bigger picture, revisit our causal inference for data scientists guide.
MetricGate. (2026). Front-Door vs Back-Door Adjustment in Causal Inference [Blog post]. https://metricgate.com/blogs/front-door-vs-back-door-adjustment/

[049.md:32506-34310] https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf | https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf
Elements of Causal Inference – Foundations
and Learning Algorithms. The MIT Press, Cambridge, MA.
M. Porta. 2014. The deconstruction of paradoxes in epidemiology. (2014).
OUPblog, ⟨https://blog.oup.com/2014/10/deconstruction-paradoxes-sociology-
epidemiology/⟩ (May 14).
M.T. Ribeiro, S. Singh, and C. Guestrin. 2016. Why should I trust you?: Explaining the
predictions of any classifier. In Proceedings of the 22nd ACM SIGKDD International
Conference on Knowledge Discovery and Data Mining. ACM, New York, NY, 1135–
1144.
J.M. Robins and S. Greenland. 1992. Identifiability and Exchangeability for Direct and
Indirect Effects. Epidemiology 3, 2 (1992), 143–155.
P. Rosenbaum and D. Rubin. 1983. The central role of propensity score in observational
studies for causal effects. Biometrika 70 (1983), 41–55.
S. Shimizu, P.O. Hoyer, A. Hyvärinen, and A.J. Kerminen. 2006. A linear non-Gaussian
acyclic model for causal discovery. Journal of the Machine Learning Research 7 (2006),
2003–2030.
I. Shpitser and J. Pearl. 2008. Complete Identification Methods for the Causal Hierarchy.
Journal of Machine Learning Research 9 (2008), 1941–1979.
P. Spirtes, C.N. Glymour, and R. Scheines. 2000. Causation, Prediction, and Search (2nd
ed.). MIT Press, Cambridge, MA.
J. Tian and J. Pearl. 2002. A general identification condition for causal effects. In
Proceedings of the Eighteenth National Conference on Artificial Intelligence. AAAI
Press/The MIT Press, Menlo Park, CA, 567–573.
Mark J. van der Laan and Sherri Rose. 2011. Targeted Learning: Causal Inference for
Observational and Experimental Data. Springer, New York.
T.J. VanderWeele. 2015. Explanation in Causal Inference: Methods for Mediation and
Interaction. Oxford University Press, New York.
, Vol. 1, No. 1, Article . Publication date: November 2018.

[126.md:78024-79406] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
are logically necessary if one wants in general to do causal inference.
1.4 Pearl Hierarchy – A Graphical Perspective
All conceivable quantities from any layer of the PCH – associational, interventional, and
counterfactual – are immediately computable once the fully speciﬁed SCM is known. Unfor-
tunately, we usually cannot determine the structural model at this level of precision in most
practical settings, and the CHT severely curtails the ability to “climb up” the PCH via lower-
level data. Still, learning about cause and effect relationships is arguably one of the main goals
found throughout the empirical sciences. How might we progress?
The recognition that there are mechanisms underlying the phenomena of interest, but that
we usually cannot determine them precisely, gives rise to the discipline of causal inference
[Pearl 2000]. Virtually every approach to causal inference works under the stringent condition
that only partial knowledge of the underlying SCM is available. In particular, our goal here is
to understand the conditions under which valid causal claims can be made (following the
semantics given by the SCM) when the data scientist does not have direct access to the
underlying causal mechanisms (the SCM itself), but only some features and data thereof. For
instance, one typical task is to determine the effect of an intervention – what would happen

[107.md:297804-299048] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
Moreover, the causal question that one seeks to answer may be of any kind: whether about the cause of an outcome, the mechanism (or pathway) through which
156
Part II Model-Based Causal Inference
an effect unfolds, or any other query of interest to the analyst, as long as it is a question about the case at hand. We deal in this chapter with confirmatory process tracing in the sense that our focus is on how to draw causal inferences given a set of background beliefs about how the world works, rather than how to inductively derive theoretical insights from the evidence. We note that other parts of the book – in particular, our treatments of population-level and mixed-data inference in Chapter 9, of model-justification in Chapter 15, and of model-evaluation in Chapter 16 – show how we can learn about theory from the data within a causal-model framework. Our purpose in this chapter is to show how process tracing, defined in this manner, can be grounded in a causal model and implemented within a causal-model framework. In a nutshell, the procedure we describe here involves the use of observable nodes on a causal graph to assess the value of one or more unobserved nodes on a causal graph that are informative for our causal query.

[045.md:53326-54720] Congres AFSP Toulouse 2007 | http://www.afsp.msh-paris.fr/congres2007/tablesrondes/textes/tr1sess1goertz.pdf
evidence – i.e., particular observations – should count more heavily than others. Rather,
quantitative researchers usually weight a priori all observations equally. They then work
to establish a pattern of conforming observations against a null hypothesis. With this ap-
proach, a single observation cannot lend decisive support or critically undermine a theory;
only a pattern of many observations can bolster or call into question a theory. Statistical
results which draw too heavily on a few speciﬁc observations (often outliers) are suspect.
These different uses of data correspond to Brady and Collier’s (2004, 252–55) distinc-
tion between “causal-process” and “data-set” observations. A data-set observation is simply
a row in a standard rectangular data set and is ordinarily what statistical researchers call a
case or an observation. Data-set observations provide analytic leverage because they show
or do not show statistically signiﬁcant patterns of association between variables as well as
allow for the estimation of the size of effects. By contrast, “A causal-process observation
is an insight or piece of data that provides information about context or mechanism and
contributes a different kind of leverage in causal inference. It does not necessarily do so as
part of a larger, systematized array of observations. . . . a causal-process observation may
be like a ‘smoking gun.

[107.md:47863-49255] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
As a model-based approach, it is a framework especially well suited to fields of inquiry in which exogeneity frequently cannot be assumed by design – that is, in which we often have no choice but to be engineers. Second, we draw connections between the Bayesian networks approach and key concerns and challenges with which the social sciences routinely grapple. Working with causal models and DAGs most naturally connects to concerns about confounding and identification that have been central to much quantitative methodological development. Yet we also show how causal models can address issues central to process tracing, such as how to select cases for examination, how to think about the probative value of causal
13
1 Introduction
process observations, and how to structure our search for evidence, given finite resources. Third, we provide a set of usable tools for implementing the approach. We provide software, the CausalQueries package, that researchers can use to make research design choices and draw inferences from the data. There are also important limits to this book’s contributions and aims. First, while we make use of Bayesian inference throughout, we do not engage here with fundamental debates over or critiques of Bayesianism itself. (For excellent treatments of some of the deeper issues and debates, see, for instance, Earman (1992) and Fairfield and Charman (2017).

[125.md:140185-141780] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
2nd ed. Springer-Verlag, New
York.
Rosenbaum, P. and Rubin, D. (1983). The central role of propensity score in
J. Pearl/Causal inference in statistics 145
observational studies for causal eﬀects. Biometrika 70 41–55.
Rothman, K. (1976). Causes. American Journal of Epidemiology 104 587–592.
Rubin, D. (1974). Estimating causal eﬀects of treatments in randomized and
nonrandomized studies. Journal of Educational Psychology 66 688–701.
Rubin, D. (2004). Direct and indirect causal eﬀects via potential outcomes.
Scandinavian Journal of Statistics 31 161–170.
Rubin, D. (2005). Causal inference using potential outcomes: Design, modeling,
decisions. Journal of the American Statistical Association 100 322–331.
Rubin, D. (2007). The design versus the analysis of observational studies for
causal eﬀects: Parallels with the design of randomized trials. Statistics in
Medicine 26 20–36.
Rubin, D. (2009). Author’s reply: Should observational studies be designed
to allow lack of balance in covariate distributions across treatment group?
Statistics in Medicine 28 1420–1423.
Shpitser, I. and Pearl, J. (2006). Identiﬁcation of conditional interventional
distributions. In Proceedings of the Twenty-Second Conference on Uncertainty
in Artiﬁcial Intelligence (R. Dechter and T. Richardson, eds.). AUAI Press,
Corvallis, OR, 437–444.
Shpitser, I. and Pearl, J. (2007). What counterfactuals can be tested. In
Proceedings of the Twenty-Third Conference on Uncertainty in Artiﬁcial In-
telligence. AUAI Press, Vancouver, BC, Canada, 352–359. Also, Journal of
Machine Learning Research, 9:1941–1979, 2008.

[125.md:116893-118264] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
watching would surely aﬀect my future use of aspirin. Likewise, to take an
example from common judicial standard, judgment in favor of a plaintiﬀ should
be made if and only if it is “more probable than not” that the damage would
not have occurred but for the defendant’s action (Robertson, 1997).
J. Pearl/Causal inference in statistics 137
These two examples fall under the category of “causes of eﬀects” because
they concern situations in which we observe both the eﬀect, Y = y, and the
putative cause X = x and we are asked to assess, counterfactually, whether the
former would have occurred absent the latter.
We have remarked earlier (footnote 11) that counterfactual probabilities con-
ditioned on the outcome cannot in general be identiﬁed from observational or
even experimental studies. This does not mean however that such probabilities
are useless or void of empirical content; the structural perspective may guide
us in fact toward discovering the conditions under which they can be assessed
from data, thus deﬁning the empirical content of these counterfactuals.
Following the 4-step process of structural methodology – deﬁne, assume, iden-
tify, and estimate – our ﬁrst step is to express the target quantity in counterfac-
tual notation and verify that it is well deﬁned, namely, that it can be computed
unambiguously from any fully-speciﬁed causal model.

[040.md:124595-125977] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
This could occur either because there is a confounding 
explanation that exerts a stronger causal effect, or simply 
because the postulated causal process essentially yields 
no results: a scattered pattern of  causal statements that 
do not converge around the favored mechanism. Note 
that if  this possibility is not allowed, then the process is 
prone to bias from the start. 
Here is a core and fundamental difference between 
our process tracing methodology and most others: The 
Qualitative and Multi-Method Research | 23
veiling and coding process provides the raw material for 
the construction of  causal mechanisms and explanations 
as well as the evaluation of  existing ones. Thus, the ma-
jor work of  the researcher begins with the analysis of  the 
raw causal claim data. 
We can think of  our methodology using the com-
mon detective metaphor deployed by Collier (2011) in 
his discussion of  process tracing in the context of  a 
Sherlock Holmes story. The veil of  ignorance produces 
causal claims—clues or what we call Lego blocks—from 
source material. The detective must then integrate them 
into a causal story that is coherent with the clues. In the 
integration phase the detective might then go back to 
the source material to look for specific evidence missing 
from the raw data (clues) but which might prove critical 
in the complete causal mechanism.

[040.md:109336-110676] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
on Levitsky and Way’s (2010) Competitive Authoritarianism. 
We use this example to discuss the use of  a veil of  ig-
norance in determining and coding secondary sources 
for causal claims. The example can be extended to other 
primary and secondary sources. 
We conclude this essay with an evaluation of  how 
the veil of  ignorance methodology fits into the larger 
multi-method enterprise by considering how it fares 
against the standards for causal process observation out-
lined by Bennett and Checkel (2015). 
Veil of ignorance Process Tracing I:  
Selecting Data Sources 
The critical first step in the veil of  ignorance work-
flow—Box 1 in Figure 1—is defining the event or out-
come to be explained. The approach focuses on with-
in-case causal inference (of  the causes of  World War 
I, for example). This section and the next describe the 
workflow for what we call the causal claim data collec-
tion part of  the workflow, which consists of  lightly shad-
ed boxes and arrows in Figure 1. 
The VPT methodology involves coding causal claims 
in what we call the sources, whether primary or second-
ary. In QuIP, the sources are the intended beneficiaries 
of  development interventions, who are sampled for in-
terviews or to participate in focus groups to generate 
narrative data. These data are used to identify recurring

[088.md:7160-8511] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Given the developments in causal inference in the past decades, there are now tools available that enable researchers to improve their causal inferences, notwithstanding the specific research approach at hand. One central approach to this is a graphical method using DAGs, which allows researchers to reason about causal assumptions and make research design decisions as well as statistical analysis decisions. This approach, spearheaded by Judea Pearl since the 1990s, has taken up speed over the years such that it is now a comprehensive framework of causal inference (Hernan & Robins, 2020; Morgan & Winship 2015; Pearl, 1995, 2009). Most prominently employed in epidemiology (Munafo et al., 2018), there are numerous recent efforts to introduce and apply these principles to psychology (Lee 2012; Rohrer 2018), sociology (Elwert & Winship, 2014), as well as many other fields (Griffiths et al., 2020). The power of this approach is that—with only a few key principles—researchers can begin to improve their causal inferences in varied research contexts and every stage of the research process (see Section “Using DAGs in different phases of educational technology research”). To our knowledge, no such introduction has been explicitly presented to the field of Educational Technology.
DAGs consist of visual representations of causal assumptions.

[126.md:99663-100967] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
3 Causal Inference via L2-constraints – Semi-Markovian Causal Bayes Networks
The treatment provided for the Markovian case turned out to be simple and elegant, yet
surprisingly powerful. The causal graph is a perfect surrogate for the SCM in the sense that
all L2 quantities (causal effects) are computable from L1-type of data (observational) and
the constraints in G. A “model-theoretic” way of understanding this result is summarized
in Fig. 1.6(a), which shows that all the SCMs that induce the same causal diagram and
generate the same observational distribution will also generate the same set of experimental
distributions, immediately computable via the truncated product (Thm. 3). This is a quite
remarkable result since we moved from a model based on L1-structural constraints (e.g., a
Bayes net) such that no causal inference was permitted, to a model encoding L2-constraints
(a Causal Bayes net) such that any conceivable cross-layer inference is immediately allowed.
42 A condition known as conditional ignorability follows, i.e., Yx ⊥⊥ X | Z [Imbens and Rubin 2015, Rosenbaum and
Rubin 1983], whenever these conditions of the corollary are satisﬁed; see discussion in [Pearl 2000, § 11.3.2].
1.4 Pearl Hierarchy – A Graphical Perspective 35
X Y
(a)
X Y
(b)
X Y
(c)
X Y
(d)
X Y
(e)
Figure 1.

[128.md:226959-228431] Causality: Models, Reasoning, and Inference | https://archive.illc.uva.nl/cil/uploaded_files/inlineitem/Pearl_2009_Causality.pdf
conditional independencies and yet impose different equality constraints on the joint
distributions. These constraints, dubbed “dormant independencies,” were characterized
systematically in Tian and Pearl (2002b) and Shpitser and Pearl (2008); they promise to
provide a powerful new discovery tool for structure learning.
A program of benchmarks of causal discovery algorithms, named “Causality
Workbench,” has been reported by Guyon et al. (2008a,b; http://clopinet.com/causality).
Regular contests are organized in which participants are given real data or data generated
by a concealed causal model, and the challenge is to predict the outcome of a select set
of interventions. 
64 A Theory of Inferred Causation
CHAPTER THREE
Causal Diagrams and the Identiﬁcation of 
Causal Effects 
The eye obeys exactly 
the action of the mind.
Emerson (1860)
Preface
In the previous chapter we dealt with ways of learning causal relationships from raw data.
In this chapter we explore the ways of inferring such relationships from a combination
of data and qualitative causal assumptions that are deemed plausible in a given domain.
More broadly, this chapter aims to help researchers communicate qualitative assump-
tions about cause–effect relationships, elucidate the ramiﬁcations of such assumptions,
and derive causal inferences from a combination of assumptions, experiments, and data.
Our major task will be to decide whether the assumptions given are sufﬁcient for assess-

[108.md:1424-2799] Causal inference | https://macartan.github.io/projects/causal_inference/
Indeed, the implied estimand can range anywhere from the lowest to the highest stratum-level average effect. To facilitate the interpretation of results using this approach, I establish that if stratum-level average effects are monotonic in the shares assigned to treatment, then the fixed effects estimand lies between the average treatment effect for the treated and the average treatment effect for the controls.
- Process tracing is a strategy for inferring within-case causal effects from observable implications of causal processes. Bayesian nets, developed by computer scientists and used now in many disciplines, provide a natural framework for describing such processes, characterizing causal estimands, and assessing the value added of additional information for understanding different causal estimands. We describe how these tools can be used by scholars of process tracing to justify inference strategies with reference to lower level theories and to assess the probative value of new within-case information.
- "I give an illustration of a simple problem in which a Bayesian researcher can choose between random assignment of a treatment or delegating assignment to an informed—but motivated—agent. In effect she compares between learning from an RCT or from an observational study. She evaluates designs according to an expected squared error criterion (ESE).

[032.md:57918-59332] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
While in many observational settings researchers do not know the assignment process, in others, researchers may know how assignment works without necessarily controlling it. In regression discontinuity designs, causal identification is often premised on the claim that potential outcomes are continuous at a critical threshold (see De la Cuesta and Imai Reference De la Cuesta and Imai2016; Sekhon and Titiunik Reference Sekhon and Titiunik2016). The declaration of such designs involves a model that defines the unknown potential outcomes functions mapping average outcomes to the running and treatment variables. Our inquiry is the difference in the conditional expectations of the two potential outcomes functions at the discontinuity. The data strategy involves passive observation and collection of the data. The answer strategy is a polynomial regression in which the assignment variable is linearly interacted with a fourth order polynomial transformation of the running variable. In Supplementary Materials Section 3.8, we declare and diagnose such a design.
The declaration highlights a difference between this design and many others: the estimand here is not an average of potential outcomes of a set of sample units, but rather an unobservable quantity defined at the limit of the discontinuity. This feature makes the definition of diagnosands such as bias or external validity conceptually difficult.

[107.md:370738-372082] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
set_restrictions(c( "(R[M=1] > R[M=0])", "(Y[R=1] < Y[R=0]) | (Y[D=1] < Y[D=0])"))
Note that this model includes an unobserved confound. Monotonicity restrictions are again imposed (though we relax these when we return to the model in Chapter 10).
9
Integrated Inferences
We extend the analysis from Chapter 7 to multi-case settings and demonstrate how we can use the approach for mixed-method analysis. When analyzing multiple cases, we update our theory from the evidence and can then use our updated theory to draw both population- and case-level inferences. While single-case process tracing is entirely theoryinformed, mixed-data inference is thus also data-informed. The approach can integrate information across any arbitrary mix of data structures, such as “thin” data on causes and outcomes in many cases and “thicker” process evidence on a subset of those cases. We now extend the approach introduced in Chapter 7 to show how we can undertake causal-model-based causal inference using data on multiple cases. In the single-case process-tracing setup, we start with a set of beliefs about causal effects at each node (i.e., about the distribution of nodal types in the population) and apply those beliefs, in combination with case-specific evidence, to the case at hand. The model itself remains static in single-case process tracing.

[074.md:1624-3030] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
This is an unfortunate state of aﬀairs;
without understanding the causal processes that underpin these associations, we foreclose
opportunities to advance our theories of civil war and to contribute to policy debates about
the eﬃcacy of diﬀerent policies in violent settings.1
This chapter’s emphasis is on the practicalities of marrying design-based inference with
the strengths of process tracing to improve our ability to build and (especially) test theories
about civil war onset and dynamics. Bennett and Checkel’s (this volume) ten precepts for
process tracing are used as a springboard for a discussion of how to identify and conduct
rigorous process tracing in settings marked by poor (or no) data, security concerns, and ﬂuid
processes. The chapter also introduces ideas from the now-burgeoning literature on causal
inference to help guide decisions about case selection and evidentiary standards. In particular,
the approach advocated here draws on a potential outcomes framework that hinges on the
use of counterfactual observations, “elaborate” theory, and qualitative evidence on treatment
assignment to facilitate drawing causal inferences about why wars break out and how they
are fought.
The chapter is structured as follows. The ﬁrst section details the near absence of process
tracing as a methodological approach in journal articles published since 1994 on civil war
onset and dynamics.

[125.md:12441-13842] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
deﬁned in term of distribution functions.
This demarcation line is extremely useful in causal analysis for it helps in-
vestigators to trace the assumptions that are needed for substantiating various
types of scientiﬁc claims. Every claim invoking causal concepts must rely on
some premises that invoke such concepts; it cannot be inferred from, or even
deﬁned in terms statistical associations alone.
2.3. Ramiﬁcations of the basic distinction
This principle has far reaching consequences that are not generally recognized
in the standard statistical literature. Many researchers, for example, are still
convinced that confounding is solidly founded in standard, frequentist statis-
tics, and that it can be given an associational deﬁnition saying (roughly): “U is
a potential confounder for examining the eﬀect of treatment X on outcome Y
when both U and X and U and Y are not independent.” That this deﬁnition
and all its many variants must fail (Pearl, 2000a, Section 6.2)2 is obvious from
the demarcation line above; if confounding were deﬁnable in terms of statistical
associations, we would have been able to identify confounders from features of
nonexperimental data, adjust for those confounders and obtain unbiased esti-
mates of causal eﬀects. This would have violated our golden rule: behind any
causal conclusion there must be some causal assumption, untested in obser-
vational studies.

[179.md:120-861] Building on Solid Ground: Robust Case Selection in Multi‐Method Research | https://doi.org/10.1111/spsr.12052
The social sciences are currently witnessing a trend toward multi‐method research (MMR). However, many important issues have not been sufficiently addressed so far. The focus of this paper is case selection for process tracing on the basis of regression results, which is the main point of intersection between the two methods. Based on a review, we first show that the current empirical and methodological literature does not fully appreciate the implications of modeling uncertainty and non‐robust quantitative results. The major problem is that non‐robust regression results may lead to invalid choices and faulty inferences. We develop a novel selection procedure that takes these issues into account and improves causal inference inMMR.
