# Evidence pack: confounder identification in observational data, process tracing versus Pearl causal inference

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

[139.md:128-1504] Front-Door vs Back-Door Adjustment in Causal Inference | https://metricgate.com/blogs/front-door-vs-back-door-adjustment/
Front-Door vs Back-Door Adjustment in Causal Inference
When you want to estimate the causal effect of a treatment on an outcome from observational data, the central obstacle is confounding. Two formal tools from Judea Pearl's causal framework tell you exactly which variables to adjust for: back-door adjustment and front-door adjustment. The choice between them hinges on a single question - are your confounders measured or hidden? This guide compares front-door vs back-door adjustment, shows the assumptions behind each, and demonstrates with an R simulation how the front-door criterion can recover a causal effect even when a confounder is completely unobserved. To experiment interactively, try our Front-Door Adjustment Calculator.
Both criteria are read directly off a directed acyclic graph (DAG) that encodes your assumptions about how variables cause one another. If you are new to building these graphs, our DAG epidemiologic analysis reference is a good companion, and the broader causal inference for data scientists primer sets the stage.
Back-door adjustment requires you to measure and control every confounder. Front-door adjustment sidesteps that by routing the effect through a mediator, so it can identify causal effects even when the confounder is unobserved - provided the mediator assumptions hold.
The Back-Door Criterion: Blocking Confounding Paths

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

[096.md:84202-86111] Social Inquiry and Bayesian Inference | https://api.pageplace.de/preview/DT0400.9781108383943_A45554072/preview-9781108383943_A45554072.pdf
population of cases, as per the frequentist definition of probability, rather
than degrees of belief given the information we possess; (ii) aiming to assess
the truth of a single hypothesis in light of the evidence, as per frequentist
null hypothesis testing, without directly comparing how well the evidence
fits with rival hypotheses; (iii) dichotomizing evidentiary support into con-
firming versus disconfirming categories, rather than asking to what degree
theevidencesupportsaparticularhypothesisoverrivals,and(iv)associating
eachpotentiallycontributingindependentvariablewithaseparatehypothesis,
rather than articulating a comprehensive hypothesis that explains how all
variables deemed salient bring about the outcome. The final tendency may
arise from a frequentist regression perspective that focusses on the causal
contribution of each independent variable in turn. We will expound on all of
theseissuesthroughoutthebook.
Chapter 9 explicates our view that Bayesian probability provides a single,
unifiedframeworkofinferencethatmakesitunnecessarytointroducevarious
types of multi-method research, to triangulate between distinct methodolo-
gies,ortodistinguishbetweendifferentsourcesofanalyticleverageassociated
with correlational data versus within-case evidence. In fact, from a Bayesian
perspective,manycommonlydrawndistinctionsinsocialsciencemethodol-
ogyareoverstated.
We develop this perspective with an emphasis on quantitative and cross-
case versus qualitative and within-case research, as well as experimental
versus observational data. We argue that within a Bayesian framework, while
different types of evidence may be better suited to particular kinds of ques-
tions,anyandallrelevantevidence,whetherquantitativeorqualitative,cross-
case or within-case, experimental or observational, can and should inform
our probabilities. In principle, all evidence contributes to inference in the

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

[107.md:6936-8175] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
3 Features of Bayesian Updating
100 100 116 125
6
Theories as Causal Models 6.1 Models as Theories Of 6.2 Gains from Theory 6.3 Formal Theories and Causal Models
131 133 138 147
Part II
Model-Based Causal Inference
7
Process Tracing with Causal Models 7.1 The Intuition 7.2 A Formalization of the General Approach 7.3 Mapping from Models to Classic Qualitative Tests 7.4 Assessing Probative Value from a Graph 7.5 Principles of Learning 7.6 Appendix: Process Tracing with CausalQueries
155 157 159 169 170 181 185
8
Process-Tracing Applications 8.1 Inequality and Democratization 8.2 Institutions and Growth 8.3 Appendix: Forming Models in CausalQueries
189 190 207 215
9
Integrated Inferences 9.1 From One Unit to Many 9.2 General Procedure 9.3 Payoffs 9.4 Extensions 9.5 Appendix: Mixing Methods with CausalQueries
217 218 221 237 246 253
10
Integrated Inferences Applications 10.1 Inequality and Democratization 10.2 Institutions and Growth 10.3 Conclusion
259 260 267 278
vii
Contents
11
Part III
Mixing Models 11.1 A Jigsaw Puzzle: Integrating across a Model 11.2 Combining Observational and Experimental Data 11.3 Transportation of Findings across Contexts 11.4 Multilevel Models, Meta-analysis
281 283 286 291 293
Design Choices
12

