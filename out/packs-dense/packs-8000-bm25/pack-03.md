# Evidence pack: equifinality in comparative case studies process tracing versus Bayesian causal inference

[042.md:241050-242387] and Contemporary Political Science | https://www.qmmrpublication.com/_files/ugd/7e043e_0cfb20e039a04476a423fbd1766f00db.pdf
Comparative designs do causal inference by 
comparing cases. This is for example treatment versus 
control cases in experiments. In QCA, the core logical 
minimization procedure involves case comparisons. 
The clearest and most obvious choice today would be 
matching. In a matched pair design, one has treatment 
versus control with matching on confounders. This is 
clearly very similar to Mill’s method of  difference or 
the classic most similar systems design. Hence, it is not 
surprising that scholars have argued for its application in 
the qualitative methods space. Weller and Barnes (2014) 
as well as Nielsen (2016) have drawn attention to the 
fact that matching is the current methodology for doing 
paired comparisons. If  the work in question is not doing 
this, then I do not consider it “comparative” in terms of  
causal inference.
 I argue that most of  those doing multiple case 
studies, basically more than two, are doing what I will 
call serial case studies. They are examining a theory or 
hypothesis across multiple cases and arguing that their 
theory or hypothesis works in these cases. It is serial 
because this is done one case at a time, often using the 
kinds of  methodologies of  process tracing that Mahoney 
so nicely describes in his book.
 It is useful to go back to a classic in the comparative

[042.md:242387-243784] and Contemporary Political Science | https://www.qmmrpublication.com/_files/ugd/7e043e_0cfb20e039a04476a423fbd1766f00db.pdf
case study literature, the book that introduced or made 
famous focused case comparisons. This is of  course the 
George and Smoke book on deterrence in American 
foreign policy (1974). What did they actually do in this 
book? They had a series of  questions that they asked of  
the eleven cases of  deterrence analyzed in the book. In 
modern language this would be roughly coding eleven 
cases on a variety of  variables. In the conclusions and 
an important appendix, they ask about what kinds of  
generalizations they can arrive at given their analysis. 
2  I have looked at many of  them published by major university presses over the last couple of  years, for example, there are a significant 
number in security studies published by Princeton and Cornell.
This illustrates a serial case study: a series of  hypotheses 
or theory is applied sequentially across multiple cases. 
There is no paired design at all, and hence no comparative 
causal inference.
Leaping forward several decades we can look at 
Fairfield and Charman’s (2021) recent APSA paper 
entitled, “Bayesian inference with multiple cases: 
unifying process tracing and comparative analysis.” Quite 
interestingly, they note in the first paragraph the move 
away from “comparative” case studies to within-case 
process tracing in general. They then want to integrate 
the two within a Bayesian framework. In their example

[050.md:94031-95569] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
of Political Methodology”. Chapter Process Tracing: a Bayesian Perspective, edited by Janet
M. Box-Steffensmeier, 702–721. Oxford University Press.
Bennett, Andrew, and Colin Elman. 2007. “Case study methods in the international relations
subfield”. Comparative Political Studies 40 (2): 170–195.
Collier, David. 2011. “Understanding process tracing.” PS: Political Science & Politics 44 (4):
823–830.
Fairfield, Tasha, and Andrew E. Charman. 2022. Social inquiry and Bayesian inference:
Rethinking qualitative research. Cambridge University Press.
Falleti, Tulia G. 2015. “The comparative sequential method”. In Advances in comparative-
historical analysis, 211–239. Cambridge University Press.
Fisher, Ronald Aylmer. 1935. The design of experiments. Edinburgh / London: Oliver & Boyd.
Fog, Agner. 2023. “Biased Urn Theory”. Vignette for the BiasedUrn R Package.
George, Alexander L., and Andrew Bennett. 2005. Case studies and theory development in the
social sciences. MIT Press.
Gerring, John. 2004. “What is a case study and what is it good for?” American political science
review 2 (98): 341–354.
39
Glynn, Adam, and Nahomi Ichino. 2015. “Using qualitative information to improve causal
inference”. American Journal of Political Science 59 (4): 1055–1071.
Hall, Peter. 2013. “Tracing the progress of process tracing”. European political science 12 (1):
20–30.
Holland, Paul W. 1986. “Statistics and causal inference”. Journal of the American statistical
Association 81 (396): 945–960.
Humphreys, Macartan, and Alan M. Jacobs. 2015.

[050.md:59836-61293] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
Comparative studies in society and history 22 (2): 174–197.
Skocpol, Theda, and Margaret Somers. 1980. “The uses of comparative history in macrosocial
inquiry”. Comparative studies in society and history 22 (2): 174–197.
Small, Mario. 2009. “How many cases do I need?’ On science and the logic of case selection in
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
– . 2021. “Updating Bayesian (s): A critical evaluation of Bayesian process tracing”. Political
Analysis 29 (1): 58–74.
– . 2022. “Return to the scene of the crime: Revisiting process tracing, Bayesianism, and
murder”. Political Analysis 30 (2): 306–310.
22
Table of contents
1 Introduction 1
2 Setting the problem 3
3 The urn model without randomization 5
3.1 Why this p-value is conservative . . . . . . . . . . . . . .

