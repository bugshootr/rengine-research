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

[032.md:57918-59332] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
While in many observational settings researchers do not know the assignment process, in others, researchers may know how assignment works without necessarily controlling it. In regression discontinuity designs, causal identification is often premised on the claim that potential outcomes are continuous at a critical threshold (see De la Cuesta and Imai Reference De la Cuesta and Imai2016; Sekhon and Titiunik Reference Sekhon and Titiunik2016). The declaration of such designs involves a model that defines the unknown potential outcomes functions mapping average outcomes to the running and treatment variables. Our inquiry is the difference in the conditional expectations of the two potential outcomes functions at the discontinuity. The data strategy involves passive observation and collection of the data. The answer strategy is a polynomial regression in which the assignment variable is linearly interacted with a fourth order polynomial transformation of the running variable. In Supplementary Materials Section 3.8, we declare and diagnose such a design.
The declaration highlights a difference between this design and many others: the estimand here is not an average of potential outcomes of a set of sample units, but rather an unobservable quantity defined at the limit of the discontinuity. This feature makes the definition of diagnosands such as bias or external validity conceptually difficult.

[107.md:370738-372082] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
set_restrictions(c( "(R[M=1] > R[M=0])", "(Y[R=1] < Y[R=0]) | (Y[D=1] < Y[D=0])"))
Note that this model includes an unobserved confound. Monotonicity restrictions are again imposed (though we relax these when we return to the model in Chapter 10).
9
Integrated Inferences
We extend the analysis from Chapter 7 to multi-case settings and demonstrate how we can use the approach for mixed-method analysis. When analyzing multiple cases, we update our theory from the evidence and can then use our updated theory to draw both population- and case-level inferences. While single-case process tracing is entirely theoryinformed, mixed-data inference is thus also data-informed. The approach can integrate information across any arbitrary mix of data structures, such as “thin” data on causes and outcomes in many cases and “thicker” process evidence on a subset of those cases. We now extend the approach introduced in Chapter 7 to show how we can undertake causal-model-based causal inference using data on multiple cases. In the single-case process-tracing setup, we start with a set of beliefs about causal effects at each node (i.e., about the distribution of nodal types in the population) and apply those beliefs, in combination with case-specific evidence, to the case at hand. The model itself remains static in single-case process tracing.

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

[107.md:373350-374699] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
Thus, the conceptual work for mixedmethods inference from causal models has, in a sense, been done already. We then show how we can deploy the same machinery, under assumptions regarding independence across cases, to learn about general causal processes. We explore the main payoffs of the approach: the ways in which it allows us to mix methods, integrate population- and case-level inference, and learn about causality in the absence of causal identification. And then, in the chapter’s final section, we illustrate several ways in which the baseline approach can be extended – to the analysis of nonbinary data and to modeling measurement error and spillovers.
9.1 From One Unit to Many Conceptualized correctly, there is no deep difference between the logic of inference used in single-case and in multi-case studies. To be clear, our claim here is not that any single “case” can be disaggregated into many “cases,” thereby allowing for large-n analysis of single units (King et al., 1994). Our point is, rather, the opposite: Fundamentally, model-based inference always involves comparing a pattern of data with the logic of the model. Studies with multiple cases can, in fact, be conceptualized as single-case studies: We always draw our inferences from a single collection of clues, whether those clues have come from one or from many units.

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

[097.md:13876-15278] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
, Collier, Brady, and Seawright (2010), p.~181), and have sometimes mapped out broad strategies of multimethod research design (Evan S. Lieberman (2005), Seawright and Gerring (2008), Seawright (2016)), they have rarely provided specific guidance on how the integration of inferential leverage should unfold. In particular, the literature has not supplied specific, formal procedures for aggregating findings—whether mutually reinforcing or contradictory—across different modes of analysis.6
As we aim to demonstrate in this book, however, grounding inference in causal models provides a very natural way of combining information of the \(X,Y\) variety with information about the causal processes connecting \(X\) and \(Y\). The approach that we develop here can be readily addressed both to the case-oriented questions that tend to be of interest to qualitative scholars and to the population-oriented questions that tend to motivate quantitative inquiry.
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model, and in turn, a query.

[126.md:151447-152725] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
2006], ideally with minimal human supervision, machine learning faces formidable inferential
challenges that can be understood through the lenses of the PCH. In fact, a central question
for machine learning concerns what kinds of inferences one can possibly hope to make from
54 Given that this is a very dense and technical section, a detailed summary of the results is provided in Sec. 1.4.4.
52 Chapter 1 On Pearl’s Hierarchy and the Foundations of Causal Inference
what kinds of data (which may include, e.g., data produced via interactions in the world). The
PCH addresses this question in a direct and transparent way.
As a suggestive ﬁnal example to illustrate the subtleties as well as the signiﬁcance of the
PCH in practically important tasks, consider a problem that has been increasingly prominent
in discussions around the role of AI in contemporary society, namely whether we ought to
prefer an AI system or a human medical doctor in a decision-making setting.55
Example 14 (MD versus AI physicians). Imagine a case of a patient who needs to decide
between two styles of treatment: an AI physician, who is a black-box and cannot explain
itself, or a human physician, who is a medical doctor (MD) and can, for instance, offer clear
explanations for their decisions.

[097.md:27179-28492] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
Yet we also show how causal models can address issues central to process tracing, such as how to select cases for examination, how to think about the probative value of causal process observations, and how to structure our search for evidence, given finite resources.
Third, we provide a set of usable tools for implementing the approach. We provide software, the CausalQueries package, that researchers can use to make research design choices and draw inferences from the data.
There are also important limits to this book’s contributions and aims. First, while we make use of Bayesian inference throughout, we do not engage here with fundamental debates over or critiques of Bayesianism itself. (For excellent treatments of some of the deeper issues and debates, see, for instance, Earman (1992) and Fairfield and Charman (2017).)
Second, this book does not address matters of data collection (e.g., conducting interviews, searching for archival documents) or the construction of measures. For the most part, we assume that reliable data can be gathered (even if it is costly to do so), and we bracket the challenges that surround the measurement process itself.10 That said, a core concern of the book is using causal models to identify the kinds of evidence that qualitative researchers will want to collect.

[029.md:12304-13668] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
in their theoretical priors and thus in part addresses concerns that a focus on identiﬁcation
can crowd out attention to theory (Huber 2013). The case-level inferences that emerge are
model-dependent, conditional on beliefs about general causal relations. Yet by logically tying
data to theory, the framework also allows for learning about models as case-level data are
observed.
In section 2 we begin with a discussion of causal relations. We give a brief overview of the
counterfactual model, outlining the potential outcomes approach that is familiar already in
political science, though we also highlight some implications of this model which are perhaps
less familiar and sit uncomfortably with common conceptions of the logic of process tracing.
We describe counterfactual relations as sets of structural equations and demonstrate how
elements of these relations are visually represented by causal graphs. We then describe
a broad collection of causal estimands including, but also extending beyond, traditional
counterfactual causes, and show how these can be represented as statements about values of
nodes on a causal graph—including, in many cases, unobservable nodes.
4
Section 3 describes an approach for justifying a causal model as an implication of an underlying
causal model. We advocate conceptualizing theory in terms of underlying causal models

