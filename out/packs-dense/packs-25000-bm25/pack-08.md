# Evidence pack: critiques from quantitative causal inference selection bias post-treatment conditioning reshaped process tracing protocols since 2010

[129.md:21963-23706] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
Although bias is often defined as the difference from the total effect, we adopt the above definition for clarity in the quantitative characterization of post-treatment bias.
The following theorem characterizes post-treatment bias while controlling for confounding bias.
Theorem 3.6.
Assume that Assumption 2.1 holds. Let \(\bm{G}=(\bm{V},\bm{E},\bm{B})\) be the causal path diagram associated with model (2.1). For any subset \(\bm{Z}\subset\bm{V}\setminus\{X_{i},X_{j}\}\) that blocks every back-door path \(X_{j}\dashleftarrow X_{i}\), the bias of the coefficient \(\beta_{ij\mid\bm{Z}}\) in (3.1) is given by
|  | \[\gamma_{ij\mid\bm{Z}}=-\sum_{X_{p}\in\bm{S}_{1}}\gamma_{ip\mid\bm{S}\setminus\{X_{p}\}}\tau_{pj\mid do(\bm{S}_{2}\setminus\{X_{j}\})}.\] |  | 
As indicated by the back-door criterion, confounding bias can be eliminated by blocking every back-door path. The first condition (i) of the selective-door criterion implies that \(\tau_{pj\mid do(\bm{S}_{2}\setminus\{X_{j}\})}=0\) and can be understood as a condition to prevent post-treatment bias. In particular, conditioning on a descendant \(X_{p}\) of the outcome variable \(X_{i}\) is problematic, since whenever there exists an unblocked directed path \(X_{j}\rightarrow\rightarrow X_{i}\), a sequence of vertices \(X_{j}\rightarrow\rightarrow X_{i}\rightarrow\rightarrow X_{p}\leftarrow\leftarrow X_{i}\) exists, leading to post-treatment bias. On the other hand, if each path from \(X_{j}\) to \(X_{i}\) is blocked (i.e., \(\tau_{pj\mid do(\bm{S}_{2}\setminus\{X_{j}\})}=0\) ), the partial regression coefficient vanishes even when a decendant of the outcome variable \(X_{i}\) is included among the conditioning variables.
3.4 Necessity for Almost All Parameter Points

[129.md:2917-4330] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
If we are interested in the mediated effect along the path \(X\rightarrow M_{2}\rightarrow Y\) in Figure 1, neither condition clearly indicates whether this effect can be identified via the partial regression coefficient \(\beta_{YX\mid M_{1}}\). As it turns out, this coefficient still coincides with the causal effect of interest, implying that the existing conditions can be generalized.
As shown in (1.1), mediation analysis often makes use of post-treatment variables to block certain causal paths. When conditioning on a mediator, one might expect to control only for the mediated effect; however, it may also induce unintended bias. For example, a variable such as \(M_{2}\) in Figure 1, which is influenced by multiple variables, is referred to as a collider, and it is well known that conditioning on a collider can introduce such bias. Nevertheless, the mechanism underlying post-treatment bias has not yet been fully elucidated.
In regression analysis, nonlinear terms are often included to capture complex relationships. For example, if the data-generating process of \(M_{2}\) is given by \(M_{2}=XM_{1}\), the directed edges \(X\rightarrow M_{2}\) and \(M_{1}\rightarrow M_{2}\) in Figure 1 represent nonlinear causal relationships. In such cases, Imai et al. (2010a) and VanderWeele (2013) examine the identification of total causal effects of \(X\) on \(Y\) using partial regression coefficients.

[088.md:17798-19033] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Conditioning on a collider, as it is called, or endogenous selection bias is an increasingly recognized pitfall that can have devastating effects on the validity of causal claims (Elwert & Winship, 2014; Munafo et al., 2018; Richardson et al., 2019). Notably, the issue is not (only) about the representativity of the sample, where findings may not be applied to other populations. Endogenous selection bias is more pervasive in that it also biases the estimate itself, thus limiting internal validity. As with confounding, a frequent result of conditioning on a collider is a false-positive, finding an effect or association where there is none. Illustrative examples of how this bias works exactly can be found in Rohrer (2018) and Griffith et al. (2020). Collider bias completes the three fundamental causal configurations found in a DAG. A summary of these configurations and their immediate implications can be found in Table 2.
The relation between structural equation models and DAGs
As structural equation modeling (SEM) is a popular tool for educational technology research that is also frequently used for non-experimental research designs (e.g., Lai et al., 2016; Lee et al., 2010; Makransky & Lilleholt, 2018; Rahman et al.

[129.md:4330-5851] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
However, these results rely on specific structural assumptions; therefore, it is necessary to discuss this problem in a more generalized setting.
Against this background, we propose a generalized graphical criterion and provide, in a generic sense, a necessary and sufficient condition under which a partial regression coefficient coincides with a causal effect not mediated by other explanatory variables. In addition, we provide a quantitative characterization of post-treatment bias while controlling for confounding bias. This characterization shows that the joint structure of directed paths and back-door paths is the source of this bias, and that there exist structures that cannot be captured by the conventional concept of path blocking. Finally, we show that the above results can be applied to nonlinear data-generating processes and discuss a decomposition of linear and nonlinear causal effects.
The remainder of this paper is organized as follows. Section 2 introduces key terms as preliminaries. Section 3 formulates the problem addressed in this paper and presents the main theorems. This section also discusses the mechanisms underlying post-treatment bias and applications to nonlinear causal models. All proofs are presented in the Appendix.
2 Preliminaries
2.1 Model Setup
Let \(\bm{V}=\{X_{1},\dots,X_{N}\}\) be a finite set of random variables with nonzero variances. Note that \(\bm{V}\) may include unobservable variables. This paper considers the following model for the data-generating process:

[129.md:20008-21963] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
Thus, we also provides sufficient conditions under which all regression coefficients can be interpreted as causal effects.
Proposition 3.5.
The following statements are equivalent:
- (i) 
For any \(X_{j}\in\bm{S}\), the set \(\bm{S}\setminus\{X_{j}\}\) satisfies the selective-door criterion relative to \((X_{j},X_{i})\).
- (ii) 
For any \(X_{j}\in\bm{S}\), the set \(\bm{S}\setminus\{X_{j}\}\) blocks every back-door path \(X_{j}\dashleftarrow X_{i}\).
- (iii) 
For any \(X_{j}\in\bm{S}\), the set \(\bm{S}\setminus\{X_{j}\}\) blocks every back-door path \(X_{j}\dashleftarrow X_{i}\) that contains no v-structure.
Condition \((iii)\) is particularly easy to check because \(\bm{S}\setminus\{X_{j}\}\) blocks a back-door path from \(X_{j}\) to \(X_{i}\) that contains no v-structure if and only if \(X_{i}\notin\bm{S}\) and at least one vertex \(X_{k}\in\bm{S}\setminus\{X_{j}\}\) lies on that back-door path.
3.3 Post-Treatment Bias
Biases that arise from conditioning on post-treatment variables (i.e., descendants in the graph) are referred to as post-treatment bias. Examining the mechanism of this bias helps clarify why condition (i) of the selective-door criterion is required.
In addition to the set \(\bm{S}=\{X_{j}\}\cup\bm{Z}\) in (3.1), the following sets are introduced:
|  | \(\displaystyle\bm{S}_{1}\) | \(\displaystyle=\{\,X_{k}\in\bm{S}\mid\text{$\bm{S}\setminus\{X_{k}\}$ unblocks a back-door path $X_{k}\dashleftarrow X_{i}$}.\,\}\) |  | 
|  | \(\displaystyle\bm{S}_{2}\) | \(\displaystyle=\{\,X_{k}\in\bm{S}\mid\text{$\bm{S}\setminus\{X_{k}\}$ blocks every back-door path $X_{k}\dashleftarrow X_{i}$}.\,\}\) |  | 
The bias \(\gamma_{ik\mid\bm{S}\setminus\{X_{k}\}}\) corresponding to each coefficient \(\beta_{ik\mid\bm{S}\setminus\{X_{k}\}}\) in (3.1) is defined as
|  | \[\gamma_{ik\mid\bm{S}\setminus\{X_{k}\}}\coloneq\beta_{ik\mid\bm{S}\setminus\{X_{k}\}}-\tau_{ik\mid do(\bm{S}\setminus\{X_{k}\})},\quad X_{k}\in\bm{S}.\] |  |

[097.md:39562-40949] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
- For application to quantitative analysis strategies in political science, Rohrer (2018) and Glynn and Quinn (2007) give clear introductions to how these methods can be used to motivate strategies for conditioning and adjusting for causal inference. García and Wantchekon (2015) demonstrate how these methods can be used to assess claims of external validity. With a focus on qualitative methods, Waldner (2015) uses causal diagrams to lay out a “completeness standard” for good process tracing. Weller and Barnes (2014) employ graphs to conceptualize the different possible pathways between causal and outcome variables among which qualitative researchers may want to distinguish. Generally, in discussions of qualitative methodology, graphs are used to capture core features of theoretical accounts, but are not developed specifically to ensure a representation of the kind of independence relations implied by structural causal models (notably, what is called the “Markov condition” in the literature). Moreover, efforts to tie these causal graphs to probative observations, as in Waldner (2015), are generally limited to identifying steps in a causal chain that the researcher should seek to observe.↩︎
- See Mosley (2013) for a treatment of complexities around interview research in political science and Evan S. Lieberman (2010) on strategies for historically oriented research.↩︎

[074.md:41165-42557] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
Table 2, I use the example of prior violence in a village by the counterinsurgent as one
key conditioning factor with varying levels (here, high/medium/low). We might imagine
that diﬀerent mechanisms operate under diﬀerent circumstances; a one-time event may have
diﬀerent meaning than repeated violence, and so revenge motives or nationalism may have
more purchase when heavy oppression is used rather than a one-time, possibly accidental,
event. Stratifying our sample along these important covariates before process tracing also
aids in illustrating gaps in our coverage; it may be impossible, for example, to access high
violence areas, placing an important limit on the generalizability of our ﬁndings.
The credibility of our estimates about violence’s eﬀects is also enhanced if we can demon-
strate that this victimization occurred “as if” randomly. For most microlevel studies, the
problem of selection bias looms large. That is, the individuals victimized diﬀer in some im-
portant fashion than non-victims since they were selected by the state for victimization. Some
studies (e.g. Condra and Shapiro, 2012), however, contend that we can assume casualties are
inﬂicted more or less randomly—unlucky individuals are in the “wrong place and time”—and
so we can treat these casualties as unconnected (“plausibly exogenous”) to broader patterns
of war. The beneﬁt, of course, is clear.

[179.md:120-861] Building on Solid Ground: Robust Case Selection in Multi‐Method Research | https://doi.org/10.1111/spsr.12052
The social sciences are currently witnessing a trend toward multi‐method research (MMR). However, many important issues have not been sufficiently addressed so far. The focus of this paper is case selection for process tracing on the basis of regression results, which is the main point of intersection between the two methods. Based on a review, we first show that the current empirical and methodological literature does not fully appreciate the implications of modeling uncertainty and non‐robust quantitative results. The major problem is that non‐robust regression results may lead to invalid choices and faulty inferences. We develop a novel selection procedure that takes these issues into account and improves causal inference inMMR.

[131.md:15478-16603] The Mathematics of Causal Inference | https://ww2.amstat.org/meetings/proceedings/2013/data/assets/handouts/308836_78845.pdf
because it does not block the path X ←W1 ←Z1 →Z3 ←Z2 →W2 →Y .
3Such derivations are illustrated in graphical details in (Pearl, 2009b, p. 87).
5
JSM 2013 - Section on Statistical Education
2519
The intuition behind the back-door criterion is as follows. The back-door paths in the
diagram carry spurious associations from X to Y , while the paths directed along the arrows
from X to Y carry causative associations. Blocking the former paths (by conditioning
on S) ensures that the measured association between X and Y is purely causal, namely,
it correctly represents the target quantity: the causal effect of X on Y . Conditions for
relaxing restriction 1 are given in (Pearl, 2009b, p. 338; Shpitser et al., 2010).
The implication of ﬁnding a sufﬁcient set, S, is that stratifying on S is guaranteed to
remove all confounding bias relative to the causal effect of X on Y . In other words, it
renders the causal effect of X on Y identiﬁable, via the adjustment formula4
P (Y = y|do(X = x)) =
∑
s
P (Y = y|X = x,S = s)P (S = s) (8)
Since all factors on the right-hand side of the equation are estimable (e.g., by regression)

[136.md:96564-98071] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
and Boadu, K. (2003). Pearl”s
d-separation: One more step into causal thinking. Structural Equation Modeling 10 289—
-311.
Hershberger, S. L. (2006). The problem of equivalent structural models. In Structural
equation modeling: A second course (G. R. Hancock and R. O. Mueller, eds.). Information
Age Publishing, Greenwich, CT, 21–25.
Holland, P. (1986). Statistics and causal inference. Journal of the American Statistical
Association 81 945–960.
Holland, P. (1988). Causal inference, path analysis, and recursive structural equations
models. In Sociological Methodology (C. Clogg, ed.). American Sociological Association,
Washington, D.C., 449–484.
Holland, P. (1995). Some reﬂections on Freedman’s critiques. Foundations of Science 1
50–57.
Imai, K., Keele, L. and Yamamoto, T. (2010). Identiﬁcation, inference, and sensitivity
analysis for causal mediation eﬀects. Statistical Science 25 51–71.
Imbens, G. (2010). An economist”s perspective on Shadish (2010) and West and Thoemmes
(2010). Psychological Methods 15 47–55.
Joffe, M. and Green, T. (2009). Related causal frameworks for surrogate outcomes.
Biometrics 65 530–538.
Kelloway, E. (1998). Using LISREL for structural Equation Modeling. Sage, Thousand
Oaks, CA.
Kenny, D. A. and Milan, S. (2012). Identiﬁcation: A nontechnical discussion of a tech-
nical issue. In Handbook of Structural Equation Modeling (R. Hoyle, ed.). Guilford Press,
New York, 145–163.
Kline, R. B. (2012). Assumptions in structural equation modeling. In Handbook of Struc-

[040.md:131391-132795] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
Here, we extend the basic method to a variety of  other 
primary and secondary sources. 
The veil of  ignorance approach provides some prac-
tical steps for making process tracing more rigorous and 
transparent. A core idea is to use a veil of  ignorance to 
address potential bias in selection and coding of  data for 
building and testing causal theories. We have explained 
how this entails introducing a more explicit division 
of  roles within the research process between a lead re-
searcher and research assistants delegated blindfolded 
responsibility for aspects of  data selection and coding. 
Looking at the eleven criteria for good process trac-
ing discussed above, the veil of  ignorance approach ap-
pears to have significant promise. It deals quite effec-
tively with a majority of  the listed criteria, and those it 
does not address reside in what we call the integration 
phase, where “clues” or Lego building blocks are as-
sessed, weighted, and combined. But the veil of  igno-
rance methodology assures that these bits of  evidence 
have been extracted through a process that reduces bias. 
That process rests on separating these two crucial steps 
in the process tracing exercise: The causal claims “raw 
data,” and their integration into an assessment of  postu-
lated causal mechanisms. 
Figure 3: VoiPT in the Research Triad: Generalization Issues
Case	study
Causal	mechanism:

[028.md:59460-60765] Bayesian Nested Analysis | https://osf.io/download/fjk5v
a non-signiﬁcant estimate for the main variable that we could use for illustration.
24
Figure 5: Prior and posterior distributions for degree of rule
bias.44 Process tracing could focus on this and other identiﬁcation assumptions to validate the
adjustment set or suggest how to correct it (Lieberman 2005, 442; Seawright 2016, chapter 3).
Second and building on what we discussed in Section 4.2, the share of customary court
cases as the measure for ’degree of indirect rule’ might exhibit non-systematic and systematic
measurement error. When we factor in these limitations, we ﬁnd it appropriate to update the
low prior p(MNEG) to a moderately high level. This level is high enough to justify a strong
focus on the negative mechanism in process tracing and to largely follow the template of a
44Lange (2009, 50-51) concludes that the two variables measure diﬀerent concepts because they are only
moderately related. The evidence of a moderate relation is compatible with post-treatment bias.
25
model-testing small-n analysis.
For the classiﬁcation of cases in stage 4, we calculate 1,000 predicted outcome values and
derive the 90% prediction interval (PI) for each case.45 Figure 6 plots the mean predicted
values and 90% PIs against the observed outcomes. The plot shows that 35 cases are classiﬁed

[088.md:33840-35229] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
On the other hand, it is likely that even if study planning was done without DAGs, using them to reason about bias in the analysis stage can still be valuable in improving causal inferences and reducing bias.
When deciding which variables to include in a statistical model (that is, which variable to control for), there is a frequent appeal to include more rather than fewer third variables (Spector & Brannick, 2010). This applies in particular to observational research and is due to the—occasionally mistaken—assumption that with each covariate included, any bias potentially stemming from this variable is, in a way, cleaned out from the resulting estimate. Implicitly, this further assumes that controlling cannot do harm but only good. This unprincipled, overeager approach, sometimes called garbage-can regression (Achen, 2005), was already criticized by Meehl (1970), and its fallibility is apparent given the graphical causal inference framework presented here (Lee, 2012; Pearl, 2009; Rohrer, 2018). As shown, covariates can indeed eliminate confounding but can also bring trouble if they lead to overcontrol (blocking a mediator) or endogenous selection bias (controlling for a collider).
Put succinctly, there are good controls and bad controls, as well as some more ambiguous ones (Cinelli et al., 2021), and all can be directly derived from the graphical formalism of DAGs.

[040.md:103798-105126] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
the two are completely fused: The same researcher de-
Symposium:
Authors meet Critics— 
Veil of ignorance Process Tracing
Qualitative & 
Multi-Method 
Research
Qualitative and Multi-Method Research | 19
termines the sources, examines them for causal informa-
tion, and then integrates the findings for the purpose of  
causal inference. The reference to “veils of  ignorance” 
arises from a division of  labor that allows a research as-
sistant to carry out key data selection and coding tasks 
without knowledge of  the theories, hypotheses, and 
mechanisms being tested by the principal. The result 
is less risk of  bias arising from priors. This disciplining 
function is similar in some respects to procedures ad-
vanced by Bayesian approaches to process tracing (e.g., 
Fairfield and Charman 2017, 2019). 
This division of  labor is encapsulated in Figure 1, 
which sets out the proposed workflow sequence. As can 
be seen, it distinguishes clearly between research roles, 
with the role of  the principal researcher (PR) on the 
left and the role of  research assistant (RA) on the right. 
The main role of  the PA on the left (Boxes 1 to 5) is to 
choose and theoretically frame the case study and use 
findings to build understanding of  the causal processes 
revealed. In addition, the PR identifies possible sources

[142.md:19045-20485] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
• Under what conditions can we estimate the query 
(e.g., P(y | x)) from P(v | S = 1)).  
THE  GENERAL  SELECTION 
BIAS  PROBLEM 
Input:  An augmented causal graph, describing a 
hypothesized selection process 
  