[050.md:56781-58358] a method for calculating p-values for qualitative causal inference | https://arxiv.org/pdf/2310.13826
Barrenechea, Rodrigo, and James Mahoney. 2019. “A set-theoretic approach to Bayesian process
tracing.” Sociological Methods & Research 48.3 48 (3): 451–484.
Beach, Derek, and Rasmus Brun Pedersen. 2019. Process-Tracing Methods, Foundations and
Guidelines. University of Michigan Press.
Bennett, Andrew. 2008. “The Oxford Handbook of Political Methodology The Oxford Handbook
of Political Methodology”. Chapter Process Tracing: a Bayesian Perspective, edited by Janet
M. Box-Steffensmeier, 702–721. Oxford University Press.
Bennett, Andrew, and Colin Elman. 2007. “Case study methods in the international relations
subfield”. Comparative Political Studies 40 (2): 170–195.
Collier, David. 2011. “Understanding process tracing.” PS: Political Science & Politics 44 (4):
823–830.
Fairfield, Tasha, and Andrew E. Charman. 2022. Social inquiry and Bayesian inference:
Rethinking qualitative research. Cambridge University Press.
Falleti, Tulia G. 2015. “The comparative sequential method”. In Advances in comparative-
historical analysis, 211–239. Cambridge University Press.
Fisher, Ronald Aylmer. 1935. The design of experiments. Edinburgh / London: Oliver & Boyd.
Fog, Agner. 2023. “Biased Urn Theory”. Vignette for the BiasedUrn R Package.
George, Alexander L., and Andrew Bennett. 2005. Case studies and theory development in the
social sciences. MIT Press.
Gerring, John. 2004. “What is a case study and what is it good for?” American political science
review 2 (98): 341–354.
Glynn, Adam, and Nahomi Ichino. 2015. “Using qualitative information to improve causal
inference”.

[063.md:72449-73613] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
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

[089.md:13574-15015] Explicit Bayesian Analysis for Process Tracing: Guidelines, ... | https://app.cochat.ai/papers/10.1017/pan.2017.14
- Bayesian Methods: A Social and Behavioral Sciences Approach, Second Edition Gill, J. (2007) · Chapman & Hall/CRC eBooks · doi:10.1201/9781420010824 · Cited by 124
- A Case for Cases: Comparative Narratives in Sociological Explanation Abell, P. (2009) · Sociological Methods & Research · doi:10.1177/0049124109339372 · Cited by 79 · cited 1× “Abell(2009)sharessome similarities with our approach but focuses on inferring the existence of single causal “links” in a narrative and does not recognize the importance of assessing well-posed alternative explanations rather than asking whether a given causal mechanism is present or absent.” Background
- Disciplining our conjectures: Systematizing process tracing with Bayesian analysis Bennett, A. (2014) · Process Tracing · doi:10.1017/cbo9781139858472.015 · Cited by 25
- A Set-Theoretic Approach to Bayesian Process Tracing Barrenechea, R., & Mahoney, J. (2019) · Sociological Methods & Research · doi:10.1177/0049124117701489 · Cited by 20
- DATA ANALYSIS – A DIALOGUE WITH THE DATA Sivia, D. S. (2006) · Advanced Mathematical and Computational Tools in Metrology (AMCTM) · doi:10.1142/9789812774187_0010 · Cited by 9
- Integrative Multi-Method Research Seawright, J. (2016) · Cambridge University Press eBooks · doi:10.1017/cbo9781316160831.001 · Cited by 5
- Enhancing Causal Inference in Comparisons Rohlfing, I. (2012) · Case Studies and Causal Inference · doi:10.1057/9781137271327_5

[156.md:139-1204] Bayesian Causal Inference in Process Tracing – The Importance of Being Probably Wrong | https://papers.ssrn.com/abstract=2301453
In response to King, Keohane, and Verba’s (1994) frequentist plea for causal inference, the qualitative methods literature particularly emphasized causal inference can and should be Bayesian. The appealing feature of Bayesian causal inference is that one uses evidence to update our confidence in a causal statement. The present paper starts with reviewing the existing arguments on Bayesian case studies and process tracing. A comparison of the claims with Bayes theorem shows that they are incomplete. It is either impossible to engage in Bayesianism or Bayesian inference is only possible under specific conditions that are left implicit. A formal, but simple exposition of Bayes theorem and an empirical example show that Bayesian causal inference requires the specification of three parameters by invoking theory and empirical insights. The formal exposition is used to formulate guidelines on valid case selection and causal inference in Bayesian process tracing. Moreover, I derive minimum requirements that must be met for carrying out informal Bayesianism.

[063.md:54534-55696] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
PT can assess multiple treatments or explanations by considering the likelihood of evidence under each of them.
- Path dependence. PT can untangle path dependence by examining the sequencing of events and the observable implications of theories about path-dependent mechanisms like positive returns to scale, learning by doing, first mover advantages, complementary institutions, and so on (Bennett & Elman, 2006). Most, if not all, of the research on path-dependency uses PT case studies rather than quantitative analysis.
- Equifinality. Equifinality is the existence of alternative paths to the same outcome. These paths may have many or no independent variables in common. Case studies using PT can chart out different paths to the outcome one case at a time.
- Non-independence of cases. PT can assess the evidence on mechanisms that create dependences among cases, such as learning or emulation from one case to another.
- Potential confounders. PT can assess whether any potential confounders identified in the course of research have a causal path to the outcome.
8.4.3 Process Tracing in Multimethod Research
PT can also be combined with other methods.