[006.md:2091-3648] Process Tracing—Towards a New Research Agenda | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/APSAAnnualConvention-CheckelPaper.0921.pdf
This agenda is meant to complement and not replace current efforts. It will give process 
tracing a richer, more ethically grounded, meta-theoretically plural set of tools for executing 
its data analysis.
 
Page | 1  
 
I. Introduction 
 Process tracing, as qualitative research method, has come of age.  This is most clearly 
seen in current research and pedagogy, where we focus less on the nuts and bolts (‘how to 
execute the method rigorously’) and much more on debating and teaching how to make that 
execution better.  Indeed, we have gone from a situation where many liked process tracing - 
‘process tracing is good!’ (Waldner 2011, 7) - to one where we are debating its foundational 
inferential logic and how to improve the validity of its causal claims.  One sees this in the 
growing literature on Bayesian process tracing (Fairfield and Charman 2022), set theory and 
process tracing (Barrenechea and Mahoney 2019) and, most recently, ‘veil of ignorance’ 
process tracing (Symposium 2020). 
 This literature is state of the art.  Yet, like the current disciplinary debate over data 
access and research transparency, it is premised on a core assumption of ‘I don’t trust me to 
do it right’ – process tracing, in this case. Applying Bayesian logic is simply a way to 
formalize what most of us have done informally and intuitively as we analyze the data in a 
process-tracing study: updating our beliefs in light of new evidence.  Veil of ignorance 
process tracing trusts the researcher even less, arguing for a complete separation of data

[131.md:36989-38456] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
• The feasibility of recovering relations from missing data can be determined in polyno-
mial time, provided the missingness process is encoded in a causal diagram that falls
in areas M,S, or N of Fig. 5.
7. Conclusion
The uniﬁcation of the structural, counterfactual and graphical approaches has produced
mathematical tools that have helped resolve a variety of causal inference problems (e.g.,
Summary Results 1 and 2). These tools are currently being applied to new territories of
statistical inference and have led to Summary Results 3 and 4.
13
JSM 2013 - Section on Statistical Education
2527
References
Bareinboim, E. and Pearl, J. (2012a). Causal inference by surrogate experiments: z-
identiﬁability. In de Freitas, N. and Murphy, K., editors, Proceedings of the Twenty-
Eighth Conference on Uncertainty in Artiﬁcial Intelligence, UAI ‘12, pages 113–120,
Corvalis, Oregon. AUAI Press.
Bareinboim, E. and Pearl, J. (2012b). Transportability of causal effects: Completeness
results. In Proceedings of the 26th AAAI Conference, pages 698–704, Toronto, Ontario,
Canada.
Bareinboim, E. and Pearl, J. (2013). Meta-transportability of causal effects: A formal
approach. In Proceedings of the 16th International Conference on Artiﬁcial Intelligence
and Statistics (AISTATS), pages 135–1434, Scottsdale, AZ.
Galles, D. and Pearl, J. (1998). An axiomatic characterization of causal counterfactuals.
Foundation of Science, 3(1):151–182.
Gill, R. and Robins, J. (1997).

[040.md:132795-134236] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
individual	case
Statistical	
analysis
GeneralizationVeil	of	 ignorance	
process	
tracing
QCA LNQA	(large-N	
qualitative	analysis)
Conclusion
This paper has proposed a methodology for within-case causal inference,
the VoiPT methodology. Our proposal draws on experience using the QuIP
to evaluate the impact of over forty development projects through analysis
of open-ended interviews; the idea has been ﬁeld tested. Here, we extend
the basic method to a variety of other primary and secondary sources.
The veil of ignorance approach provides some practical steps for making
process tracing more rigorous and transparent. A core idea is to use a veil
of ignorance to address potential bias in selection and coding of data for
building and testing causal theories. We have explained how this entails
introducing a more explicit division of roles within the research process
between a lead researcher and research assistants delegated blindfolded
responsibility for aspects of data selection and coding.
Looking at the eleven criteria for good process tracing discussed above
the veil of ignorance approach appears to have signiﬁcant promise. It deals
quite eﬀectively with a majority of the criteria in that list, and those it does
not address reside in what we call the integration phase where “clues”
or Lego building blocks are assessed, weighted and combined. But the
veil of ignorance methodology assures that these bits of evidence have

[127.md:22418-23712] Chapter 5 Causal Graphical Model | https://alexdeng.github.io/causal/cgm.html
6 is all we know about the relationship of \(X\) and \(Y\) and we know there exists some confounder \(U\) that is not observable, there is fundamentally no way for us to be able to differentiate the true causal effect from the confounding effect. This pattern, also called the bow pattern (Pearl 1995), is the basis of Fisher’s defense of smoking not necessarily causing lung cancer even though a 1950 study showed a positive association between smoking tobacco and lung cancer. He hypothesized a confounder (of a genetic trait) that is linked to lung cancer but also make one more likely to enjoy smoking. The causal link between tobacco usage and lung cancer was finally recognized by the medical community only after people discovered the tobacco residue, also known as tar, when in lung, coats the cilia causing them to stop working and eventually die and allows toxic particles in tobacco smoke to enter the alveoli directly. These toxic particles including carcinogens such as benzene, acrylamide and acrylonitrile that can be commonly found in tar. In other words, people have discovered the mechanism of how tobacco smoking can cause lung cancer, which is through the forming of toxic tar in the lung. It is even believed that 90 percent of lung cases could be attributed to smoking.14

[127.md:14626-15939] Chapter 5 Causal Graphical Model | https://alexdeng.github.io/causal/cgm.html
To use the truncated factorization, we need to observe all random variables in the DAG or at least the sub graph that contains all ancestors and descendants of \(X\) and \(Y\)13. But in reality we are always limited by the amount of measurements we can gather and there are almost always nodes in the DAG that are not observed. Many vertices and edges are added to the graph to account for unknown dependency links and to register the existence of certain unknown confounder. It is often true that for the purpose of studying causal relationship for two nodes \(X\) and \(Y\), many details in the graph are irrelevant and can be simplified or ignored. For this reason, a simple identification strategy requiring only a small set of observations is desired.
In the potential outcome framework, we have seen that the key is to condition on a set of covariates \(X\) that meets the conditional unconfoundedness condition (Definition 4.3). In CGM, with a DAG and the understanding of the post-intervention distribution, a similar idea is to find a set \(S\) such that \(P(Y|do(X=x),S=s) = P(Y|X=x, S=s)\). This is called the back-door criterion. A different strategy called the front-door criterion identifies a set \(S\) such that \(P(Y|do(X=x),S=s) = P(Y|do(S=s))\) where \(P(Y|do(S=s))\) can be easily identified.