53 
Z2 
W2 
W3 
X 
Y 
Z3 
Z1 
T1 
S 
Z2 
W2 
W3 
X 
Y 
Z3 
Z1 
T1 
S 
THE  SELECTION  BIAS  PROBLEM 
•  Selection bias, caused by preferential exclusion 
of samples from the data, is a major obstacle to 
valid causal and statistical inferences;  
  
 
 
 
 
 
  
5
4 
Z2 
W2 
W3 
X 
Y 
Z3 
Z1 
T1 
S 
Z2 
W2 
W3 
X 
Y 
Z3 
Z1 
T1 
S 
 
 
 
 
 
 
  
 
 
 
  
 
   
• Under what conditions can we estimate the query 
(e.g., P(y | x)) from P(v | S = 1).  
19 
55 
RECOVERING  FROM   
SELECTION  BIAS  
Theorem: Q = P(y | x) is recoverable from selection  
biased data if and only if (S ⫫ Y | X)G. 
P(y | x) is not recoverable. P(y | x) is recoverable. 
X  Y X  Y 
S  S  
Question: Under what conditions can we estimate the 
distribution P(y | x) from P(v | S =1).  
56 
Z1 
W1 
T1 
X 
W3 
W2 
Z3 
Z2 
Y 
S 
Estimate Q = P(y | x) from selection biased data 
Q is not recoverable by the previous theorem… 
      but what if P(W1, W2) is available? 
SELECTION  WITH 
EXTERNAL  INFORMATION 
               yes 
                  no 
Theorem. P(y | x) is recoverable if there is a set C such 
that  (Y ⫫ S | C, X) holds in G and P(C, X) is estimable.    
Moreover,     
57 
RECOVERABILITY  
WITH  EXTERNAL  INFORMATION 
C = {W1, W2}?

[040.md:110676-112117] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
causal claims and stories of  change, and to confront the 
prior theory underpinning the project intervention and 
experimental or other quantitative evaluations. Where 
possible, QuIP data collection entails “blindfolding” 
both field interviewers and interviewees from knowledge 
of  this prior theory and empirical work. In particular, 
interviewers are not briefed about the theory, hypoth-
esis or precise causal mechanism being tested, and are 
informed only about the outcomes of  interest. 
The QuIP experience prompted us to review how 
blindfolding or veils of  ignorance might be used to im-
prove the credibility of  process tracing. In this paper we 
identify at least two other opportunities for the veiling 
approach. First, there is the formal process of  selecting 
sources of  evidence from a wider set of  possible sources 
(Step 3 in Figure 1). Rigor here entails full transparency 
about selection criteria and procedures to avoid cher-
ry-picking those sources most favorable to a particular 
theory or causal mechanism. Second, bias can be re-
duced by delegating the task of  identifying causal claims 
embedded in selected sources (Step 5 in Figure 1) to a 
research assistant without knowledge of  the principal re-
searcher’s favored theories. 
As an ongoing example, we discuss how the veil of  
ignorance procedure might be used for selecting and 
coding secondary sources in the construction of  case 
studies.

[032.md:20405-21958] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
In Shadish, Cook, and Campbell (Reference Shadish, Cook and Campbell2002, 156), for example, the “elements of a design” consist of “assignment, measurement, comparison groups and treatments,” a definition that does not include questions of interest or estimation strategies. In some instances, quantitative researchers do present multiple elements of research design. Gerber and Green (Reference Gerber and Green2012), for example, examine data-generating models, estimands, assignment and sampling strategies, and estimators for use in experimental causal inference; and Shadish, Cook, and Campbell (Reference Shadish, Cook and Campbell2002) and Dunning (Reference Dunning2012) similarly describe the various aspects of designing quasi-experimental research and exploiting natural experiments.
In contrast, a number of qualitative treatments focus on integrating the many stages of a research design, from theory generation, to case selection, measurement, and inference. In an influential book on mixed method research design for comparative politics, for example, Geddes (Reference Geddes2003) articulates the links between theory formation (M), research question formulation (I), case selection and coding strategies (D), and strategies for case comparison and inference (A). King, Keohane, and Verba (Reference King, Keohane and Verba1994) and the ensuing discussion in Brady and Collier (Reference Brady and Collier2010) highlight how alternative qualitative strategies present tradeoffs in terms of diagnosands such as bias and generalizability.

[088.md:55996-57509] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Educational Technology Research and Development, 68(4), 1991–2001.
- Richardson, T. G., Smith, D. G., & Munafò, M. R. (2019). Conditioning on a collider may induce spurious associations: Do the results of Gale et al. (2017) support a health-protective effect of neuroticism in population subgroups? Psychological Science, 30(4), 629–632.
- Rohrer, J. M. (2018). Thinking clearly about correlations and causation: Graphical causal models for observational data. Advances in Methods and Practices in Psychological Science, 1(1), 27–42.
- Salomon, G. (1991). Transcending the qualitative-quantitative debate: The analytic and systemic approaches to educational research. Educational Researcher, 20(6), 10–18.
- Spector, P. E., & Brannick, M. T. (2010). Common method issues: An introduction to the feature topic in organizational research methods. Organizational Research Methods, 13(3), 403–406.
- Spector, J. M. (2020). Remarks on progress in educational technology. Educational Technology Research and Development, 68, 833–836.
- Steiner, P. M., Cook, T. D., & Shadish, W. R. (2011). On the importance of reliable covariate measurement in selection bias adjustments using propensity scores. Journal of Educational and Behavioral Statistics, 36(2), 213–236.
- Teo, T., Tsai, L. T., & Yang, C. C. (2013). Applying structural equation modeling (SEM) in educational research: An introduction. In Application of structural equation modeling in educational research and practice (pp. 1–21). Brill.
- VanderWeele, T. J.

[018.md:13245-14598] Combining process tracing and synthetic control method: Bridging two ways for making causal inference in case studies | https://irvapp.fbk.eu/wp-content/uploads/2021/02/WP_IRVAPP_2021-01.pdf
4 
 
trajectories for the actual and the synthetic unit best resemble each other in the pre-treatment period 
(i.e. prior to the occurrence of the event of interest)6. Accordingly, the resulting synthetic control unit 
can best reproduce the characteristics of the actual case in the pre-treatment period.  
In this way, SC not only facilitates comparative case studies based on Mill's method of difference, 
but also permits the reproduction of suitable counterfactuals: the evolution of the outcome variable 
for the synthetic control unit in the post-treatment period coincides with what would have occurred 
in the absence of the event under examination. In view of this, the estimation of the effect of that 
event is computed as the difference between the values for the outcome variable of the treated unit 
and the values of the variable outcome for the synthetic control unit in the treatment period, i.e. since 
the occurrence of the event under scrutiny (Abadie et al. 2010; 2015)7.  
The logic behind SCM can be better clarified by reference to its original application by Abadie and 
Gardeazabal (2003) in estimating the economic impact of the terrorist conflict in the Basque Country. 
In that study, the treated unit was the Basque Country since 1968, when ETA claimed its first victim. 
The outcome was measured via real per capita GDP.

[107.md:42250-43689] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
For application to quantitative analysis strategies in political science, Rohrer (2018) and Glynn and Quinn (2007) give clear introductions to how these methods can be used to motivate strategies for conditioning and adjusting for causal inference. García and Wantchekon (2015) demonstrate how these methods can be used to assess claims of external validity. With a focus on qualitative methods, Waldner (2015) uses causal diagrams to lay out a “completeness standard” for good process tracing. Weller and Barnes (2014) employ graphs to conceptualize the different possible pathways between causal and outcome variables among which qualitative researchers may want to distinguish. Generally, in discussions of qualitative methodology, graphs are used to capture core features of theoretical accounts, but are not developed specifically to ensure a representation of the kind of independence relations implied by structural causal models (notably, what is called the “Markov condition” in the literature). Moreover, efforts to tie these causal graphs to probative observations, as in Waldner (2015), are generally limited to identifying steps in a causal chain that the researcher should seek to observe.
11
1 Introduction
can help researchers assess, a priori, the relative expected informativeness of different evidentiary and case-selection strategies, conditional on how they think the world works and the question they want to answer.

[136.md:86133-87594] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
This fusion problem has received enor-
mous attention in the health and social sciences, where it is typically handled inadequately
by a statistical method called “meta analysis” which “averages out” diﬀerences instead of
rectifying them.
Using multiple “selection diagrams” to encode commonalities among studies, Bareinboim
and Pearl (2013) “synthesized” an estimator that is guaranteed to provide unbiased estimate
of the desired quantity based on information that each study share with the target environ-
ment. Remarkably, a consistent estimator may be constructed from multiple sources even in
cases where it is not constructible from any one source in isolation.
Another problem that falls under the Data Fusion umbrella is that of “Selection Bias”
(Bareinboim et al., 2014), which requires a generalization from a subpopulation selected for
a study to the population at large, the target of the intended policy.
Selection bias is induced by preferential selection of units for data analysis, usually gov-
erned by unknown factors including treatment, outcome, and their consequences, and rep-
resents a major obstacle to valid causal and statistical inferences. It cannot be removed
by randomized experiments and can rarely be detected in either experimental or observa-
tional studies. For instance, subjects reccruited for a medical trial are typically motivated
by ﬁnancial incentives or expectations to beneﬁt from the treatment. Since the sample no