[013.md:7682-9293] Process tracing methods | https://link.springer.com/chapter/10.1007/978-3-658-16936-7_43
Houndmills: Palgrave Macmillan.
- Rohlfing, Ingo. 2014. Comparative hypothesis testing via process tracing. Sociological Methods and Research 43(4): 606–642.
- Runhardt, Rosa W. 2015. Evidence for causal mechanisms in social science: Recommendations from woodward’s manipulability theory of causation. Philosophy of Science 82(5): 1296–1307.
- Russo, Federica, and Jon Williamson. 2007. Interpreting causality in the health science. International Studies in the Philosophy of Science 21(2): 157–170.
- Russo, Federica, and Jon Williamson. 2011. Generic versus single-case causality: The case of autopsy. European Journal of the Philosophy of Science 1(1): 47–69.
- Schimmelfennig, F. 2003. The EU, NATO and the integration of Europe. Rules and rhetoric. Cambridge: Cambridge University Press.
- Schneider, Carsten Q, and Ingo Rohlfing. 2013. Combining QCA and process tracing in set-theoretical multi-method research. Sociological Methods and Research 42(4): 559–597.
- Schneider, Carsten Q, and Ingo Rohlfing. 2016. Case studies nested in fuzzy-set QCA on sufficiency: Formalizing case selection and causal inference. Sociological Methods & Research 45(3): 526–568. https://doi.org/10.1177/0049124114532446.
- Sil, Rudra, and Peter J. Katzenstein. 2010. Beyond paradigms: Analytical eclecticism in the study of world politics. Basingstoke: Palgrave Macmillan.
- Swedberg, Richard. 2012. Theorizing in sociology and social science: Turning to the context of discovery. Theoretical Sociology 41(1): 1–40.
- Tannenwald, Nina. 1999. The nuclear taboo: The united states and the normative basis of nuclear non-use.

[074.md:20303-21750] Process Tracing, Causal Inference, and Civil War - Jason Lyall | https://www.jasonlyall.com/wp-content/uploads/2013/12/process.pdf
This task is especially relevant for cross-national studies, where the language of
mechanisms is often invoked in fairly coarse terms — state capture, for example, or oppor-
tunity costs — that obscures rather than reveals the causal processes unfolding at diﬀerent
subnational levels (Sambanis, 2004; Bazzi and Blattman, 2011; Berman and Couttenier, 2013;
see also Checkel 2013, ch.1). Similarly, cross-national studies that rely on exogenous events
such as price commodity shocks to explore changes in conﬂict incidence across diﬀerent states
could be strengthened by using process tracing to clarify the channel(s) through which a
shock aﬀects state capacity or rebel recruitment at the subnational level. In this setting, since
numerous mechanisms are plausible, process tracing the link between the shock and the mech-
anism would also be an important step in reducing the problem of equiﬁnality that plagues
cross-national studies.
4It is worth emphasizing that the probative value of these clues hinges on whether they are uncovered in
a treated, but not a control, case.
7
Finally, the distinction between process tracing for theory-building versus theory- testing
is an important one (Bennett and Checkel, this volume, ch.1, ch.10; see also Beach and
Pedersen 2013). While comparative observations (say, villages) within a particular case (say,
a region within a country) are useful for theory-building, out-of-sample tests are generally

[061.md:157-1805] Process Tracing: Best Practices Explained | PDF | Causality | https://www.scribd.com/document/925463467/Process-Tracing-From-Metaphor-to-Analytic-Tool
Process Tracing: Best Practices Explained
Process tracing is considered intuitive because it involves drawing causal inferences from historical cases, a practice individuals commonly perform in everyday reasoning. However, its unsystematic application can lead to inferential errors. To enhance reliability, rigorous methodological safeguards such as systematic procedures, best practice criteria, and careful examination of evidence are recommended to guide the analytical process .
Bayesian analysis can enhance the rigor of process tracing by systematizing the approach to inferential reasoning. It allows for more precise updating of hypotheses based on new evidence and aids in quantifying the degree of belief in hypotheses, thus providing a structured framework to discipline conjectures and improve the reliability of causal inference .
The ten best-practice criteria for evaluating process tracing include developing a clear research question, detailed description of causal mechanisms, thorough evidence collection, rigorous testing of alternative hypotheses, transparency in methodology, examining equifinality, assessing causal inference, robust explanation of findings, relevance to theory, and the use of systematic methodologies to document analytical steps .
Process tracing has evolved from historical narrative methods, such as those used by Thucydides, to a systematic analytic tool in social science. Historically, it was more narrative, while contemporary applications emphasize evidentiary evaluation, methodological rigor, and systematic procedures, addressing inferential errors and enhancing causal explanation precision .

