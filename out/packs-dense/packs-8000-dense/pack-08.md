# Evidence pack: critiques from quantitative causal inference selection bias post-treatment conditioning reshaped process tracing protocols since 2010

[129.md:100-1504] A Generalized Back-Door Criterion for Linear Regression | https://arxiv.org/html/2511.04060v7
A Generalized Back-Door Criterion for Linear Regression
Abstract
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. However, a general condition has not yet been fully established for settings in which mediators or nonlinear terms are included among the explanatory variables. To address this issue, this paper unifies Pearl’s single-door and back-door criteria and proposes a generalized criterion that enables the identification of causal effects not mediated by other explanatoly variables. In other words, for almost all parameter points in the parameter space of linear causal models, this criterion is a necessary and sufficient condition under which partial regression coefficients have a linear causal interpretation. In addition, this paper provides a quantitative characterization of post-treatment bias while controlling for confounding bias. These results are applicable to linear models with nonlinear terms, and the decomposition of linear and nonlinear causal effects is also discussed.
1 Introduction
The conditions under which partial regression coefficients admit a causal interpretation have been discussed in various studies. Among existing approaches, the back-door criterion (Pearl, 1998) and the conditional ignorability assumption (Rubin, 1974) are often regarded as among the most refined conditions.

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

[107.md:35767-36980] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
In fact, the relationship between theory and evidence in social inquiry is often surprisingly unclear, both in qualitative and quantitative work. We can perhaps illustrate it best, however, by reference to qualitative work, where the centrality of theory to inference has been most emphasized. In process tracing, theory is what justifies inferences. In their classic text on case-study approaches, George and Bennett (2005) describe process tracing as the search for evidence of “the causal process that a theory hypothesizes or implies” (6). Similarly, Hall (2003) conceptualizes the approach as testing for the causal-process-related observable implications of a theory; Mahoney (2010) indicates that the events for which process tracers go looking are those posited by theory (128); and Gerring (2006) describes theory as a source of predictions that the case-study analyst tests (116). Theory, in these accounts, is supposed to help us figure out where to look for discriminating evidence. What is not clear, however, is how deriving within-case empirical predictions from theory provide leverage on a causal question. From which elements of a theory can scholars derive informative observable implications?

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

[119.md:3185-4661] Integrated Inferences: Causal Models for Qualitative and ... | https://www.abebooks.com/9781107169623/Integrated-Inferences-Causal-Models-Qualitative-1107169623/plp
Integrated Inferences develops a framework for using causal models and Bayesian updating for qualitative and mixed-methods research. By making, updating, and querying causal models, researchers are able to integrate information from different data sources while connecting theory and empirics in a far more systematic and transparent manner than standard qualitative and quantitative approaches allow. This book provides an introduction to fundamental principles of causal inference and Bayesian updating and shows how these tools can be used to implement and justify inferences using within-case (process tracing) evidence, correlational patterns across many cases, or a mix of the two. The authors also demonstrate how causal models can guide research design, informing choices about which cases, observations, and mixes of methods will be most useful for addressing any given question. Introduces a Bayesian approach to the use of causal models to design and carry out qualitative and mixed-methods research. Addressed to researchers across the social sciences, this book shows how causal models allow us to combine extensive and intensive data strategies to answer both general and case-specific causal questions. This item is printed on demand. Shipping may be from our UK warehouse or from our Australian or US warehouses, depending on stock availability. Seller Inventory # 9781107169623
Quantity: 1 available
Seller: Books Puddle, Woodside, NY, U.S.A.
Condition: New.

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

[073.md:1620-3233] Introduction to Process Tracing | https://doi.org/10.4135/9781529669534
(2010).Causal Mechanisms in the Social Sciences. Annual Review of Sociology, 36,49-67. 
Journal Article
Ricks, J.I., & Liu, A.H.(2018).Process-tracing research designs. A practice guide. PS: Political Science & Politics, 51(4),842-846. 
Book Chapter
Seawright, J., & Collier, D.(2010).Glossary. Rethinking Social Inquiry, 267-303. 
Journal Article
Seawright, J., & Gerring, J.(2008).Case Selection Techniques in Case Study Research: A Menu of Qualitative and Quantitative Options. Political Research Quarterly, 61(2),294-308. 
Book
Van Evera, S.(1997).Guide to Methods for Students of Political Science. Cornell University Press, 
Book Chapter
Waldner, D.(2015).What Makes Process Tracing Good? Causal Mechanisms, Causal Inference, and the Completeness Standard in Comparative Politics. Process Tracing: From Metaphor to Analytic Tool, 126-152. 
Book Chapter
Bennett, A.(2009).Process Tracing: A Bayesian Perspective. Oxford Handbook of Political Methodology, 702-721. 
Journal Article
Fairfield, T., & Charman, A.A.(2017).Explicit Bayesian Analysis for Process Tracing: Guidelines. Opportunities and Caveats. Political Analysis , 25(3),363-380. 
Journal Article
Mahoney, J.(2012).The Logic of Process-Tracing Tests in the Social Sciences. Sociological Methods & Research, 41(4),570-597. 
Journal Article
Rohlfing, I.(2014).Comparative Hypothesis Testing Via Process-Tracing. Comparative Hypothesis Testing Via Process-Tracing, 43(4),606-642. 
Journal Article
Zaks, S.(2017).Relationships Among Rivals (RAR): A Framework for Analyzing Contending Hypotheses in Process-Tracing. Political Analysis , 25(3),344-362.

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