[006.md:18966-20088] Process Tracing—Towards a New Research Agenda | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/APSAAnnualConvention-CheckelPaper.0921.pdf
For process tracing as method, this should translate to an equal or greater amount of training 
on within-process-tracing methods as on data analysis (set theory, Bayesianism). 
 Beyond training on these various methods, process tracers are also in a position to 
contribute to their further development.  Consider interviews.  For many students of process 
tracing, they are a key method for accessing data on the mechanisms in their account (Wood 
2003; Pouliot 2010; Pouliot 2015).  Yet for interviews as qualitative method, there are 
unresolved questions of how to deal with the bias an interviewer inevitably introduces to her 
interaction with an interviewee.  Positivists refer to this as interviewer effects, while 
interpretivists talk about negotiating one’s positionality in the interview (on positionality, see 
below). 
 The methods literature, however, is not clear on how one compensates or controls for 
this source of bias.  Positivists – in a very positivist way – basically ‘solve’ the problem by 
asking for more data: increase your interview pool (Mosley 2013, 12-13).  Interpretivists, 
 
Page | 9

[040.md:235458-236966] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
” American Political Science Review 106, no. 3 (August): 495-516.
Isacoff, Jonathan B. 2005. “Writing the Arab-Israeli Conflict: Historical Bias and the Use of  History in Political Science.” Perspec-
tives on Politics 3, no. 1 (March): 71-88.
Levy, Jack S. 1990/91. “Preferences, Constraints, and Choices in July 1914.” International Security 15, no. 3 (Winter): 151-186.
Levy, Jack S. 2007. “The Role of  Necessary Conditions in the Outbreak of  World War I.” In  Explaining War and Peace: Case Studies 
and Necessary Condition Counterfactuals, edited by Gary Goertz and Jack S. Levy, 47-84. London: Routledge.
Lustick, Ian.  1996. “History, Historiography, and Political Science: Multiple Historical Records and the Problem of  Selection 
Bias.” American Political Science Review 90, no. 3 (September): 605-618.
Mahoney, James. 2010. Colonialism and Postcolonial Development: Spanish America in Comparative Perspective. New York: Cambridge 
University Press.
Mahoney, James, and Celso M. Villegas. 2007. “Historical Enquiry and Comparative Politics.” In Oxford Handbook of  Comparative 
Politics, edited by Carles Boix and Susan C. Stokes, 73-89. Oxford: Oxford University Press.
44 | Authors meet Critics—Veil of ignorance Process Tracing
Morvacsik, Andrew. 2014. “Transparency: The Revolution in Qualitative Research.” PS: Political Science and Politics 47, no. 1 (Jan-
uary): 48-53.
Thies, Cameron G. 2002. “A Pragmatic Guide to Qualitative Historical Analysis in the Study of  International Relations.

[028.md:50435-51754] Bayesian Nested Analysis | https://osf.io/download/fjk5v
outcome values. Two cases that strongly diﬀer in the outcome should also strongly diﬀer in
the values on the cause that is to be determined in exploratory process tracing. Following the
proportionality assumption, the unknown cause should be easier to detect for cases that are
diverse on Y because they are also likely to strongly diﬀer in their process observations and
produce larger likelihood ratios. We leave the illustration of case classiﬁcation and selection
for the following section, in which BNA is applied to the quantitative analysis in Lange (2009,
chapter 3).
In the following section, we illustrate the quantitative element and nesting as the hallmarks
36The case selection procedure could also be adapted to the analysis of causal heterogeneity (Hertog 2021) or
pathway cases (Weller & Barnes 2016).
37Lieberman (2005, 444) proposes the choice of cases covering a range of scores on X to test whether the same
mechanism is present for low, medium and high values. This is a valuable idea, but diﬀers from a diverse-case
strategy.
21
of nested analysis with our leading example. The purpose of the section is to show how the
ﬁrst stages of BNA can be implemented and in what way the results of BNA and FNA diﬀer
in one selected example. We do not intend to make a theoretical or empirical contribution

[045.md:44009-45424] Congres AFSP Toulouse 2007 | http://www.afsp.msh-paris.fr/congres2007/tablesrondes/textes/tr1sess1goertz.pdf
cases based on their value on the dependent variable can bias ﬁndings in statistical research
(e.g., Heckman 1976). Quantitative researchers therefore ideally try to choose populations
of cases through random selection on independent variables.
These basic differences to case selection have stimulated debate across the two tradi-
tions. In the late 1980s and early 1990s, Achen and Snidal (1989) and Geddes (1991)
criticized qualitative research designs on the subject of selecting on the dependent variable.
This foreshadowed King, Keohane, and Verba’s (1994) well-known discussion of the is-
sue, which was especially critical of research designs that lack variance on the dependent
variable (i.e., “no variance designs”). By the late 1990s, a number of scholars responded
to these criticisms. Regarding no variance designs, methodologists pointed out that if the
hypothesis under consideration postulates necessary causes, as is common in qualitative re-
search, the design is appropriate (e.g., Dion 1998; Ragin 2000; Harvey 2003; Braumoeller
and Goertz 2000).13 Likewise, other methodologists (e.g., Collier, Mahoney, and Seawright
2004) insisted that within-case analysis, which relies on causal-process observations (dis-
cussed below), provides substantial leverage for causal inference even when the N equals 1.
Nevertheless, in many research designs, qualitative scholars include negative outcome cases

[074.md:14698-16065] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
) due to practical limitations or ethical
5
concerns.
I take the Rubin Causal Model (RCM), which emphasizes the need for counterfactual
reasoning to measure causal eﬀects, as an initial point of departure (Rubin, 2006, Rosenbaum
2010, see also Evangelista, this volume). The intuition here is a simple one: every unit—be it
a village, province, or state—has a diﬀerent potential outcome depending on its assignment
to a particular treatment. Since we cannot by deﬁnition observe all outcomes in the same
unit, we must engage in counterfactual reasoning to supply the match (or control) for the unit
where an outcome was unobserved. The more similar the control and treated observations
along the values of their independent variables, the greater the conﬁdence we have in our
estimates of the treatments causal eﬀects.
The comparative nature of the RCM framework strengthens inferences from process trac-
ing in several ways. By matching treated and control observations, the number of possible
alternative explanations is reduced, simplifying the task of process tracing since some (ide-
ally all but one, but hopefully many or even most) mechanisms are being held constant by
a research design that pairs cases that have similar values on independent variables. Process
tracing can then be used to assess whether the treatment variable and the variables that could

[101.md:37482-38965] Improving Quality and Rigour with Bayesian Theory-Based ... | https://eba.se/app/uploads/2021/10/EBA-report-2021_03_webb_tillganp.pdf
5 Credibility of statements / findings / theories also depends on the quality / 
credibility of the data used to make such statements, but that’s equally true for 
qualitative and quantitative methods so this factor does not penalise one group 
of methods more than the other. 
17 
findings of qualitative research because the researchers do not assign 
a formal level of confidence to them: unlike statistical inference that 
uses p-values and 90%, 95%, and 99% confidence levels (linked to 
sample quality and size and estimated through automatic and 
repeatable procedures), qualitative findings are presumed to be 
correct on the basis of loosely structured linkages with data, in a 
process where confidence is essentially never formally estimated. In 
addition, for causal statements, credibility is enhanced because 
confounding factors can be controlled with established protocols 
(Farrington, Gottfredson, Sherman, & Welsh, 2002; Gertler, 
Martinez, Premand, Rawlings, & Vermeerch, 2011; Treasury, 2011).  
Software for the analysis of qualitative data is commonly used to 
develop or confirm theory but it still falls short of assigning a formal 
value to empirical evidence for a given theory or more generally 
estimating formal confidence levels. This makes it difficult to 
compare different theories, particularly in those common, 
ambiguous situations where theories are not mutually exclusive. 
Qualitative researchers and evaluators use a variety of arguments to

[134.md:19698-21499] References | https://doi.org/10.1017/9781009307154.011
1177/0049124113481341CrossRefGoogle Scholar
Schneider, Carsten Q., and Rohlfing, Ingo. 2016. Case Studies Nested in Fuzzy-Set QCA on Sufficiency: Formalizing Case Selection and Causal Inference. Sociological Methods & Research, 45(3), 526–568.10.1177/0049124114532446CrossRefGoogle Scholar
Schneider, Carsten Q., and Rohlfing, Ingo. 2019. Set-Theoretic Multimethod Research: The Role of Test Corridors and Conjunctions for Case Selection. Swiss Political Science Review, 25(3), 253–275.10.1111/spsr.12382CrossRefGoogle Scholar
Schneider, Carsten Q., and Wagemann, Claudius. 2006. Reducing Complexity in Qualitative Comparative Analysis (QCA): Remote and Proximate Factors and the Consolidation of Democracy. European Journal of Political Research, 45(5), 751–786.10.1111/j.1475-6765.2006.00635.xCrossRefGoogle Scholar
Schneider, Carsten Q., and Wagemann, Claudius. 2010. Standards of Good Practice in Qualitative Comparative Analysis (QCA) and Fuzzy-Sets. Comparative Sociology, 9(3), 397–418.10.1163/156913210X12493538729793CrossRefGoogle Scholar
Schneider, Carsten Q., and Wagemann, Claudius. 2012. Set-Theoretic Methods for the Social Sciences: A Guide to Qualitative Comparative Analysis. Cambridge: Cambridge University Press.10.1017/CBO9781139004244CrossRefGoogle Scholar
Schneider, Martin R., Schulze-Bentrop, Conrad, and Paunescu, Mihai. 2010. Mapping the Institutional Capital of High-Tech Firms: A Fuzzy-Set Analysis of Capitalist Variety and Export Performance. Journal of International Business Studies, 41(2), 246–266.10.1057/jibs.2009.36CrossRefGoogle Scholar
Seawright, Jason. 2016. Multi-Method Social Science. Combining Qualitative and Quantitative Tools. Cambridge: Cambridge University Press.10.1017/CBO9781316160831CrossRefGoogle Scholar
Seawright, Jason, and Gerring, John. 2008.

[048.md:26379-27576] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
access to and are not able to directly observe causal mechanisms. Some proponents of 
mechanisms take a different view, arguing that they are at least somewhat observable. 
Hedstroem and Ylikoski, for example, critique Mahoney for the view that mechanisms are 
unobservable, and draw an analogy to our ability to observe the inner workings of an auto engine 
(Hedstroem and Ylikoski, 2010: 50–51; Mahoney, 2001). 
Such critiques, however, miss the more fundamental point that causal mechanisms are in 
some sense ultimately unobservable. We do not get to observe causality – we make inferences 
about it. Moreover, we cannot unproblematically observe many mechanisms at lower levels of 
analysis – brain waves, neurons, atoms, etc. Rather, we rely on potentially fallible instruments of 
observation (brain scans, microscopes) and theories about how they work. We may be able to 
                                                           
2 We do not address a fourth issue – the difference between causal mechanisms and theories or hypotheses – as this 
has been treated elsewhere. Hedstroem and Ylikoski, 2010: 54-55, for example. 
 
Simons Papers in Security and Development No. 21/2012    14

[006.md:11529-13551] Process Tracing—Towards a New Research Agenda | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/APSAAnnualConvention-CheckelPaper.0921.pdf
which values can be assigned.  This was a limitation recognized early in the debate (Bennett 
2015, 276), but has since been forgotten.4 
 Third, applying Bayesian logic and its accompanying mathematical formulas requires 
the assignment of estimated probabilities on the prior likelihood a theory is true as well as the 
likelihood of finding evidence (in two different ways).  Bayesian analysis is impossible 
without these three estimated probabilities, which are derived in a subjective manner lacking 
any transparency. 
 Bayesian process tracers are aware of this problem (Bennett 2015, 280-81), but it is 
not clear how one fixes it.  Maybe we need a transparency index – similar to the one used in 
active citation (Moravscik 2010) - where a researcher explains what data she drew upon to fix 
a certain probability, assuring us that cognitive bias played no role, and that she did not 
cherry pick the data to get a probability that will make her favored theory work.  I am being 
facetious here, but the lack of attention to how estimated probabilities are assigned simply 
pushes to a deeper level the transparency challenges that process tracing faces. 
 Fourth, much of the application of Bayesianism to date has been to process-tracing 
greatest hits, especially Wood (2003) and Tannenwald (2007).  Yet, none of Bayesians who 
replicate Wood or Tannenwald demonstrates where the Bayesian approach improves the 
process tracing.  As Zaks argues, ‘Wood and Tannenwald are excellent data collectors, 
analyzers, and writers - skills that consistently prove to be the most central assets to good 
(and transparent) process tracing. Until Bayesian proponents can demonstrate where their 
method reveals new conclusions or more nuanced inferences, the costs of adoption will 
continue to outweigh the benefits’ (Zaks 2021, 71). 
 In sum, the jury is still out on the utility of Bayesian process tracing.  The critics have 
raised serious questions, but these individuals are few in number - Zaks, Checkel, but who

[101.md:33756-35649] Improving Quality and Rigour with Bayesian Theory-Based ... | https://eba.se/app/uploads/2021/10/EBA-report-2021_03_webb_tillganp.pdf
3 http://www.tonyohagan.co.uk/shelf/ 
15 
Process Tracing or Contribution Analysis; and commissioners 
wishing to gain a better understanding of what this process entails so 
that they can improve procurement and follow up. 
The report is structured as follows. The introductory chapter covers 
quality and explains which quality dimensions are relevant for this 
method. It also tackles the idea of theory-based evaluation and its 
several variants, along with some of the main weaknesses and 
critiques. The second chapter is theoretical and covers the basic 
notions of diagnosis in evaluation – what it is useful for and how the 
Bayes formula relates to it; the relation between qualitative and 
quantitative confidence, the confusion matrix, how to measure 
probative value and how to represent and categorise empirical 
observations, including visually on a chart. There is also a reference 
to Van Evera’s metaphors that have become famous as Process 
Tracing tests (Smoking Gun, Hoop test, etc). The third chapter 
discusses the application of the method in practice, using several 
examples from evaluations of policy influence, forestry policy, 
energy policy, and public health. It is structured in three parts, one 
for each application step: developing a testable theory, designing data 
collection and assessing evidence strength, and updating confidence 
estimating probabilities. The concluding remarks are followed by an 
annex written for commissioners presenting the method’s benefits 
from a commissioner’s perspective as well as requirements and 
typical challenges. 
1.1 Quality in research and evaluation 
Systems of quality assessment in research and evaluation4 focus on a 
number of key quality dimensions (Andrew & Halcomb, 2009; 
Bryman, 2012; DFID, 2014; Lincoln & Guba, 1985; Sale & Brazil, 
2004), out of which we can single out at least seven (Befani, 2020):