[064.md:1520-2779] Process Tracing: From Metaphor to Analytic Tool | https://mande.co.uk/2015/uncategorized/process-tracing-from-metaphor-to-analytic-tool/
Conceptually, contributors explore the relation of process tracing to mechanism-based understandings of causation. Most importantly, we articulate best practices for individual process-tracing accounts – for example, criteria for how micro to go and how to deal with the problem of equifinality (the possibility that there may be multiple pathways leading to the same outcome).
Ours is an applied methods book – and not a standard methodology text – where the aim is to show how process tracing works in practice. If Van Evera (1997), George and Bennett (2005), Gerring (2007a), and Rohlfing (2012) set the state of the art for case studies, then our volume is a logical follow-on, providing clear guidance for what is perhaps the central within-case method – process tracing.
Despite all the recent attention, process tracing – or the use of evidence from within a case to make inferences about causal explanations of that case – has in fact been around for thousands of years. Related forms of analysis date back to the Greek historian Thucydides and perhaps even to the origins of human language and society. It is nearly impossible to avoid historical explanations and causal inferences from historical cases in any purposive human discourse or activity.

[058.md:49982-51521] Process Tracing | https://www.cambridge.org/core/books/process-tracing/5BBC24CBF2E89114817741D0476C07A9
“Ideas do not Float Freely: Transnational Coalitions, Domestic Structures, and the End of the Cold War.” International Organization 48/2: 185–214.
Roberts, Clayton. 1996. The Logic of Historical Explanation. University Park, PA: Pennsylvania State University Press.
Roberts, Geoffrey. 2007. Stalin’s Wars: From World War to Cold War, 1939–1953. New Haven, CT: Yale University Press.
Roessler, Philip. 2011. “The Enemy within: Personal Rule, Coups and Civil War in Africa.” World Politics 63/2: 300–346.
Rohlfing, Ingo. 2012. Case Studies and Causal Inference. New York: Palgrave Macmillan.
Rohlfing, Ingo. 2013a. “Comparative Hypothesis Testing via Process Tracing.” Sociological Methods and Research (pre-published online, October 15; ).
Rohlfing, Ingo. 2013b. “Bayesian Causal Inference in Process Tracing: The Importance of Being Probably Wrong.” Paper presented at the Annual Meeting of the American Political Science Association. Chicago, IL (September).
Rosenbaum, Paul. 2010. Design of Observational Studies. New York: Springer.
Rothstein, Jesse. 2007. “Does Competition among Public Schools Benefit Students and Taxpayers? A Comment on Hoxby (2000).” American Economic Review 97/5: 2026–2037.
Rubbi, Antonio. 1990. Incontri con Gorbaciov: i colloqui di Natta e Occhetto con il leader sovietico. Rome: Editori Riuniti.
Rubin, Donald B. 1978. “Bayesian Inference for Causal Effects: The Role of Randomization.” Annals of Statistics 6/1: 34–58.
Rubin, Donald B.. 2006. Matched Sampling for Causal Effects. Cambridge University Press.

[041.md:271-6933] A tale of two cultures: Contrasting quantitative and qualitative research | https://www.cambridge.org/core/journals/political-analysis/article/tale-of-two-cultures-contrasting-quantitative-and-qualitative-research/74CDE90B427798F4986F0B5039D48C67
Crossref Citations
                    
                    
                      
                        This article has been cited by the following publications. This list is generated based on data provided by 
    Crossref.
                  
                  
                                
                                    
                                    Clark, William Roberts
                                    
                                    Gilligan, Michael J.
                                     and 
                                    Golder, Matt
                                  2006.
                                  A Simple Multivariate Test for Asymmetric Hypotheses.
                                  
                                  
                                  Political Analysis, 
                                  Vol. 14, 
                                  Issue. 3, 
                                
                                    p. 
                                    311.
                                
                                
                                
                                    
                                    Mahoney, James
                                  2007.
                                  Debating the State of Comparative Politics.
                                  
                                  
                                  Comparative Political Studies, 
                                  Vol. 40, 
                                  Issue. 1, 
                                
                                    p. 
                                    32.
                                
                                
                                
                                    
                                    Mahoney, James
                                  2007.
                                  Qualitative Methodology and Comparative Politics.
                                  
                                  
                                  Comparative Political Studies, 
                                  Vol. 40, 
                                  Issue. 2, 
                                
                                    p. 
                                    122.
                                
                                
                                
                                    
                                    Bennett, Andrew
                                     and 
                                    Elman, Colin
                                  2007.
                                  Case Study Methods in the International Relations Subfield.
                                  
                                  
                                  Comparative Political Studies, 
                                  Vol. 40, 
                                  Issue. 2, 
                                
                                    p. 
                                    170.
                                
                                
                                
                                    
                                    Prakash, Deepa
                                     and 
                                    Klotz, Audie
                                  2007.
                                  Should We Discard the “Qualitative” versus “Quantitative” Distinction?.
                                  
                                  
                                  International Studies Review, 
                                  Vol. 9, 
                                  Issue. 4, 
                                
                                    p. 
                                    753.
                                
                                
                                
                                    
                                    Dul, Jan
                                     and 
                                    Hak, Tony
                                  2007.
                                  To quantify or to qualify: That's not the question.
                                  
                                  
                                  Journal of Purchasing and Supply Management, 
                                  Vol. 13, 
                                  Issue. 3, 
                                
                                    p. 
                                    207.
                                
                                
                                
                                    
                                    Tansey, Oisín
                                  2007.
                                  Process Tracing and Elite Interviewing: A Case for
                                                                Non-probability Sampling.
                                  
                                  
                                  PS: Political Science & Politics, 
                                  Vol. 40, 
                                  Issue. 4, 
                                
                                    p. 
                                    765.
                                
                                
                                
                                    
                                    Dubois, Anna
                                     and 
                                    Araujo, Luis
                                  2007.
                                  Case research in purchasing and supply management: Opportunities and challenges.
                                  
                                  
                                  Journal of Purchasing and Supply Management, 
                                  Vol. 13, 
                                  Issue. 3, 
                                
                                    p. 
                                    170.
                                
                                
                                
                                    
                                    Elman, Colin
                                  2008.
                                  Symposium on Qualitative Research Methods in Political Science..
                                  
                                  
                                  The Journal of Politics, 
                                  Vol. 70, 
                                  Issue. 1,

