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

[028.md:16332-17728] Bayesian Nested Analysis | https://osf.io/download/fjk5v
13 The statistical signiﬁcance of ˆθ is taken as evidence that X
has an eﬀect (Lieberman 2005, 442). The sign of the estimate is used to infer the direction of
the eﬀect (Lieberman 2005, 439). When one estimates a negative and statistically signiﬁcant
12We would infer the absence of a systematic mechanism when the evidence indicates that the mechanism is
singular and speciﬁc to its time and space (Glennan 2010).
13Signiﬁcance testing follows null hypothesis signiﬁcance testing (NHST), as used in Lieberman (2005) and
the studies that we reviewed (Appendix Section B).
6
Table 1: Comparison of FNA and BNA
Element FNA BNA
Estimation in
quantitative analysis Point estimate ˆθ Posterior distribution π(θ|DQUANT )
Testing in
quantitative analysis Signiﬁcance testing Bayes factor
Quantitative evidence for
what mechanism is present Sign of ˆθ Updated conﬁdence in
mechanism using Bayes factorEvidence that mechanism
is present
Statistical signiﬁcance
of ˆθ
Expected strength of
qualitative evidence Not discussed
Width and location of highest
density interval for
π(θ|DQUANT )
Case selection for
process tracing Residuals based on ˆθ Residuals based on posterior predictive sampling
Strength of evidence
for mechanism
in process tracing
Does not apply Likelihood ratio
Kind of inference about
mechanism in process tracing Present or absent Posterior level of conﬁdence in presence of mechanism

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

[107.md:35767-36980] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
In fact, the relationship between theory and evidence in social inquiry is often surprisingly unclear, both in qualitative and quantitative work. We can perhaps illustrate it best, however, by reference to qualitative work, where the centrality of theory to inference has been most emphasized. In process tracing, theory is what justifies inferences. In their classic text on case-study approaches, George and Bennett (2005) describe process tracing as the search for evidence of “the causal process that a theory hypothesizes or implies” (6). Similarly, Hall (2003) conceptualizes the approach as testing for the causal-process-related observable implications of a theory; Mahoney (2010) indicates that the events for which process tracers go looking are those posited by theory (128); and Gerring (2006) describes theory as a source of predictions that the case-study analyst tests (116). Theory, in these accounts, is supposed to help us figure out where to look for discriminating evidence. What is not clear, however, is how deriving within-case empirical predictions from theory provide leverage on a causal question. From which elements of a theory can scholars derive informative observable implications?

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

[018.md:21138-22766] Combining process tracing and synthetic control method: Bridging two ways for making causal inference in case studies | https://irvapp.fbk.eu/wp-content/uploads/2021/02/WP_IRVAPP_2021-01.pdf
8 Since several European countries are affected by the Euro introduction, the analysis is performed for 
multiple-treated units. 
 
7 
 
explanation is reached by identifying the mechanisms through which the outcome of interest is 
generated (Bennett 2008a; George and Bennett 2005; Hall 2006; Bennett and George 2001). In other 
words, given that the notion of causal chain and underlying process imply that there is not too much 
proximity between the initial cause and the outcome of interest, one may rely on the intermediating 
mechanisms to make causal inference (Mayntz 2004).  
In order to trace processes, researchers usually rely on particular information, called causal process 
observations (CPOs). A CPO can be defined as ‘‘[a]n insight or piece of data that provides 
information about context, process or mechanism, and that contributes distinctive leverage in causal 
inference” (Collier, Brady, and Seawright 2010). CPOs can thus be viewed as piece of evidence 
resulting from some combination or accumulation of empirical observations and other contextual 
information about certain processes occurred within a single case. In other words, CPOs reflect in-
depth knowledge of sequential processes rather than data collected as part of a systematized array of 
variables. CPOs may be either qualitative or quantitative in nature. However, each piece of evidence 
is qualitatively different so that they remain reciprocally non-comparable (Gerring 2007). 
Furthermore, causal inference is made via within-case analysis. In other words, PT is a within-case 
method irrespective of the number of cases considered.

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

[097.md:27179-28492] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
Yet we also show how causal models can address issues central to process tracing, such as how to select cases for examination, how to think about the probative value of causal process observations, and how to structure our search for evidence, given finite resources.
Third, we provide a set of usable tools for implementing the approach. We provide software, the CausalQueries package, that researchers can use to make research design choices and draw inferences from the data.
There are also important limits to this book’s contributions and aims. First, while we make use of Bayesian inference throughout, we do not engage here with fundamental debates over or critiques of Bayesianism itself. (For excellent treatments of some of the deeper issues and debates, see, for instance, Earman (1992) and Fairfield and Charman (2017).)
Second, this book does not address matters of data collection (e.g., conducting interviews, searching for archival documents) or the construction of measures. For the most part, we assume that reliable data can be gathered (even if it is costly to do so), and we bracket the challenges that surround the measurement process itself.10 That said, a core concern of the book is using causal models to identify the kinds of evidence that qualitative researchers will want to collect.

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