[004.md:2882-3966] Process & Method in the Social Sciences: From (Meta-) Theory to Practice | http://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/IQMR-AuthorsWorkshop-CheckelPaper.0625.pdf
This plural meta-theoretical space then allows for a critical exploration of the practice of 
process in chapter 3, of the multiple methods available to capture it. These include multi-sited 
methods from anthropology; following methods from anthropology and geography; practice 
tracing from sociology; and the standard-Bayesian process tracing that dominates 
contemporary political science. When it comes to theorizing and measuring process, it turns 
out that process tracing is far from the only (method) game in town. 
In the conclusion – chapter 4 - I argue that the current gold standard in political science for 
advancing the knowledge frontier – experimental design plus causal identification – is in 
need of a rethink. If we take our collective, disciplinary foot off the meta-theoretical 
accelerator, then new designs and methods, coupled with a richer and deeper understanding 
of process and cause, appear. This will give political scientists a ‘gold-plus standard’ for 
measuring and accessing an increasingly turbulent, coming-into-being social world. 
 
Page | 1

[097.md:18024-19337] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
7 In short, how exactly can we ground causal inferences from within-case evidence in background knowledge about how the world works?
Much quantitative work in political science features a similarly weak integration between theory and research design. The modal inferential approach in quantitative work, both observational and experimental, involves looking for correlations between causes and outcomes, with less regard for intervening or surrounding causal relationships.8 If a theory suggests a set of relations, it is common to examine these separately—does \(A\) cause \(B\)?; does \(B\) cause \(C\)?; are relations stronger or weaker here or there?—without standard procedures for bringing the disparate pieces of evidence together to form theoretical conclusions. More attention has been paid to empirical implications of theoretical models than to theoretical implications of empirical models.
In this book, we seek to show how scholars can simultaneously make fuller and more explicit use of theoretical knowledge in designing their research projects and analyzing data, and make use of data to update theoretical models. Like Clarke and Primo, we treat models not as veridical accounts of the world but as maps–maps, based on prior theoretical knowledge, about causal relations in a domain of interest.

[128.md:20194-21765] Causality: Models, Reasoning, and Inference | https://archive.illc.uva.nl/cil/uploaded_files/inlineitem/Pearl_2009_Causality.pdf
marily to readers in the ﬁelds of statistics, artiﬁcial intelligence, philosophy, cognitive
science, and the health and social sciences. Following a description of the conceptual
and mathematical advances in causal inference, the book emphasizes practical methods
for elucidating potentially causal relationships from data, deriving causal relationships
from combinations of knowledge and data, predicting the effects of actions and policies,
evaluating explanations for observed events and scenarios, and – more generally – iden-
tifying and explicating the assumptions needed for substantiating causal claims.
Ten years ago, when I began writing Probabilistic Reasoning in Intelligent Systems
(1988), I was working within the empiricist tradition. In this tradition, probabilistic re-
lationships constitute the foundations of human knowledge, whereas causality simply
provides useful ways of abbreviating and organizing intricate patterns of probabilistic re-
lationships. Today, my view is quite different. I now take causal relationships to be the
xv
fundamental building blocks both of physical reality and of human understanding of that
reality, and I regard probabilistic relationships as but the surface phenomena of the causal
machinery that underlies and propels our understanding of the world.
Accordingly, I see no greater impediment to scientiﬁc progress than the prevailing
practice of focusing all of our mathematical resources on probabilistic and statistical infer-
ences while leaving causal considerations to the mercy of intuition and good judgment.

[040.md:102375-103798] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
projects (2019); in this essay, we extend it to a variety of  
other settings. 
Our approach starts with the proposition that diverse 
forms of  qualitative evidence—open-ended interviews, 
primary sources such as archival material, as well as sec-
ondary sources—all contain a variety of  causal claims. 
The method seeks to tap these claims for the purpose 
of  causal inference in a systematic and transparent way, 
reducing possible sources of  bias both in identifying 
sources and extracting information from them. 
Figure /one.taboldstyle: The VoiPT Workflow
Work	flow	of	principal	researcher Work	flow	of	research	
assistant(s)1. Select	and	clarify	an	event	or	outcome
2. Select
potentially
relevant	theories	
and	mechanisms
i. Identify	possible	data
sources	and	criteria	for
selecting	from	them
ii. Select	data	sources	using	set
criteria
iii. Data	collection	and
recording
iv. Causal	coding	(‘Lego	blocks’)
3. Integration:	aggregate,	build	and	evaluate
possible	causal	mechanisms	to	explain	the
selected	event	or	outcome
4. Report	preferred	explanation
5. Back	checks
(optional)
Generalization	
(optional)	– see	Fig.3
/two.taboldstyle
Core to the veil of  ignorance methodology is the 
separation of  the interpretive role of  the principal re-
searcher(s) from the task of  extracting what might be 
called “causal claim Lego blocks.” This is a radical de-
parture from current practice in process tracing where

[029.md:6560-7951] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
3 But what other elements of a theory—such as conditioning variables, pre-treatment
variables, or post-outcome variables—imply potential observations with probative value on
causal relations? Given a set of possible things to be observed in a case, how can theory help
us distinguish more from less informative observations? Of the many possible observations
suggested by a theory, how can we determine which would add probative value to the evidence
already at hand? How do the evidentiary requisites for drawing a causal inference, given a
theory, depend on the particular causal question of interest—on whether, for instance, we
are interested in identifying the cause of an outcome, estimating an average causal eﬀect, or
identifying the pathway through which an eﬀect is generated? In short, how exactly can we
ground causal inferences from within-case evidence in background knowledge about how the
world works?
This question ﬁnds an answer in methods developed in the study of Bayesian networks—a
ﬁeld pioneered by scholars in computer science, statistics, and philosophy—that has had
limited traction to date in quantitative political science but that addresses very directly the
kinds of problems that qualitative scholars routinely grapple with.4 We begin by showing
how a theory can be formalized as a causal model represented by a causal graph and a
set of structural equations.