[021.md:260-1591] Dealing With Causal Complexity and Equifinality in International Relations: A Fuzzy-Set Qualitative Comparative Analysis of Conflict Resolution | https://methods.sagepub.com/case/causal-complexity-equifinality-in-intl-relations-qual-comparative-analysis
Dealing With Causal Complexity and Equifinality in International Relations: A Fuzzy-Set Qualitative Comparative Analysis of Conflict Resolution
- Case
Abstract
This case deals with the efforts carried out by third parties in the resolution of separatist armed conflicts. The basic premises are that multilateral mediation success is the result of the combination of multiple conditions (complex causality) and that more than one path can lead to conflict resolution (equifinality). During the early stages of the research, I recognized that both qualitative and classic quantitative analyses could not effectively account for complex causality and equifinality. As a consequence, I opted for using fuzzy-set qualitative comparative analysis, a relatively new method in the field of international relations and probably the best-suited technique to identify the combinations of factors that affect a certain outcome and the different paths that can lead to a common end state. Moreover, qualitative comparative analysis allows comparison between cases and at the same time offers detailed account of the complexity of each case. Thus, on one hand, qualitative comparative analysis provides the researcher with the tools to gather in-depth knowledge of the cases, and, on the other hand, it also allows to make some generalizations.

[071.md:4375-5888] Process Tracing: From Metaphor to Analytic Tool | https://mande.co.uk/2015/uncategorized/process-tracing-from-metaphor-to-analytic-tool?action=genpdf&id=5672
Subsequent chapters take up this last issue in greater detail
and assess the contributions of process tracing in particular research programs or bodies of theoryâ?
Preface
Part I. Introduction:
1. Process tracing: from philosophical roots to best practices Andrew Bennett and Jeffrey T. Checkel
Part II. Process Tracing in Action:
2. Process tracing the effects of ideas Alan M. Jacobs
3. Mechanisms, process, and the study of international institutions Jeffrey T. Checkel
4. Efficient process tracing: analyzing the causal mechanisms of European integration Frank
Schimmelfennig
5. What makes process tracing good? Causal mechanisms, causal inference, and the completeness
standard in comparative politics David Waldner
6. Explaining the Cold Warâ??s end: process tracing all the way down? Matthew Evangelista
7. Process tracing, causal inference, and civil war Jason Lyall
Part III. Extensions, Controversies, and Conclusions:
8. Improving process tracing: the case of multi-method research Thad Dunning
9. Practice tracing Vincent Pouliot
10. Beyond metaphors: standards, theory, and the â??where nextâ?? for process tracing Jeffrey T.
Checkel and Andrew Bennett
Appendix. Disciplining our conjectures: systematizing process tracing with Bayesian analysis.
See also: Bennett, A., 2008. Process Tracing: A Bayesian Perspective. The Oxford Handbook of
Political Methodology Chapter 30. Pages 702â??721. (a pdf)
Category
1. Uncategorized
Date
17/12/2026
Date Created
24/03/2015
Author
admin
Page 2
Footer Tagline

[069.md:83432-84951] Causal Inference and Policy Evaluation from Case Studies ... | https://link.springer.com/chapter/10.1007/978-3-031-12982-7_8
), The Oxford handbook of philosophy of social science (pp. 65–84). Oxford University Press. https://doi.org/10.1093/oxfordhb/9780195392753.013.0004
- Waldner, D. (2016). Invariant causal mechanisms. Qualitative & Multi-Method Research, Spring/Fall, 28–33. https://doi.org/10.5281/zenodo.823264
- Woodward, J. (2005). Making things happen: A theory of causal explanation. Oxford University Press.
- Zaks, S. (2020). Updating Bayesian(s): A critical evaluation of Bayesian process tracing. Political Analysis, 29(1), 58–74. https://doi.org/10.1017/pan.2020.10
- Zaks, S. (2021). Return to the scene of the crime: Revisiting process tracing, Bayesianism, and murder. Political Analysis. https://doi.org/10.1017/pan.2021.24
Suggested Reading
- Bennett, A., & Checkel, J. (Eds.). (2015). Process tracing: From metaphor to analytic tool. Cambridge University Press.
- Bennett, A. (2022). Drawing contingent generalizations from case studies, and process tracing for program evaluation. In M. Woolcock, J. Widner, & D. Ortega-Nieto (Eds.), The case for case studies. Cambridge University Press.
- Bennett, A., Fairfield, T., & Charman, A. (2021). Understanding Bayesianism: Fundamentals for process tracers. Political Analysis. https://doi.org/10.1017/pan.2021.23
- Fairfield, T., & Charman, A. (2022). Social inquiry and Bayesian inference: Rethinking qualitative research. Cambridge University Press.
- George, A., & Bennett, A. (2005). Case studies and theory development in the social sciences. MIT Press.
- Humphreys, M.

