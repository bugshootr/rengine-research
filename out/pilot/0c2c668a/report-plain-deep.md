# Heterogeneity-robust DiD estimators: assumptions, adoption in AER/QJE/JPE, and Roth's (2022) critique

**Main gap:** I could not find a systematic count of how often AER, QJE or JPE labor and health papers from 2020–2024 use each estimator. I also found no coding of whether those papers justify the choice with Monte Carlo simulations or sensitivity analyses. Section 4 therefore gives what the evidence supports, plus a protocol for building the count. Section 5 states what is unverified.

## 1. The problem and the proposed solutions

**The problem.** With staggered adoption and heterogeneous or dynamic effects, the two-way fixed effects (TWFE) coefficient is a weighted average of effects that can include negative weights. Goodman-Bacon (2021) shows that the static TWFE estimate is a weighted average of all 2×2 comparisons. Some of those use already-treated units as controls, the so-called "forbidden comparisons". De Chaisemartin and D'Haultfœuille's survey makes the same point and illustrates it with Gentzkow et al. (2011), where the negative weights sum to −1.43 for the first-difference coefficient ([survey](https://arxiv.org/html/2112.04565v6)).

**A terminology correction.** Your prompt lists a "two-stage aggregation approach, interaction-weighted estimators, and imputation-based methods". These are not three separate families, as far as I can tell:

- Gardner's two-stage DiD and Borusyak–Jaravel–Spiess (BJS) are the same imputation idea. The de Chaisemartin and D'Haultfœuille survey says Gardner (2021) and Liu et al. (2021) "propose the same imputation method as Borusyak et al."
- Callaway–Sant'Anna (CS) is a group-time ATT estimator that is then aggregated. Its aggregation step is probably what you mean by "aggregation".
- Sun–Abraham (SA) is the interaction-weighted (IW) estimator.

## 2. Comparison of the estimators

The table draws on the Roth–Sant'Anna–Bilinski–Poe synthesis ([arXiv](https://ar5iv.labs.arxiv.org/html/2201.01194); [Journal of Econometrics 2023](https://econpapers.repec.org/RePEc:eee:econom:v:235:y:2023:i:2:p:2218-2244)) and the de Chaisemartin–D'Haultfœuille survey ([arXiv](https://arxiv.org/html/2112.04565v6)).

| | **Callaway–Sant'Anna** | **Sun–Abraham (interaction-weighted)** | **BJS / Gardner (imputation, two-stage)** |
|---|---|---|---|
| Construction | Estimates ATT(g,t) for each cohort and period from 2×2 comparisons, then aggregates them (event-time, cohort, calendar). | Saturates the event-study regression with cohort × relative-time interactions, then takes a weighted average of the cohort-specific effects. | Stage 1 fits unit and time effects on untreated observations only. Stage 2 imputes the untreated outcome for treated observations and averages the differences. |
| Control group | Never-treated or not-yet-treated. Covariates are allowed through conditional parallel trends. | Never-treated, or the last-treated cohort if there are none. The survey says it has no conditional parallel trends option or not-yet-treated controls. | Not-yet-treated and never-treated units, through the fitted model. |
| Parallel trends | Needed only for post-treatment comparisons (Assumption 4.a in the synthesis). The base period is the last pre-treatment period. | Parallel trends on the never-treated path. | Needed for all groups and periods (Assumption 4), because every pre-period is used. |
| Treatment-effect heterogeneity | Unrestricted across cohorts and time. | Unrestricted across cohorts and time. | Unrestricted (the effect for each treated observation is imputed). Efficiency results use Gauss-Markov assumptions. |
| Anticipation | Assumes none, but a known anticipation window can be handled by moving the base period back. This is my recollection of the CS paper and I did not check it in this research. | Assumes none. | Assumes none, but the survey says BJS is less biased than the other two if anticipation occurs a few periods before treatment. The survey does not say why. A plausible mechanism, which I did not verify, is that BJS can restrict the imputation sample to periods before anticipation begins. |
| Efficiency and robustness | More robust over long horizons, but less efficient if errors are homoskedastic and serially uncorrelated. | Similar in spirit to CS, with a different weighting. | More efficient under homoskedasticity and no serial correlation, but more sensitive to trend violations over longer horizons. |

The synthesis's practical advice: use CS where there is high serial correlation or you doubt long-horizon parallel trends. Use BJS where serial correlation is low and you trust trends in all periods. Expect the robust estimators to give similar answers, and check that they do ([synthesis](https://ar5iv.labs.arxiv.org/html/2201.01194); [World Bank summary](https://blogs.worldbank.org/en/impactevaluations/new-synthesis-and-key-lessons-recent-difference-differences-literature)).

**The main tension.** The choice trades efficiency against robustness:

- Using all pre-periods (BJS) gains precision but requires stronger trend assumptions.
- Using only the last pre-period (CS) is more robust to differential trends but noisier.
- Every estimator rules out anticipation unless it is modeled. In practice this is the assumption most often left untested.
- None of these estimators fixes violations of parallel trends. They fix only the TWFE aggregation and weighting problem.

## 3. Roth's (2022) concerns and how the new estimators address them

Roth's "Pretest with Caution" (*AER: Insights* 4(3), 305–22) makes two points ([AEA](https://www.aeaweb.org/doi/10.1257/aeri.20210236); [summary](https://ideas.repec.org/a/aea/aerins/v4y2022i3p305-22.html)):

1. **Low power.** Conventional pre-trend tests often fail to detect violations that would still bias estimates substantially. In his review of AEA papers, linear violations detected only 50% of the time could produce bias about as large as the estimated effect.
2. **Pre-test bias.** Conditioning the analysis on passing the pre-test can worsen the bias and the under-coverage of confidence intervals.

**What the new estimators do and do not change:**

- **They fix a different problem.** Heterogeneity-robust estimators repair the weighting and contamination of TWFE event-study leads and lags. Pre-period coefficients from a dynamic TWFE regression can be contaminated by post-treatment effects. This is a real improvement, because pre-trend plots from robust estimators are cleaner.
- **They do not fix the power or pre-test problems.** Cleaner pre-trend coefficients still have low power and still invite pre-test selection. The synthesis lists the three pre-testing issues as separate from the staggered-timing issue ([synthesis](https://ar5iv.labs.arxiv.org/html/2201.01194)).
- **Imputation estimators can separate the two steps.** From my recollection of BJS, not verified here, their pre-trend test is run on a separate regression that does not use the treated observations. That makes it independent of the main estimate under their assumptions, which limits one source of pre-test contamination. It does not remove the power problem.
- **Sensitivity analysis is the proposed remedy.** Rambachan and Roth (*REStud* 2023, "A More Credible Approach to Parallel Trends", HonestDiD) bound post-treatment violations by a multiple M̄ of the maximal pre-treatment violation, or by smoothness restrictions, and report robust confidence sets ([REStud](https://restud.com/a-more-credible-approach-to-parallel-trends); [RePEc](https://econpapers.repec.org/RePEc:oup:restud:v:90:y:2023:i:5:p:2555-2591.)). It is designed to be paired with CS-, SA- or BJS-style event-study coefficients.
- **Roth's `pretrends` package** evaluates a given test's power against a hypothesized violation.

In short, the new estimators address Roth's concerns only indirectly. HonestDiD and power diagnostics are the direct answers.

## 4. Which approach dominates in AER/QJE/JPE labor and health papers, 2020–2024?

**I could not establish this.** The searches turned up no study that codes the estimator choice in these three journals for this period. What I found:

- **A pre-period baseline only.** Of the 100 most-cited AER papers from 2015 to 2019, 26 estimate a TWFE regression, and only four have a binary, staggered treatment ([survey](https://arxiv.org/html/2112.04565v6)). The share of papers with a staggered design was therefore small at that point. This sample predates the adoption of the new estimators.
- **Proxies from other fields.** In finance and accounting (2000–2019), Baker, Larcker and Wang count 751 DiD papers, of which 366 (49%) use a staggered design. The two versions of that paper report slightly different totals ([paper](https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf)). A business-research study finds no heterogeneity-robust estimator in 29 *Management Science* papers from 2019–2022, against 32.6% of 89 papers in 2025–2026 ([arXiv](https://arxiv.org/html/2611.11003v2)). Both are working papers and not economics journals.
- **Practitioner guidance.** Baker, Callaway, Cunningham, Goodman-Bacon and Sant'Anna's guide (*JEL* 2026) treats the estimators as aggregations of 2×2 comparisons and does not name a winner ([JEL](https://www.aeaweb.org/doi/10.1257/jel.20251650)). CS is the standard reference for multi-period staggered DiD ([did package vignette](https://cran.r-project.org/web/packages/did/vignettes/multi-period-did.html)).

**My assessment, as a hypothesis and not a finding.** I expect the following, but this research does not demonstrate it:

- CS (with the `did` package) is probably the most commonly cited estimator.
- The imputation estimators are probably the next most common, helped by easy Stata and R implementations.
- SA is probably used mainly for event-study plots.
- Many papers still report TWFE as the main specification, with robust estimators as robustness checks.
- Even if one estimator leads on counts, "dominance" does not follow from the evidence, since the synthesis finds the estimators often agree.

**Justification by simulation or sensitivity analysis.** I found no evidence on how often applied authors run their own Monte Carlo simulations to justify the choice. The Monte Carlo evidence sits in the methods papers and is generally cited, not rerun. I would expect applied papers to rely on two things. One is a Goodman-Bacon decomposition or a comparison across several robust estimators. The other is HonestDiD sensitivity plots. Neither expectation is verified here.

**Protocol to settle it.** I could not run this within the research:

1. Define the sample: AER (including *AER: Insights*, if wanted), QJE and JPE, 2020–2024.
2. Tag the papers by JEL codes J (labor) and I (health).
3. Keep those with a DiD or event-study design.
4. Code the main estimator, the robustness estimators, whether pre-trends are tested or HonestDiD is used, whether anticipation is addressed, and whether any simulation is reported.

## 5. What I could not establish

- The adoption shares by estimator for AER, QJE and JPE, 2020–2024, in labor and health.
- How often these papers justify the estimator with Monte Carlo evidence or sensitivity analysis.
- Primary-source verification of three points: how CS handles known anticipation windows, the structure of the BJS pre-trend test, and which Monte Carlo designs the Gardner and SA papers report. I did not read the original papers, and the Roth synthesis PDF did not render in my fetch. My statements on these come from secondary summaries or memory and are labeled above.
- Sources I leaned on for Roth (2022) and Rambachan–Roth are abstract-level summaries from search results, not full reads of the papers.

## Sources

- Roth (2022), *Pretest with Caution*: <https://www.aeaweb.org/doi/10.1257/aeri.20210236>, <https://ideas.repec.org/a/aea/aerins/v4y2022i3p305-22.html>
- Roth, Sant'Anna, Bilinski & Poe (2023), synthesis: <https://ar5iv.labs.arxiv.org/html/2201.01194>, <https://econpapers.repec.org/RePEc:eee:econom:v:235:y:2023:i:2:p:2218-2244>, <https://blogs.worldbank.org/en/impactevaluations/new-synthesis-and-key-lessons-recent-difference-differences-literature>
- Rambachan & Roth (2023): <https://restud.com/a-more-credible-approach-to-parallel-trends>, <https://econpapers.repec.org/RePEc:oup:restud:v:90:y:2023:i:5:p:2555-2591.>
- de Chaisemartin & D'Haultfœuille, survey: <https://arxiv.org/html/2112.04565v6>
- Baker, Larcker & Wang: <https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf>
- Business-research re-estimation: <https://arxiv.org/html/2611.11003v2>
- Baker et al., *JEL* practitioner's guide: <https://www.aeaweb.org/doi/10.1257/jel.20251650>
- `did` package vignette: <https://cran.r-project.org/web/packages/did/vignettes/multi-period-did.html>