[142.md:12380-14499] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
OUTPUT: 
1.  Transportable or not? 
2.  Measurements to be taken in the 
experimental study 
3.  Measurements to be taken in the 
target population 
4.  A transport formula 
5.  Completeness (Bareinboim, 2012) 
S        Factors creating differences 
P*(y|do(x))=
P(y|do(x),z)P*(z|w)
w
∑
z
∑ P(w|do(w),t)P*(t)
t
∑
S'
13 
META-SYNTHESIS  AT  WORK 
X Y 
(f) Z 
W 
X Y 
(b) Z 
W X Y 
(c) Z 
S 
W X Y 
(a) Z 
W 
X Y 
(g) Z 
W 
X Y 
(e) Z 
W 
S S 
Target population                 R = P*(y | do(x)) 
X Y 
(h) Z 
W X Y 
(i) Z 
S 
W 
S 
X Y 
(d) Z 
W 
∏*
MATHEMATICAL  RESULT  #3: 
(Transportability and meta-transportability are solved) 
•  Nonparametric transportability of experimental results 
from multiple environments can be decided in 
polynomial time, provided commonalities and 
differences are encoded in selection diagrams. 
•  When transportability is feasible, the transport formula 
can be derived in polynomial time, which specifies the 
information needed to be extracted from each 
environment to synthesize a consistent estimate for the 
target environment. 
•  The algorithm is complete. 
1.  The causal revolution – from associations to 
intervention to counterfactuals  
2.  The two fundamental laws of causal inference 
3.  From counterfactuals to problem solving 
a)  policy evaluation  (ATE, ETT, …) 
b)  Mediation 
c)  transportability – external validity 
d)  missing data 
e)  [attribution, selection bias, heterogeneity] 
OUTLINE 
14 
MISSING  DATA:  FROM  A  CAUSAL  
INFERENCE  PERSPECTIVE   
(Mohan, Pearl & Tian 2013) 
• Pervasive in every experimental science.    
• Huge literature, powerful software industry, 
deeply entrenched culture.  
• Current practices are based on statistical 
characterization (Rubin, 1976) of a problem 
that is inherently causal.  
• Needed:  (1) theoretical guidance,                 
(2) performance guarantees, and (3) tests of 
assumptions. 
Graphical Models for Inference With Missing Data 
Karthika Mohan, Judea Pearl and Jin Tian 
Distribution  with missing values 
Graph depicting the missingness process 
Observed proxy of Z 
 Z* 
Treatment 
Discomfort

[074.md:18918-20303] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
tions are “clues” that can shift beliefs about a theory’s validity since their presence denotes
that a speciﬁed process—and only that process—is responsible for the observed outcome.4
Third, treating potential outcomes explicitly also focuses ones attention on the key question
of treatment assignment. The non-random nature of most “treatments” that interest civil war
scholars means dealing with a host of methodological issues that can frustrate causal inference.
Process tracing can help here, too. Qualitative data can be used to trace how the treatment
was assigned to treated and control units, for example, a procedure Thad Dunning in chapter
8 refers to as a treatment-assignment causal process observation or CPO (see also Dunning
2012, 209). Understanding how the treatment was assigned, and whether it was truly assigned
as-if random across units, is especially important for micro-level studies that rely on natural
or quasi-experiments to ﬁnd starting points in the dynamics of civil war violence. Tracing the
logic of assignment is especially important when evidence for these conditioning variables is
private information among combatants, making it diﬃcult to match on across cases.
More broadly, process tracing can be used to explore whether the proposed casual path-
way between an independent variable (or treatment) and the suggested mechanism is even
plausible.

[128.md:158230-159645] Causality: Models, Reasoning, and Inference | https://archive.illc.uva.nl/cil/uploaded_files/inlineitem/Pearl_2009_Causality.pdf
that underly the observations?
In Section 2.2 we deﬁne the notions of causal models and causal structures and then de-
scribe the task of causal discovery as an inductive game that scientists play against Nature.
In Section 2.3 we formalize the inductive game by introducing “minimal model” seman-
tics – the semantical version of Occam’s razor – and exemplify how, contrary to common
folklore, causal relationships can be distinguished from spurious covariations following
this standard norm of inductive reasoning. Section 2.4 identiﬁes a condition, called sta-
bility (or faithfulness), under which effective algorithms exist that uncover structures of
casual inﬂuences as deﬁned here. One such algorithm (called IC), introduced in Sec-
tion 2.5, uncovers the set of all causal models compatible with the data, assuming all
variables are observed. Another algorithm (IC*), described in Section 2.6, is shown to
uncover many (though not all) valid causal relationships when some variables are not
observable. In Section 2.7 we extract from the IC* algorithm the essential conditions un-
der which causal inﬂuences are inferred, and we offer these as independent deﬁnitions
of genuine inﬂuences and spurious associations, with and without temporal information.
Section 2.8 offers an explanation for the puzzling yet universal agreement between the
temporal and statistical aspects of causation. Finally, Section 2.

[057.md:30252-31716] Comparative Political Studies | https://comunicacaoeleitoral.ufpr.br/wp-content/uploads/2019/08/Mahoney-Qualitative-Methodology.pdf
of general causal principles to explain outcomes (see Goldstone, 1997;
McKeown, 1999). Not all pieces of evidence count equally. Some forms of evi-
dence are like “smoking guns” that strongly suggest a theory is correct; other
kinds of evidence are “air-tight alibis” that strongly suggest a theory is not cor-
rect. For qualitative researchers, a theory is often only one key observation
away from being falsified. And yet, qualitative researchers often have certain
kinds of evidence that suggest that the likelihood of theory falsification ever
occurring is small.
In comparative politics, scholars use within-case analysis to locate the
intervening mechanisms linking a hypothesized explanatory variable to an
outcome. The identification of such mechanisms helps researchers avoid mis-
taking a spurious correlation for a causal relationship, even when only one or
a small number of cases are analyzed. When clear mechanisms linking a pre-
sumed explanatory variable and outcome variable are identified, one’s confi-
dence that the relationship really is causal is increased; if such mechanisms
cannot be identified, one’s confidence about causality is challenged.
For example, Luebbert (1991, pp. 308-309) uses process tracing to elim-
inate the “Moore-Gerschenkron thesis,” which holds that fascist regimes
result from the presence of labor-repressive landed elites who are able to
draw substantial lower-class rural support for fascism. Although there is a

[050.md:97026-98017] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
field-based research.” Ethnography 10 (1): 5–38.
Thelen, K., and J. Mahoney. 2015. “Comparative-historical analysis in contemporary political
science” [inlangit]. Advances in comparative-historical analysis 3:36.
Titiunik, Rocio. 2015. “Can big data solve the fundamental problem of causal inference?” PS:
Political Science & Politics 1 (48): 75–79.
Van Evera, Stephen. 1997. Guide to methods for students of political science. Cornell University
Press.
Waldner, David. August 2025. “Qualitative Causal Inference & Explanation”. Unpublished
Book Manuscript.
Zaks, Sherry. 2017. “Relationships Among Rivals (RAR): A Framework for Analyzing Con-
tending Hypotheses in Process Tracing”. Political Analysis 25 (03): 344–362.
40
Zaks, Sherry. 2021. “Updating Bayesian (s): A critical evaluation of Bayesian process tracing”.
Political Analysis 29 (1): 58–74.
– . 2022. “Return to the scene of the crime: Revisiting process tracing, Bayesianism, and
murder”. Political Analysis 30 (2): 306–310.
41