[009.md:4690-6177] Updating Bayesian (s): A critical evaluation of Bayesian process tracing | https://www.cambridge.org/core/journals/political-analysis/article/updating-bayesians-a-critical-evaluation-of-bayesian-process-tracing/3F9504656A884F380AE64151F5C8BE06
and Collier, D., 161–199. Lanham, MD: Rowman & Littlefield.Google Scholar
Collier, D. 2011. “Understanding Process Tracing.” PS: Political Science and Politics 44(4):823–830.Google Scholar
Crano, W. D. 1977. “Primacy Versus Recency in Retention of Information and Opinion Change.” The Journal of Social Psychology 101:87–96.CrossRefGoogle Scholar
Fairfield, T., and Charman, A.. 2017. “Explicit Bayesian Analysis for Process Tracing: Guidelines, Opportunities, and Caveats.” Political Analysis 25(3):363–380.CrossRefGoogle Scholar
Fairfield, T., and Charman, A.. 2019. “A Dialogue with the Data: The Bayesian Foundations of Iterative Research in Qualitative Social Science.” Perspectives on Politics 17(1):154–167.CrossRefGoogle Scholar
George, A. L., and Bennett, A.. 2005. Case Studies and Theory Development in the Social Sciences . Cambridge, MA: MIT Press.Google Scholar
George, A. L., and McKeown, T. J.. 1985. Case Studies and Theory Development in the Social Sciences . Cambridge, MA: MIT Press.Google Scholar
Goertz, G., and Mahoney, J.. 2012. A Tale of Two Cultures: Qualitative and Quantitative Research in the Social Sciences . Princeton, NJ: Princeton University Press.CrossRefGoogle Scholar
Hall, P. A. 2006. “Systematic Process Analysis: When and How to Use It.” European Management Review 3(1):24–31.CrossRefGoogle Scholar
Humphreys, M., and Jacobs, A.. 2015. “Mixing Methods: A Bayesian Approach.” American Political Science Review 109(4):653–673.CrossRefGoogle Scholar

[117.md:69168-70800] The Many Threats from Mechanistic Heterogeneity That Can Spoil Multimethod Research | https://doi.org/10.1007/978-3-031-12982-7_10
A unifying framework for causal analysis in set-theoretic multimethod research. Sociological Methods & Research, 47(1), 37–63. https://doi.org/10.1177/0049124115626170
- Runhardt, R. W. 2015. ‘Evidence for Causal Mechanisms in Social Science: Recommendations from Woodward’s Manipulability Theory of Causation.’ Philosophy of Science, 82 (5): 1296-1307.
- Runhardt, R.W. 2021. ‘Evidential Pluralism and Epistemic Reliability in Political Science: Deciphering Contradictions between Process Tracing Methodologies.’ Philosophy of the Social Sciences, 51(4):425-442.
- Russo, F., & Williamson, J. (2011). Generic versus single-case causality: The case of autopsy, 25.
- Sartori, G. (1970). Concept misformation in comparative politics. American Political Science Review, 64(4), 1033–1053. https://doi.org/10.2307/1958356
- Sayer, A. (2000). Realism and social science. Sage. https://doi.org/10.4135/9781446218730
- Schneider, C. Q., & Rohlfing, I. (2016). Case studies nested in fuzzy-set QCA on sufficiency: Formalizing case selection and causal inference. Sociological Methods & Research, 45(3), 526–568. https://doi.org/10.1177/0049124114532446
- Schneider, C. Q., & Rohlfing, I. (2019). Set-theoretic multimethod research: The role of test corridors and conjunctions for case selection. Swiss Political Science Review, 25(3), 253–275. https://doi.org/10.1111/spsr.12382
- Schoonenboom, J., & Burke Johnson, R. (2017). How to construct a mixed methods research design. KZfSS Kölner Zeitschrift Für Soziologie Und Sozialpsychologie, 69(S2), 107–131. https://doi.org/10.1007/s11577-017-0454-1
- Schwartz-Shea, P., & Yanow, D. (2012).

[100.md:86-1532] What makes process tracing good? | https://doi.org/10.1017/cbo9781139858472.008
Causal mechanisms, causal inference, and the completeness standard in comparative politics
Published online by Cambridge University Press: 05 November 2014
Introduction
Why did some European democracies survive the interwar period while others were replaced by fascist dictatorships? Why do some instances of civil war culminate in democratic transitions? What are the causes of the emergence of sovereign nation-states in early modern Europe? Scholars addressing these foundational questions of comparative politics have been among the pioneers of process tracing. A close examination of a small number of such important studies should be illuminating for our efforts to articulate “best practices” for causal inference via within-case analysis, or process tracing. On the one hand, these studies give us an opportunity to observe closely the procedures and standards that have emerged over the past decade – practices that are summarized concisely in the editors’ introduction to this volume. On the other, they give us the raw material for thinking about a refined and expanded set of best practices and evaluative standards.
I develop these arguments by closely examining a small number of exemplars of process tracing. Before conducting that assessment, however, it is helpful to highlight where these studies overlap with our extant understanding of process tracing, but also where they direct us toward some new methodological directions.

[048.md:6994-8390] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
Simons Papers in Security and Development No. 21/2012    6 
 