[006.md:48762-49986] Process Tracing—Towards a New Research Agenda | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/APSAAnnualConvention-CheckelPaper.0921.pdf
Routledge. 
Parkinson, Sarah and Elisabeth J. Wood. 2015. “Transparency in Intensive Research on 
Violence: Ethical Dilemmas and Unforeseen Consequences.” Qualitative & Multi-
Method Research: Newsletter of the American Political Science Association 
Organized Section for Qualitative and Multi-Method Research 13/1: 22-27. 
Pouliot, Vincent. 2007. “‘Sobjectivism’: Toward a Constructivist Methodology.” 
International Studies Quarterly 51/2: 359-384. 
-------. 2008. “The Logic of Practicality: A Theory of Practice of Security Communities.” 
International Organization 62/2: 257-288. 
-------. 2010. International Security in Practice: The Politics of NATO-Russia Diplomacy. 
Cambridge: Cambridge University Press. 
-------. 2015. “Practice Tracing.” In Andrew Bennett and Jeffrey T. Checkel. Editors. Process 
Tracing: From Metaphor to Analytic Tool. Cambridge: Cambridge University Press - 
Chapter 9. 
Robinson, Corey. 2017. “Tracing and Explaining Securitization: Social Mechanisms, Process 
Tracing and the Securitization of Irregular Migration.” Security Dialogue 48/6: 505-
523. 
Samii, Cyrus. 2016. “Causal Empiricism in Quantitative Research (Review Essay).” The 
Journal of Politics 78/3: 941-955. 
 
Page | 22

[075.md:40786-42167] Explicit Bayesian Analysis for Process Tracing | http://cpd.berkeley.edu/wp-content/uploads/2018/02/CPC_Fairfield_article.pdf
% 
""!%%%   
!

	

"	
!#"""  " !#!$"
""!%%%   " !
""! 

	
not arrive at the same posterior probabilities upon analyzing the evidence in a di￿erent order, we
have made a mistake somewhere in our reasoning that needs to be corrected.
Because we are free to consider the evidence in any order, we can look for sequences that
facilitate conditioning on previously incorporated evidence when assessing likelihoods. Placing
strongly discriminating evidence last can preclude having to condition other pieces of evidence
on the conjunction of a hypothesis and an observation that is extremely implausible under
that hypothesis—a di￿icult mental exercise that requires imagining very surprising flukes or
coincidences. Incorporating highly decisive evidence last can also obviate careful conditioning on
previous evidence, because the likelihood ratios will be extremely large regardless. On the other
hand, if the evidence is decisive enough, we could incorporate it first and be done, since additional
evidence will contribute only marginally to our posteriors.￿￿
￿.￿Logarithmic scales for probabilities
Whereas most research on Bayesian process tracing assigns values to probabilities on essentially

[107.md:33162-34333] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model and, in turn, a query. While the apparatus that we present is formal, the approach – in asking how pieces of evidence drawn from different parts of a process map onto a base of theoretical knowledge – is arguably most closely connected to process tracing in its core logic.
6
A small number of exceptions stand out. In the approach suggested by Gordon and Smith (2004), for instance, available expert (possibly imperfect) knowledge regarding the operative causal mechanisms for a small number of cases can be used to anchor the statistical estimation procedure in a large-N study. Western and Jackman (1994) propose a Bayesian approach in which qualitative information shapes subjective priors that in turn affect inferences from quantitative data.

[107.md:295326-296612] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
Thus, we might begin with a formal specification like that in Figure 6.7 but with initial uncertainty about player rationality, optimizing behavior, and equilibrium selection. This theory nests Nash but does not presume the theory to be a valid description of processes in the world. Combined with data, however, we shift to a more refined theory that might select Nash from the lower level model. Finally, we can apply the ideas of Section 6.2 to formal theories and ask: Is the theory useful? For instance, does data on player rationality help us better understand the relationship between game structure and welfare?
Part II Model-Based Causal Inference
7
Process Tracing with Causal Models
We show how process tracing can be implemented within a causal-model framework. The chapter outlines a model-based procedure for drawing case-level inferences from within-case evidence. We also show how a key result from the causal-models literature provides a condition for when the observation of a node in a causal model (a “clue”) may be (or certainly will not be) informative, and we extract a set of implications for processtracing strategies. We now show how we can use causal models to address the kinds of problems of causal inference that social scientists frequently grapple with.

[125.md:52408-53443] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
paths in the diagram carry spurious associations from X to Y , while the paths
directed along the arrows from X to Y carry causative associations. Blocking
the former paths (by conditioning on S) ensures that the measured association
between X and Y is purely causative, namely, it correctly represents the target
quantity: the causal eﬀect of X on Y . The reason for excluding descendants of
X (e.g., W3 or any of its descendants) is given in (Pearl, 2009a, p. 338–41).
Formally, the implication of ﬁnding an admissible set S is that, stratifying on
S is guaranteed to remove all confounding bias relative the causal eﬀect of X
on Y . In other words, the risk diﬀerence in each stratum of S gives the correct
causal eﬀect in that stratum. In the binary case, for example, the risk diﬀerence
in stratum s of S is given by
P (Y = 1|X = 1, S = s) − P (Y = 1|X = 0, S = s)
J. Pearl/Causal inference in statistics 115
while the causal eﬀect (of X on Y ) at that stratum is given by
P (Y = 1|do(X = 1), S = s) − P (Y = 1|do(X = 0), S = s).

[063.md:66025-67388] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
Humphreys and Jacobs argue that the core logic of their approach is most closely connected to PT and Bayesian inference, and they maintain that formally representing theories as DAGs helps guide methodological choices in both PT and quantitative analysis in ways that modify some traditional advice about how to carry out PT. Contrary to some earlier advice on case selection, for example, they argue that model-based inference demonstrates that for many inferential purposes “on the regression line” cases, or cases in which the outcome of interest occurred, are not necessarily the most informative. Optimal case selection, in their view, depends on the population distribution of different kinds of cases and the probative value of the available evidence. They also argue that the focus on intervening causal chains (mediators) in PT can sometimes be less productive than examining moderating conditions (moderators). Finally, DAGs can inform choices in multimethod work between breadth (how many cases to study) and depth (how intensively to study individual cases).
More generally, Humphreys and Jacobs argue that their approach dissolves the usual distinctions between qualitative and quantitative research, and that it can address and integrate case level and population level queries.
8.6 Conclusions
PT methods have many uses and comparative advantages.

[032.md:97821-99238] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
Diagnosands such as bias can then be assessed relative to a true estimand of zero. This approach will not work for diagnosands like power or the Type-S rate. Second, set a series of potential outcomes functions that correspond to competing theories. This approach enables the researcher to judge whether the design yields answers that help adjudicate between the theories.
I Estimands. The estimand function creates a summary of potential outcomes. In principle, the estimand function can also take realizations of assignments as arguments, in order to calculate post-treatment estimands. Below, the estimand is the Average Treatment Effect, or the average difference between treated and untreated potential outcomes.
estimand <- declare_estimand(ATE = mean(Y_Z_1 − Y_Z_0))
D(1) The sampling strategy. Defines the distribution over possible samples for which outcomes are measured, p S.
In the example below each unit generated by P(U) is sampled with 10% probability. Again sampling describes a sampling strategy and not an actual sample.
sampling <- declare_sampling(n = 100)
D(2) The treatment assignment strategy. Defines the strategy for assigning variables under the notional control of researchers. In this example each sampled unit is assigned to treatment independently with probability 0.5. In designs in which the sampling process or the assignment process are in the control of researchers, p z is known.

[018.md:35580-37109] Combining process tracing and synthetic control method: Bridging two ways for making causal inference in case studies | https://irvapp.fbk.eu/wp-content/uploads/2021/02/WP_IRVAPP_2021-01.pdf
Furthermore, if PT analysis can supplement the SC method in identifying causal mechanism, that 
identification can be strengthened by providing causes-of-effect accounts for the comparison units of 
the case of interest too. In other words, one may perform what Tarrow (2010) calls ‘dual-process 
tracing’ in order to trace and then contrast causal mechanisms of treated and comparison units. This 
would, moreover, make PT more compatible with SC logic. In fact, although processes would be 
traced for these units in accordance with within-case logic, a between-case analysis would be also 
carried out for them. Clearly, the selection of comparison units is, in this case, ensured by the 
transparency of the SC method – i.e.  the explicit contribution of each potential comparison unit in 
constructing the synthetic unit. As Abadie et al (2015: 508) themselves note, by explicitly specifying 
the set of units that are used for comparison, the SC method does not preclude but facilitates detailed 
qualitative analysis and comparison between the case of interest and the set of comparison units 
selected by the SC method.  
Accordingly, since the synthetic Basque Country was constructed as a weighted average of Catalonia 
and Madrid (see section 2), the socio-economic processes that occurred in these two regions during 
1968-1997 period (i.e. the treatment period for Basque Country) may be traced and then contrasted 
with the corresponding processes for Basque Country. Specifically, given that these two regions did

[042.md:123866-125405] and Contemporary Political Science | https://www.qmmrpublication.com/_files/ugd/7e043e_0cfb20e039a04476a423fbd1766f00db.pdf
, the degree of  confidence in causal 
inferences). At the same time, all experimental studies are 
“context-dependent” and, thus, “the generalizability of  
experimental effects is always at issue” (Shadish, Cook, 
and Campbell 2002, 5). In this sense, scholars regularly 
consider experiments low in external validity (i.e., the 
degree of  generality of  the causal inferences drawn) and 
encourage us to “be cautious about the conclusions that 
can be drawn from experimental methods” (Hall 2012, 
44; see also Deaton 2010 426; Fukuyama 2013, 93; Thelen 
and Mahoney 2015, 11).2 Indeed, while experiments are 
very capable of  dealing with the fundamental problem 
of  causal inference, they are less equipped to tackle the 
fundamental issue of  external validity.
Experimental researchers are increasingly aware of  
these criticisms. Since the early 2000s, experimenters 
noticed a “near obsession” with external validity 
issues “to dismiss experiments” (McDermott 2002, 
334). Over time, these researchers developed different 
empirical strategies for dealing with these issues, to 
the point that concerns about external validity have 
become a constitutive feature of  the most recent wave 
of  experimental research (Druckman and Green 2021; 
see also Kam and Trussler 2017, 791). However, new 
advances in experimental political science for enhancing 
the level of  external validity are overwhelmingly 
quantitative. Hence, the potential contributions of  
qualitative methods have been largely neglected in the 
literature.

[142.md:17229-19014] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
Z	


Y	


Rz	


(treatment) 
(outcome) 
(masking Z) 
(discomfort) 
⊥⊥
Now X      Y | Z  is testable 
•  Two statistically indistinguishable models, yet 
P(X,Y) is recoverable in (a) and not in (b).          
•  No universal algorithm exists that decides 
recoverability (or guarantees unbiased 
results) without looking at the model. 
AN  IMPOSSIBILITY  THEOREM 
FOR  MISSING  DATA 
Rx X Y 
(a) 
  
(b) 
Rx Y X 
Accident Injury 
 Injury Treatment 
Missing (X)	


Education 
       (latent) 
Missing (X)	


•  Two statistically indistinguishable models, P(X) is 
recoverable in both, but through two different methods: 
•  No universal algorithm exists that produces an unbiased 
estimate whenever such exists. 
A  STRONGER  IMPOSSIBILITY  
THEOREM 
Rx X Y 
(a) (b) 
  
 Rx Y X 
 
In (a):  P(X)= P(Y)P(X|Y,Rx=0),  whiley∑
in (b):  P(X)=P(X|Rx=0)
17 
49 
THE  PROBLEM  OF 
SELECTION  BIAS 
•  Systematic exclusion of samples from the data is 
a major obstacle to valid causal and statistical 
inferences;   
•  In general, it cannot be removed by randomized 
experiments and can hardly be detected in either 
experimental or passive observations. 
  
  Goal: Provide methods capable of mitigating  
   and sometimes eliminating this bias.  
 
(Joint work with Bareinboim & Tian) 
50 
X 
S 
UY 
Y 
c0 
β1 β2 
SAMPLE  SELECTION  IN  THE  
LANGUAGE  OF  GRAPHS 
UX 
Augmented graph 
S = 1:  Included in the sample 
S = 0:  Excluded from the sample 
51 
X 
S 
UY 
Y 
c0 
β1 β2 
•  Cannot be eliminated by adjustment or by randomization 
TWO  SOURCES  OF 
SELECTION  BIAS: 
UX 
X → S ← Y Collider 
X →Y ← UY Virtual collider 
18 
CONFOUNDING BIAS vs  
SELECTION BIAS 
52 G1 
 G2 
•  Unblockable “flow” of information between 
treatment and outcome — spurious correlation. 
X  Y 
Z  
X  Y 
S

[128.md:78158-79428] Causality: Models, Reasoning, and Inference | https://archive.illc.uva.nl/cil/uploaded_files/inlineitem/Pearl_2009_Causality.pdf
renders its causes X2 and X3 dependent, as if a pathway were opened along the arrows
converging at X4. 
At ﬁrst glance, readers might ﬁnd it a bit odd that conditioning on a node not lying on
a blocked path may unblock the path. However, this corresponds to a general pattern of
causal relationships: observations on a common consequence of two independent causes
tend to render those causes dependent, because information about one of the causes tends
to make the other more or less likely, given that the consequence has occurred. This pat-
tern is known as selection bias or Berkson’s paradox in the statistical literature (Berkson
1946) and as the explaining away effect in artiﬁcial intelligence (Kim and Pearl 1983).
For example, if the admission criteria to a certain graduate school call for either high
grades as an undergraduate or special musical talents, then these two attributes will be
found to be correlated (negatively) in the student population of that school, even if these
attributes are uncorrelated in the population at large. Indeed, students with low grades
are likely to be exceptionally gifted in music, which explains their admission to the
graduate school.
Figure 1.3 illustrates more elaborate examples of d-separation: example (a) contains