[129.md:100-1504] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
A Generalized Back-Door Criterion for Linear Regression
Abstract
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. However, a general condition has not yet been fully established for settings in which mediators or nonlinear terms are included among the explanatory variables. To address this issue, this paper unifies Pearl’s single-door and back-door criteria and proposes a generalized criterion that enables the identification of causal effects not mediated by other explanatoly variables. In other words, for almost all parameter points in the parameter space of linear causal models, this criterion is a necessary and sufficient condition under which partial regression coefficients have a linear causal interpretation. In addition, this paper provides a quantitative characterization of post-treatment bias while controlling for confounding bias. These results are applicable to linear models with nonlinear terms, and the decomposition of linear and nonlinear causal effects is also discussed.
1 Introduction
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. Among existing approaches, the back-door criterion (Pearl, 1998) and the conditional ignorability assumption (Rubin, 1974) are often regarded as among the most refined conditions.

[136.md:5727-7091] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
(Haavelmo, 1943; Koopmans, 1953) to Blalock (1964) and Duncan (1975), have all considered
SEM a mathematical tool for drawing causal conclusions from a combination of observational
data and theoretical assumptions. They were explicit about the importance of the latter,
but also adamant about the unambiguous causal reading of the model parameters, once the
assumptions are substantiated.1 In time, however, the causal reading of structural equation
models and the theoretical basis on which it rests were suspected of “ad hockery,” even to
seasoned workers in the ﬁeld. This occurred partially due to the revolution in computer
power, which made workers “lose control of their ability to see the relationship between
theory and evidence” (Sørensen, 1998, p. 241), and partly due to a steady erosion of the basic
understanding of SEMs, which Pearl (2009, p. 138) attributes to notational shortsightedness
(i.e., the failure of the equality sign to distinguish structural from regressional equations).
In his critical paper on SEM, Freedman (1987, p. 114) challenged the causal interpreta-
tion of SEM as “self-contradictory,” and none of the 11 discussants of his paper were able to
detect his error and to articulate the correct, noncontradictory interpretation of the example
presented by Freedman. Instead, SEM researchers appeared willing to accept contradic-

[080.md:44095-45431] bayesian-process-tracing.pdf - Justin Esarey | https://www.justinesarey.com/bayesian-process-tracing.pdf
Of course, it is possible that she reconsidered but did not change her foreign policy
priorities, and that her later decisions (e.g., about air strikes on Libya) were still driven
by considerations of international law. We translate these interpretations into probability
distributions:
pM w ∼ ϕT(0.9, 0.1) qM w ∼ U(0, 1)
pR w ∼ ϕT(0.9, 0.1) qR w ∼ U(0, 1)
Adding this information to our prior analysis results in the posterior distributions
depicted by Figure 7. The figure shows that our confidence in both theories’ truth rises
considerably with the addition of this evidence; our posterior belief in HM is in the left
panel and our posterior belief in HR is in the right panel.
Figure 7: Posterior inference for partially complementary theories with three pieces of
evidence, ρ = 0.6)
Conclusion
The precision and rationality of Bayesian Process Tracing, and the intrinsic transparency
and reproducibility that it provides for qualitative empirical research, are methodologi-
27
cally appealing. BPT “ensures clear identification and careful assessment of salient evi-
dence” and “facilitates more effective communication of degrees of belief” (Fairfield and
Charman, 2017, p. 376). It pushes “researchers to make specific and public the assump-
tions they must make implicitly for process tracing to work” (Bennett, 2015, p. 297).

[131.md:12887-14202] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
P (y|do(x),z,w) = P (y|do(x),w) if (Y⊥⊥Z|X,W )GX (5)
Rule 2 (Action/observation exchange):
P (y|do(x),do(z),w) = P (y|do(x),z,w) if (Y⊥⊥Z|X,W )GXZ (6)
Rule 3 (Insertion/deletion of actions):
P (y|do(x),do(z),w) = P (y|do(x),w) if (Y⊥⊥Z|X,W )GXZ(W ) , (7)
where Z(W ) is the set of Z-nodes that are not ancestors of any W -node in GX.
To establish identiﬁability of a causal query Q, one needs to repeatedly apply the
rules of do-calculus to Q, until an expression is obtained which no longer contains a do-
operator3; this renders it estimable from nonexperimental data. The do-calculus was proven
to be complete for queries in the form Q = P (y|do(x),z) (Huang and Valtorta, 2006; Sh-
pitser and Pearl, 2006), which means that if Q cannot be reduced to probabilities of observ-
ables by repeated application of these three rules, such a reduction does not exist, i.e., the
query is not estimable from observational studies without strengthening the assumptions.
Covariate Selection: The back-door criterion
Consider an observational study where we wish to ﬁnd the effect of treatment (X) on
outcome (Y ), and assume that the factors deemed relevant to the problem are structured as
in Fig. 1(a); some are affecting the outcome, some are affecting the treatment, and some are
affecting both treatment and response.

[065.md:22678-24519] 9074 Process Tracing and International Political Economy ... | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Oxford-IPE-HB-CheckelChapter.1220.pdf
The cutting edge is thus defined by what the literature has prioritized – formalization 
– and what it has neglected.  Formalization is one of the last steps in the use of process 
tracing, helping us with data analysis.  By focusing so intently on it, scholars have neglected 
what comes before: how one does the data collection (within process-tracing methods) and, 
more fundamentally, meta-theory (the missing interpretive variant). 
A. Transparency and Formalization 
The debate over transparency among process tracers is linked to the broader debate in 
the discipline over data access and research transparency, or DA-RT for short.10 Despite a 
professed epistemological pluralism, these discussions have mostly been among positivists. 
Indeed, of the thirteen reports released by the ‘Qualitative Transparency Deliberations’ in 
January 2019, only two addressed transparency from an interpretive perspective.11 
Consistent with a core positivist tenent that seeing is believing (Johnson 2006), much 
of the DA-RT/transparency debate and recommendations have come down to some version of 
‘show me the goods.’  This might mean archiving one’s data in qualitative data repositories 
(Mannheimer, et al 2019); or using active citation (Moravcsik 2010); or attaching numbers to 
our causal hunches in process tracing to make the logic behind them more visible (Bennett 
2015).  These are all sensible proposals, but note that they are premised on a separation 
between the researcher and what she studies – something again consistent with the positivist 
world view. 
So, how might we operationalize transparency principles for a qualitative IPE 
researcher using process tracing, with – say – interviews as a key method for data collection? 
The answer for some students of process tracing is to employ a combination of active citation

