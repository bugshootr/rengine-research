# Evidence pack: critiques from quantitative causal inference selection bias post-treatment conditioning reshaped process tracing protocols since 2010

[129.md:100-1504] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
A Generalized Back-Door Criterion for Linear Regression
Abstract
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. However, a general condition has not yet been fully established for settings in which mediators or nonlinear terms are included among the explanatory variables. To address this issue, this paper unifies Pearl’s single-door and back-door criteria and proposes a generalized criterion that enables the identification of causal effects not mediated by other explanatoly variables. In other words, for almost all parameter points in the parameter space of linear causal models, this criterion is a necessary and sufficient condition under which partial regression coefficients have a linear causal interpretation. In addition, this paper provides a quantitative characterization of post-treatment bias while controlling for confounding bias. These results are applicable to linear models with nonlinear terms, and the decomposition of linear and nonlinear causal effects is also discussed.
1 Introduction
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. Among existing approaches, the back-door criterion (Pearl, 1998) and the conditional ignorability assumption (Rubin, 1974) are often regarded as among the most refined conditions.

[097.md:39562-40949] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
- For application to quantitative analysis strategies in political science, Rohrer (2018) and Glynn and Quinn (2007) give clear introductions to how these methods can be used to motivate strategies for conditioning and adjusting for causal inference. García and Wantchekon (2015) demonstrate how these methods can be used to assess claims of external validity. With a focus on qualitative methods, Waldner (2015) uses causal diagrams to lay out a “completeness standard” for good process tracing. Weller and Barnes (2014) employ graphs to conceptualize the different possible pathways between causal and outcome variables among which qualitative researchers may want to distinguish. Generally, in discussions of qualitative methodology, graphs are used to capture core features of theoretical accounts, but are not developed specifically to ensure a representation of the kind of independence relations implied by structural causal models (notably, what is called the “Markov condition” in the literature). Moreover, efforts to tie these causal graphs to probative observations, as in Waldner (2015), are generally limited to identifying steps in a causal chain that the researcher should seek to observe.↩︎
- See Mosley (2013) for a treatment of complexities around interview research in political science and Evan S. Lieberman (2010) on strategies for historically oriented research.↩︎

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

[129.md:4330-5851] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
However, these results rely on specific structural assumptions; therefore, it is necessary to discuss this problem in a more generalized setting.
Against this background, we propose a generalized graphical criterion and provide, in a generic sense, a necessary and sufficient condition under which a partial regression coefficient coincides with a causal effect not mediated by other explanatory variables. In addition, we provide a quantitative characterization of post-treatment bias while controlling for confounding bias. This characterization shows that the joint structure of directed paths and back-door paths is the source of this bias, and that there exist structures that cannot be captured by the conventional concept of path blocking. Finally, we show that the above results can be applied to nonlinear data-generating processes and discuss a decomposition of linear and nonlinear causal effects.
The remainder of this paper is organized as follows. Section 2 introduces key terms as preliminaries. Section 3 formulates the problem addressed in this paper and presents the main theorems. This section also discusses the mechanisms underlying post-treatment bias and applications to nonlinear causal models. All proofs are presented in the Appendix.
2 Preliminaries
2.1 Model Setup
Let \(\bm{V}=\{X_{1},\dots,X_{N}\}\) be a finite set of random variables with nonzero variances. Note that \(\bm{V}\) may include unobservable variables. This paper considers the following model for the data-generating process:

[179.md:120-861] Building on Solid Ground: Robust Case Selection in Multi‐Method Research | https://doi.org/10.1111/spsr.12052
The social sciences are currently witnessing a trend toward multi‐method research (MMR). However, many important issues have not been sufficiently addressed so far. The focus of this paper is case selection for process tracing on the basis of regression results, which is the main point of intersection between the two methods. Based on a review, we first show that the current empirical and methodological literature does not fully appreciate the implications of modeling uncertainty and non‐robust quantitative results. The major problem is that non‐robust regression results may lead to invalid choices and faulty inferences. We develop a novel selection procedure that takes these issues into account and improves causal inference inMMR.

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