[097.md:13876-15278] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
, Collier, Brady, and Seawright (2010), p.~181), and have sometimes mapped out broad strategies of multimethod research design (Evan S. Lieberman (2005), Seawright and Gerring (2008), Seawright (2016)), they have rarely provided specific guidance on how the integration of inferential leverage should unfold. In particular, the literature has not supplied specific, formal procedures for aggregating findings—whether mutually reinforcing or contradictory—across different modes of analysis.6
As we aim to demonstrate in this book, however, grounding inference in causal models provides a very natural way of combining information of the \(X,Y\) variety with information about the causal processes connecting \(X\) and \(Y\). The approach that we develop here can be readily addressed both to the case-oriented questions that tend to be of interest to qualitative scholars and to the population-oriented questions that tend to motivate quantitative inquiry.
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model, and in turn, a query.

[146.md:140-1308] How Conditioning on Posttreatment Variables Can Ruin Your Experiment and What to Do about It | https://doi.org/10.1111/ajps.12357
Abstract In principle, experiments offer a straightforward method for social scientists to accurately estimate causal effects. However, scholars often unwittingly distort treatment effect estimates by conditioning on variables that could be affected by their experimental manipulation. Typical examples include controlling for posttreatment variables in statistical models, eliminating observations based on posttreatment criteria, or subsetting the data based on posttreatment variables. Though these modeling choices are intended to address common problems encountered when conducting experiments, they can bias estimates of causal effects. Moreover, problems associated with conditioning on posttreatment variables remain largely unrecognized in the field, which we show frequently publishes experimental studies using these practices in our discipline's most prestigious journals. We demonstrate the severity of experimental posttreatment bias analytically and document the magnitude of the potential distortions it induces using visualizations and reanalyses of real‐world data. We conclude by providing applied researchers with recommendations for best practice.

[107.md:161776-163052] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
But because Suzy did actually hit the bottle, we are not permitted to condition on Suzy not hitting the bottle in determining actual causation. We thus cannot – even through conditioning on actually occurring events – construct any counterfactual comparison in which Billy’s throw is a counterfactual cause of the bottle’s breaking. The striking result here is that there can be grounds to claim that a condition was the actual cause of an outcome even though, under the counterfactual definition, the effect of that condition on the outcome is 0. (At the same time, all counterfactual causes are automatically actual causes; they meet Condition 2 by conditioning on nothing at all, an empty set W .) One immediate methodological implication follows: Since actual causes need not be causes, there are risks in research designs that seek to understand causal effects by tracing back actual causes – that is, the way things actually happened. If we traced back from the breaking of the bottle, we might be tempted to identify Suzy’s throw as the cause of the outcome. We would be right only in an actual-causal sense, but wrong in the standard, counterfactual causal sense. Chains of events that appear to “generate” an outcome are not always causes in the counterfactual sense.

[142.md:20491-22075] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
= {W2, Z1, Z2}? 
   = {W2,  Z3}? 	


 P(y | x) = ∑ P(y | x, c, S = 1) P(c | x) 	


c	


Z1 
W1 
T1 
X 
W3 
W2 
Z3 
Z2 
Y 
S 
yes 
20 
SUMMARY  OF  
SELECTION  BIAS  RESULTS 
•  Nonparametric recoverability from selection bias can be 
decided provided that an augmented causal graph is available.     
•  When recoverability is feasible, the estimand can be derived in 
polynomial time.      
•  The result is complete for pure recoverability and sufficient for 
recoverability with external information. 
  
•  The back-door criterion can be generalized to handle 
selection bias.   
  
•  Stronger results can be obtained for the OR recoverability.  
CONCLUSIONS CONCLUSIONS 
 
1.  Think nature, not data, not even experiment. 
2.  Think hard, but only once – the rest is mechanizable. 
3.  Speak a language in which the veracity of each 
assumption can be judged by users, and which tells 
you whether any of those assumptions can be refuted 
by data. 
4.  Proceed in a language in which your research 
question can be answered from the assumptions plus 
the data. 
Thank you 
21 
TRANSPORTABILITY  OF  KNOWLEDGE 
ACROSS  DOMAINS 
(with E. Bareinboim) 
   
1.  A Theory of causal transportability 
When can causal relations learned from experiments 
be transferred to a different environment in which no  
experiment can be conducted? 
  
2.  A Theory of statistical transportability 
When can statistical information learned in one domain 
be transferred to a different domain in which   
a.  only a subset of variables can be observed? Or,  
b.  only a few samples are available?

[088.md:49176-50542] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
, & Pearl, J. (2013). Eight myths about causality and structural equation models. In Handbook of causal analysis for social research (pp. 301–328). Springer.
- Boerebach, B. C., Lombarts, K. M., Keijzer, C., Heineman, M. J., & Arah, O. A. (2012). The teacher, the physician and the person: How faculty’s teaching performance influences their role modelling. PLoS One, 7(3), e32089.
- Bulfin, S., Henderson, M., Johnson, N. F., & Selwyn, N. (2014). Methodological capacity within the field of “educational technology” research: An initial investigation. British Journal of Educational Technology, 45(3), 403–414.
- Cheng, L., Ritzhaupt, A. D., & Antonenko, P. (2019). Effects of the flipped classroom instructional strategy on students’ learning outcomes: A meta-analysis. Educational Technology Research and Development, 67(4), 793–824.
- Cinelli, C., Forney, A., & Pearl, J. (2021). A crash course in good and bad controls. Sociological Methods & Research. https://doi.org/10.1177/00491241221099552
- Di, X., & Zheng, X. (2022). A meta-analysis of the impact of virtual technologies on students’ spatial ability. Educational Technology Research and Development, 70(1), 73–98.
- Elwert, F., & Winship, C. (2014). Endogenous selection bias: The problem of conditioning on a collider variable. Annual Review of Sociology, 40, 31.
- Eutsler, L., Mitchell, C., Stamm, B.

[032.md:83162-84536] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
An alternative answer strategy is to attempt to subset the analysis of the weight effects to a group of infants whose survival does not depend on the treatment. This approach is equivalent to the “find always-responders” strategy for avoiding post-treatment bias in audit studies (Coppock Reference Coppock2019). In the original study, for example, the effects on survival are much larger among infants younger than two years old. If indeed the survival of infants above this age threshold is unaffected by the treatment, then it is possible to provide unbiased estimates of the weight-for-age effect, if only among this group. In terms of bias, such an approach does at least as well if we assume that there is no correlation between weight and mortality, and better if such a correlation does exist. It thus satisfies the “robustness to alternative models” criterion.
A reasonable counter to this replication effort might be to say that the alternative answer strategy does not meet the criterion of “home ground dominance” with respect to RMSE. The increase in variance from subsetting to a smaller group may outweigh the bias reduction that it entails. In both cases, transparent arguments can be made by formally declaring and comparing the original and modified designs.
The design replication also highlights the relatively low power of the weight-for-age estimator.

[117.md:61556-63045] The Many Threats from Mechanistic Heterogeneity That Can Spoil Multimethod Research | https://doi.org/10.1007/978-3-031-12982-7_10
Process-tracing methods: Foundations and guidelines (2nd ed.). University of Michigan Press.
- Beach, D., & Rohlfing, I. (2018). Integrating cross-case analyses and process tracing in set-theoretic research: Strategies and parameters of debate. Sociological Methods & Research, 47(1), 3–36. https://doi.org/10.1177/0049124115613780
- Beach, D., Pedersen, R. B., & Siewert, M. B. (2019). Case selection and nesting of process-tracing case studies. In Process-tracing methods: Foundations and guidelines (2nd ed.). University of Michigan Press.
- Bennett, A., & Checkel, J. T. (Eds.). (2015). Process tracing. From metaphor to analytic tool. Cambridge. Cambridge University Press.
- Binder, M. (2015). Paths to intervention: What explains the Un’s selective response to humanitarian crises? Journal of Peace Research, 52(6), 712–726. https://doi.org/10.1177/0022343315585847
- Blatter, J., & Haverland, M. (2012). Designing case studies: Explanatory approaches in small-N research. Palgrave Macmillan.
- Brady, H. E., & Collier, D. (Eds.). (2010). Rethinking social inquiry: Diverse tools, shared standards (2nd ed.). Rowman & Littlefield Publishers.
- Bryman, A. (2006). Mixed methods. Sage benchmarks in social research methods. Sage.
- Bunge, M. (1997). Mechanism and explanation. Philosophy of the Social Sciences, 27(4), 410–465.
- Capano, G., & Howlett, M. (2021). Causal logic and mechanisms in policy design: How and why adopting a mechanistic perspective can improve policy design.

[029.md:42785-43981] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
did break (Condition 1), and “A threw” has no strict subsets (Condition 3). Condition 2 is
met if A’s throw made a diﬀerence, counterfactually speaking; and in determining this, we are
permitted to condition on any event or set of events that actually happened (or on nothing
at all). To see why Condition 2 is satisﬁed, we have to think of there being three steps in the
process: A and B throw, A’s or B’s rock hits the bottle, and the bottle breaks. In actuality,
B’s stone did not hit the bottle. And conditioning on this actually occurring event, the bottle
wouldn’t have broken had A not thrown. From the perspective of counterfactual causation,
it may seem odd to condition on B’s stone not hitting the bottle when thinking about A
not throwing the stone since throwing the stone was the very thing that prevented B from
hitting the bottle. Yet Halpern argues that this is an acceptable thought experiment since it
is conditioning only on facts of the case. Moreover, the same argument shows why B is not
an actual cause. The reason is that B’s throw is only a cause in those conditions in which A
did not hit the bottle; but A did hit the bottle, so we are not permitted to condition on A

[126.md:45178-46317] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
consistent with the events over the counterfactual variables – for instance, Yx = y, ...,
Zw = z, i.e., Y = y, ..., Z = z in the submodels Mx, ..., Mw, respectively.
1.2 Structural Causal Models and the Causal Hierarchy 17
Example 5 (Example 2 continued). Since there is a group of patients who did not receive
the treatment and died (X = 0,Y = 0), one may wonder whether these patients would have
been alive (Y = 1) had they been given the treatment (X = 1). In the language of Layer 3, this
question is written as P(YX=1 = 1 | X = 0,Y = 0). This is a non-trivial question since these
individuals did not take the drug and are already deceased in the actual world (as displayed
after the conditioning bar, X = 0,Y = 0); the question is about an unrealized world and how
these patients would have reacted had they been submitted to a different course of action
(formally written before the conditioning bar, YX=1 = 1). In other words, did they die because
of the lack of treatment? Or would this fatal unfolding of events happen regardless of the
treatment? Unfortunately, there is no conceivable experiment in which we could draw samples

[018.md:3240-4706] Combining process tracing and synthetic control method: Bridging two ways for making causal inference in case studies | https://irvapp.fbk.eu/wp-content/uploads/2021/02/WP_IRVAPP_2021-01.pdf
1. Introduction 
In recent years, a growing literature has examined the combination of different methods for 
comparative research. Many works have proposed combining quantitative and qualitative methods 
(for an overview, see e.g. Kuehn and Rohlfing 2016). This article also moves in that direction. 
However, in contrast to most efforts, the present attempt does not concern the large-N/small-N issue 
but focuses instead on the sole case-study framework. The potential combination in this case regards 
two leading methods designed to examine a single or a few cases: the synthetic control (SC) method 
and the process tracing (PT) method. 
SC is a quantitative method ascribable to the impact-evaluation perspective based on the 
counterfactual model of causality. It was initially introduced by Abadie and Gardeazabal (2003) and 
subsequently developed by Abadie et al. (2010; 2015) and by numerous econometricians (for an 
overview, see Abadie 2019). On the other hand, PT is a qualitative method designed to craft suitable 
explanations of specific outcomes. Referring to the historian’s methodology of explanation, George 
(1979) first proposed using PT in the social sciences1.  PT was then extensively developed by George 
and several other scholars (e.g. Bennett and George 2001; George and Bennett 2005; Bennett 2008a; 
2010; Collier 2011; Mahoney 2012).  
Although these two methods derive from and belong to different methodological traditions, their

[136.md:83422-84845] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
“selection diagrams” to encode knowledge about diﬀerences and commonalities among pop-
ulations of interest, Pearl and Bareinboim (2014) have reduced questions of transportability
to symbolic derivations in the do-calculus, and developed procedures for deciding whether
causal eﬀects in the target population can be inferred from experimental ﬁndings in the
study population.
A selection diagram is a causal diagram annotated with new variables, called S-nodes,
which point to the the mechanisms where discrepancies between the two populations are
suspected to take place. The task of deciding if transportability is feasible now reduces to a
syntactic problem of separating (using the do-calculus) the do-operator from a the S-variables
in the query expression P (y|do(x),z,s).
Theorem 3 Pearl and Bareinboim (2011)
Let D be the selection diagram characterizing two populations, π and π∗, and S a set of
selection variables in D. The relation R = P∗(y|do(x),z) is transportable from π and π∗ if
and only if the expression P (y|do(x),z,s) is reducible, using the rules of do-calculus, to an
expression in which S appears only as a conditioning variable in do-free terms.
While Theorem 3 does not specify the sequence of rules leading to the needed reduction
(if such exists), a complete and eﬀective graphical procedure was devised by Bareinboim and
Pearl (2014), which also produces a transport formula whenever possible.

[048.md:74343-75701] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
Yet triangulation is not a panacea, as its successful use requires that the error term in each 
stream of evidence, on average, points in such a way that it cancels those in others. If all the 
streams of evidence are subject to the same selection bias, however, then errors can cumulate, 
making researchers unaware of this problem ever more confident in a false explanation 
(Symposium, 2007: 10; Kuehn and Rohlfing, 2009). Seemingly “diverse” sources of evidence 
(documents, media coverage, interviews) could actually all originate from one or a few 
individuals with instrumental reasons to convince observers of a particular explanation. We 
return below to the importance of considering such potential biases in evidentiary sources. 
As it can demand both diverse and deep evidence, and may require significant “straw in 
the wind” evidence when the more definitive kind is not available, process tracing can be quite 
time consuming. Elizabeth Wood’s excellent study of the Salvadoran civil war, for example, 
advances a rich, process-based argument that draws on an enormous amount of information. Yet, 
it was also fifteen years in the making (Wood, 2003, xi–xv; see also Petersen, this volume). 
Carefully executed process tracing thus requires that researchers think at an early point about 
their own financial limits and temporal constraints.