distance between the broad claim that ‘process tracing is good’ and the precise claim ‘this is an 
instance of good process tracing’” (Waldner, 2011: 7). 
This volume addresses such concerns, and does so along several dimensions. Meta-
theoretically, it establishes a philosophical basis for process tracing – one that captures 
mainstream uses while simultaneously being open to applications by interpretive scholars. 
Conceptually, contributors explore the relation of process tracing to mechanism-based 
understandings of causation. Most important, we develop evaluative standards for individual 
process-tracing accounts – for example, criteria for how micro to go and how to deal with the 
problem of equifinality (the possibility that there may be multiple paths or combinations of 
different variables that can produce the same kind of outcome). 
Ours is an applied methods book – and not a standard methodology text – where the aim 
is to show how process tracing works in practice. If Van Evera (1997), George and Bennett 
(2005) and Gerring (2007a) set the state of the art for case studies, then our volume is a logical 
follow-on, establishing clear standards for what is perhaps the central within case method – 
process tracing. 
Despite all the recent attention, process tracing – or the use of evidence from within a

[040.md:137228-138709] Veil of ignorance Process Tracing and Contested Critical Observations | https://www.maxwell.syr.edu/docs/default-source/research/qmmr-fall-2020-vol-18-no-2.pdf?sfvrsn=a5a6c479_3
“Explicit Bayesian Analysis for Process Tracing.” Political Analysis 25, no. 3 (July): 
363–80.
___. 2019. “A Dialogue with the Data: The Bayesian Foundations of  Iterative Research in Qualitative Social Science.” Perspectives 
on Politics 17, no. 1 (March): 154-167.
Goertz, Gary, and Stephan Haggard. 2021. “Generalization, Case Studies, and Within-Case Causal Inference: Large-N Qualita-
tive Analysis (LNQA).” In H. Kincaid and J. Van Bouwel (eds.) The Oxford handbook on the philosophy of  political science. Oxford: 
Oxford University Press.
Levitsky, Steven, and Lucan Way. 2010. Competitive Authoritarianism: Hybrid Regimes After the Cold War. Cambridge: Cambridge 
University Press. 
Mahoney, James. 2007. “The Elaboration Model and Necessary Causes.” In Explaining War and Peace: Case Studies and Necessary 
Condition Counterfactuals, edited by Gary Goertz and Jack Levy, 281-306. London: Routledge. 
___. Forthcoming. The Logic of  Social Science. Princeton: Princeton University Press. 
Seawright, Jason, and John Gerring, 2008. “Case selection techniques in case study research: a menu of  qualitative and quantita-
tive options.” Political Research Quarterly, no. 61: 294-308.
Waldner, David. 2015. “Process Tracing and Qualitative Causal Inference.” Security Studies 24, no. 2 (June): 239–50. 
Qualitative and Multi-Method Research Fall 2020, Vol. 18, No. 2 https://doi.org/10.5281/zenodo.4046609
VPT: A Bad Idea Whose Time Has Come?
Derek Beach
Aarhus University
T

[048.md:77082-78528] https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf | https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/14884/SimonsWorkingPaper21.pdf
effort, and resources on evidence that proves to have no effect on one’s estimates on the 
verisimilitude of alternative explanations. 
7) Combine process tracing with case comparisons when useful for the research goal and 
feasible. 
Although some have argued that single case or “no variance” designs are weak (King, 
Keohane, and Verba, 1994), process tracing within single cases can in fact lead to convincing 
explanations if appropriate evidence is accessible. Moreover, if the explanations of these cases 
disprove claims of necessity or sufficiency, or if the cases are most likely for a theory that fails to 
explain them or least likely for an explanation that succeeds, their explanation can have more 
general implications for the veracity and scope conditions of contending theories. Yet for many 
inferential purposes, comparative case studies can be more powerful sources of inference than 
single case designs. 
In a most-similar case comparison, in which two cases differ on one independent variable 
and on the dependent variable, process tracing can help establish that the one independent 
variable that differs is related through a convincing hypothesized causal process to the difference 
in the cases’ outcomes. As most-similar cases rarely control for all but one potentially causal 
factor, process tracing can also establish that other differences between the cases do not account 
for the difference in their outcomes.

[060.md:3029-4556] Updating Bayesian(s): A Critical Evaluation of Bayesian Process Tracing | https://doi.org/10.1017/pan.2020.10
Lanham, MD: Rowman & Littlefield.Google Scholar
Bennett, A. 2014. “Process Tracing with Bayes: Moving Beyond the Criteria of Necessity and Sufficiency.” Qualitative and Multimethod Research 12(1):46–51.Google Scholar
Bennett, A. 2015a. “Disciplining Our Conjectures: Systematizing Process Tracing with Bayesian Analysis.” In Process Tracing: From Metaphor to Analytic Tool , edited by Bennett, A. and Checkel, J. T., 276–298. Cambridge: Cambridge University Press.Google Scholar
Bennett, A. 2015b. “Using Process Tracing to Improve Policy Making: The (Negative) Case of the 2003 Intervention in Iraq.” Security Studies 24(2):228–238.CrossRefGoogle Scholar
Bennett, A., and Checkel, J. T., eds. 2015. Process Tracing: From Metaphor to Analytic Tool . Cambridge: Cambridge University Press.Google Scholar
Bennett, A., Fairfield, T., and Soifer, H.. 2019. “Comparative Methods and Process Tracing.” American Political Science Association Organized Section for Qualitative and Multi-Method Research, Qualitative Transparency Deliberations, Working Group Final Reports, Report III.1 (January 2019). Available at SSRN: https://ssrn.com/abstract=3333405 or http://dx.doi.org/10.2139/ssrn.3333405.CrossRefGoogle Scholar
Brady, H. E. 2006. “Toward a Pluralistic Vision of Methodology.” Political Analysis 14(3):353–368.CrossRefGoogle Scholar
Brady, H. E., Collier, D., and Seawright, J.. 2010. “Sources of Leverage in Causal Inference.” In Rethinking Social Inquiry: Diverse Tools, Shared Standards , Second ed., edited by Brady, H. E.