[004.md:45089-47078] Process & Method in the Social Sciences: From (Meta-) Theory to Practice | http://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/IQMR-AuthorsWorkshop-CheckelPaper.0625.pdf
improving their research and strengthening the validity of their causal claims: pre-registration 
/ pre-analysis plans (McDermott, 2022); experimental designs (Dunning, 2015; Mahoney and 
Thelen, 2015: chapter 1); qualitative transparency (Jacobs and Buthe, 2021); developing a 
rigorous standard process tracing (Beach and Pederson, 2013, 2019; Bennett and Checkel, 
2015); and, most recently, applying Bayesian logic to the causal claims we make in 
qualitative research (Fairfield and Charman, 2022). 
For many, causal identification strategies integrated with experimental designs (Mize 
and Manago, 2022) and, for qualitative researchers, Bayesian process tracing (Book 
Symposium, 2023) are the gold standards for the discipline.7 Making an analogy to particle 
physics, Sil and Simmons (2025: 66) – in a brilliant turn of phrase – refer to this as the 
discipline’s ‘standard model.’ The problem, or rather the limitation, of such standards is they 
are premised on a snapshot view of the social world, where the goal is strengthened causal 
inference, with cause conceptualized in frequentist or Bayesian terms. The philosophical 
shadow of positivism looms large. 
To invoke a different philosophical language, the development and application of 
methods (quantitative, qualitative, experimental) in contemporary political science has settled 
into a period of normal science, to invoke Thomas Kuhn’s apt term. For Kuhn, this meant a 
community of scholars conducts research: 
based on achievements assumed as the foundation of the practice of the community. 
These achievements are accepted by the community without being exposed to critical 
review. They define the disciplinary field addressed by the members of the 
community, the lists of problems that they consider legitimate, the accepted 
procedures for dealing with these problems, the ontology of objects that make up the 
world, and the general laws or hypotheses that account for those problems (Melogno, 
2024: 80).

[136.md:89049-90586] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
Signiﬁcantly, Rubin’s taxonomy has been replaced by variable-based taxonomy of
“missing at random” categories that researchers can both comprehend and test against data.
In particular, simple procedures were devised which operate on the missingness diagram and
provide meaningful performance guarantees in broad categories of missing data problem,
including when data are missing not at random. These include testability conditions for
both MAR and MNAR categories.
More generally, the missing-data problem was shown to be a causal, not statistical prob-
lem – the statistical terminology that has dominated the SEM literature in the past is
incapable of capturing the assumptions needed for processing missing data problems.
8 Conclusions
This chapter casts the methodology of structural equation modeling as a causal-inference
engine that takes qualitative causal assumptions, data and queries as inputs and produces
quantitative causal claims, conditional on the input assumptions, together with data-ﬁtness
ratings to well-deﬁned statistical tests.
We show that graphical encodings of the input assumption can also be used as eﬃcient
mathematical tools for identifying testable implications, deciding query identiﬁcation and
generating estimable expressions for causal and counterfactual expressions. We discussed the
logical equivalence of the structural and potential-outcome frameworks and demonstrated the
advantages of a symbiotic approach by oﬀering a simple solution to the mediation problem
for models with categorical data.

[137.md:1857-3649] CAUSES AND COUNTERFACTUALS: CONCEPTS, ... | http://media.nips.cc/Conferences/2013/nips-dec2013-pearl-bareinboim-tutorial-full.pdf
Joint 
Distribution   
P 
 
Joint 
Distribution   
P′ 
Data 
Inference 
Q(M) 
(Aspects of M) 
Data  
Generating 
Model 
M – Invariant strategy (mechanism, recipe, law, 
protocol) by which Nature assigns values to 
variables in the analysis. 
 
Joint 
Distribution   
THE STRUCTURAL MODEL 
PARADIGM 
M 
P – model of data, M – model of reality •   
P 
WHAT  KIND  OF  QUESTIONS  SHOULD  
THE  NEW  ORACLE  ANSWER 
THE  CAUSAL  HIERARCHY 
(What is?) 
(What if?) 
(Why?) 
P(y | A) 
P(y | do(A) 
P(yA’ | A) 
SYNTACTIC DISTINCTION 
•  Observational Questions: 
“What if we see A”   
•  Action Questions: 
“What if we do A?”   
•  Counterfactuals Questions: 
“What if we did things differently?”   
•  Options:  
“With what probability?” 
WHAT  KIND  OF  QUESTIONS  SHOULD  
THE  NEW  ORACLE  ANSWER 
THE  CAUSAL  HIERARCHY 
•  Observational Questions: 
“What if we see A”   
•  Action Questions: 
“What if we do A?”   
•  Counterfactuals Questions: 
“What if we did things differently?”   
•  Options:  
“With what probability?” 
Bayes Networks 
Causal Bayes Networks 
Functional Causal  
Diagrams 
GRAPHICAL  REPRESENTATIONS 
FROM STATISTICAL TO CAUSAL ANALYSIS: 
2.  THE  SHARP  BOUNDARY 
CAUSAL 
Spurious correlation 
Randomization / Intervention 
“Holding constant” / “Fixing” 
Confounding / Effect 
Instrumental variable 
Ignorability / Exogeneity 
ASSOCIATIONAL 
Regression 
Association / Independence 
“Controlling for” / Conditioning 
Odds and risk ratios 
Collapsibility / Granger causality 
Propensity score 
1.  Causal and associational concepts do not mix. 
2.    
3.    
4.    
4.  Non-standard mathematics: 
a)  Structural equation models (Wright, 1920; Simon, 1960) 
b)  Counterfactuals (Neyman-Rubin (Yx), Lewis (x        Y)) 
ASSOCIATIONAL 
Regression 
Association / Independence

[137.md:8567-9936] CAUSES AND COUNTERFACTUALS: CONCEPTS, ... | http://media.nips.cc/Conferences/2013/nips-dec2013-pearl-bareinboim-tutorial-full.pdf
• What happens when P changes? 
e.g., Infer whether less people would get cancer   
        if we ban smoking.     
Q = P(Cancer = true | do(Smoking = no))  !
CAUSAL INFERENCE:  
MOVING BETWEEN REGIMES!
Data!
Inference!
Q(Pʹ′) 
(Aspects of Pʹ′)!
Pʹ′  
Distribution 
(Regime 2)  !
P 
Distribution 
(Regime 1)  !
change!
 Not an aspect of P.!
Observation 1:   
The distribution alone tells us nothing about 
change; it just describes static conditions of a 
population (under a specific regime).   
 
 Observation 2:    
We need to be able to represent “change,”  
or how the population reacts when it 
undergoes change in regimes. !
THE BIG PICTURE:  
THE CHALLENGE OF CAUSAL INFERENCE!
Alternative world!
X! Y!
Z!
W!
• Goal: how much Y changes with X if we vary X between two 
different constants free from the influence of Z.  
• This is the definition of causal effect.!
Z:  age, sex 
X:  action  
W: mediator 
Y:  outcome !
Real world!
X! Y!
Z!
W!
change!
P(z, x, w, y)	

 P(y | do(x))	


METHOD FOR COMPUTING CAUSAL EFECTS: 
RANDOMIZED EXPERIMENTS!
Alternative world!
X! Y!
Z!
W!
do(X0)	


X0!
 Y!
Z!
W!
do(X1)	


X
1!
 Y!
Z!
W!
P(y | do(X0))	

 P(y | do(X1))	


Randomization:!
Real world!
X! Y!
Z!
W!
change!
Z:  age, sex 
X:  action  
W: mediator 
Y:  outcome !
PROBLEM 1. COMPUTING EFFECTS  
FROM OBSERVATIONAL DATA!
Alternative world!
X! Y!
Z!
W!
P(y | do(x))