[107.md:47863-49255] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
As a model-based approach, it is a framework especially well suited to fields of inquiry in which exogeneity frequently cannot be assumed by design – that is, in which we often have no choice but to be engineers. Second, we draw connections between the Bayesian networks approach and key concerns and challenges with which the social sciences routinely grapple. Working with causal models and DAGs most naturally connects to concerns about confounding and identification that have been central to much quantitative methodological development. Yet we also show how causal models can address issues central to process tracing, such as how to select cases for examination, how to think about the probative value of causal
13
1 Introduction
process observations, and how to structure our search for evidence, given finite resources. Third, we provide a set of usable tools for implementing the approach. We provide software, the CausalQueries package, that researchers can use to make research design choices and draw inferences from the data. There are also important limits to this book’s contributions and aims. First, while we make use of Bayesian inference throughout, we do not engage here with fundamental debates over or critiques of Bayesianism itself. (For excellent treatments of some of the deeper issues and debates, see, for instance, Earman (1992) and Fairfield and Charman (2017).

[107.md:354501-355657] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
As a simple example one might imagine a system in which X = K if q ∈ a, b and X = 1 − K if q ∈ c, d. Then, if we observe, say, X = Y = K = 1, we can infer that q = b. Another way to think about what is happening in graph (5) is that K is providing information about the assignment process. In this graph, the causal effect (Y’s potential outcomes, determined by Q) is also a partial determinant of the assignment of cases to values on X. In terms of cross-case correlational inference, then, we would think of this as a situation of confounding. Observing another cause of X, then, allows us to more fully characterize the process of assignment.
180
Part II Model-Based Causal Inference
Y observed, K can provide information on Q via the more direct collision, K → Y ← Q. If X is observed, then the first path is blocked, but the second still remains active. As with any pre-outcome variable, for a confounder clue to provide purchase on Y’s nodal type, Y itself must be observed. In a sense, then, the role of confounders as clues in case-level inference is the mirror image of the role of confounders as covariates in cross-case correlational inference.

[069.md:72440-73604] Causal Inference and Policy Evaluation from Case Studies ... | https://link.springer.com/chapter/10.1007/978-3-031-12982-7_8
What are the meanings of the following terms for kinds of complexity: indigeneity, path dependence, equifinality, multiple treatments, non-independence of cases, potential confounders? How can process tracing help untangle each of these kinds of complexity?
- 
                    10.
                    
                      How can process tracing be combined with statistical analysis of observational data? With quasi-experiments?
- 
                    11.
                    
                      Under what conditions is it possible to generalize the results of a case study, and under what conditions is it not possible to do so?
- 
                    12.
                    
                      How does formal Bayesian process tracing differ from less formal methods of process tracing? Is it advisable to do and write up formal Bayesian process tracing on every piece of evidence in a case study? Why or why not?
- 
                    13.
                    
                      What is a Directed Acyclic Graph and how can it assist in process tracing and the integration of qualitative and quantitative evidence?
- 
                    14.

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

[032.md:57918-59332] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
While in many observational settings researchers do not know the assignment process, in others, researchers may know how assignment works without necessarily controlling it. In regression discontinuity designs, causal identification is often premised on the claim that potential outcomes are continuous at a critical threshold (see De la Cuesta and Imai Reference De la Cuesta and Imai2016; Sekhon and Titiunik Reference Sekhon and Titiunik2016). The declaration of such designs involves a model that defines the unknown potential outcomes functions mapping average outcomes to the running and treatment variables. Our inquiry is the difference in the conditional expectations of the two potential outcomes functions at the discontinuity. The data strategy involves passive observation and collection of the data. The answer strategy is a polynomial regression in which the assignment variable is linearly interacted with a fourth order polynomial transformation of the running variable. In Supplementary Materials Section 3.8, we declare and diagnose such a design.
The declaration highlights a difference between this design and many others: the estimand here is not an average of potential outcomes of a set of sample units, but rather an unobservable quantity defined at the limit of the discontinuity. This feature makes the definition of diagnosands such as bias or external validity conceptually difficult.

[088.md:24497-25888] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Because time zones differences may be unavailable for control due to being unmeasured, researchers would need to find a way to control for peer interaction, as this would also block this back-door path from transmitting non-causal association, intervention ← time zone differences → [peer interaction] → student learning. In this case, a causal effect of the intervention on student learning could be obtained by finding a valid measure of peer interaction and statistically controlling for it.
The most significant difference between DAGs and SEMs, however, is the premium placed on explicit causal inference. However, as we will show, this difference is somewhat resolved upon closer inspection. Because many SEM studies rely on observational data, researchers are hesitant to claim causality from their estimates, despite the array of directional arrows populating the model and the causal foundations of SEM (Bollen & Pearl, 2013; Pearl, 2012). This speaks to the broader hesitancy of quantitative researchers to speak causally through non-experimental data (Hernán, 2018).
For example, many technology acceptance studies working with SEM use terms like “predict” to interpret estimates between what are clearly seen as independent variables (i.e., expectancies and conditions) on the intention to use a technology (e.g., Islamoglu et al., 2021; Leow et al., 2021; Rahman et al., 2021).

[107.md:238633-239837] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
The result can then be figured out as p(q = 1) =
1× 14 1× 14 +1× 14 +1× 14 +0× 14
= 13 . This
answer requires summing over only one causal type. The quantity p(q = 0) is 6
For an abstract representation of the relations between assumptions, queries, data, and conclusions, see Figure 1 in Pearl (2012). For a treatment of the related idea of abduction, see Pearl (2009, p. 206).
125
5 Bayesian Answers
of course, the complement of this, but using Bayes’ formula, one can see that it can also be found by summing over the posterior probability of the three causal types for which the statement q = 0 is true.
5.3 Features of Bayesian Updating Bayesian updating has implications that may not be obvious at first glance. These will matter for all forms of inference we examine in this book, but they can all be illustrated in simple settings.
5.3.1 Priors Matter As we noted in the previous section, probative value does not depend upon priors. However, the amount of learning that results from a given piece of new data can depend strongly on prior beliefs. We have already seen this with the example of interpreting our test results above. Figure 5.3 illustrates the point for process tracing inferences.

[088.md:39493-40909] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
By creating plausible DAGs derived from information presented in the papers and substantive reasoning, they found likely instances of all three causal inference pitfalls, i.e., confounding bias, overcontrol bias, and collider bias. Reasoning about these sources of bias allowed for alternative interpretations of puzzling findings and, in some cases, led to simple proposals to decrease bias in future studies. For example, in line with other commentators, they identified Arnold & Pistilli (2012) as an instance of confounder bias. An analytics-based early warning system, Course Signals, provided striking effects on retention rates. Missing was, however, the complication that students further along their educational trajectory were more likely to encounter Course Signals, and the number of classes taken directly affects student retention (Fig. 8a). In this case, error-free measurement and, thus, complete adjustment for the confounding variable would have been possible.
In other instances, easy fixes are not available. This is the case when, for example, studies control for a collider by design, e.g., conducting their analyses only on students who completed a MOOC. The identification of such biases can lead to alternative interpretations of the results. For example, Zhu et al. (2016) longitudinally looked at how students’ social connectedness in a MOOC forum was associated with learning engagement.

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