[099.md:59388-61146] Fully specified Bayes factors for hypothesis testing and ... | https://arxiv.org/pdf/2606.16683
and David Collier, 702–721. Oxford University Press. https://doi.org/10.1093/oxfordhb
/9780199286546.003.0030.
Bennett, Andrew, Andrew E. Charman, and Tasha Fairfield. 2022. “Understanding
Bayesianism: Fundamentals for Process Tracers”. Political Analysis 30 (2): 298–305.
https://doi.org/10.1017/pan.2021.23.
Collier, David. 2011. “Understanding process tracing”. PS: Political Science & Politics 44 (4):
823–830. https://doi.org/10.1017/S1049096511001429.
Fairfield, Tasha, and Andrew E. Charman. 2017. “Explicit Bayesian analysis for process
tracing: Guidelines, opportunities, and caveats”. Political Analysis 25 (3): 363–380.
– . 2022. Social inquiry and Bayesian inference: Rethinking qualitative research. Cambridge
University Press. https://doi.org/10.1017/9781108377522.
22
Falleti, Tulia G. 2006. “Theory-guided process-tracing in comparative politics: something
old, something new”. APSA-CP: Newsletter of the Organized Section in Comparative Pol-
itics of the American Political Science Association 17 (1): 9–14. Visited on May 16, 2026.
https://web.archive.org/web/20250604002402/https://www.polisci.upenn.edu/%20~fall
eti/Falleti-CP-APSANewsletter06-TGPT.pdf.
Gelman,Andrew,JohnB.Carlin,HalS.Stern,DavidB.Dunson,AkiVehtari,andDonaldB.
Rubin. 2013. Bayesian Data Analysis. 3rd edition. Boca Raton, FL: Chapman / Hall/CRC.
https://doi.org/10.1201/b16018.
George, Alexander L., and Andrew Bennett. 2005. Case Studies and Theory Development in
the Social Sciences. Cambridge, MA: MIT Press.
Gerring, John. 2004. “What is a case study and what is it good for?” American Political
Science Review 98 (2): 341–354. https://doi.org/10.1017/S0003055404001182.
Hall, Peter A. 2013. “Tracing the progress of process tracing”. European Political Science 12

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

[107.md:219702-220885] Integrated Inferences: Causal Models for Qualitative and Mixed- ... | https://dokumen.pub/integrated-inferences-causal-models-for-qualitative-and-mixed-method-research-strategies-for-social-inquiry-1107169623-9781107169623.html
(2010) can usefully think of “clues” as akin to causal process observations, although we highlight that there is no requirement that the clues be generated by the causal process connecting X to Y.
117
5 Bayesian Answers
As we will show, we can think of our question – did X taking on the value it did in this case cause Y to take on the value it did – as a question about the case’s nodal type for Y. So, to make inferences, the analyst looks for clues that will be observed with some probability if the case is of a given type and that will not be observed with some probability if the case is not of that type. It is relatively straightforward to express the logic of process tracing in Bayesian terms. As noted by others (e.g., Beach and Pedersen, 2013; Bennett, 2008; Rohlfing, 2012), there is an evident connection between the use of evidence in process tracing and Bayesian inference. See Fairfield and Charman (2017) for a detailed treatment of a Bayesian approach to qualitative research. As we have shown elsewhere, translating process tracing into Bayesian terms can also aid the integration of qualitative with quantitative causal inferences (Humphreys and Jacobs, 2015).

[063.md:47501-48770] Causal Inference and Policy Evaluation from Case Studies Using Bayesian Process Tracing | https://doi.org/10.1007/978-3-031-12982-7_8
The authors intuitively used the likelihood of evidence under alternative explanations, together with the laws of probability, to update views of the likelihood of alternative COVID transmission paths in light of the evidence.
The chapter turns in the penultimate section to new methodological developments and the question of whether using the Bayesian logic of PT more formally and explicitly improves inference to the best explanation.
8.4 The “Replication Crisis” and the Comparative Advantages of Process Tracing Case Studies
8.4.1 The Replication Crisis
In the last 15 years, concerns over a “replication crisis” have swept through the social and medical sciences and the policy analysis and program evaluation communities. The crisis centers on the concern over high rates of failure in attempts to replicate peer-reviewed research findings in medicine and the social sciences, including those based on experiments as well as observational statistical studies. This does not necessarily mean that studies whose findings cannot be replicated are wrong—there are many reasons it may not be possible to replicate a study or its findings, including changes in the historical context that make it impossible to recreate the same sample as that in the original study.