[003.md:1807-3279] Process Analytics in Political Science: How, Why and Where Next | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Process-Analytics-in-Political-Science-How-Why-Where-Next.pdf
The argument proceeds in four steps. First, I sketch how political science – in both its 
positivist/critical-realist and interpretive flavors – has added processual understandings of the 
social world to its conceptual and methodological toolkits. Second, I argue that attention to 
relational ontologies has made possible and legitimated this processual turn. The pluralist 
meta-theoretical space I describe allows for a critical exploration – in the paper’s third section 
– of the multiple tools available to capture process. These include multi-sited methods from 
anthropology; following methods from anthropology and geography; practice tracing from 
sociology; and the standard-Bayesian process tracing that dominates contemporary political 
science. When it comes to theorizing and measuring process, it turns out that process tracing 
is far from the only game (method) in town. 
 
In the conclusion, I argue that the current gold standard in political science for advancing the 
knowledge frontier – experimental design plus causal identification – is not so much incorrect 
as incomplete. If we take our collective, disciplinary foot off the meta-theoretical accelerator, 
then new designs and methods, coupled with a richer and deeper understanding of process 
and cause, appear. Such process analytics will give political scientists a ‘gold-plus standard’ 
for measuring and accessing an increasingly turbulent, coming-into-being social world. 
 
Page | 1

[050.md:2985-4349] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
An urn model simulates the process of drawing items from a larger set, like balls in an
urn. While Fisher justified his urn model using randomized treatment, we justify our urn model
focusing on “conservatism.”1 That is, among all urn models that describe how observations
support a rival theory or not, the urn model we propose makes it hardest to reject the rival
theory, thus preventing false positive errors. Since process-tracing observations tend to arise via
purposive search whereas experimental observations tend to arise in controlled environments,
we develop a framework for sensitivity analysis for the assumptions behind this urn model and
suggest a workflow in which sensitivity analysis plays a central role.
For reasons that should become clear, we call our urn model the “+1 hypergeometric model”
or “+1 urn model.” Together, the information produced by this test and by the associated
sensitivity analysis provide a reasonable basis to reject or fail to reject a rival theory about one
case relying solely on qualitative observational evidence about that case. We further address
process tracers’ concern with the strength of individual pieces of data by showing how to use
the urn model to represent the probative weight of one or more observations.
Although our test (as others before) will not solve process tracing’s general inability to use

[136.md:1544-2945] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
– a belief we all share in practice.
The answer is that a huge logical gap exists between “proving causation,” which requires
careful manipulative experiments, and “interpreting parameters as causal eﬀects,” which
may be based on ﬁrm scientiﬁc knowledge or on previously conducted experiments, perhaps
by other researchers. One can legitimately be in possession of a parameter that stands for
a causal eﬀect and still be unable, using statistical means alone, to determine the magni-
tude of that parameter given nonexperimental data. As a matter of fact, we know that no
such statistical means exists; that is, causal eﬀects in observational studies can only be sub-
stantiated from a combination of data and untested theoretical assumptions, not from the
data alone. Thus, if reliance on theoretical assumptions disqualiﬁes SEM’s parameters from
having an interpretation as causal eﬀects, no method whatsoever can endow any parameter
1
Chapter for R. H. Hoyle (Ed.), Handbook of Structural Equation Modeling. 
New York: Guilford Press, Chapter 5, pp. 68-91, 2012. 
TECHNICAL REPORT 
R-370 
June 2021
with such interpretation, and causal vocabulary should be purged from scientiﬁc discourse –
an unthinkable restriction.
But then, if the parameters estimated by SEM methods are legitimate carriers of causal
claims, and if those claims cannot be proven valid by the data alone, what is the empirical

[136.md:102770-104314] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
Primer. Wiley, New York.
Pearl, J. and Mackenzie, D. (2018). The Book of Why: The New Science of Cause and
Eﬀect. Basic Books, New York.
Petersen, M., Sinisi, S. and van der Laan, M. (2006). Estimation of direct causal
eﬀects. Epidemiology 17 276–284.
Robins, J. (2001). Data, design, and background knowledge in etiologic inference. Epi-
demiology 12 313–320.
38
Robins, J. and Greenland, S. (1992). Identiﬁability and exchangeability for direct and
indirect eﬀects. Epidemiology 3 143–155.
Rubin, D. (1974). Estimating causal eﬀects of treatments in randomized and nonrandomized
studies. Journal of Educational Psychology 66 688–701.
Rubin, D. (1976). Inference and missing data. Biometrika 63 581–592.
Rubin, D. (2004). Direct and indirect causal eﬀects via potential outcomes. Scandinavian
Journal of Statistics 31 161–170.
Shadish, W., Cook, T. and Campbell, D. (2002). Experimental and quasi-experimental
design for generalized causal inference. Houghton-Miﬄin, Boston.
Shpitser, I. and Pearl, J. (2006a). Identiﬁcation of conditional interventional distri-
butions. In Proceedings of the Twenty-Second Conference on Uncertainty in Artiﬁcial
Intelligence (R. Dechter and T. Richardson, eds.). AUAI Press, Corvallis, OR, 437–444.
Shpitser, I. and Pearl, J. (2006b). Identiﬁcation of joint interventional distributions
in recursive semi-Markovian causal models. In Proceedings of the Twenty-First National
Conference on Artiﬁcial Intelligence. AAAI Press, Menlo Park, CA, 1219–1226.
Shpitser, I. and Pearl, J. (2008). Dormant independence.

[050.md:4349-5773] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
research design to justify a simple stochastic model (as a randomized experiment would),
it builds on the rationale of randomized experiments, following what Morton and Williams
(2010) called “experimental reasoning.” Our use of probabilities is also inspired by Glynn
and Ichino (2015) who rely on qualitative information to calibrate p-values, as well as on
the more general probabilistic turn in process tracing led by Fairfield and Charman (2022)
and Humphreys and Jacobs (2015). We add to that work by building on Fisher rather than
Bayes, and in the end develop a particularly simple and probably conservative way to apply
probability theory in hypothesis testing in qualitative research. By adopting p-values to judge
the evidentiary strength of qualitative evidence, we bring the complex world of estimating the
causes of effects via process tracing closer to the simpler world of testing hypotheses about the
effects of causes.2
1Fisher’s model represents the the variation in a hypothetical null relationship by showing how a result would
vary across the randomizations implied by the experimental design.
2See Waldner (August 2025) for a recent in-depth discussion about qualitative causal inference and for an
introduction to counterfactual causal inference see “10 Things to Know About Causal Inference”” by
Macartan Humphreys available at: https://egap.org/resource/10-things-to-know-about-causal-inference/
2