[019.md:4372-5621] Conservative solutions for progress: On solution types when combining QCA with in-depth process-tracing | https://link.springer.com/article/10.1007/s11135-021-01191-x
Existing scholarship on QCA solution selection tends to favor either the enhanced intermediate solution (Schneider and Wagemann 2012, 278; Dusa 2019, 24) or the parsimonious one (Baumgartner 2015). However, both solution types can be problematic when adopting underlying assumptions of case-based designs and in-depth tracing of mechanisms as systems (Beach and Pedersen 2016; Goertz and Mahoney 2012; Waldner 2012). In this article, we shed light on three important and linked challenges to consider when selecting the most appropriate QCA solution in multimethod designs: omitted conditions, mechanistic heterogeneity, and generalization.
With Haesebrouck and Thomann (2021), we share the understanding that when working with mechanistic theory, QCA can solely find potential causes to be studied in a suitable population of cases for cautious generalization (Beach and Kass 2020, 9). From a mechanistic perspective, a process causal theory differs from counterfactual assumptions on what could have occurred in the absence of a condition (Beach 2018), since its primary aim is to infer whether a certain causal mechanism works as theorized in a particular case or within a group of (relatively) homogeneous cases (Beach and Pedersen 2016, 2019).

[003.md:22391-24432] Process Analytics in Political Science: How, Why and Where Next | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Process-Analytics-in-Political-Science-How-Why-Where-Next.pdf
and Lake, 2018; Delamont and Atkinson, 2018; Krause, 2021; Kapiszewski and Wood, 
2022). 
My second hitting-the-wall concern about process tracing is that it too often ignores 
what is arguably the method’s core: getting high-quality data on causal mechanisms. This 
neglected core is the nuts-and-bolts work of the method, or what I would call within-process-
tracing methods. Proponents of process tracing need to devote more attention to the 
techniques required for well-executed data collection – the method’s ‘front end’. When 
teaching the method, I am struck that most students think it starts when we measure the 
observable implications of a causal mechanism or – for Bayesians – when we calculate priors 
on a piece of evidence. But the data for measuring those mechanisms comes from 
somewhere: typically, from interviews, fieldwork and ethnography / political ethnography, 
archives, surveys, and discourse analysis (Checkel, 2021). 
Thanks to the revolution in qualitative methods since the early 2000s, we have a 
wealth of practical literature devoted to these various within-process-tracing techniques 
(Hansen, 2006; Trachtenberg, 2006; Schatz, 2009; Mosley, 2013; Fowler, 2013; 
Kapiszewski, MacLean and Read, 2015; Hopf and Allan, 2016; Fujii, 2010; Fujii, 2017; Cyr 
and Goodman, 2024; Procter and Spector, 2024). Teaching these methods must become a part 
of our process-tracing pedagogy. 
Consider the benefits of such a pedagogic move. Many scholars cite Elisabeth 
Wood’s (2003) book on the Salvadoran civil war as a process-tracing exemplar (Lyall 2015, 
189-191). It is a model because of the richness and quality of her data, gleaned from 
interviews, political ethnography and her ethnographic map-making workshops. Her process 
tracing works because she devotes an entire chapter and a part of her conclusions to 
operationalizing her within-process-tracing methods, discussing how she will use them to 
draw inferences on insurgent preferences, threats to the validity of those inferences, and the 
Page | 11

[048.md:98959-101150] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
Yet, this down-in-the trenches research should be done smartly, which is to say it must 
simultaneously be attentive to broader environmental, ethical and structural contexts (see also 
Chapter 10, this volume).11 
In Part III, we step back and – in three separate essays – explore the research frontier. 
Chapter 8 makes explicit a theme touched upon in several earlier contributions – the relation of 
process tracing to quantitative methods – and does so by highlighting the key role it can and 
should play in multi-method research. If this analysis bridges different methodological traditions, 
then Chapter 9 goes a step further, examining the role of process tracing in interpretive social 
science. It explores the gap that separates positivist and post-positivist understandings of the 
technique, and argues that an engagement around the concept of practice can minimize the meta-
theoretical challenges involved in bridging such a divide. 
                                                           
11 More formally, our intent here is to push contributors to think counterfactually: Absent process tracing and 
mechanisms, how and in what ways would policy recommendations in their particular area of study differ? 
 
Simons Papers in Security and Development No. 21/2012    42 
 
In Chapter 10, the co-editors revisit the standards of good process tracing, synthesize and 
critique the volume as a whole, and outline an agenda for future development of and research on 
process tracing. In particular, proponents of process tracing need to remember that method is not 
an end in itself; rather, it is a tool helping us build and test theory. And the latter remains a 
central challenge for process tracers – how to combine the technique’s use with the development 
of cumulable social science theory (see also Hedstroem and Ylikoski, 2010: 61–62). Moreover, 
process tracing is only one way to capture process. Future work thus needs to integrate this 
volume’s findings with insights gleaned from statistical approaches, agent-based modeling 
exercises, and applications of discourse analysis, among others.  
  Process Tracing: From Philosphical Roots to Best Practice    43

[063.md:81999-83441] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
American Political Science Review, 99(3), 435–452. https://doi.org/10.1017/S0003055405051762
- Lu, J., Gu, J., Li, K., Xu, C. S. W., Lai, Z., Zhou, D., Yu, C., Xu, B., & Yang, Z. (2020). COVID-19 outbreak associated with air conditioning in restaurant, Guangzhou, China, 2020. Emerging Infectious Diseases, 26(7). https://doi.org/10.3201/eid2607.200764
- Machamer, P., Darden, L., & Craver, C. (2000). Thinking about mechanisms. Philosophy of Science, 67(1), 1–25. https://www.jstor.org/stable/188611
- Schneider, C., & Rohlfing, I. (2013). Combining QCA and process tracing in set-theoretic multi-method research. Sociological Methods and Research. https://doi.org/10.1177/0049124113481341
- Shadish, W., Cook, T., & Campbell, D. (2002). Experimental and quasi-experimental designs for generalized causal inference. Houghton-Mifflin.
- Shen, Y., Li, C., Dong, H., et al. (2020). Community outbreak investigation of SARS-COV-2 transmission among bus riders in Eastern China. JAMA Internal Medicine, 180(12), 1665–1671. https://doi.org/10.1001/jamainternmed.2020.5225
- Small, M. (2011). How to conduct a mixed methods study: Recent trends in a rapidly growing literature. Annual Review of Sociology, 37, 57–86. https://doi.org/10.1146/annurev.soc.012809.102657
- Van Evera, S. (1997). Guide to methods for students of political science. Cornell University Press.
- Waldner, D. (2012). Process tracing and causal mechanisms. In H. Kincaid (Ed.

[101.md:137968-139473] Improving Quality and Rigour with Bayesian Theory-Based ... | https://eba.se/app/uploads/2021/10/EBA-report-2021_03_webb_tillganp.pdf
begin) 
Published 
knowledge product 
has influenced local 
government’s 
resilience strategy 
S – ; T1E – 
Irrelevant, Straw-in-
the-Wind 
(Prior roughly the 
same as posterior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same 
as posterior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same 
as posterior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same as 
posterior) 
Draft knowledge 
product has 
influenced interview 
protocols 
S – T1E LOW 
Smoking Gun 
(Posterior 
considerably higher 
than prior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same 
as posterior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same 
as posterior) 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
(Prior roughly the same as 
posterior) 
74 
Word-by-word 
matching between 
draft toolkit and 
interview protocols 
Word-by-word matching 
between interview 
protocols and 
recommendations brief 
Word-by-word matching 
between 
recommendations brief 
and resilience strategy 
Timeline of access to 
interview protocols (last 
accessed around the time 
field work has been said to 
begin) 
Interview protocols 
have been 
instrumental to 
research resulting in 
recommendations 
brief 
S – ; T1E – 
Irrelevant, Straw-in-
the-Wind 
Prior roughly the 
same as posterior 
S – T1E LOW 
Smoking Gun 
Posterior considerably 
higher than prior 
S – ; T1E – 
Irrelevant, Straw-in-the-
Wind 
Prior roughly the same as 
posterior

[097.md:24704-26073] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
Models can, likewise, provide an explicit framework for positing and learning about the generalizability and portability of findings across research contexts.
- Guidance for research design. With a causal model in hand, we can formally assess key multi-method design choices, including the balance we should strike between breadth (the number of cases) and depth (intensiveness of analysis in individual cases) and the choice of cases for intensive analysis.
Using causal models also has substantial implications for common methodological intuitions, advice, and practice. To touch on just a few of these implications:
- Our elaboration and application of model-based process tracing shows that, given plausible causal models, process tracing’s common focus on intervening causal chains may be much less productive than other empirical strategies, such as examining moderating conditions.
- Our examination of model-based case selection indicates that, for many common purposes, there is nothing particularly special about “on the regression line” cases or those in which the outcome occurred, and there is nothing necessarily damning about selecting on the dependent variable. Rather, optimal case selection depends on factors that have to date received little attention, such as the population distribution of cases and the probative value of the available evidence.

[125.md:59746-61081] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
“propensity score” method of (Rosenbaum and Rubin, 1983) which were found
to be particularly useful when dimensionality is high and data are sparse (see
Pearl (2009a, pp. 348–52)).
It should be emphasized, however, that contrary to conventional wisdom (e.g.,
(Rubin, 2007, 2009)), propensity score methods are merely eﬃcient estimators
of the right hand side of (25); they cannot be expected to reduce bias in case the
set S does not satisfy the back-door criterion (Pearl, 2009a,b,c). Consequently,
the prevailing practice of conditioning on as many pre-treatment measurements
as possible should be approached with great caution; some covariates (e.g., Z3
in Fig. 3) may actually increase bias if included in the analysis (see footnote 20).
Using simulation and parametric analysis, Heckman and Navarro-Lozano (2004)
and Wooldridge (2009) indeed conﬁrmed the bias-raising potential of certain co-
variates in propensity-score methods. The graphical tools presented in this sec-
tion unveil the character of these covariates and show precisely what covariates
should, and should not be included in the conditioning set for propensity-score
matching (see also (Pearl and Paz, 2009)).
3.3.4. Bayesianism and causality, or where do the probabilities come from?
Looking back at the derivation of causal eﬀects in Sections 3.2 and 3.3, the

[048.md:78528-79457] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
Similarly, process tracing can help affirm that the one 
independent variable that is the same between two least-similar cases accounts for the similarity 
in their outcomes, and that similarities in other potentially causal factors do not explain the 
cases’ common outcome.  
An additional synergy between process tracing and case comparisons is that an 
explanation inductively derived from process tracing might lead the researcher to reconsider their 
case selection. If the close study of a case leads to the discovery of an omitted variable, adding 
this variable into the theoretical framework can change the definition of the relevant population 
of cases. Adding a variable can also change which cases are most-similar, least-similar, or 
deviant or anomalous, hence changing which cases are most useful to study for theory testing or 
theory development. 
 
Simons Papers in Security and Development No. 21/2012    34

[074.md:42557-44166] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
If civilian casualties are not intimately tied to broader
patterns of violence, then we are able to estimate cleanly the eﬀects of these casualties on
subsequent violence, without worrying about selection eﬀects that might confound our study.
Whether this claim is plausible given the possibility of substantial heterogeneity in how
civilians are victimized, variation in the meaning of victimization depending on the perpe-
trator’s identity, and the prospect that civilians are often targeted strategically, is a central
question for inductive process tracing. Determining whether (and when) the “as-if” random
assumption holds also helps determine which populations we can generalize to when making
14
Proposed Mechanisms Possible Measures
Revenge View of Government/Counterinsurgent, Sense of Loss
Economic immiseration Changes in Livelihood, Beliefs about (Future) Well-Being
Group identity Perception of Status; Magnitude of Coethnic bias
Risk Willingness to Consider Risky Actions
Selective incentives Receipt and Views of Rebel Provision of Goods/services
Table 3: Possible mechanisms linking civilian victimization to insurgent recruitment and
violence. Proposed measures (not exhaustive) are designed to be consistent with multiple
methodologies, including survey and behavioral experiments, focus groups, interviews, and
ethnographic approaches that remain open to post-positivist notions of causation. Measured
relative to control observations (individuals with no or diﬀerent exposure to civilian victim-
ization)
claims about violence’s eﬀects.
What form does the process tracing actually take?

[043.md:90523-91959] Qualitative | http://www.thaddunning.com/wp-content/uploads/2009/12/Spring-2007-Newsletter.pdf
They will judge the candidate based on how she
looks on paper. Instead of looking at the candidate’s scholar-
ship, they like to count the number of publications weighted
by journal, the number and size of grants, and the number of
favorable and unfavorable tenure letters. The multi-methods
candidate looks worse on paper than does a deeply special-
ized candidate, and so the bias against multi-methodism is
further amplified.
To the extent that young political scientists anticipate
the bias of the tenure process, they have powerful incentives
to become deeply specialized rather than “spreading them-
selves too thin.” In practice, it seems that people’s types are
relatively fixed—they are who they are and do what they do,
and they either survive or die. This is why the bias in the
tenure process tends to create a selection effect rather than
an incentive effect. Post-tenure, deeply specialized political
scientists will dominate the landscape at the expense of multi-
methodists, with detrimental consequences for the vibrancy
of political science.
Given the structural bias against multi-methodists, the
average multi-method political scientist who makes tenure at
a leading research university will be a better scholar than is
the average specialized political scientist. It immediately fol-
lows that multi-methodists will be disproportionately repre-
sented among the leading intellectual figures in political sci-
ence.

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