[048.md:55062-56993] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
Process tracing can also readily be combined with quantitative techniques in a mixed-
method design. Building upon Lieberman’s (2005, 2009) idea of nested analysis, for example, it 
can be applied to a few cases selected from a statistical analysis to clarify whether the direction 
of causal influence is indeed from the independent variable to the dependent variable, and not the 
reverse, and to help assess whether any observed correlations might be spurious.5 In these ways, 
process tracing on the mechanisms hypothesized in statistical models can greatly increase the 
confidence in the causal significance of the correlations identified in them. 
In a variation on the above, (quasi-) quantitative techniques such as agent-based 
modeling can be used to check the plausibility of inferences about causal mechanisms derived 
from process tracing. Consider contemporary research on civil war, where a central finding is 
                                                           
5 Nested analysis is just one of several mixed-method designs where process tracing can play a central role. See 
Dunning, this volume. 
  Process Tracing: From Philosphical Roots to Best Practice    25 
 
that such conflicts are anything but ‘civil’: mechanisms of transnational diffusion play central 
roles. Scholars have now utilized process tracing to document a number of these mechanisms, 
including framing, resource mobilization and social learning (Checkel, 2013: passim). 
Such findings can be strengthened through the careful application of agent-based 
modeling, where one assesses the plausibility of the mechanisms by using computer simulation. 
If the results of the simulations resemble the empirical patterns of conflict diffusion uncovered 
through process tracing, then the validity of the posited causal relation is strengthened (Nome 
and Weidmann, 2013; see also Hoffmann, 2008; and Hedstroem and Ylikoski, 2010: 62–63).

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

[009.md:250-1696] Updating Bayesian (s): A critical evaluation of Bayesian process tracing | https://www.cambridge.org/core/journals/political-analysis/article/updating-bayesians-a-critical-evaluation-of-bayesian-process-tracing/3F9504656A884F380AE64151F5C8BE06
Given the increasing quantity and impressive placement of work on Bayesian process tracing, this approach has quickly become a frontier of qualitative research methods. Moreover, it has dominated the process-tracing modules at the Institute for Qualitative and Multi-Method Research (IQMR) and the American Political Science Association (APSA) meetings for over five years, rendering its impact even greater. Proponents of qualitative Bayesianism make a series of strong claims about its contributions and scope of inferential validity. Four claims stand out: (1) it enables causal inference from iterative research, (2) the sequence in which we evaluate evidence is irrelevant to inference, (3) it enables scholars to fully engage rival explanations, and (4) it prevents ad hoc hypothesizing and confirmation bias. Notwithstanding the stakes of these claims and breadth of traction this method has received, no one has systematically evaluated the promises, trade-offs, and limitations that accompany Bayesian process tracing. This article evaluates the extent to which the method lives up to the mission. Despite offering a useful framework for conducting iterative research, the current state of the method introduces more bias than it corrects for on numerous dimensions. The article concludes with an examination of the opportunity costs of learning Bayesian process tracing and a set of recommendations about how to push the field forward.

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

[065.md:4058-6163] 9074 Process Tracing and International Political Economy ... | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Oxford-IPE-HB-CheckelChapter.1220.pdf
Page | 2  
 
method, but less attentive to the natural follow-on: the within case methods needed to carry 
out the case study.  This is surprising as the methods literature on such within-case methods 
(process tracing, interviews, document analysis, discourse, ethnography) is by now quite 
substantial. 
 If my first section is backward looking, the next looks to the future. As qualitative IPE 
scholars begin to utilize methods such as process tracing, I argue they should not be passive 
consumers of the technique.  Instead, they should use the turn to process tracing to advance it 
in three ways.  For one, they should push process tracing to be more transparent, but not by 
applying Bayesian logic.  In addition, these scholars are well-placed to help process tracers 
address a neglected issue: the additional methods process tracing requires to gather data on its 
causal mechanisms.  I will call this the challenge of developing within-process-tracing 
methods.  Finally, those qualitative IPE scholars who work interpretatively should help 
develop the currently missing interpretative variant of process tracing.  
 I offer one caveat before beginning. Qualitative IPE is not alone in its neglect of 
process tracing or the operational use of qualitative methods more generally.  This methods-
empirics disconnect is also evident in constructivist international-relations (IR) theory 
(Checkel 2018), while historical institutionalists and students of comparative historical 
analysis confront serious methodological challenges in measuring one of their central 
concepts: critical junctures (Symposium 2017). Thus, while my arguments and critiques here 
address qualitative IPE, they likely generalize to other political science subfields where 
qualitative methods play an important role. 
II. Process Tracing and IPE – An Overview 
 How do qualitative IPE researchers use their methods?  To answer this question, I 
focus on the period 2010-20, and survey the following literature and sources: the journals 
Review of International Political Economy (RIPE), New Political Economy (NPE),