[063.md:5618-6838] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
The regularity approach, which Henry Brady calls “neo-Humean” after the philosopher David Hume, focuses on what Hume called “constant conjunction,” or what we now call correlation as the key to scientific explanation (Brady, 2008). The well-known limitation of this approach is that correlation does not equal causation. Even when observational data is plentiful, and robust correlations convince us that some causal relationship probably exists, the nature of the process that generates the correlations may be unknown, and the direction of causation—does A cause B, or does B or the expectation of B cause A—is not always certain. Statistical analyses also face the “ecological inference problem”: even if a correlation is causal, it does not necessarily explain any individual case in the population under study. A medicine could be helpful on average, for example, and at the same time be lethal to those who have an allergy to that medicine.
The counterfactual approach, and associated “potential outcomes” methods, posit that something is a cause if it satisfies the following: “if A then B, if not A then not B” (or, if not A then B does not happen in the same way, at the same time, or with the same magnitude).

[164.md:157-1543] Causal Generative Model for Root-Cause Diagnosis and Fault Propagation Analysis in Industrial Processes | https://doi.org/10.1109/tim.2023.3273686
Fault tracing technology, including root-cause diagnosis and propagation analysis, has become a growing hot spot in the field of industrial process monitoring. However, it is currently limited by the use of restricted alarm sequence data and the analysis without fault propagation analysis. To solve these problems, this article proposes a novel fault tracing method, namely causal topology-based variable-wise generative model (CTVGM). The CTVGM is first established according to the topological order of the variable causal graph. It contains a series of causal functions that are trained with normal data. Then, fault samples can be restored by the CTVGM to build up a diagnosis index called the recovery ratio (RR), which is used to determine the root causes. Meanwhile, the fault propagation paths are inferred by the recovery routes. In addition, a hierarchical CTVGM-based fault tracing strategy is designed to reduce the computation burden and enhance the modeling efficiency for large-scale complicated processes. The effectiveness of the proposed fault tracing method is verified on a numerical example and the Tennessee Eastman process case. Compared with existing methods, the results show that the proposed method not only achieves more accurate root-cause diagnosis performance but also obtains fault tracing results that are highly consistent with the process mechanisms.

[063.md:58487-59639] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
This would only generalize to the relatives of candidates, or perhaps more loosely to social relations not ordinarily considered to be important to voting decisions (and some voters might vote against their in-laws despite sharing their party affiliations and policy views!).
In addition, the understanding of causal mechanisms that emerges from PT on a case, to the extent that this understanding is accurate, may generalize not only to similar cases or populations but to populations and contexts different from those of the case study at hand. As noted above, Darwin’s theory of evolution applied not only to birds but to all living creatures. This is different from testing or applying a theory to an out-of-sample subset of a population, as is sometimes done in statistical analyses; it is applying a theory to an out-of-population case or sample.
8.4.5 Limitations of Process Tracing
The limitations of PT correspond with the strengths of experimental, quasi-experimental methods and studies using statistical analyses of observational data. PT does not produce estimates of average effects, or correlation coefficients of independent variables.

[014.md:16165-17615] Case study research and causal inference | https://link.springer.com/article/10.1186/s12874-022-01790-8
They analyse the interplay of gender roles, employment, and insurance status in generating competing drivers of health seeking, and point to the ways in which current policies deterring self-referral do not align well with micro- and macro-level determinants of service use. The study authors also note that because their methods generate data on ‘why’ as well ‘what’ people do, they can “lay the groundwork” ( [22], p54] for developing future interventions. Here, again, a single case is sufficient. In understanding the causal pathways that led to this patient’s use of emergency care, it is clear why policies addressing inequalities through deterring low-income users would be unlikely to work.
Mechanisms: how causal relationships operate
A strength of case study approaches compared with variable-based designs is furnishing evidence of how causal relationships operate, deriving from both direct observations of causal processes and from analysis of comparisons within and between cases. All cases contain multiple observations; variations can be observed over time and space, across or within cases [14]. Observing regularities, co-variation and deviant or surprising findings, and then using processes of analytic induction [23] or abductive logic [24] to derive, develop and test causal theories using observations from the case, can build a picture of causal pathways.
Process tracing is one formal qualitative methodology for doing this.

[050.md:50113-51457] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
that the test was rigged in her favor.
It is clear that our urn model would not turn a case study into a randomized experiment15,
and that the limitations of observational research remain. This is why we propose a sensitivity
analysis as an integral part of the process.
9 Discussion and conclusion
The recent probabilistic turn in process tracing (Bennett 2008; Fairfield and Charman 2022;
Humphreys and Jacobs 2015) renewed the method’s focus on causal inference within cases
(Falleti 2015; Collier 2011) and kicked off an important debate (Zaks 2021, 2022). We add
a new approach to this discussion and expand the toolkit available to process tracers with a
framework that builds on a key summary of evidence developed for randomized experiments:
the p-value. Given that one cannot randomize history, we shifted the focus from randomization
to conservativeness, or error avoidance, granted by the report of p-values’ exact upper bound
instead of Fisher’s exact p.
Our test uses what we called a +1 hypergeometric null model to calculate a p-value upper
bound and a measure of sensitivity expressed in odds-ratios. Together, the two probabilities
allow us to cast doubt upon a rival theory about a single case knowing that a false positive is
the least likely possibility within the model. Once a rival theory is rejected, the researcher can

[003.md:41886-43940] Process Analytics in Political Science: How, Why and Where Next | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Process-Analytics-in-Political-Science-How-Why-Where-Next.pdf
appear in discipline-wide fields discussions over ethics. That’s the good news. The bad news 
is an old story: As a discipline, we typically do not discuss meta-theory. This time, we need 
the conversation. If we take relationalism seriously, it has far-reaching implications for our 
methods and ethics – our research on them; how we use them; and our pedagogy. Yet, the 
disciplinary discussion has barely begun. 
 Indeed, we are perhaps heading in the other direction – strengthening our collective 
bet on substantialism. Over the past decade, political scientists have advanced a number of 
ideas for improving their research and strengthening the validity of their causal claims: pre-
registration / pre-analysis plans (McDermott, 2022); experimental designs (Dunning, 2015; 
Mahoney and Thelen, 2015: chapter 1); qualitative transparency (Jacobs and Buthe, 2021); 
developing a rigorous standard process tracing (Beach and Pederson, 2013, 2019; Bennett 
and Checkel, 2015); and, most recently, applying Bayesian logic to the causal claims we 
make in qualitative research (Fairfield and Charman, 2022). 
For many, causal identification strategies integrated with experimental designs (Mize 
and Manago, 2022) and, for qualitative researchers, Bayesian process tracing (Book 
Symposium, 2023) are the gold standards for the discipline.7 Making an analogy to particle 
physics, Sil and Simmons (ND: 66) – in a brilliant turn of phrase – refer to this as the 
discipline’s ‘standard model.’ The problem, or rather the limitation, of such standards is they 
are premised on a snapshot view of the social world, where the goal is strengthened causal 
inference, with cause conceptualized in frequentist or Bayesian terms. The philosophical 
shadow of positivism looms large. 
Yet, the foregoing discussion suggests that if we take seriously the philosophical, 
methodological and ethical implications of putting the social world into motion, then we need 
to revisit those proposals and standards, with a broadened set of philosophical priors. Instead
