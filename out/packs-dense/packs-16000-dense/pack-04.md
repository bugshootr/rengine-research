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

[139.md:9151-10539] Front-Door vs Back-Door Adjustment in Causal Inference | https://metricgate.com/blogs/front-door-vs-back-door-adjustment/
Why the Naive Estimate Fails
It is worth dwelling on why the unadjusted regression in the simulation overshoots so badly. The confounder U simultaneously pushes up both the treatment and the outcome, so part of the observed X-Y association is pure confounding rather than causation. A regression of Y on X cannot separate the two and attributes all of it to the treatment. Adjusting for the mediator does not fix this either - it over-corrects by removing the legitimate causal pathway, a phenomenon known as over-control bias. Only the front-door product, which estimates each causal link on a side of the graph the confounder cannot reach, isolates the genuine effect. This three-way contrast is exactly what the feature chart at the top of this article visualizes.
When Neither Applies
Real DAGs are messy. If you have no complete confounder set and no clean mediator, other identification strategies step in - instrumental variables, regression discontinuity, or difference-in-differences. Front-door and back-door adjustment are also the building blocks of formal causal mediation analysis, which decomposes total effects into direct and indirect parts. For matching-based alternatives under measured confounding, see our post on coarsened exact matching vs propensity score matching.
Key Takeaways
- Back-door adjustment works only when every confounder is measured and controlled.