[107.md:35767-36980] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
In fact, the relationship between theory and evidence in social inquiry is often surprisingly unclear, both in qualitative and quantitative work. We can perhaps illustrate it best, however, by reference to qualitative work, where the centrality of theory to inference has been most emphasized. In process tracing, theory is what justifies inferences. In their classic text on case-study approaches, George and Bennett (2005) describe process tracing as the search for evidence of “the causal process that a theory hypothesizes or implies” (6). Similarly, Hall (2003) conceptualizes the approach as testing for the causal-process-related observable implications of a theory; Mahoney (2010) indicates that the events for which process tracers go looking are those posited by theory (128); and Gerring (2006) describes theory as a source of predictions that the case-study analyst tests (116). Theory, in these accounts, is supposed to help us figure out where to look for discriminating evidence. What is not clear, however, is how deriving within-case empirical predictions from theory provide leverage on a causal question. From which elements of a theory can scholars derive informative observable implications?

[065.md:9022-11025] 9074 Process Tracing and International Political Economy ... | https://www.eui.eu/Documents/DepartmentsCentres/SPS/Profiles/Checkel/Oxford-IPE-HB-CheckelChapter.1220.pdf
more as metaphor than as methodological tool.  It is puzzling that one stills sees this usage, as 
by 2015, the methods literature had elaborated the techniques and best practices for using the 
method in a rigorous manner (Beach and Pedersen 2013; Bennett and Checkel 2015). 
 Data from the two leading qualitative IPE/political-economy journals support these 
points.  For RIPE, 12 out of the 26 articles explicitly employing process tracing between 
2010 and 2020 do not cite any methodological text.  That is, in nearly half the cases (46%), 
the reader is told a key method will be process tracing, but given zero information on how the 
method will be used to make causal inferences or reconstruct interpretive narratives.  Four 
articles do have one citation to the process tracing literature, but it is to George and Bennett 
(2005). While this is for sure a foundational text – it put process tracing on the map for 
political scientists – it lacks the operational focus of later work (how do I use it?  what can go 
wrong?).5 
 For New Political Economy, the numbers are similar.  Of the 12 articles between 2010 
and 2020 that explicitly use process tracing, fully half (6 out of 12) do not cite any 
methodological text. 
 Second and consistent with a lack of engagement with the methodological literature, 
process tracing, even when it is the explicit method of choice for IPE scholars, is poorly 
defined. Several inductive studies do not specify in their method section that they will 
employ inductive process tracing (Quaglia 2012; Steinlin and Trampusch 2012; Piroska and 
Podvršič 2020). Others seem to mistake process tracing for content/discourse analysis (Wood 
and Ausserladscheider 2020). Indeed, researchers often use ‘process tracing’ to mean nothing 
more than her/his case study has a temporal element. 
 Third, the meta-theoretical and theoretical understanding of causal mechanisms is 
often underdeveloped in qualitative IPE.  Without hypothesized mechanisms, the use of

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

[040.md:268657-270074] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
Mahoney (this issue) is the one reviewer who sees a 
role for the methodology in what he calls “contested ob-
servations.” We take this to mean some causal links in the 
causal mechanism are noncontroversial while others gen-
50 | Authors meet Critics—Veil of ignorance Process Tracing
erate much debate. If  one looks at the causal mechanisms 
surrounding virtually any social science outcome of  seri-
ous substantive interest, there are almost certainly going 
to be aspects of  those causal claims that are controversial. 
Minimally, such an assessment requires a reasonably sys-
tematic survey of  competing causal claims and sources, 
precisely the activity that the veil of  ignorance approach 
is designed to strengthen. 
Mahoney is the most straightforward about his priors 
when he says that the extent of  the source bias prob-
lem should not be exaggerated. Beach (this issue) says the 
same thing: “The authors postulate—without evidence—
that confirmation bias is an endemic problem in process 
tracing, insinuating that much existing PT consists of  
“just-so stories” where researchers search for evidence 
that confirms their pet theory. In reality, contrary to what 
these authors write, confirmation bias in non-experimen-
tal science is not avoided by “blinding,” but instead by be-
ing one’s own strongest critic when evaluating empirical 
evidence, achieved in PT through thorough and transpar-