[004.md:23526-25638] Process & Method in the Social Sciences: From (Meta-) Theory to Practice | http://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/IQMR-AuthorsWorkshop-CheckelPaper.0625.pdf
It is certainly not impossible to address such issues, and other qualitative methods texts do so 
(Fujii, 2017; Procter and Spector, 2024). Moreover, there is a rich and meta-theoretically 
plural applied ethics literature upon which process tracers could draw to think through the 
theory and practice of their own ethics (Wood, 2006; Parkinson and Wood, 2015; Fujii, 2017; 
Monroe, 2018; Cronin-Furman and Lake, 2018; Delamont and Atkinson, 2018; Krause, 2021; 
Kapiszewski and Wood, 2022; Knott and Kostovicova, 2025). 
My second hitting-the-wall concern about process tracing is that it too often ignores 
what is arguably the method’s core: getting high-quality data on causal mechanisms. This 
neglected core is the nuts-and-bolts work of the method, or what I would call within-process-
tracing methods. Proponents of process tracing need to devote more attention to the 
techniques required for well-executed data collection – the method’s ‘front end’. When 
teaching the method, I am struck that most students think it starts when we measure the 
observable implications of a causal mechanism or – for Bayesians – when we calculate priors 
on a piece of evidence. But the data for measuring those mechanisms comes from 
somewhere: typically, from interviews, fieldwork and ethnography / political ethnography, 
archives, surveys, and discourse analysis (Checkel, 2021). 
Thanks to the revolution in qualitative methods since the early 2000s, we have a 
wealth of practical literature devoted to these various within-process-tracing techniques 
(Hansen, 2006; Trachtenberg, 2006; Schatz, 2009; Mosley, 2013; Fowler, 2013; 
Kapiszewski, MacLean and Read, 2015; Hopf and Allan, 2016; Fujii, 2010; Fujii, 2017; Cyr 
and Goodman, 2024; Procter and Spector, 2024). Teaching these methods must become a part 
of our process-tracing pedagogy. 
Consider the benefits of such a pedagogic move. Many scholars cite Elisabeth 
Wood’s (2003) book on the Salvadoran civil war as a process-tracing exemplar (Lyall 2015, 
189-191). It is a model because of the richness and quality of her data, gleaned from 
Page | 11

[026.md:2758-3894] The causal implications of mechanistic thinking: Identification using directed acyclic graphs (DAGs) | https://link.springer.com/chapter/10.1007/978-94-007-6094-3_14
In a seminal paper, Angrist et al. (1996) show that when the effect of T on Y is heterogeneous, the traditional IV estimator only estimates the average causal effect of T on Y for those individuals whose behavior is shifted by Z, giving what they term the “local average treatment effect.” Of course in this situation, we would need to add to the DAG in Fig. 14.5 a variable W * that captured this heterogeneity and it is affecting both T and Y. If Z and W * were associated, then traditional IV identification would no longer hold as there would be an unblocked path going from Z to W * to Y. See section 7.5.1 of Morgan and Winship (2010) for further explanation.
- 12. Criteria (1) and (2) need also to prohibit the possibility that by conditioning on a variable in order to block a path, one has not conditioned on a collider and thus induced a new unblocked path. See Elwert and Winship (2012) for a discussion of situations where if one is considering conditioning on a variable, one is “damned if you do and damned if you don’t.”
- 13. As noted above, a causal DAG includes all common determinants of variables in the DAG.
- 14.

[125.md:96096-97470] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
W3x⊥⊥{Yw3, X}, read: “the value that W3 would obtain had X been x is inde-
pendent of the value that Y would obtain had W3 been w3 jointly with the value
of X.” Such assumptions are cast in a language so far removed from ordinary
19Inquisitive readers are invited to guess whether Xz⊥⊥Z|Y holds in Fig. 2(a), then reﬂect
on why causality is so slow in penetrating statistical education.
J. Pearl/Causal inference in statistics 130
understanding of scientiﬁc theories that, for all practical purposes, they cannot
be comprehended or ascertained by ordinary mortals. As a result, researchers
in the graph-less potential-outcome camp rarely use “conditional ignorability”
(39) to guide the choice of covariates; they view this condition as a hoped-for
miracle of nature rather than a target to be achieved by reasoned design.20
Replacing “ignorability” with a conceptually meaningful condition (i.e., back-
door) in a graphical model permits researchers to understand what conditions
covariates must fulﬁll before they eliminate bias, what to watch for and what to
think about when covariates are selected, and what experiments we can do to
test, at least partially, if we have the knowledge needed for covariate selection.
Aside from oﬀering no guidance in covariate selection, formulating a problem
in the potential-outcome language encounters three additional hurdles. When

[029.md:5242-6560] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
implications of a theory, Mahoney (2010) indicates that the events for which process tracers
1In Humphreys and Jacobs (2015) we use a fully Bayesian structure to generalize Van Evera’s four test
types in two ways: ﬁrst, by allowing the probative values of clues to be continuous; and, second, by allowing
for researcher uncertainty (and, in turn, updating) over these values. In the Bayesian formulation, use of
information in K is not formally used to conduct tests in the manner suggested by the names of these
strategies, but rather to update beliefs about diﬀerent propositions.
2Note that these statements are statements about likelihood functions and do not require a speciﬁcally
Bayesian mode of inference.
2
go looking are those posited by theory (128), and Gerring (2006) describes theory as a source
of predictions that the case-study analyst tests (116).
Theory, in these accounts, is supposed to tell us where to look. What we do not yet
have, however, is a systematic account of how researchers can derive within-case empirical
predictions from theory and how exactly doing so provides leverage on a causal question.
From what elements of a theory can scholars derive informative within-case observations?
Process tracing is commonly thought of as focusing on the causal chain theorized to connect
X to Y.

[079.md:11617-13123] Explicit Bayesian Analysis for Process Tracing | https://static.cambridge.org/content/id/urn:cambridge.org:id:article:S1047198717000146/resource/name/S1047198717000146sup001.pdf
g. Hacker and Pierson 2010), but also for developing countries 
(e.g. Kaufman 2009).  For the case of Chile, Luna (2010) analyzes in detail how right parties have 
successfully defended the economic interests of their core upper-income constituency while still 
winning broad support among low-income voters who would stand to benefit from redistribution.  
Accordingly, we place a low prior probability on HMV of 0.001% and equal probabilities on HEA, HI, 
and HCC of 33.3%.  These assignments correspond to a prior log-odds ratio of 45 dB against HMV 
relative to each of the other hypotheses.  Using our sound analogy (Section 3.6), we could say that 
HMV is “sleeping” in the background, and it would take roughly 45 dB to “wake it up” (Table 1 
below).  It is worth noting that from the perspective of logical Bayesianism, instead of relying on 
our intuition to penalize HMV we should begin with indifference priors and systematically 
incorporate all prior evidence we possess that bears on the hypotheses.  That approach is clearly 
infeasible in practical terms—we would need to apply Bayes’ rule to every piece of qualitative and 
quantitative evidence that Luna (2010) provides in his extensive analysis, not to mention all other 
works in the large body of literature on median voter theories and redistribution.  
“Explicit Bayesian Analysis for Process Tracing: Guidelines, Opportunities, and Caveats”  
Tasha Fairfield and Andrew Charman, Political Analysis, 2017, DOI: 10.1017/pan.2017.14.