[137.md:23755-25142] CAUSES AND COUNTERFACTUALS: CONCEPTS, ... | http://media.nips.cc/Conferences/2013/nips-dec2013-pearl-bareinboim-tutorial-full.pdf
IGNORE 
Deactivating a link – a new type of intervention 
THE  MEDIATION  FORMULAS 
IN  UNCONFOUNDED  MODELS   
DE=[E(Y|x1,z)−E(Y|x0,z)]P(z|x0) z ∑
IE=[E(Y|x0,z)[P(z|x1)−P(z|x0) z ∑ ]
TE=E(Y|x1)−E(Y|x0)
Fraction of responses explained by mediation 
(sufficient) 
Fraction of responses owed to mediation 
(necessary) 
TE≠DE+IE
TE−DE=
IE=
X 
Z 
Y 
z = f (x, u1) 
y = g (x, z, u2) 
u1 independent of u2 
Complete identification conditions for confounded models 
with multiple mediators (Pearl 2001; Shpitser 2013). 
THE  MEDIATION  FORMULAS 
IN  UNCONFOUNDED  MODELS   
DE=[E(Y|x1,z)−E(Y|x0,z)]P(z|x0) z ∑
IE=[E(Y|x0,z)[P(z|x1)−P(z|x0) z ∑ ]
TE=E(Y|x1)−E(Y|x0) TE≠DE+IE
X 
Z 
Y 
z = f (x, u1) 
y = g (x, z, u2) 
u1 independent of u2 
There exists a set W such that: 
A-1 No member of W is a descendant of X. 
A-2 W blocks all back-door paths from M to Y, 
 disregarding the one through X. 
A-3 The W -specific effect of X on M is identifiable. 
    P(m | do(x),w)	


A-4 The W–specific effect of {X, M} on Y is identifiable. 
    P(y | do(x,m),w)	


M 
X Y 
M 
X Y (a) (b) 
W  (confounder) 
No confounding 
TRANSPARENT CONDITIONS  OF  
NDE  IDENTIFICATION 
M	


Y	


W2	


T	


W3	


M	


W2	


Y	

T	


W3	


M	


Y	


W2	


T	


W3	


M	


Y	


W2	


T	


W3	


(b) 
M	


Y	


W2	


T	


W3	


(a) 
M	


Y	


W2	


T	


W3	


(c) 
(e) (d) (f) 
WHEN  CAN  WE  IDENTIFY 
MEDIATED  EFFECTS?

[107.md:54254-55583] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
We show, for instance, how we can learn jointly from the data generated by an observational study and an experimental study of the same causal domain and how models can help us reason in principled ways about the transportability of findings across contexts. In the third part, we unpack what causal models can contribute to research design. In terms of the Model-Inquiry-Data strategy-Answer strategy framework from Blair et al. (2023), we can think of Chapters 2, 4, and 5 as corresponding to models, inquiries, and answer strategies, while Data strategies are dealt with in this third part. Across Chapters 12, 13, and 14 we demonstrate how researchers can mobilize their models, as well as prior observations, to determine what kind of new evidence is likely to be most informative about the query of interest, how to strike a balance between extensiveness and intensiveness of analysis, and which cases to select for indepth process tracing. Consistent with the principle in Blair et al. (2023) to design holistically, we find that questions around data-selection strategies cannot be answered in isolation from model and query specification. The fourth and final part of the book steps back to put the modelbased approach into question. Until this point, we will have been advocating an embrace of models to aid inference.

[126.md:98327-99663] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
34 Chapter 1 On Pearl’s Hierarchy and the Foundations of Causal Inference
Structural Causal Models
(Unobserved)
M ∗ M ′
(L1) Observational Distributions Data
P∗(V)=P′(V)
(L2)
Interventional
Distributions
Query
P∗(Y|do(x)) =
P′(Y|do(x))
?
Causal Bayesian Network
G
(a)
Structural Causal Models
(Unobserved)
M ∗ M ′
(L1) Observational Distributions Data
P∗(V)=P′(V)
(L2)
Interventional
Distributions
Query
P∗(Y|do(x))
P′(Y|do(x))
?
Causal Bayesian Network
G
(b)
Figure 1.6: Two identiﬁability scenarios. In some settings, the causal graph is sufﬁcient for
solving this task (a), while in others the problem is unsolvable (b).
P(Y | do(x)) is always identiﬁable and given by the expression
P(Y | do(x)) = ∑
z
P(Y | x,z)P(z), (1.33)
where Z is the set of all variables not affected by the action X (non-descendants of X). ■
The importance of this result stems from the fact that the estimand in Eq. (1.33), called
adjustment, is generally used in many ﬁelds – viz., averaging the conditional probability of
Y given X by the margins of the covariates. This corollary speciﬁes a condition on its causal
validity; in words, if the set of covariates Z is constituted by all pre-treatment variables and
the model is Markovian (all relevant sources of variations are measured), adjusting for these
variables will lead to the causal effect.42
1.4.

[130.md:18012-19286] Causal model | https://en.wikipedia.org/wiki/Causal_model
Formally, Z is a confounder if "Y is associated with Z via paths not going through X". These can often be determined using data collected for other studies. Mathematically, if
X and Y are confounded (by some confounder variable Z).[7]: 151
Earlier, allegedly incorrect definitions of confounder include:[7]: 152
- "Any variable that is correlated with both X and Y."
- Y is associated with Z among the unexposed.
- Noncollapsibility: A difference between the "crude relative risk and the relative risk resulting after adjustment for the potential confounder".
- Epidemiological: A variable associated with X in the population at large and associated with Y among people unexposed to X.
The latter is flawed in that given that in the model:
Z matches the definition, but is a mediator, not a confounder, and is an example of controlling for the outcome.
In the model
Traditionally, B was considered to be a confounder, because it is associated with X and with Y but is not on a causal path nor is it a descendant of anything on a causal path. Controlling for B causes it to become a confounder. This is known as M-bias.[7]: 161
Backdoor adjustment
[edit]
For analysing the causal effect of X on Y in a causal model all confounder variables must be addressed (deconfounding).

[126.md:79406-80747] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
with Y were X to be intervened on and set to x, P(Y | do(X = x)) – from observational data,
P(X,Y ). This constitutes a cross-layer inference where the goal is to use data from layer L1 to
try to make an inference about an L2 quantity, given a partial speciﬁcation of the underlying
SCM (see Fig. 1.4(a-d)).
In this section, we investigate the question of what type of causal knowledge could be (1)
intuitively meaningful, (2) possibly available, and (3) powerful enough to encode constraints
that would allow cross-layer inferences, as if the SCM were itself available. A key observation
useful to answer this question is that each SCM imprints speciﬁc “marks” on the distributions
it generates, depicted generically in the schema in Fig. 1.4(d) as structural constraints.
1.4.1 Causal Inference via L1-constraints
Following this discussion, a ﬁrst attempt to solve our task could be to leverage L1-constraints,
those imprinted on the observed L1 data by the unknown SCM, to make inferences about
the target L2-quantity. This is especially appealing considering that L1 data is often readily
available. The signature type of constraint for L1 distributions is known as conditional
independence, and Bayesian Networks (BNs) are among the most prominent formal models
28 Chapter 1 On Pearl’s Hierarchy and the Foundations of Causal Inference

[088.md:12498-13855] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
To arrive at this conclusion, all paths connecting X and Y must be considered, irrespective of the direction of arrows. In this case, the inspection yields one open back-door path (Pearl et al., 2016), which should be blocked in the language of DAGs. A standard way of blocking paths is by measuring the confounder and controlling for it statistically. This is often also referred to as conditioning, adjusting, or stratifying. Graphically, this is depicted by a box around the variable controlled for (Fig. 1b). The most straightforward way of doing this is by group-specific analyses, that is, looking at different levels of the confounder individually. This would mean separating highly engaged and hardly engaged students instead of considering them simultaneously. If the confounder is adequately controlled, X and Y are d-separated (Pearl, 1995), meaning that no open back-door paths remain. Then, the causal effect is identified under the assumption that the DAG is complete—that is, no other confounding is present. The statistical estimate of X on Y would then yield the true causal effect. Aside from group-specific analyses, there are many other approaches, of which we will only mention a few. Researchers may instead opt for the covariate-in-regression approach, including one or more third variables (i.e., confounders) in a regression model.

[126.md:143314-144734] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
the modern literature of causation at the time [Pearl 1995], and going back at least to [Rubin
1974]. In practice, however, there exist other issues that plague most data collection, includ-
ing selection bias, external validity, transportability, and, broadly speaking, due to issues of
generalizability. Building on the insights learned by handling the problem of confounding,
a general framework has been introduced and developed to solve the data-fusion problem,
i.e., cohesively combining multiple datasets coming from various, heterogeneous sources, and
plagued with different types of biases [Bareinboim and Pearl 2016]. For some recent develop-
ments on the fusion framework, refer to [Correa et al. 2019a,b] and [Lee et al. 2020], and for
some applications in the context of econometrics, see [H¨unermund and Bareinboim 2019].
1.5 Reﬂections and Conclusions
We investigated a mathematical structure called the Pearl Causal Hierarchy (PCH), which was
discovered by Judea Pearl when studying the conditions under which some types of causal
explanations can be inferred from data [Pearl 2000, Pearl and Mackenzie 2018]. The PCH
is certainly one of the most productive conceptual breakthroughs in the science of causal
inference over the last decades. It highlights and formalizes the distinct roles of some basic
human capabilities – seeing, doing, and imagining – spanning cognition, AI, and scientiﬁc
discovery.

[142.md:26169-27724] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
1. What is the meaning of PN(x,y): 
 “Probability that event y would not have occurred if 
it were not for event x, given that x and y did in fact 
occur.” 
 
Answer: 
 
 
Computable from M 
 
PN(x,y)=P(Yx'=y'|x,y)
THE  ATTRIBUTION  PROBLEM 
Definition: 
 
1. What is the meaning of PN(x,y): 
 “Probability that event y would not have occurred if 
it were not for event x, given that x and y did in fact 
occur.” 
2. Under what condition can PN(x,y) be learned from 
statistical data, i.e., observational, experimental 
and combined. 
Identification: 
26 
ATTRIBUTION  MATHEMATIZED 
(Tian and Pearl, 2000) 
•  Bounds given combined nonexperimental and 
experimental data (P(y,x), P(yx), for all y and x) 
max
0
P(y)−P(yx')
P(x,y)
⎧
⎨
⎪
⎪
⎩
⎪
⎪
⎫
⎬
⎪
⎪
⎭
⎪
⎪
  ≤PN≤min
1
P(y'x')
P(x,y)
⎧
⎨
⎪
⎪
⎩
⎪
⎪
⎫
⎬
⎪
⎪
⎭
⎪
⎪
PN=P(y|x)−P(y|x') P(y|x) +P(y|x')−P(yx') P(x,y)
•     Identifiability under monotonicity (Combined data) 
CAN FREQUENCY DATA DECIDE 
LEGAL RESPONSIBILITY? 
•  Nonexperimental data: drug usage predicts longer life 
•  Experimental data: drug has negligible effect on survival 
   Experimental  Nonexperimental 
    do(x)  do(x′)         x      x′     
Deaths (y)        16      14         2     28 
Survivals (y′)     984    986     998   972  
   1,000 1,000  1,000 1,000 
1.  He actually died 
2.  He used the drug by choice 
 
PNΔ= P(Yx'=y'|x,y)>0.50
•     Court to decide (given both data):  
Is it more probable than not that A would be alive  
but for the drug? 
•     Plaintiff: Mr. A is special. 
SOLUTION TO THE  
ATTRIBUTION PROBLEM

[163.md:101-1201] Process Tracing and the Problem of Missing Data | https://doi.org/10.1177/0049124119826153
Scholars who conduct process tracing often face the problem of missing data. The inability to document key steps in their causal chains makes it difficult to validate theoretical models. In this article, we conceptualize “missingness” as it relates to process tracing, describe different scenarios in which it is pervasive, and present three ways of addressing the problem. First, researchers should contextualize the data generation process. This requires characterizing the process whereby the actors that populate models decide whether to leave traces of their actions and motives. Researchers can thus assess whether or not incentives to produce missingness are compatible with the microfoundations of the theory, and consequently, whether or not missingness is disconfirmatory. Second, researchers may invest in indirect tests of causal mechanisms. Generating out-of-context data about microfoundations offers a plausible window into inaccessible mechanisms. Third, specifying the analytical status of steps in the causal chain allows scholars to make up for deficiencies in evidentiary support.

[130.md:15021-16556] Causal model | https://en.wikipedia.org/wiki/Causal_model
In this way, instrumental variables allow causal factors to be quantified without data on confounders.[7]: 249
For example, given the model:
is an instrumental variable, because it has a path to the outcome and is unconfounded, e.g., by .
In the above example, if and take binary values, then the assumption that does not occur is called monotonicity[clarification needed].[7]: 253
Refinements to the technique[clarification needed] include creating an instrument[clarification needed] by conditioning on other variable[clarification needed] to block[clarification needed] the paths[clarification needed] between the instrument and the confounder[clarification needed] and combining multiple variables to form a single instrument[clarification needed].[7]: 257
Mendelian randomization
[edit]
Definition: Mendelian randomization uses measured variation in genes of known function to examine the causal effect of a modifiable exposure on disease in observational studies.[13][14]
Because genes vary randomly across populations, presence of a gene typically qualifies as an instrumental variable, implying that in many cases, causality can be quantified using regression on an observational study.[7]: 255
Associations
[edit]
Independence conditions
[edit]
Independence conditions are rules for deciding whether two variables are independent of each other. Variables are independent if the values of one do not directly affect the values of the other. Multiple causal models can share independence conditions. For example, the models
and

[130.md:64-1555] Causal model | https://en.wikipedia.org/wiki/Causal_model
Causal model
In metaphysics and statistics, a causal model (also called a structural causal model) is a conceptual model that represents the causal mechanisms of a system.[2][page needed] Causal models often employ formal causal notation, such as structural equation modeling or causal directed acyclic graphs (DAGs), to describe relationships among variables and to guide inference.
By clarifying which variables should be included, excluded, or controlled for, causal models can improve the design of empirical studies and the interpretation of results.[3] They can also enable researchers to answer some causal questions using observational data, reducing the need for interventional studies such as randomized controlled trials.
In cases where randomized experiments are impractical or unethical—for example, when studying the effects of environmental exposures or social determinants of health—causal models provide a framework for drawing valid conclusions from non-experimental data.[4]
Causal models can help with the question of external validity (whether results from one study apply to unstudied populations). Causal models can allow data from multiple studies to be merged (in certain circumstances) to answer questions that cannot be answered by any individual data set.
Causal models have found applications in signal processing, epidemiology, machine learning,[2] cultural studies, and urbanism, and they can describe both linear and nonlinear processes.[5]
Definition
[edit]

[128.md:155437-156853] Causality: Models, Reasoning, and Inference | https://archive.illc.uva.nl/cil/uploaded_files/inlineitem/Pearl_2009_Causality.pdf
mal treatment and feasible computation in the mid-1980s, when the mathematical rela-
tionships between graphs and probabilistic dependencies came to light. The approach
described herein is an outgrowth of Rebane and Pearl (1987) and Pearl (1988b, Chap. 8),
which describes how causal relationships can be inferred from nontemporal statistical data
if one makes certain assumptions about the underlying process of data generation (e.g., that
it has a tree structure). The prospect of inferring causal relationships from weaker struc-
tural assumptions (e.g., general directed acyclic graphs) has motivated parallel research
efforts at three universities: UCLA, Carnegie Mellon University (CMU), and Stanford. The
UCLA and CMU teams pursued an approach based on searching the data for patterns of con-
ditional independencies that reveal fragments of the underlying structure and then piec-
ing those fragments together to form a coherent causal model (or a set of such models). The
Stanford group pursued a Bayesian approach, where data are used to update prior prob-
abilities assigned to candidate causal structures (Cooper and Herskovits 1991). The UCLA
and CMU efforts have led to similar theories and almost identical discovery algorithms,
which were implemented in the TETRAD II program (Spirtes et al. 1993). The Bayesian
approach has since been pursued by a number of research teams (Singh and Valtorta 1995;

[045.md:54720-56097] Congres AFSP Toulouse 2007 | http://www.afsp.msh-paris.fr/congres2007/tablesrondes/textes/tr1sess1goertz.pdf
’ It gives insight into causal mechanisms, insight that is essential
to causal assessment and is an indispensable alternative and/or supplement to correlation-
based causal inference” (Brady and Collier 2004, 252–53). Causal-process observations
are crucial for theory testing in a qualitative setting precisely because one sorts through the
data with pre-existing theoretical beliefs (including common sense).
Like Brady and Collier, I believe that both kinds of evidence can be useful. I would
simply add that causal-process observations are especially useful when one seeks to explain
speciﬁc outcomes in particular cases, whereas data-set observations are especially helpful
when one wishes to generalize about average causal effects for a large population. Thus, if
your goal is to explain particular outcomes, it makes sense to move back and forth between
theory and the data; it does not make sense to carry out a single pass of the data or to avoid
all ex post model revisions (though researchers must still be sensitive to simply ﬁtting a
theory to the data). By contrast, if one seeks to estimate average causal effects, one should
normally assume a more strict differentiation between theory and data, and one should not
move as freely back and forth between theory and data (though speciﬁcation searches and
other data probes may be consistent with good practice).

[139.md:6458-7738] Front-Door vs Back-Door Adjustment in Causal Inference | https://metricgate.com/blogs/front-door-vs-back-door-adjustment/
par(mar = c(5, 6, 4, 2), bg = "white")
bp <- barplot(est, col = c("#d62728", "#ff7f0e", "#2ca02c"),
              ylab = "Estimated effect of X on Y",
              main = "Front-Door Recovers the True Causal Effect",
              ylim = c(0, max(est) * 1.15))
abline(h = true_effect, lty = 2, lwd = 2, col = "black")
text(bp, est + 0.03, sprintf("%.2f", est), font = 2)
legend("topright", "True effect = 0.48", lty = 2, lwd = 2, bty = "n")
R
Notice the pattern: the naive estimate is inflated by the confounder, "adjusting" for the mediator pulls it the other way by blocking the causal path, and the front-door product lands almost exactly on the truth. This is the front-door criterion's headline promise - identification without ever observing U.
Step-by-Step: Choosing Your Strategy
- Draw the DAG encoding every assumed cause-effect relationship.
- List back-door paths from treatment to outcome and identify which variables block them.
- Check if all confounders are measured. If yes, back-door adjustment is the simplest valid choice.
- If a confounder is hidden, look for a fully mediating variable and verify the three front-door conditions.
- Estimate and validate with a sensitivity analysis to probe assumption violations.
A Worked Intuition for the Smoking Example

[097.md:20689-22064] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
Engaging in this modest degree of formalization yields enormous benefits. It allows us, for a wide range of causal questions, to specify causal questions clearly and to draw inferences about those questions from new data.
For scholars engaging in process tracing, the benefits of this approach are multiple. In particular, the framework that we describe in this book provides:
- A clear language for defining causal questions of interest, consistent with advances using the potential outcomes framework and those using graphical causal models.
- A strategy for assessing the “probative value” of evidence drawn from different parts of any causal network. The approach yields a principled and transparent approach to answering the question: How should the observation of a given piece of data affect my causal beliefs about a case?
- A transparent, replicable method for aggregating inferences from observations drawn from different locations in a causal network. Having collected multiple pieces of evidence from different parts of a causal process or case context, what should I end up believing about the causal question of interest?
- A common approach for assessing a wide variety of queries (estimands). We can use the same apparatus to learn simultaneously about different case-level and population-level causal questions, such as “What caused the outcome in this case?

[130.md:16556-18012] Causal model | https://en.wikipedia.org/wiki/Causal_model
have the same independence conditions, because conditioning on leaves and independent. However, the two models do not have the same meaning and can be falsified based on data (that is, if observational data show an association between and after conditioning on , then both models are incorrect). Conversely, data cannot show which of these two models are correct, because they have the same independence conditions.
Conditioning on a variable is a mechanism for conducting hypothetical experiments. Conditioning on a variable involves analyzing the values of other variables for a given value of the conditioned variable. In the first example, conditioning on implies that observations for a given value of should show no dependence between and . If such a dependence exists, then the model is incorrect. Non-causal models cannot make such distinctions, because they do not make causal assertions.[7]: 129–130
Confounder/deconfounder
[edit]
An essential element of correlational study design is to identify potentially confounding influences on the variable under study, such as demographics. These variables are controlled for to eliminate those influences. However, the correct list of confounding variables cannot be determined a priori. It is thus possible that a study may control for irrelevant variables or even (indirectly) the variable under study.[7]: 139
Causal models offer a robust technique for identifying appropriate confounding variables.

[131.md:41629-43197] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
Can one assess
whether missing data are missing at random in medical studies? Statistical methods in
medical research, 15(3):213–234.
Rosenbaum, P. and Rubin, D. (1983). The central role of propensity score in observational
studies for causal effects. Biometrika, 70:41–55.
Rubin, D. (1976). Inference and missing data. Biometrika, 63:581–592.
Shpitser, I. (2013). Counterfactual graphical models for longitudinal mediation analysis
with unobserved confounding. Cognitive Science, 37(6):1011–1035.
Shpitser, I. and Pearl, J. (2006). Identiﬁcation of conditional interventional distributions. In
Dechter, R. and Richardson, T., editors, Proceedings of the Twenty-Second Conference
on Uncertainty in Artiﬁcial Intelligence, pages 437–444. AUAI Press, Corvallis, OR.
Shpitser, I., VanderWeele, T., and Robins, J. (2010). On the validity of covariate adjust-
ment for estimating causal effects. In Proceedings of the Twenty-Sixth Conference on
Uncertainty in Artiﬁcial Intelligence, pages 527–536. AUAI, Corvallis, OR.
Tian, J., Paz, A., and Pearl, J. (1998). Finding minimal separating sets. Technical Report
R-254, University of California, Los Angeles, CA.
Tian, J. and Pearl, J. (2002). A general identiﬁcation condition for causal effects. In
Proceedings of the Eighteenth National Conference on Artiﬁcial Intelligence, pages 567–
573. AAAI Press/The MIT Press, Menlo Park, CA.
Verma, T. and Pearl, J. (1990). Equivalence and synthesis of causal models. In Proceed-
ings of the Sixth Conference on Uncertainty in Artiﬁcial Intelligence, pages 220–227,
Cambridge, MA.

[029.md:129524-130934] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
science, biomedics, and philosophy. Drawing on insights from this literature, the strategy
for justifying inferences that we explore here is one in which the researcher makes use of
background knowledge about a domain to embed process-tracing clues within a causal model
of the phenomenon of interest. A formalization of the logic of process tracing inference,
together with a formalization of theoretical priors, permits researchers to provide a clear
account of the probative value of within-case evidence, conditional on theory. Techniques
developed in the study of probabilistic models then let one assess the informational ﬂows
between variables given a structural model in order to mark out a strategy to form posteriors
over estimands of interest, and in doing so update the theory.
The procedure that emerges involves three steps: representing existing knowledge as a causal
graph and underlying structural model; deﬁning causal queries in terms of root nodes on that
graph; and identifying variables that are informative about these query nodes given already-
observed data. This last step may also require recourse to lower-level models that provide
47
theoretical justiﬁcation for inference strategies. While the basic properties of structural and
graphical models that we exploit are well understood, they have not, to our knowledge, been
used to underpin the inferential logic of process tracing.

[048.md:19768-21227] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
results of case study research concerns disagreements over which cases should or should not be 
included in a defined population.  
We define within-case evidence as evidence from within the temporal, spatial, or topical 
domain defined as a case. This can include a great deal of evidence on contextual or background 
factors that influence how we measure and interpret the variables within a case. Henry Brady and 
David Collier provide a useful distinction here between data set observations and causal process 
observations. Data set observations are “an array of scores on specific variables for a designated 
sample of cases,” and these observations provide the basis for statistical analyses. Causal process 
observations are “observations on context, process, or mechanism” and are used in within-case 
analyses such as process tracing (Brady and Collier, 2010: 12). 
Process tracing is closely related to historical explanation, as that term is used by the 
historian Clayton Roberts. In Roberts’s view, an historical explanation is not simply a detailed 
description of a sequence of events; rather, it draws on theories to explain each important step 
that contributes to causing the outcome. Roberts distinguishes here between macro-correlation 
and micro-correlation, the latter of which is quite similar to process tracing. Macro-correlation 
involves an attempt to explain historical cases at a high level of generality through universalistic

[064.md:2779-4226] Process Tracing: From Metaphor to Analytic Tool | https://mande.co.uk/2015/uncategorized/process-tracing-from-metaphor-to-analytic-tool/
Although social science methodologists have debated and elaborated on formal approaches to inference such as statistical analysis for over a hundred years, they have only recently coined the term “process tracing” or attempted to explicate its procedures in a systematic way. Perhaps this is because drawing causal inferences from historical cases is a more intuitive practice than statistical analysis and one that individuals carry out in their everyday lives. Yet, the seemingly intuitive nature of process tracing obscures that its unsystematic use is fraught with potential inferential errors; it is thus important to utilize rigorous methodological safeguards to reduce such risks.
The goal of this book is therefore to explain the philosophical foundations, specific techniques, common evidentiary sources, and best practices of process tracing to reduce the risks of making inferential errors in the analysis of historical and contemporary cases. This introductory chapter first defines process tracing and discusses its foundations in the philosophy of social science. We then address its techniques and evidentiary sources, and advance ten bestpractice criteria for judging the quality of process tracing in empirical research. The chapter concludes with an analysis of the methodological issues specific to process tracing on general categories of theories, including structuralinstitutional, cognitive-psychological, and sociological.

[131.md:1597-2963] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
In Section 2 we deﬁne Structural Causal Models (SCM) and state the two fundamental
laws of causal inference: (1) how counterfactuals and probabilities of counterfactuals are
deduced from a given SCM and (2) how features of the observed data are shaped by the
graphical structure of a SCM.
Section 3 deﬁnes the challenge of identifying causal parameters and presents a complete
solution to the problem of nonparametric identiﬁcation of causal effects. Given data from
observational studies and qualitative assumptions in the form of a graph with measured
and unmeasured variables, we need to decide algorithmically whether the assumptions are
sufﬁcient for identifying causal effects of interest, what covariates should be measured and
what the statistical estimand is of the identiﬁed effect.
Section 4 summarizes mathematical results concerning nonparametric mediation, which
aims to estimate the extent to which a given effect is mediated by various pathways or
mechanisms. A simple set of conditions will be presented for estimating natural direct and
indirect effects in nonparametric models.
Section 5 deals with the problem of “generalizability” or “external validity”: under
what conditions can we take experimental results from one or several populations and apply
them to another population which is potentially different from the rest. A complete solution

[040.md:199162-200594] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
whether qualitative and interpretive scholars have ana-
lyzed the evidence fairly and not simply “cherry-picked” 
what they were already inclined to believe. These critics 
even suggest that “bias” has led qualitative and interpre-
tive researchers to omit the key causal factors altogether. 
 I share the overarching goal of  Copestake, Goertz, 
and Haggard to enhance the credibility of  qualitative 
methods. It is vital to establish the foundation for causal 
inference in qualitative and interpretive research. And, 
yet, I disagree with many of  the basic assumptions and 
implications of  their approach. The Veil of  ignorance 
Process Tracing methodology (VPT) will not solve old 
problems but instead create new ones. The approach 
is based on several key assumptions that do not hold. 
Moreover, the method amplifies existing power dynam-
ics and increases inequalities involved in the production 
of  knowledge.
To begin, VPT is predicated on several unfounded 
and unreasonable assumptions. First, the whole notion 
of  a “veil of  ignorance” depends critically on the Princi-
pal Researcher (PR) delegating the process of  selecting 
data for analysis and conducting the preliminary coding 
to a Research Assistant (RA), who has no knowledge of  
the theoretical framework, hypotheses, or causal mecha-
nisms. Still, the PR must develop some kind of  criteria 
for the RA to select data and identify potential causal

[094.md:3350-4975] The Bayesian foundations of iterative ... | https://researchonline.lse.ac.uk/id/eprint/89261/1/Fairfield_The_Bayesian_foundations_Accepted.pdf
1 
1. Introduction 
In the context of the replication crisis, APSA’s transparency initiative, and surrounding 
debates, scholars have sought to revalue, explicate, and improve inference in qualitative research 
that proceeds in an inherently iterative manner, where prior knowledge informs hypotheses and 
data gathering strategies, evidence inspires new or refined hypotheses along the way, and there is 
continual feedback between theory and data.  This iterative style of research, which is common 
in process tracing and comparative historical analysis, diverges from norms that mandate 
differentiating and sequencing exploratory (theory-building, inductive) and confirmatory 
(theory-testing, deductive) stages of research.  Theory-testing purportedly requires new data that 
did not contribute to inspiring hypotheses, and any deviations from a specified research design 
should be reported.1  Furthermore, theory testing is generally granted higher status.2  
Advocates of iterative qualitative research have suggested the key to enhancing its status 
and improving inference lies in finding ways to conform to norms of differentiating exploration 
from confirmation and testing theory with new evidence.  Scholars have called for greater 
transparency about analytical sequencing3 and advocate various mechanisms for keeping track of 
when a hypothesis was devised relative to specific stages of data collection, including pre-
registration,4 online logging,5 or time-stamping data as “used” vs. “unused” throughout the 
research process.6  Meanwhile, a recent APSA joint-committee proposal for a political science

[088.md:39493-40909] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
By creating plausible DAGs derived from information presented in the papers and substantive reasoning, they found likely instances of all three causal inference pitfalls, i.e., confounding bias, overcontrol bias, and collider bias. Reasoning about these sources of bias allowed for alternative interpretations of puzzling findings and, in some cases, led to simple proposals to decrease bias in future studies. For example, in line with other commentators, they identified Arnold & Pistilli (2012) as an instance of confounder bias. An analytics-based early warning system, Course Signals, provided striking effects on retention rates. Missing was, however, the complication that students further along their educational trajectory were more likely to encounter Course Signals, and the number of classes taken directly affects student retention (Fig. 8a). In this case, error-free measurement and, thus, complete adjustment for the confounding variable would have been possible.
In other instances, easy fixes are not available. This is the case when, for example, studies control for a collider by design, e.g., conducting their analyses only on students who completed a MOOC. The identification of such biases can lead to alternative interpretations of the results. For example, Zhu et al. (2016) longitudinally looked at how students’ social connectedness in a MOOC forum was associated with learning engagement.

[137.md:9938-12086] CAUSES AND COUNTERFACTUALS: CONCEPTS, ... | http://media.nips.cc/Conferences/2013/nips-dec2013-pearl-bareinboim-tutorial-full.pdf
P(z, x, w, y)	


Questions:  
 * What is the relationship between P(z, x, w, y) and P(y | do(x))? 
 * Is P(y | do(x)) = P(y | x)?   
?!
Real world!
X! Y!
Z!
W!
Z:  age, sex 
X:  action  
W: mediator 
Y:  outcome !
change!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
         
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
       
season!
sprinkler! rain!
wet!
slippery!
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
        = P(p1) + P(p2) 
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
  
season!
sprinkler! rain!
wet!
slippery!
p2!
p1!
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
season!
sprinkler! rain!
wet!
slippery!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
     = P(p1) + P(p2) 
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
     !
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
p1!
season!
sprinkler! rain!
wet!
slippery!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
     = P(p1) + P(p2) 
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
     !
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
p1!
season!
sprinkler! rain!
wet!
slippery!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
     = P(p1) + P(p2) 
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
     = P(p1)!
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
p1!
season!
sprinkler! rain!
wet!
slippery!
Queries:    
Q1 = Pr(wet | Sprinkler = on)  
        = P(p1) + P(p2) 
 
 
 
Q2 = Pr(wet | do(Sprinkler = on)) 
     = P(p1) 
∑Se,Ra,Sl  P(Se) P(Sp | Se) P(Ra | Se) P(We | Sp, Ra) P(Sl | We)!
COMPUTING CAUSAL EFFECTS  
FROM OBSERVATIONAL DATA!
OUTLINE!
Concepts:    
  * Causal inference ⎯ a paradigm shift  
  * The two fundamental laws  
Basic tools:   
  * Graph separation  
  * The truncated product formula  
  * The back-door adjustment formula 
  * The do-calculus    
Capabilities:    
  * Policy evaluation  
  * Transportability 
  * Mediation 
  * Missing Data!
TOOL 2. TRUNCATED FACTORIZATION PRODUCT 
(OPERATIONALIZING INTERVENTIONS)!
Corollary (Truncated Factorization, Manipulation Thm., G-comp.):  
The distribution generated by an intervention do(X=x) 
(in a Markovian model M) is given by the truncated factorization:

[032.md:52695-54031] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
Diagnosis of this design illustrates some of its advantages. In particular, in some settings the within-case analysis can guide researchers to models that better capture data generating processes and improve identification. The declaration also highlights the design features that are left to researchers. How many cases should be gathered and how should they be selected? What thresholds should be used to decide whether a theory is successful or not? The design diagnosis suggests interesting interactions between these design elements. For instance, if the bar for success in the theory testing stage is low in terms of the minimum share of cases explained that are considered adequate, then the researcher might be better off sampling fewer qualitative cases in the testing stage and more in the development stage. More variability in the first stage makes it more likely that one would reject a theory, which might in turn lead to the discovery of a better theory.
Observational Regression-Based Strategies
Many observational studies seek to make causal claims, but do not explicitly employ the potential outcomes framework, instead describing inquiries in terms of model parameters. Sometimes studies describe their goal as the estimation of a parameter β from a model of the form y i = α + βx i + ε i. What is the estimand here?

[049.md:29450-31038] https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf | https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf
Human-Level Intelligence or Animal-Like Abilities? Technical
Report. Department of Computer Science, University of California, Los Angeles,
CA. arXiv:1707.04327.
J.Y. Halpern and J. Pearl. 2005. Causes and Explanations: A Structural-Model Approach—
Part I: Causes. British Journal of Philosophy of Science 56 (2005), 843–887.
A. Jaber, J.J. Zhang, and E. Bareinboim. 2018. Causal Identification under Markov Equiv-
alence. In Proceedings of the Thirty Fourtth Conference on Uncertainty in Artificial
Intelligence, Amir Globerson and Ricardo Silva (Eds.). AUAI Press, Corvallis, OR,
978–987.
B.M. Lake, R. Salakhutdinov, and J.B. Tenenbaum. 2015. Human-level concept learning
through probabilistic program induction. Science 350 (2015), 1332–1338. Issue 6266.
G. Marcus. 2018. Deep Learning: A Critical Appraisal. Technical Report.
Departments of Psychology and Neural Science, New York University, NY.
⟨https://arxiv.org/pdf/1801.00631.pdf⟩.
K. Mohan and J. Pearl. 2018. Graphical Models for Processing Missing Data. Technical
Report R-473, ⟨http://ftp.cs.ucla.edu/pub/stat_ser/r473.pdf⟩. Department of Com-
puter Science, University of California, Los Angeles, CA. Forthcoming, Journal of
American Statistical Association (JASA).
K. Mohan, J. Pearl, and J. Tian. 2013. Graphical Models for Inference with Missing Data.
In Advances in Neural Information Processing Systems 26, C.J.C. Burges, L. Bottou,
M. Welling, Z. Ghahramani, and K.Q. Weinberger (Eds.). Curran Associates, Inc,
1277–1285. ⟨http://papers.nips.cc/paper/4899-graphical-models-for-inference-with-
missing-data.pdf⟩.
S.L.

[049.md:23699-25116] https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf | https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf
The
do-calculus discussed above now offers a complete methodology
for overcoming bias due to environmental changes. It can be used
both for re-adjusting learned policies to circumvent environmental
changes and for controlling disparities between non-representative
samples and a target population [Bareinboim and Pearl 2016].
Tool 6: Recovering from Missing Data
Problems of missing data plague every branch of experimental sci-
ence. Respondents do not answer every item on a questionnaire,
sensors malfunction as weather conditions worsen, and patients
often drop from a clinical study for unknown reasons. The rich
literature on this problem is wedded to a model-free paradigm of
associational analysis and, accordingly, it is severely limited to situ-
ations where missingness occurs at random, that is, independent of
values taken by other variables in the model. Using causal models
of the missingness process we can now formalize the conditions
, Vol. 1, No. 1, Article . Publication date: November 2018.
The Seven Tools of Causal Inference
with Reflections on Machine Learning • :5
under which causal and probabilistic relationships can be recovered
from incomplete data and, whenever the conditions are satisfied,
produce a consistent estimate of the desired relationship [Mohan
and Pearl 2018; Mohan et al. 2013].
Tool 7: Causal Discovery
The d-separation criterion described above enables us to detect and

[026.md:9562-10960] The causal implications of mechanistic thinking: Identification using directed acyclic graphs (DAGs) | https://link.springer.com/chapter/10.1007/978-94-007-6094-3_14
Varieties of social explanation: An introduction to the philosophy of social science. Boulder: Westview.
- Machamer, P., Darden, L., & Craver, C. F. (2000). Thinking about mechanisms. Philosophy of Science, 67(1), 1–25.
- Mahoney, J. (2012). The logic of process tracing tests in the social sciences. Sociological Methods & Research, 41(4), 570–597.
- Morgan, S. L., & Winship, C. (2007). Counterfactuals and causal inference: Methods and principles for social research. New York: Cambridge University Press.
- Morgan, S. L., & Winship, C. (2010). Bringing context and variability back in to causal analysis. In H. Kincaid (Ed.), Oxford handbook of the philosophy of the social sciences (pp. 319–354). Oxford: Oxford University Press.
- Pearl, J. (2000). Causality: Models, reasoning and inference. New York: Cambridge University Press.
- Pearl, J. (2009). Causality: Models, reasoning, and inference (2nd ed.). New York: Cambridge University Press.
- Pearl, J. (2010). On measurement bias in causal inference. In P. Grunwald, & P. Spirtes (Eds.), Proceedings of UAI (pp. 425–432). Corvallis: AUAI.
- Pearl, J. (2012). The causal mediation formula—A guide to the assessment of pathways and mechanisms. Prevention Science, 13(4), 426–436.
- Reskin, B. (2003). Including mechanisms in our models of ascriptive inequality. American Sociological Review, 68, 1–21.
- Robins, J., & Greenland, S. (1992).

[097.md:13876-15278] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
, Collier, Brady, and Seawright (2010), p.~181), and have sometimes mapped out broad strategies of multimethod research design (Evan S. Lieberman (2005), Seawright and Gerring (2008), Seawright (2016)), they have rarely provided specific guidance on how the integration of inferential leverage should unfold. In particular, the literature has not supplied specific, formal procedures for aggregating findings—whether mutually reinforcing or contradictory—across different modes of analysis.6
As we aim to demonstrate in this book, however, grounding inference in causal models provides a very natural way of combining information of the \(X,Y\) variety with information about the causal processes connecting \(X\) and \(Y\). The approach that we develop here can be readily addressed both to the case-oriented questions that tend to be of interest to qualitative scholars and to the population-oriented questions that tend to motivate quantitative inquiry.
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model, and in turn, a query.

[050.md:108-1564] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
Experimental reasoning in process tracing: a
method for calculating p-values for qualitative
causal inference
Matias López∗and Jake Bowers†
2025-05-05
We introduce a method for calculating p-values to test causal hypotheses in
qualitative research a la process tracing. As in an experiment, our p-value tells us
how often one would make the same or more compelling observations favoring one
theory while entertaining a rival theory. We adapt Fisher’s (1935) randomization-
based urn model to the reality of qualitative researchers, who cannot randomize
history, but can make observations about historical processes. Our test includes a
method of sensitivity analysis which allows researchers to account for the possibility
of observation bias, as well as a framework for representing the varying strenght of
individual pieces of evidence, altoguether informing the robustness of qualitative
causal inefernce. We provide simulations and replications of previously published
work to illustrate how to execute our test using any type of qualitative data about
events that took place within one case. This approach adds to the pluralistic turn
in the use of probability theory in theory-testing process tracing by offering a
simple model with provable conservatism, while relying on few assumptions the
consequences of which can be directly assessed.
1 Introduction
The recent probabilistic turn in process tracing has made it easier to evaluate the probative

[097.md:27179-28492] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
Yet we also show how causal models can address issues central to process tracing, such as how to select cases for examination, how to think about the probative value of causal process observations, and how to structure our search for evidence, given finite resources.
Third, we provide a set of usable tools for implementing the approach. We provide software, the CausalQueries package, that researchers can use to make research design choices and draw inferences from the data.
There are also important limits to this book’s contributions and aims. First, while we make use of Bayesian inference throughout, we do not engage here with fundamental debates over or critiques of Bayesianism itself. (For excellent treatments of some of the deeper issues and debates, see, for instance, Earman (1992) and Fairfield and Charman (2017).)
Second, this book does not address matters of data collection (e.g., conducting interviews, searching for archival documents) or the construction of measures. For the most part, we assume that reliable data can be gathered (even if it is costly to do so), and we bracket the challenges that surround the measurement process itself.10 That said, a core concern of the book is using causal models to identify the kinds of evidence that qualitative researchers will want to collect.
