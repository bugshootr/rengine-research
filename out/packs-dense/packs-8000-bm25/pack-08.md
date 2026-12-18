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

[057.md:21317-22754] Comparative Political Studies | https://comunicacaoeleitoral.ufpr.br/wp-content/uploads/2019/08/Mahoney-Qualitative-Methodology.pdf
useful to briefly consider the critiques before turning to the positive contribu-
tion of qualitative methodology. Achen and Snidal (1989), Geddes (2003), and
 at Harvard Libraries on January 29, 2010 http://cps.sagepub.comDownloaded from 
King, Keohane, and Verba (1994) all suggest that selection bias in small-N
studies produces serious error that can be avoided in good large-N, quantita-
tive research. The heart of the criticism is that qualitative studies “select on the
dependent variable” and thereby fail to study samples with the full range of
variation on this variable. Indeed, qualitative studies sometimes select only
cases with the same value on the dependent variable, frequently an extreme
value (e.g., exceptionally high growth rates), and thus from the perspective of
mainstream statistical analysis cannot identify the causal factors that differen-
tiate cases with this value from those without it. In specifically the field of
comparative politics, Geddes has been most forceful in arguing that selection
on the dependent variable is a major problem in well-known works on eco-
nomic growth (Johnson, 1987), social revolution (Skocpol, 1979), and infla-
tion (Hirschman, 1973).
One response of qualitative researchers to these concerns is to emphasize
how within-case analysis, a technique of causal assessment discussed below, is
not subject to the same kinds of selection issues that arise in large-N regression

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

[029.md:10830-12304] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
show how researchers, having encoded their background knowledge in graphical form, can
then use a set of simple graph-analytic rules to distinguish informative from uninformative
data, given prior observations. As we show, the graphical relations that are critical for
within-case inference are, in a certain sense, the opposite of those that are central to cross-
case inference. For quantitative analysis drawing on cross-case correlations, knowledge that
ﬂows of information between variables are blocked, given what has been observed, provides
a justiﬁcation for drawing causal claims from correlations between variables; conditioning
on confounders blocks dependencies that would otherwise bias correlational results. For
qualitative analysis using case-level data, in contrast, knowledge that information ﬂows
between observable and query nodes are open indicates that additional within-case information
would be informative about causal estimands given what is already known.
We further show how a model’s structural equations—which can be non-parametric and
express uncertainty about the functional form characterizing causal relations—can be used
to derive the probative value of clues.
The framework thus provides guidance on within-case research design, for a given estimand
of interest, conditional on the researcher’s beliefs about how the world works. By the same
token, the approach gives process tracers a principled way of grounding their causal inferences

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