[045.md:75840-77360] Congres AFSP Toulouse 2007 | http://www.afsp.msh-paris.fr/congres2007/tablesrondes/textes/tr1sess1goertz.pdf
The phantom menace: omitted variable bias in econometric research. Conﬂict Man-
agement and Peace Science 22:341–52.
Collier, D. 1993. The comparative method. In A. Finifter, ed., Political science: the state of the
discipline II. Washington, D.C.: American Political Science Association.
Collier, D., and S. Levitsky. 1997. Democracy with adjectives: conceptual innovation in comparative
research. World Politics 49:430–51.
Collier, D., and J.E. Mahon. 1993. Conceptual stretching revisited: adapting categories in compara-
tive analysis. American Political Science Review 87:845–55.
Collier, D., J. Mahoney, and J. Seawright. 2004. Claiming too much: warnings about selection bias.
In H.E. Brady and D. Collier (eds.) Rethinking social inquiry: diverse tools, shared standards.
Lanham: Rowman and Littleﬁeld.
Coppedge, M. Thickening thin concepts and theories: combining large-n and small in comparative
politics. Comparative Politics 31:465–76.
Coppedge, M. Forthcoming. Approaching democracy. Cambridge: Cambridge University Press.
Dawid, P. 2000. Causal inference without counterfactuals (with discussion). Journal of the American
Statistical Association 95:407–50.
Dion, D. 1998. Evidence and inference in the comparative case study. Comparative Politics 30:127–
45.
Dr`eze, J., and A. Sen. 1989. China and India. In Hunger and public action. Oxford: Clarendon
Press.
Eliason, S., and R. Stryker. 2006. Goodness-of-ﬁt tests and descriptive measures in fuzzy-set analy-
sis. Unpublished manuscript.
Elman, C. 2005.

[130.md:12467-13741] Causal model | https://en.wikipedia.org/wiki/Causal_model
, an arrow connecting variables and with the arrowhead at indicates that a change in causes a change in (with an associated probability). A path is a traversal of the graph between two nodes following causal arrows.[7]
Causal diagrams include causal loop diagrams, directed acyclic graphs, and Ishikawa diagrams.[7]
Causal diagrams are independent of the quantitative probabilities that inform them. Changes to those probabilities (e.g., due to technological improvements) do not require changes to the model.[7]
Model elements
[edit]
Causal models have formal structures with elements with specific properties.[7]
Junction patterns
[edit]
The three types of connections of three nodes are linear chains, branching forks and merging colliders.[7]
Chain
[edit]
Chains are straight line connections with arrows pointing from cause to effect. In this model, is a mediator in that it mediates the change that would otherwise have on .[7]: 113
Fork
[edit]
In forks, one cause has multiple effects. The two effects have a common cause. There exists a (non-causal) spurious correlation between and that can be eliminated by conditioning on (for a specific value of ).[7]: 114
"Conditioning on " means "given " (i.e., given a value of ).
An elaboration of a fork is the confounder:

[069.md:4243-5609] Causal Inference and Policy Evaluation from Case Studies ... | https://link.springer.com/chapter/10.1007/978-3-031-12982-7_8
Next, the chapter assesses the comparative advantages of PT vis-à-vis other methods, including some of those addressed in the other chapters in this volume. This section also identifies the kinds of research questions and research contexts for which PT is most useful. The chapter then outlines two new developments in PT methods: formal Bayesian PT, and the use of causal models in the form of Directed Acyclic Graphs to assist in PT and to integrate qualitative and quantitative evidence. The chapter concludes with the strengths and limits of the method.
8.2 The Epistemic Foundations of Process Tracing
For policy purposes as well as academic theoretical progress, we need causal knowledge: what will be the outcome if we try policy X or if X happens in the world? Yet all research methods confront what has been called the “fundamental problem of causal inference”: we cannot rerun history after trying policy X, or after X happens in the world, and observe the outcome in the absence of X, while holding all other variables and historical developments constant.
Although no method can fully surmount this problem, scholars have outlined four general approaches to causation and associated methodological approaches to causal inference: regularity, counterfactual analysis, manipulation/experiments, and the causal mechanism account (Brady, 2008; see Chap. 2).

[101.md:136998-137968] Improving Quality and Rigour with Bayesian Theory-Based ... | https://eba.se/app/uploads/2021/10/EBA-report-2021_03_webb_tillganp.pdf
Log (LR) of O1 for T2 (e.g., 
1.4) 
S of O2 for T2 (e.g., 0.1) 
T1E of O2 for T2 (e.g., 0.7) 
LR of O2 for T2 (e.g., 0.14) 
Log (LR) of O2 for T2 (e.g., 
-1.9) 
S of On for T2 (e.g., 0.9) 
T1E of On for T2 (e.g., 0.4) 
LR of On for T2 (e.g., 2.2) 
Log (LR) of On for T2 (e.g., 0.8) 
…  … … … … 
Theory P (Tp) S of O1 for Tp 
T1E of O1 for Tp 
LR of O1 for Tp 
Log (LR) of O1 for Tp 
S of O2 for Tp 
T1E of O2 for Tp 
LR of O2 for Tp 
Log (LR) of O2 for Tp 
… S of On for Tp 
T1E of On for Tp 
LR of On for Tp 
Log (LR) of On for Tp 
73 
Table 8: Ontological objects (theories) vs. empirical observations in the urban crises example 
Word-by-word 
matching between 
draft toolkit and 
interview protocols 
Word-by-word matching 
between interview 
protocols and 
recommendations brief 
Word-by-word matching 
between 
recommendations brief 
and resilience strategy 
Timeline of access to 
interview protocols (last 
accessed around the time 
field work has been said to

[004.md:64330-65683] Process & Method in the Social Sciences: From (Meta-) Theory to Practice | http://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/IQMR-AuthorsWorkshop-CheckelPaper.0625.pdf
Lebow, Richard Ned and Thomas Risse-Kappen. Editors. 1995. International Relations 
Theory and the End of the Cold War. NY: Columbia University Press. 
Lepeu, Jan. 2025. I Sanction Therefore I Am: A Genealogy of the Emergence of International 
Sanctioning as an EU Foreign Policy Practice. PhD Thesis. San Domenico di 
Fiesole: Department of Political and Social Sciences, European University Institute 
(July). 
Lichterman, Paul. 2017. “Interpretive Reflexivity in Ethnography.” Ethnography 18/1: 35-45. 
Lindemann, Hilde. 2019. “Feminist Ethics of Care and Responsibility.” In Hilde Lindemann. 
An Invitation to Feminist Ethics, Second Edition. NY: Oxford University Press – 
Chapter 6. 
Ludwig, David and Stéphanie Ruphy. 2021. “Scientific Pluralism.” In Edward N. Zalta. 
Editor. The Stanford Encyclopedia of Philosophy. Stanford, CA: Department of 
Philosophy, Stanford University (Winter). (Accessed 02.06.25) 
Lyall, Jason. 2015. “Process Tracing, Causal Inference and Civil War.” In Andrew Bennett 
and Jeffrey T. Checkel. Editors. Process Tracing: From Metaphor to Analytic Tool. 
Cambridge: Cambridge University Press – Chapter 7. 
Mahoney, James. 2010. “After KKV. The New Methodology of Qualitative Research.” 
World Politics 62/1: 120-147. 
-------. 2021. The Logic of Social Science. Princeton, NJ: Princeton University Press. 
Page | 28

[125.md:98971-100352] Causal inference in statistics: An overview | https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf
interpreting the result in graphical terms or plain causal language. The media-
tion problem of Section 5.1 illustrates how such symbiosis clariﬁes the deﬁnition
and identiﬁcation of direct and indirect eﬀects.
In contrast, when the mediation problem is approached from an orthodox
potential-outcome viewpoint, void of the structural guidance of Eq. (27), para-
doxical results ensue. For example, the direct eﬀect is deﬁnable only in units
absent of indirect eﬀects (Rubin, 2004, 2005). This means that a grandfather
20The opaqueness of counterfactual independencies explains why many researchers within
the potential-outcome camp are unaware of the fact that adding a covariate to the analysis
(e.g., Z3 in Fig. 4, Z in Fig. 5a) may actually increase confounding bias in propensity-score
matching. Paul Rosenbaum, for example, writes: “there is little or no reason to avoid adjust-
ment for a true covariate, a variable describing subjects before treatment” (Rosenbaum, 2002,
p. 76). Rubin (2009) goes as far as stating that refraining from conditioning on an available
measurement is “nonscientiﬁc ad hockery” for it goes against the tenets of Bayesian philosophy
(see (Pearl, 2009b,c; Heckman and Navarro-Lozano, 2004) for a discussion of this fallacy).
J. Pearl/Causal inference in statistics 131
would be deemed to have no direct eﬀect on his grandson’s behavior in families

[042.md:76612-77999] and Contemporary Political Science | https://www.qmmrpublication.com/_files/ugd/7e043e_0cfb20e039a04476a423fbd1766f00db.pdf
9  This resonates with Bell-Martin’s claim in her article in this symposium that “ethnographic evidence facilitates greater construct and 
ecological validity of  our instruments” (p. 2). While I didn’t conduct an ethnography, in-depth interviews served a similar purpose.
10  The standard errors for list experiment estimates are larger than they would have been for a direct question with no response bias (Blair 
and Imai 2012; Corstange 2009).
11  For this project, the list of  responses was not read aloud to increase privacy.
12  For other examples of  the use of  list experiments to measure clientelism and patronage see, for instance, Frye, Reuter, and Szakonyi 
(2014), González-Ocantos et al. (2012), González-Ocantos and Oliveros (2019), and Mares and Young (2018; 2019).
13  Note that the survey was implemented in 2010 and 2011. Since then, a lot has been written about how to conduct list experiments. 
mean number of  items, or in my case, activities, reported 
by the two groups therefore provide a point estimate 
of  the proportion of  respondents who performed the 
sensitive activity.12
List experiments are, of  course, not the only method 
of  indirect questioning to deal with social desirability 
bias. Two interesting alternatives are the randomized 
response technique (e.g., Gingerich 2013) and the 
crosswise model (e.g., Corbacho et al. 2016). I chose to

[126.md:131525-132780] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
SCM compatible with the graph, the causal effect will always be the same, regardless of
its idiosyncrasies. This particular expression is known as the front-door adjustment since
it leverages the outgoing arrows from X, in contrast to the back-door which considered
the incoming arrows towards X. The conditions under which the front-door adjustment
(Eq. (1.50)) can be applied are more general than the graph in Fig. 1.11(a), as shown in [Pearl
2000, § 3.3.2], and generalized in [H¨unermund and Bareinboim 2019, Thm. 3.5]. The front-
door setting can be seen as the composition of two consecutive applications of the back-door
adjustment, one with the empty set and another with the set {X}.52
Finally, there are more involved scenarios that generated surprise in the literature since they
go beyond some of the intuitions discussed in the examples above; for instance, see diagram
in Fig. 1.12(a). The task is to identify the effect of X on Y , P(Y | do(x)), from P(W,Z,X,Y ).
It is obvious that the effect cannot be identiﬁed by the back-door criterion since the empty
set is not admissible, and in GX , conditioning on {Z},{W },{Z,W } leaves the back-door path
XL9999KW L9999KY opened. It is also clear that no front-door strategy can be used due to

[142.md:10744-12373] THE SCIENCE OF CAUSE AND EFFECT | https://www.psychometricsociety.org/sites/main/files/file-attachments/judeapearl-keynote-july2014.pdf?1576096745=
MATHEMATICAL  RESULT  #2: 
(Natural mediation is a solved problem) 
•  Ignorability is not required for identifying natural effects 
•  The nonparametric estimability of natural (and 
controlled) direct and indirect effects can be determined 
mechanically given any causal graph G with both 
measured and unmeasured variables. 
•  If NDE (or NIE) is estimable, then its estimand can be 
derived mechanically in polynomial time. 
•  The algorithm is complete and was extended to any 
path-specific effect by Shpitser (2013). 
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
12 
TRANSPORTABILITY  OF  KNOWLEDGE 
ACROSS  DOMAINS 
(with E. Bareinboim) 
   
A Theory of Causal Transportability 
When can causal relations learned from experiments 
be transferred to another environment, different from 
the first, in which no experiment can be conducted. 
 
External Validity – Decades of Literature  
Cox (1958) 
Campbell and Stanley (1963) 
Manski (2007) 
  
 
MOVING  FROM  THE  LAB  TO  THE  
REAL  WORLD . . .  
Real world 
Everything is assumed  
to be the same,  
trivially transportable! 
Everything is assumed  
to be the different,  
not transportable! 
X Y 
Z 
W 
X Y 
Z 
W 
X Y 
Z 
W Lab 
H1 
H2 
U 
W 
RESULT:  ALGORITHM  TO  DETERMINE 
IF  AN  EFFECT  IS  TRANSPORTABLE 
X Y Z 
V 
S 
T 
INPUT:  Annotated Causal Graph

[136.md:33210-34505] The Causal Foundations of Structural Equation Modeling | https://ftp.cs.ucla.edu/pub/stat_ser/r370-hoyle.pdf
“surgically modiﬁed” submodel Mx.
We see that every structural equation, say y = a + bx + uY , carries counterfactual
information, Yxz(u) = a + bx + uY , where Z is any set of variables in the model that do not
appear on the right-hand side of the equation. Naturally, when U is a random variable, Yx
will be a random variable as well, the distribution of which is dictated by both P (u) and
the model Mx. It can be shown (Pearl, 2009, Ch. 7) that equation (6) permits us to deﬁne
joint distributions of counterfactual variables and to detect conditional independencies of
counterfactuals directly from the path diagram.
4.4.1 Reading counterfactuals: An example
This capacity of structural equations to encode and deliver counterfactual information, at
both the unit and population levels, is hardly known among SEM researchers, and should
receive much greater emphasis in education and the mainstream literature. It is an essential
tool to ward oﬀ critiques who view counterfactuals as an exclusive property of the potential-
outcome framework (Holland, 1988; Imbens, 2010; Rubin, 2004; Sobel, 2008; Wilkinson et al.,
1999). This capacity can be demonstrated by a simple example, using a 3-variable linear
model; the same one used by Holland (1988) and Sobel (2008) to “prove” that structural

[097.md:15278-16607] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
While the apparatus that we present is formal, the approach—in asking how pieces of evidence drawn from different parts of a process map onto a base of theoretical knowledge—is arguably most closely connected to process tracing in its core logic.
1.1.3 Connecting Theory and Empirics
The relationship between theory and empirics has been a surprisingly uncomfortable one in political science. In a prominent intervention, for instance, Clarke and Primo (2012) draw attention to—and critique—political scientists’ widespread reliance on the “hypothetico-deductive” (H-D) framework, in which a theory or model is elaborated, empirical predictions derived, and data sought to test these predictions and the model from which they derive. Clarke and Primo draw on decades of scholarship in the philosophy of science pointing to deep problems with the H-D framework, including the idea that the truth of a model logically derived from first principles can be tested against evidence.
In fact, the relationship between theory and evidence in social inquiry is often surprisingly unclear, both in qualitative and quantitative work. We can perhaps illustrate it best, however, by reference to qualitative work, where the centrality of theory to inference has been most emphasized. In process tracing, theory is what justifies inferences.

[028.md:6981-8329] Bayesian Nested Analysis | https://osf.io/download/fjk5v
the general idea of a nested analysis can be transferred to BNA, but that this requires multiple signiﬁcant
modiﬁcations to the workﬂow.
8These three perspectives on eﬀects - positive, negative, null - are the default in empirical research, including
our leading empirical example and the reviewed articles (Section B), and also underlie our discussion.
2
We show how to use the Bayes factor as an element of testing in Bayesian regression (Kruschke &
Liddell 2018, 179) for inferring how much it changes the conﬁdence that a mechanism is present.
Since it is the goal to update the conﬁdence in a causal mechanism based on inferences about
a causal eﬀect, we further argue that one should factor in the credibility of the quantitative
inferences and to adjust the Bayes factors with a credibility assessment of the quantitative
causal inference. The updated level of conﬁdence in a mechanism then informs the decision
about the amount of resources and attention one should expend on collecting evidence on one
mechanism supporting an eﬀect in one direction, or on multiple, rival mechanisms underpinning
eﬀects working in diﬀerent directions. Second, we show how one can infer the range of the most
probable eﬀects of X from the posterior highest density interval as an element of estimation
in Bayesian regression (Kruschke & Liddell 2018, 179).

[126.md:111935-113167] 1On Pearl's Hierarchy and the Foundations of Causal ... | https://causalai.net/r60.pdf
If we condition on D, E will not
be independent of its non-descendants in the graph. Obviously, E is automatically connected
to its bidirected neighbors, so it cannot be separated from C. Further, upon conditioning on the
parent D, the collider through C is opened up since D is its descendant (i.e., EL9999KC ← A
carries correlation given D). In this case, the ancestors and descendants of C also become
correlated with E, which is now connected to every other variable in the graph (A,F,B).
Further, note that by conditioning on C itself, its descendants will be independent of E but
its ancestors and ancestors’ descendants will still be connected. In this graph, E is connected
to all other nodes upon conditioning on its observed parent D and C-component neighbor C,
i.e., A,B,F. Then, we also need to condition on the parents of C (i.e., A) to render its other
ancestors and their descendants (i.e., F) independent of E.
Putting these observations together, for each endogenous variable Vi, we need to condition
on its parents, the variables in the same C-component that precede it, and the parents of the
1.4 Pearl Hierarchy – A Graphical Perspective 39
latter so as to shield Vi from the other non-descendants in the graph.

[063.md:27586-28793] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
- Instrumentation: changes in measurement instruments or technologies can affect the assessment of outcomes.
- Testing: exposure to testing or assessment can change the way stakeholders respond to events or policies.
- Mortality: there may be selection bias regarding which stakeholders or recipients drop out of a population being studied.
- Sequencing: the order in which events happen or program treatments are implemented may affect outcomes.
- Selection: if acceptance into a program or population is not random—for example, if the program chooses to address the easiest cases first (low-hanging fruit) or the hardest cases first (triage), there can be selection bias.
- Diffusion: if stakeholders interact with each other, this can affect results of a policy or program.
- Design contamination: competition among stakeholders can affect outcomes; those not selected as beneficiaries of a policy might try harder to improve their own outcomes, or they might become demoralized and not try as hard to succeed.
- Multiple treatments: if governments or other organizations are administering programs at the same time, or if a program being evaluated includes multiple treatments this can affect outcomes.

[032.md:14633-15996] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
In all cases, the evaluation of a design depends on the assessment of a diagnosand, and comparing the diagnoses to what could be achieved under alternative designs.
Choice of Diagnosands
What diagnosands should researchers choose? Although researchers commonly focus on statistical power, a larger range of diagnosands can be examined and may provide more informative diagnoses of design quality. We list and describe some of these in Table 1, indicating for each the design information that is required in order to calculate them.
The set listed here includes many canonical diagnosands used in classical quantitative analyses. Diagnosands can also be defined for design properties that are often discussed informally but rarely subjected to formal investigation. For example one might define an inference as “robust” if the same inference is made under different analysis strategies. One might conclude that an intervention gives “value for money” if estimates are of a certain size and be interested in the probability that a researcher in correct in concluding that an intervention provides value for money.
We believe there is not yet a consensus around diagnosands for qualitative designs. However, in certain treatments clear analogues of diagnosands exist, such as sampling bias or estimation bias (e.g., Herron and Quinn Reference Herron and Quinn2016).

[003.md:17850-19758] Process Analytics in Political Science: How, Why and Where Next | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Process-Analytics-in-Political-Science-How-Why-Where-Next.pdf
logic.1 This work allows us to measure the observable implications of causal mechanisms, the 
‘cogs and wheels’ putting the social world into motion (Hedstroem and Ylikoski. 2010; 
Saetre, ND). These texts, and many of their authors, play leading roles in the pedagogy of the 
method, offering courses and modules at the Institute for Qualitative and Multi-Method 
Research, ECPR’s summer and winter methods schools, and the summer programs at the 
Inter-university Consortium for Political and Social Research (ICPSR). 
These mainstream process methods excel at telling causal stories – more formally, 
tracing causal processes – in increasingly rigorous ways. Many would argue that the 
application of Bayesian reasoning marks a real step-change in the method’s use (Book 
Symposium, 2023), and I agree. It allows qualitative researchers to nail the causal story in a 
way that many scholars thought impossible in the messy social world. 
So, what is the problem? Above, I suggested that these process tracing methods were 
starting to ‘hit a wall.’ The difficulties are of two types: (1) meta-theoretical; and (2) 
methodological, or the nuts-and-bolts work of process tracing. On the former, the earlier 
promise of a meta-theoretically plural process tracing has been lost in the various efforts to 
formalize it. Bennett and Checkel (2015) were explicit about this pluralism, even 
commissioning one chapter by an interpretive scholar (Pouliot, 2015). 
Indeed, Bayesian process tracers, by assigning probabilities and percentages to 
theoretical priors and pieces of evidence – numbers that are testing ‘hypotheses’ and not 
causal mechanisms – are moving away from the method’s mechanistic critical/scientific-
realist core and closer to neo-positivism.2 Such moves are hard to justify, especially at a time 
when much of social science is moving in the opposite direction – to relational ontologies.
