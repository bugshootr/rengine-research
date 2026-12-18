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

[126.md:8553-10045] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
4 Chapter 1 On Pearl’s Hierarchy and the Foundations of Causal Inference
Unobserved
Causal
Mechanisms
Observed
Phenomena
SCM
(Unobserved Nature)
P(Ux,Uy)
{
X ← fX (Ux)
Y ← fY (X,Uy)
P(X,Y )
L1
P(Y |do(X))
L2
P(Yx|x′,y′)
L3
(a)
L1 Associational
L2 Interventional
L3 Counterfactual
(b)
Figure 1.1: (a) Collection of causal mechanisms (or SCM) generating certain observed phe-
nomena (qualitatively different probability distributions). (b) PCH’s containment structure.
many others helped to understand and formalize this notion. In fact, following this precise
mathematization, we now see a blossoming of algorithmic developments and rapid expansion
towards applications.1
What was the crucial development that spawned such dramatic progress on this centuries-
old problem? One critical insight, tracing back at least to the British empiricist philosophers, is
that the causal mechanisms behind a system under investigation are not generally observable,
but they do produce observable traces (“data,” in modern terminology).2 That is, “reality”
and the data generated by it are fundamentally distinct. This dichotomy has been prominent
at least since Pearl’s seminal Biometrika paper [Pearl 1995], and received central status and
comprehensive treatment in his longer treatise [Pearl 2000, 2009]. This insight naturally leads
to two practical desiderata for any proper framework for causal inference, namely:
1. The causal mechanisms underlying the phenomenon under investigation should be ac-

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

[130.md:34514-36064] Causal model | https://en.wikipedia.org/wiki/Causal_model
66 (2): 177–179. doi:10.1080/00325481.1979.11715231. PMID 450828.
- ↑ Katan MB (March 1986). "Apolipoprotein E isoforms, serum cholesterol, and cancer". Lancet. 1 (8479): 507–8. doi:10.1016/s0140-6736(86)92972-7. PMID 2869248. S2CID 38327985.
- ↑ Smith, George Davey; Ebrahim, Shah (2008). Mendelian Randomization: Genetic Variants as Instruments for Strengthening Causal Inference in Observational Studies. National Academies Press (US).
- ↑ Pearl 2009, chapter 3-3 Controlling Confounding Bias.
- ↑ Pearl, Judea; Glymour, Madelyn; Jewell, Nicholas P (7 March 2016). Causal Inference in Statistics: A Primer. John Wiley & Sons. ISBN 978-1-119-18684-7.
- ↑ Pearl 2009, p. 207.
- ↑ Hao, Karen (May 8, 2019). "Deep learning could reveal why the world works the way it does". MIT Technology Review. Archived from the original on 2019-05-11. Retrieved February 10, 2020.
Sources
[edit]
- Pearl, Judea (2009-09-14). Causality. Cambridge University Press. ISBN 978-1-139-64398-6.
- Dawid, A. Philip. "Beware of the DAG!." Causality: objectives and assessment. PMLR, 2010. https://proceedings.mlr.press/v6/dawid10a/dawid10a.pdf
External links
[edit]
- Pearl, Judea (2010-02-26). "An Introduction to Causal Inference". The International Journal of Biostatistics. 6 (2) 7. doi:10.2202/1557-4679.1203. ISSN 1557-4679. PMC 2836213. PMID 20305706.
- Causal modeling at PhilPapers
- Falk, Dan (2019-03-17). "AI Algorithms Are Now Shockingly Good at Doing Science". Wired. ISSN 1059-1028. Retrieved 2019-03-20.
- Maudlin, Tim (2019-08-30). "The Why of the World".

[125.md:54449-55792] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
simultaneously, associated with Y , given X. This need not hold for any speciﬁc
members of S. For example, the variable Z3 in Fig. 4, though it is a member
of every suﬃcient set and hence a confounder, can be unassociated with both
Y and X (Pearl, 2000a, p. 195). Conversely, a pre-treatment variable Z that
is associated with both Y and X may need to be excluded from entering a
suﬃcient set.
The back-door criterion allows us to write Eq. (25) directly, by selecting a
suﬃcient set S directly from the diagram, without manipulating the truncated
factorization formula. The selection criterion can be applied systematically to
diagrams of any size and shape, thus freeing analysts from judging whether
“X is conditionally ignorable given S,” a formidable mental task required in
the potential-response framework (Rosenbaum and Rubin, 1983). The criterion
also enables the analyst to search for an optimal set of covariate—namely, a set
S that minimizes measurement cost or sampling variability (Tian et al., 1998).
All in all, one can safely state that, armed with the back-door criterion,
causality has removed “confounding” from its store of enigmatic and controver-
sial concepts.
J. Pearl/Causal inference in statistics 116
3.3.2. General control of confounding
Adjusting for covariates is only one of many methods that permits us to es-

[108.md:1424-2799] Causal inference | https://macartan.github.io/projects/causal_inference/
Indeed, the implied estimand can range anywhere from the lowest to the highest stratum-level average effect. To facilitate the interpretation of results using this approach, I establish that if stratum-level average effects are monotonic in the shares assigned to treatment, then the fixed effects estimand lies between the average treatment effect for the treated and the average treatment effect for the controls.
- Process tracing is a strategy for inferring within-case causal effects from observable implications of causal processes. Bayesian nets, developed by computer scientists and used now in many disciplines, provide a natural framework for describing such processes, characterizing causal estimands, and assessing the value added of additional information for understanding different causal estimands. We describe how these tools can be used by scholars of process tracing to justify inference strategies with reference to lower level theories and to assess the probative value of new within-case information.
- "I give an illustration of a simple problem in which a Bayesian researcher can choose between random assignment of a treatment or delegating assignment to an informed—but motivated—agent. In effect she compares between learning from an RCT or from an observational study. She evaluates designs according to an expected squared error criterion (ESE).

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

[040.md:105126-106498] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
of  data and criteria for selecting from them (Box i). The 
RA then takes on the role of  source selection, evidence 
collection, and coding (Boxes ii to iv). The whole process 
relates to a single case, but once complete it may contrib-
ute to wider generalization (discussed further below and 
illustrated by Figure 3). 
A second core aspect of  this methodology is a la-
ser-like focus on causal mechanisms. The methodology 
is designed to support process tracing or causal process 
observation: the identification of  the presence (or ab-
sence) of  postulated causal mechanisms in a given case 
and a consideration of  how they worked to produce the 
outcome of  interest. 
A causal mechanism can be represented in a variety 
of  ways, for example, a game-theoretic model. A postu-
lated causal mechanism is constituted in our approach by 
means of  a causal mechanism figure (e.g., Figure 2; see 
Waldner 2015 and Mahoney, forthcoming for additional 
examples). A causal mechanism comprises a set of  pro-
posed causal links that combine to produce an outcome; 
these relationships can be represented via a single causal 
diagram that outlines characteristics of  the causal rela-
tionships. Testing for a proposed causal mechanism 
means using empirical information, quantitative or qual-
itative, to assess whether the mechanism did, in fact, have 
causal effect.

[088.md:40909-42179] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Due to the high drop-out rate characteristic for MOOCs, they conducted their analyses on an increasingly truncated sample of students. Plausibly, both variables of interest, social connectedness, and learning engagement affect MOOC attrition, making this a collider (Fig. 8b). The severity of collider bias would then increase with each passing week, as students successively drop out and the remaining sample becomes increasingly non-representative concerning the variables of interest.
Importantly, post-hoc reasoning about bias in the available literature can contribute to the identification of further research gaps. It is possible that an extensive literature has been produced on the effects of, for example, an innovative educational technology on learning outcomes, yet still, its causal foundations are shaky. Critically, this is more than just a question of whether experimental data is available. By reasoning about causality with the help of DAGs, it is possible to arrive at conclusions showing that an experiment may have yielded biased causal inferences due to, for example, blocking a mediator and, on the other hand, observational research may have provided more substantial evidence for causal claims due to appropriate choice of statistical control.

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

[131.md:38456-39982] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
Sequential models for coarsening and missingness. In
Proceedings of the First Seattle Symposium on Survival Analysis, pages 295–305.
Greenland, S., Pearl, J., and Robins, J. (1999). Causal diagrams for epidemiologic research.
Epidemiology, 10(1):37–48.
Halpern, J. (1998). Axiomatizing causal reasoning. In Cooper, G. and Moral, S., editors,
Uncertainty in Artiﬁcial Intelligence, pages 202–210. Morgan Kaufmann, San Francisco,
CA. Also, Journal of Artiﬁcial Intelligence Research 12:3, 17–37, 2000.
Huang, Y. and Valtorta, M. (2006). Pearl’s calculus of intervention is complete. In Dechter,
R. and Richardson, T., editors, Proceedings of the Twenty-Second Conference on Uncer-
tainty in Artiﬁcial Intelligence, pages 217–224. AUAI Press, Corvallis, OR.
Imai, K., Keele, L., and Yamamoto, T. (2010). Identiﬁcation, inference, and sensitivity
analysis for causal mediation effects. Statistical Science, 25(1):51–71.
Little, R. (1988). A test of missing completely at random for multivariate data with missing
values. Journal of the American Statistical Association, 83(404):1198–1202.
Little, R. and Rubin, D. (2002). Statistical analysis with missing data. Wiley, New York.
Mohan, K. and Pearl, J. (2013). A note on the testability of missing data models. Technical
Report R-415, <http://ftp.cs.ucla.edu/pub/stat ser/r415.pdf>, University of California
Los Angeles, Computer Science Department, CA.
Mohan, K., Pearl, J., and Tian, J. (2013). Missing data as a causal inference problem.
Technical Report R-410, <http://ftp.cs.