[063.md:66025-67388] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
Humphreys and Jacobs argue that the core logic of their approach is most closely connected to PT and Bayesian inference, and they maintain that formally representing theories as DAGs helps guide methodological choices in both PT and quantitative analysis in ways that modify some traditional advice about how to carry out PT. Contrary to some earlier advice on case selection, for example, they argue that model-based inference demonstrates that for many inferential purposes “on the regression line” cases, or cases in which the outcome of interest occurred, are not necessarily the most informative. Optimal case selection, in their view, depends on the population distribution of different kinds of cases and the probative value of the available evidence. They also argue that the focus on intervening causal chains (mediators) in PT can sometimes be less productive than examining moderating conditions (moderators). Finally, DAGs can inform choices in multimethod work between breadth (how many cases to study) and depth (how intensively to study individual cases).
More generally, Humphreys and Jacobs argue that their approach dissolves the usual distinctions between qualitative and quantitative research, and that it can address and integrate case level and population level queries.
8.6 Conclusions
PT methods have many uses and comparative advantages.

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

[097.md:16607-18024] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
In their classic text on case-study approaches, George and Bennett (2005) describe process tracing as the search for evidence of “the causal process that a theory hypothesizes or implies” (6). Similarly, P. A. Hall (2003) conceptualizes the approach as testing for the causal-process-related observable implications of a theory; Mahoney (2010) indicates that the events for which process tracers go looking are those posited by theory (128); and Gerring (2006) describes theory as a source of predictions that the case-study analyst tests (116). Theory, in these accounts, is supposed to help us figure out where to look for discriminating evidence.
What is not clear, however, is how deriving within-case empirical predictions from theory provide leverage on a causal question. From which elements of a theory can scholars derive informative observable implications? How do the evidentiary requisites for drawing a causal inference, given a theory, depend on the particular causal question of interest—on whether, for instance, we are interested in identifying the cause of an outcome in a case, estimating an average causal effect, or identifying the pathway through which an effect is generated? Perhaps most confusingly, when a theory tells us what to look for to draw an inference, are we to make the inferences that we draw be about the theory itself or are we constrained to making theory-dependent inferences?

[065.md:27087-29091] 9074 Process Tracing and International Political Economy ... | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Oxford-IPE-HB-CheckelChapter.1220.pdf
scientist no less - on how to establish one’s positionality in an interview context (Fujii 2017; 
see also Fujii 2010).  If Moravcsik’s transparency index allows us to see the data, a 
positionality index helps one better understand the social process through which that data was 
constructed. 
Her interview data now in hand, transparently collected, the IPE process tracer now 
needs to figure out what that data means – the data analysis.  What causal inferences can she 
glean from it?  This is where Bayesianism enters the picture, with the argument being it 
improves and make more visible the logic behind the causal inferences we make in process 
tracing (Bennett 2015; Fairfield and Charman 2017; Fairfield and Charman 2019). A number 
of leading scholars support it and Bayesian process tracing is being taught widely, as shown 
above. 
 Does the use of Bayesianism result in better, more rigorous and transparent 
applications of process tracing?  Proponents cautiously answer in the affirmative (Fairfield 
and Charman 2017), while critics argue that the application of Bayesian logic is undercut by a 
number of logical and practical challenges (Zaks 2021). My own view accords more with the 
critics. Bayesian process tracing offers little improvement over the way the method has been 
carried out previously – for three reasons. 
 First, Bayesian logic cannot work with inductive forms of process tracing, as one has 
no (deductively derived) theoretical priors to which values can be assigned.  This was a 
limitation recognized early in the debate (Bennett 2015, 276), but has since been forgotten. 
Second, applying Bayesian logic and its accompanying mathematical formulas requires the 
assignment of estimated probabilities on the prior likelihood a theory is true as well as the 
likelihood of finding evidence (in two different ways).  Bayesian analysis is impossible 
without these three estimated probabilities, which are derived in a subjective manner lacking 
any transparency.

[097.md:13876-15278] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
, Collier, Brady, and Seawright (2010), p.~181), and have sometimes mapped out broad strategies of multimethod research design (Evan S. Lieberman (2005), Seawright and Gerring (2008), Seawright (2016)), they have rarely provided specific guidance on how the integration of inferential leverage should unfold. In particular, the literature has not supplied specific, formal procedures for aggregating findings—whether mutually reinforcing or contradictory—across different modes of analysis.6
As we aim to demonstrate in this book, however, grounding inference in causal models provides a very natural way of combining information of the \(X,Y\) variety with information about the causal processes connecting \(X\) and \(Y\). The approach that we develop here can be readily addressed both to the case-oriented questions that tend to be of interest to qualitative scholars and to the population-oriented questions that tend to motivate quantitative inquiry.
As will become clear, when we structure our inquiry in terms of causal models, the conceptual distinction between qualitative and quantitative inference becomes hard to sustain. Notably, this is not because all causal inferences depend fundamentally on covariation but because in a causal-model-based inference, what matters for the informativeness of a piece of evidence is how that evidence alters beliefs about a model, and in turn, a query.