[088.md:17798-19033] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
Conditioning on a collider, as it is called, or endogenous selection bias is an increasingly recognized pitfall that can have devastating effects on the validity of causal claims (Elwert & Winship, 2014; Munafo et al., 2018; Richardson et al., 2019). Notably, the issue is not (only) about the representativity of the sample, where findings may not be applied to other populations. Endogenous selection bias is more pervasive in that it also biases the estimate itself, thus limiting internal validity. As with confounding, a frequent result of conditioning on a collider is a false-positive, finding an effect or association where there is none. Illustrative examples of how this bias works exactly can be found in Rohrer (2018) and Griffith et al. (2020). Collider bias completes the three fundamental causal configurations found in a DAG. A summary of these configurations and their immediate implications can be found in Table 2.
The relation between structural equation models and DAGs
As structural equation modeling (SEM) is a popular tool for educational technology research that is also frequently used for non-experimental research designs (e.g., Lai et al., 2016; Lee et al., 2010; Makransky & Lilleholt, 2018; Rahman et al.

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

[032.md:20405-21958] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
In Shadish, Cook, and Campbell (Reference Shadish, Cook and Campbell2002, 156), for example, the “elements of a design” consist of “assignment, measurement, comparison groups and treatments,” a definition that does not include questions of interest or estimation strategies. In some instances, quantitative researchers do present multiple elements of research design. Gerber and Green (Reference Gerber and Green2012), for example, examine data-generating models, estimands, assignment and sampling strategies, and estimators for use in experimental causal inference; and Shadish, Cook, and Campbell (Reference Shadish, Cook and Campbell2002) and Dunning (Reference Dunning2012) similarly describe the various aspects of designing quasi-experimental research and exploiting natural experiments.
In contrast, a number of qualitative treatments focus on integrating the many stages of a research design, from theory generation, to case selection, measurement, and inference. In an influential book on mixed method research design for comparative politics, for example, Geddes (Reference Geddes2003) articulates the links between theory formation (M), research question formulation (I), case selection and coding strategies (D), and strategies for case comparison and inference (A). King, Keohane, and Verba (Reference King, Keohane and Verba1994) and the ensuing discussion in Brady and Collier (Reference Brady and Collier2010) highlight how alternative qualitative strategies present tradeoffs in terms of diagnosands such as bias and generalizability.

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

[032.md:39388-40657] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
11.
Once declared, the design can be diagnosed not only in terms of its bias, but also as a function of quantities specific to Bayesian estimation approaches, such as the expected shift in the location and scale of the posterior distribution relative to the prior distribution. The diagnosis shows that the informative prior approach yields more certain and more biased inferences than the uniform prior approach. In terms of the bias-variance tradeoff, the informative priors decrease the posterior standard deviation by 40% relative to the uniform priors, but increase the bias by 33%.
Causal Inference
The approach to design diagnosis we propose can be used to declare and diagnose a range of research designs typically employed to answer causal questions in the social sciences.
Process Tracing
Although not all approaches to process tracing are readily amenable to design declaration (e.g., theory-building process tracing, see Beach and Pedersen Reference Beach and Pedersen2013, 16), some are. We focus here on Bayesian frameworks that have been used to describe process tracing logics (e.g., Bennett Reference Bennett, Bennett and Checkel2015; Humphreys and Jacobs Reference Humphreys and Jacobs2015; Fairfield and Charman Reference Fairfield and Charman2017).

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

[107.md:42250-43689] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
For application to quantitative analysis strategies in political science, Rohrer (2018) and Glynn and Quinn (2007) give clear introductions to how these methods can be used to motivate strategies for conditioning and adjusting for causal inference. García and Wantchekon (2015) demonstrate how these methods can be used to assess claims of external validity. With a focus on qualitative methods, Waldner (2015) uses causal diagrams to lay out a “completeness standard” for good process tracing. Weller and Barnes (2014) employ graphs to conceptualize the different possible pathways between causal and outcome variables among which qualitative researchers may want to distinguish. Generally, in discussions of qualitative methodology, graphs are used to capture core features of theoretical accounts, but are not developed specifically to ensure a representation of the kind of independence relations implied by structural causal models (notably, what is called the “Markov condition” in the literature). Moreover, efforts to tie these causal graphs to probative observations, as in Waldner (2015), are generally limited to identifying steps in a causal chain that the researcher should seek to observe.
11
1 Introduction
can help researchers assess, a priori, the relative expected informativeness of different evidentiary and case-selection strategies, conditional on how they think the world works and the question they want to answer.

[088.md:44938-46285] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
On the contrary, the past two decades have seen tremendous progress in developing quantitative methodological approaches to draw causal inferences from observational research. Where randomized experiments remove confounders from the picture entirely, research with observational data must account for potential biases by deliberately using state-of-the-art methods and employing substantive knowledge to reason causally. With an explicit goal of studying causal mechanisms (with or without experimental data), researchers may be encouraged to use, for example, propensity score matching, instrumental variable estimation, regression discontinuity, and much more (Antonakis et al., 2010). The conceptual basis for making decisions in light of this methodological pluralism can be found in causal reasoning with DAGs.
Spector (2020) lamented the lack of progress in educational technology, a phenomenon, we argue, that can be traced back to ineffective knowledge cumulation. Following West et al. (2020), we agree that undergirding robust educational technology in research and practice is good theory. We further posit that undergirding good theory is a robust body of causal knowledge, cumulated over time. Because no single study can test all hypotheses and rule out all alternative explanations, it is imperative to build on the work of others.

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

[107.md:24992-26273] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
Though the approach we use relies on models, we also highlight the importance of being skeptical toward models, checking their performance, and – to the extent possible – basing them on weaker, more defensible models. In practice, we sometimes find that progress, even for qualitative methods, relies on the kind of background knowledge that requires randomization. (See our discussions in Sections 11.2 and especially 15.1.1.) 2
Of course, even when randomization is possible, the conditions needed for clean inference from an experiment can sometimes be difficult to meet (Cook, 2018).
5
1 Introduction
1.1.2 Qualitative and Mixed-Method Inference Recent years have seen the elucidation of the inferential logic behind “process-tracing” procedures used in qualitative political science and other disciplines. On our read of this literature, the logic of process tracing depends on a particular form of model-based inference.3 While process tracing as a method has been around for more than three decades (e.g., George and McKeown, 1985), its logic has been most fully laid out by qualitative methodologists in political science and sociology over the last 20 years (e.g., Bennett and Checkel, 2015b; Brady and Collier, 2010; George and Bennett, 2005; Hall, 2003; Mahoney, 2010).

[146.md:140-1308] How Conditioning on Posttreatment Variables Can Ruin Your Experiment and What to Do about It | https://doi.org/10.1111/ajps.12357
Abstract In principle, experiments offer a straightforward method for social scientists to accurately estimate causal effects. However, scholars often unwittingly distort treatment effect estimates by conditioning on variables that could be affected by their experimental manipulation. Typical examples include controlling for posttreatment variables in statistical models, eliminating observations based on posttreatment criteria, or subsetting the data based on posttreatment variables. Though these modeling choices are intended to address common problems encountered when conducting experiments, they can bias estimates of causal effects. Moreover, problems associated with conditioning on posttreatment variables remain largely unrecognized in the field, which we show frequently publishes experimental studies using these practices in our discipline's most prestigious journals. We demonstrate the severity of experimental posttreatment bias analytically and document the magnitude of the potential distortions it induces using visualizations and reanalyses of real‐world data. We conclude by providing applied researchers with recommendations for best practice.

[088.md:33840-35229] Causal reasoning with causal graphs in educational technology research | https://doi.org/10.1007/s11423-023-10241-0
On the other hand, it is likely that even if study planning was done without DAGs, using them to reason about bias in the analysis stage can still be valuable in improving causal inferences and reducing bias.
When deciding which variables to include in a statistical model (that is, which variable to control for), there is a frequent appeal to include more rather than fewer third variables (Spector & Brannick, 2010). This applies in particular to observational research and is due to the—occasionally mistaken—assumption that with each covariate included, any bias potentially stemming from this variable is, in a way, cleaned out from the resulting estimate. Implicitly, this further assumes that controlling cannot do harm but only good. This unprincipled, overeager approach, sometimes called garbage-can regression (Achen, 2005), was already criticized by Meehl (1970), and its fallibility is apparent given the graphical causal inference framework presented here (Lee, 2012; Pearl, 2009; Rohrer, 2018). As shown, covariates can indeed eliminate confounding but can also bring trouble if they lead to overcontrol (blocking a mediator) or endogenous selection bias (controlling for a collider).
Put succinctly, there are good controls and bad controls, as well as some more ambiguous ones (Cinelli et al., 2021), and all can be directly derived from the graphical formalism of DAGs.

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

[028.md:75964-77511] Bayesian Nested Analysis | https://osf.io/download/fjk5v
Rohlﬁng, Ingo. 2008. What You See and What You Get: Pitfalls and Principles of Nested
Analysis in Comparative Research. Comparative Political Studies, 41(11), 1492–1514.
Rouder, Jeﬀrey N. 2014. Optional stopping: No problem for Bayesians. Psychonomic Bulletin
& Review, 21(2), 301–308.
Schneider, Carsten Q., & Rohlﬁng, Ingo. 2013. Combining QCA and Process Tracing in Set-
Theoretic Multi-Method Research. Sociological Methods & Research, 42(4), 559–597.
Seawright, Jason. 2016. Multi-Method Social Science: Combining Qualitative and Quantitative
Tools. Cambridge: Cambridge University Press.
Seawright, Jason, & Gerring, John. 2008. Case Selection Techniques in Case Study Research: A
Menu of Qualitative and Quantitative Options. Political Research Quarterly, 61(2), 294–308.
van Grootel, Leonie, Balachandran Nair, Lakshmi, Klugkist, Irene, & van Wesel, Floryt. 2020.
Quantitizing Findings from Qualitative Studies for Integration In Mixed Methods Reviewing.
Research Synthesis Methods, advance access.
Vanpaemel, Wolf. 2010. Prior sensitivity in theory testing: An apologia for the Bayes factor.
Journal of Mathematical Psychology, 54(6), 491–498.
Weller, Nicholas, & Barnes, Jeb. 2016. Pathway Analysis and the Search for Causal Mechanisms.
Sociological Methods & Research, 45(3), 424–457.
Zaks, Sherry. 2020. Updating Bayesian(s): A Critical Evaluation of Bayesian Process Tracing.
Political Analysis, advance access, 1–17.
35
Appendices
for manuscript Bayesian Nested Analysis
36
A Overview over formal notation and its meaning
In table A.

[029.md:111-1328] Qualitative inference from causal models | https://macartan.github.io/assets/pdf/papers/2017_qualdag.pdf
Qualitative Inference from Causal Models
Macartan Humphreys∗and Alan Jacobs†
Draft January 2017 (v 0.2): Comments welcome
Abstract
Process tracing is a strategy for inferring within-case causal eﬀects from observable
implications of causal processes. Bayesian nets, developed by computer scientists and
used now in many disciplines, provide a natural framework for describing such processes,
characterizing causal estimands, and assessing the value added of additional information
for understanding diﬀerent causal estimands. We describe how these tools can be used
by scholars of process tracing to justify inference strategies with reference to lower level
theories and to assess the probative value of new within-case information.
Contents
1 Introduction 2
2 Causes 5
2.1 The counterfactual model . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
2.2 Causal Models and Directed Acyclic Graphs . . . . . . . . . . . . . . . . . . 7
2.3 Queries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
2.4 Inference . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
2.5 A running example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17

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

[117.md:54578-55747] The Many Threats from Mechanistic Heterogeneity That Can Spoil Multimethod Research | https://doi.org/10.1007/978-3-031-12982-7_10
Beach, Derek, and Rasmus Brun Pedersen. 2019. Process-Tracing Methods: Foundations and Guidelines. Second Edition. Ann Arbor: University of Michigan Press.
- 
                    2.
                    
                      Beach, Derek, and Ingo Rohlfing. 2018. Integrating Cross-Case Analyses and Process Tracing in Set-Theoretic Research: Strategies and Parameters of Debate. Sociological Methods & Research 47(1): 3–36.
- 
                    3.
                    
                      Lieberman, Evan S. 2005. Nested Analysis as a Mixed-Method Strategy for Comparative Research. American Political Science Review 99 (03): 435–52.
- 
                    4.
                    
                      Seawright, Jason. 2016. Multi-Method Social Science: Combining Qualitative and Quantitative Tools. Strategies for Social Inquiry. Cambridge: Cambridge University Press.
- 
                    5.
                    
                      Schneider, Carsten Q., and Ingo Rohlfing. 2016. Case Studies Nested in Fuzzy-Set QCA on Sufficiency: Formalizing Case Selection and Causal Inference. Sociological Methods & Research 45 (3): 526–68.
- 
                    6.

[165.md:135-819] Process Tracing and the Problem of Evaluating Causal Relationships Within a Case | https://doi.org/10.1177/00483931261441189
Process tracing method in the social sciences seek to assess hypothesized causal mechanisms in individual cases, but practitioners face a problem: How to use within-case evidence to evaluate singular causal relationships within hypothesized mechanism. This paper presents a partial solution to this problem by treating detailed features of the outcomes as observable consequences of the hypothesized causal relationships, given suitable auxiliary assumptions. This approach is then illustrated through analysis of a process-tracing study by Vesla Weaver. The paper concludes by examining how the feature-based approach relates to other frameworks for assessing singular causal claims.

[107.md:386919-388019] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
The core steps in this procedure are: • to figure out all possible causal types implied by a DAG • to describe a set of distributions over these causal types • for any distribution over causal types, figure out the likelihood of any data pattern. With this likelihood in hand, we have enough to update our beliefs over distributions of causal types once we encounter the data. With updated beliefs about the distribution of causal types, we are ready, in turn, to pose any causal query of interest. This procedure can be seen as a generalization of the analysis used in Chickering and Pearl (1996) to study compliance. We use the same basic logic here, but now for arbitrary DAGs, data structures, and queries. Appendix shows how to implement all steps in code and provides a replication of the analysis in Chickering and Pearl (1996). 9.2.1 Setup We now describe the procedure in more detail. The key steps are as follows. 1. A DAG. As with process tracing, we begin with a graphical causal model specifying possible causal linkages between nodes. Our “chain” model for instance has DAG: X → M → Y.

[032.md:97821-99238] Declaring and diagnosing research designs | https://www.cambridge.org/core/journals/american-political-science-review/article/declaring-and-diagnosing-research-designs/3CB0C0BB0810AEF8FF65446B3E2E4926
Diagnosands such as bias can then be assessed relative to a true estimand of zero. This approach will not work for diagnosands like power or the Type-S rate. Second, set a series of potential outcomes functions that correspond to competing theories. This approach enables the researcher to judge whether the design yields answers that help adjudicate between the theories.
I Estimands. The estimand function creates a summary of potential outcomes. In principle, the estimand function can also take realizations of assignments as arguments, in order to calculate post-treatment estimands. Below, the estimand is the Average Treatment Effect, or the average difference between treated and untreated potential outcomes.
estimand <- declare_estimand(ATE = mean(Y_Z_1 − Y_Z_0))
D(1) The sampling strategy. Defines the distribution over possible samples for which outcomes are measured, p S.
In the example below each unit generated by P(U) is sampled with 10% probability. Again sampling describes a sampling strategy and not an actual sample.
sampling <- declare_sampling(n = 100)
D(2) The treatment assignment strategy. Defines the strategy for assigning variables under the notional control of researchers. In this example each sampled unit is assigned to treatment independently with probability 0.5. In designs in which the sampling process or the assignment process are in the control of researchers, p z is known.

[111.md:161-2402] Integrated Inferences by Macartan Humphreys, Alan M. Jacobs | https://www.abebooks.com/Integrated-Inferences-Macartan-Humphreys-Alan-Jacobs/32341660686/bd
Integrated Inferences. This item is unavailable.
Language: English
Published by Cambridge University Press, GB, 2023
- Hardcover
- New
See all details
Seller: Rarewaves.com USA, London, London, United KingdomRarewaves.com USA
AbeBooks seller since June 11, 2025
Condition: New
US$ 182.26
Item description from seller
There is a growing consensus in the social sciences on the virtues of research strategies that combine quantitative with qualitative tools of inference. Integrated Inferences develops a framework for using causal models and Bayesian updating for qualitative and mixed-methods research. By making, updating, and querying causal models, researchers are able to integrate information from different data sources while connecting theory and empirics in a far more systematic and transparent manner than standard qualitative and quantitative approaches allow. This book provides an introduction to fundamental principles of causal inference and Bayesian updating and shows how these tools can be used to implement and justify inferences using within-case (process tracing) evidence, correlational patterns across many cases, or a mix of the two. The authors also demonstrate how causal models can guide research design, informing choices about which cases, observations, and mixes of methods will be most useful for addressing any given question.…
Seller Inventory # LU-9781107169623
- Title
  Integrated Inferences
- Author
  Macartan Humphreys, Alan M. Jacobs
- Publisher
  Cambridge University Press, GB
- Publication year
  2023
- Condition
  New
- Binding
  Hardback
- Language
  English
- ISBN 10
  1107169623
- ISBN 13
  9781107169623
- Item weight
  975 grams
- Dimensions
  17.15 x 3.18 x 24.77 cm
"Synopsis" may belong to another edition of this title.
About the Author
Alan M. Jacobs is Professor of Political Science at the University of British Columbia, conducting research on comparative political economy in democratic settings. He has been President of the APSA's Qualitative and Multi-Method Research section, winner of the section's Mid-Career Achievement Award, and a regular instructor at the Institute for Qualitative and Multi-Method Research.
"About the title" may belong to another edition of this title.

[097.md:12337-13876] Chapter 1 Introduction | Integrated Inferences: Causal ... | https://macartan.github.io/integrated_inferences/HJC1.html
In addition to clarifying the logic of qualitative inference, we will argue that such causal models can also enable the systematic integration of qualitative and quantitative forms of evidence. Social scientists are increasingly developing mixed-method research designs, and research strategies that combine quantitative with qualitative forms of evidence (Small 2011). A typical mixed-methods study includes the estimation of causal effects using data from many cases as well as a detailed examination of the processes taking place in a few cases. Classic examples of this approach include Lieberman’s study of racial and regional dynamics in tax policy (Evan S. Lieberman 2003); Swank’s analysis of globalization and the welfare state (Swank (2002)); and Stokes’ study of neoliberal reform in Latin America (Stokes 2001). Major recent methodological texts provide the intellectual justification of this trend toward mixing, characterizing small-\(n\) and large-\(n\) analysis as drawing on a single logic of inference (King, Keohane, and Verba (1994)) and/or as serving complementary functions Collier, Brady, and Seawright (2010). The American Political Science Association now has an organized section devoted in part to the promotion of multimethod investigations, and the emphasis on multiple strategies of inference research is now embedded in guidelines from many research funding agencies (Creswell and Garrett 2008).
However, while scholars frequently point to the benefits of mixing correlational and process-based inquiry (e.g.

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

[009.md:250-1696] Updating Bayesian (s): A critical evaluation of Bayesian process tracing | https://www.cambridge.org/core/journals/political-analysis/article/updating-bayesians-a-critical-evaluation-of-bayesian-process-tracing/3F9504656A884F380AE64151F5C8BE06
Given the increasing quantity and impressive placement of work on Bayesian process tracing, this approach has quickly become a frontier of qualitative research methods. Moreover, it has dominated the process-tracing modules at the Institute for Qualitative and Multi-Method Research (IQMR) and the American Political Science Association (APSA) meetings for over five years, rendering its impact even greater. Proponents of qualitative Bayesianism make a series of strong claims about its contributions and scope of inferential validity. Four claims stand out: (1) it enables causal inference from iterative research, (2) the sequence in which we evaluate evidence is irrelevant to inference, (3) it enables scholars to fully engage rival explanations, and (4) it prevents ad hoc hypothesizing and confirmation bias. Notwithstanding the stakes of these claims and breadth of traction this method has received, no one has systematically evaluated the promises, trade-offs, and limitations that accompany Bayesian process tracing. This article evaluates the extent to which the method lives up to the mission. Despite offering a useful framework for conducting iterative research, the current state of the method introduces more bias than it corrects for on numerous dimensions. The article concludes with an examination of the opportunity costs of learning Bayesian process tracing and a set of recommendations about how to push the field forward.

[017.md:89-1960] Causal-process tracing | https://link.springer.com/chapter/10.1057/9781137016669_3
Abstract
In most small-N studies, the tracing of causal processes plays an important role. Very often, causal-process tracing (CPT) is used as a complementary technique to co-variational analysis (COV). Tracing the process that leads from a causal factor to an outcome makes it possible to enhance the internal validity of a causal claim that ‘x matters’ (Gerring 2007a: 173–84). This ‘added value’ is especially warranted when the compared cases are not as similar as they should be (to be ‘controlled’), when the co-variatonal analysis is indeterminate (because more than one independent variable co-varies with the dependent variable in a theoretically meaningful way), or when the measurement and classification of variables is not as clear-cut as it should be. We will provide examples for the combination of COV and CPT in Section 5.2, wherein we address overlaps and combinations of the three approaches to case study research.
Access this chapter
Tax calculation will be finalised at checkout
Purchases are for personal use only
Preview
Unable to display preview. Download preview PDF.
Similar content being viewed by others
Copyright information
© 2012 Joachim Blatter and Markus Haverland
About this chapter
Cite this chapter
Blatter, J., Haverland, M. (2012). Causal-Process Tracing. In: Designing Case Studies. Research Methods Series. Palgrave Macmillan, London. https://doi.org/10.1057/9781137016669_3
Download citation
- DOI: https://doi.org/10.1057/9781137016669_3
- Publisher Name: Palgrave Macmillan, London
- Print ISBN: 978-1-349-32085-1
- Online ISBN: 978-1-137-01666-9
- eBook Packages: Palgrave Political & Intern. Studies CollectionPolitical Science and International Studies (R0)
Keywords
These keywords were added by machine and not by the authors. This process is experimental and the keywords may be updated as the learning algorithm improves.

[057.md:22754-24253] Comparative Political Studies | https://comunicacaoeleitoral.ufpr.br/wp-content/uploads/2019/08/Mahoney-Qualitative-Methodology.pdf
studies (see Collier, Mahoney, & Seawright, 2004). Likewise, qualitative
methodologists may stress how the absence of variation on the dependent vari-
able is not a methodological fallacy for studies that analyze necessary causes
(Braumoeller & Goertz, 2000; Dion, 1998). These responses suggest that many
concerns about selection bias in qualitative research are a fundamental misap-
plication of ideas from regression analysis to qualitative research.
However, another response, more relevant in the present context,
involves the ways in which qualitative researchers constitute populations
and establish the scope of their theories. Most basically, qualitative analysts
often believe that samples drawn from large populations are heterogeneous
vis-à-vis the theories that interest them. Qualitative researchers therefore
choose to locate smaller populations of cases that exhibit sufficient simi-
larity to be meaningfully compared to one other. In particular, they attempt
to ensure that their populations of cases meet the assumptions of causal and
conceptual homogeneity that are required for most modes of causal infer-
ence in the social sciences (Goertz & Mahoney, 2005; Ragin, 2000).
The absence of homogeneity (i.e., heterogeneity) produces instability in
causal inference, and it can be generated in various ways. It may be that, in
cases outside an initial context, unknown or unanalyzable variables are pre-
sent that produce unstable causal inferences. Or the problem could be insta-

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

[076.md:102-1488] Process tracing, causal inference, and civil war | https://doi.org/10.1017/cbo9781139858472.010
Published online by Cambridge University Press: 05 November 2014
Introduction
Process tracing is an invaluable tool in the civil war scholar’s toolkit. Or, rather, it should be, for it provides the ability to move beyond statistical association toward causal inference about why (and how) outcomes are produced in civil war settings. Yet, scholars have too often neglected its use. Instead, great pains have been taken to construct research designs that (at best) are able to identify suggestive correlations between variables, but lack the ability to test the mechanism(s) at work. Qualitative research is not immune to this criticism, either, for process tracing, when properly conducted, establishes a standard for rigor that often goes unmet even in detailed historical cases (see also Evangelista, this volume, Chapter 6). This is an unfortunate state of affairs; without understanding the causal processes that underpin associations, we foreclose opportunities to advance our theories of civil war and contribute to debates about the efficacy of different policies in violent settings.
This chapter emphasizes the practicalities of marrying design-based inference with the strengths of process tracing to improve our ability to build and (especially) test theories about civil war onset and dynamics. Bennett and Checkel’s ten best practices for process tracing (this volume, pp.
