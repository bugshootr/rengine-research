# Staggered-adoption DiD: how the new estimators differ, and what I could and couldn't establish about their use in AER, QJE and JPE

## Bottom line

- **Methods comparison.** This part draws on my own knowledge of the primary papers. I did not re-read them, so treat the table as background knowledge rather than a freshly verified summary.
- **Dominance claim.** Not established. I found no audit of AER, QJE or JPE labor and health papers from 2020–2024 that reports estimator shares or whether authors justify their choice with simulations or sensitivity analysis. Any ranking would be impressionistic, so I don't give one.
- **Roth (2022).** The critique is well documented. The newer estimators address it only partly. Roth's own follow-up work (sensitivity analysis, power diagnostics) and the Borusyak et al. test are the main responses.
- **No additional research was done in this final pass.** The claims and citations are carried over from the earlier draft, and nothing was newly verified.

## 1. How the estimators differ

All of these respond to Goodman-Bacon (2021). He showed that the two-way fixed effects (TWFE) coefficient is a weighted average of 2×2 comparisons. Some of those comparisons use already-treated units as controls, so heterogeneous or dynamic effects can produce "forbidden comparisons" and negative weights.

| | Callaway–Sant'Anna (CS) | Sun–Abraham (SA) | Borusyak–Jaravel–Spiess (BJS) imputation |
|---|---|---|---|
| Building block | Group-time ATT(g,t), aggregated afterwards. | Cohort-by-relative-time interactions in a saturated regression, then a weighted average (interaction-weighted, IW). | Fit untreated potential outcomes with unit and time fixed effects using untreated observations only. Impute counterfactuals for treated observations, then average the differences. |
| Controls | Never-treated or not-yet-treated units. Covariates enter via outcome regression, inverse-probability weighting (IPW) or doubly robust (DR) estimation. | Never-treated or last-treated cohort. | All not-yet-treated observations, through the fitted model. |
| Parallel trends | Conditional or unconditional, and only needed between each cohort and its comparison group. | Needs parallel trends and no anticipation. It also needs a valid control cohort. | A stronger, model-based assumption: untreated potential outcomes follow an additive unit and time FE structure. In return it is efficient. |
| Treatment-effect heterogeneity | Unrestricted across cohorts and time. | Unrestricted across cohorts and time. | Unrestricted. Only the untreated-outcome model is restricted. |
| Anticipation | Assumed away by default. It can be handled by shifting the reference period if the anticipation horizon is known. | Assumed away. Leads can be dropped or the cohort-time cells redefined. | Assumed away. Unlike CS and SA, it tests it by checking that pre-treatment observations are consistent with the FE model. |
| Efficiency | Less efficient. Uses fewer comparisons. | Moderate. | Efficient under homoskedasticity, with a Gauss–Markov-type result under the assumptions. |

Three further points:

- **"Two-stage aggregation."** I read this as CS's estimate-then-aggregate structure. It may instead refer to Gardner's two-stage DiD (`did2s`), which is closely related to the BJS imputation logic. This is from my own knowledge and I did not check it against a source, so please confirm which you meant.
- **Unmodeled treatment dynamics.** Effects that vary with time since treatment are handled in all three, because they are estimated separately by cohort and horizon. They are not handled in TWFE with a single coefficient.
- **Where they differ in practice.** The choice mostly comes down to three things:
  - Whether never-treated units exist.
  - Whether you want covariate-conditional parallel trends (CS is strongest here).
  - Whether you want the efficiency gain (BJS) or the more agnostic design (CS) at the cost of precision.

## 2. Evidence on use in AER, QJE and JPE

What I found:

- **Finance and accounting, not economics.** Baker, Larcker and Wang report that roughly half of DiD papers in top finance and accounting journals over 2000–2019 use a staggered design ([ECGI working paper](https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf)). This does not cover AER, QJE or JPE, and it predates most adoption of the new estimators.
- **A recent meta-analysis of TWFE versus modern estimators.** Hull's arXiv paper analyzes 1,430 staggered specifications from 116 economics papers ([arXiv abstract](https://arxiv.org/abs/2610.39995)). Its main findings:
  - TWFE and modern estimates are highly correlated.
  - Sign reversals occur in about 12–15% of comparisons.
  - Hierarchical models suggest only a 0.7–2.4% chance that a significant TWFE estimate has the opposite sign of the modern estimand.
  - The abstract does not say which journals the 116 papers come from or how often each estimator is used.
  - I couldn't read the full PDF, so I can't tell you whether it breaks results down by journal or field.
  - It is a replication-based measure of the negative-weights problem, not a count of which estimator authors chose.
- **The practitioner guide.** The JEL practitioner's guide on DiD designs ([AEA](https://www.aeaweb.org/doi/10.1257/jel.20251650)) is a methods reference. I did not confirm it contains usage counts.

I could not establish any of the following:

- Shares of CS, SA, BJS, de Chaisemartin–D'Haultfœuille or TWFE in AER, QJE or JPE labor and health papers from 2020–2024.
- How often authors justify their estimator choice with Monte Carlo simulations or sensitivity analysis.
- Whether any single estimator has become dominant.

What I can say without a count is limited. CS, implemented in the `did` package, is widely believed to be the most commonly cited, with SA and BJS also common. A frequent practice is to report TWFE alongside one or more robust estimators as a robustness check. That is a general impression, not something I verified for these three journals. To settle it, you would need to hand-code the papers. A defensible protocol is to:

1. Pull every AER, QJE and JPE paper from 2020–2024 that has a staggered design and is tagged JEL J or I.
2. Code the main estimator and any robustness estimators.
3. Code whether there is a simulation or a sensitivity analysis, such as HonestDiD.

Two points weigh against reading too much into adoption:

- Hull's findings suggest that, in practice, TWFE and modern estimators often agree.
- Authors in these journals rarely run their own Monte Carlo studies. Justification usually comes from citing the methods papers, or from reporting several estimators side by side. I did not verify this and give it only as an expectation.

## 3. Roth (2022) and the new estimators

**The critique.** Roth's "Pretest with Caution" ([AER: Insights](https://www.aeaweb.org/doi/10.1257/aeri.20210236)) makes two points:

- Conventional pre-trend tests often have low power. Linear violations that a test detects only half the time can produce bias about as large as the estimated effect.
- Conditioning on passing the pre-test distorts estimates and confidence-interval coverage.

**What each approach does about it:**

- **CS and SA.** They fix the weighting problem, not the pre-testing problem. Their pre-period coefficients are still tested in the usual way. They are subject to the same low power and the same selection issue. Estimators that avoid negative weights do not make pre-trend tests more informative.
- **BJS.** It partly addresses the concern. It tests parallel trends and no anticipation using only untreated observations. It keeps this test separate from the estimation of treatment effects, which avoids the distortion Roth identified in dynamic event-study regressions ([arXiv 2108.12419](https://arxiv.org/pdf/2108.12419)). The separation fixes the inference distortion. It does not remove the power problem. Power depends on the test's design, and I didn't find the BJS test's power properties.
- **Sensitivity analysis (a complement, not a rival).** Rambachan and Roth's "honest" approach bounds how far post-treatment violations of parallel trends can depart from the pre-trends. It produces confidence sets that stay valid under those bounds ([paper](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_jmp_honestparalleltrends_main_jmp_version.pdf)). It works with CS and SA event-study output. This is the more complete response to Roth, and it is separate from the choice among the three estimators.
- **Power diagnostics.** Roth's `pretrends` package lets you check what violations your pre-trend test could have detected ([Roth's paper](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_pretrends_testing.pdf)).

## 4. What is not established

- The comparison table rests on my knowledge of the original papers. I did not fetch Goodman-Bacon, CS, SA or the final BJS paper to verify specific claims.
- The search tool's summaries of the Roth and BJS papers were thin, and I used them only for the points cited above.
- Which estimator dominates in AER, QJE and JPE labor and health papers (2020–2024) is not established, nor how often authors justify their choice with Monte Carlo simulations or sensitivity analyses. If you are writing this up, say so, or build the hand-coded sample described above.
- The power properties of the BJS pre-trend test are not established.

## Sources

- [Baker, Larcker and Wang, "How Much Should We Trust Staggered DiD Estimates?" (ECGI)](https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf)
- [Hull, "How Different are Different Differences-in-Differences?" (arXiv abstract)](https://arxiv.org/abs/2610.39995)
- [JEL practitioner's guide to DiD designs (AEA)](https://www.aeaweb.org/doi/10.1257/jel.20251650)
- [Roth (2022), "Pretest with Caution" (AER: Insights)](https://www.aeaweb.org/doi/10.1257/aeri.20210236)
- [Roth, pre-trends testing paper](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_pretrends_testing.pdf)
- [Rambachan and Roth, honest parallel trends (working paper)](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_jmp_honestparalleltrends_main_jmp_version.pdf)
- [Borusyak, Jaravel and Spiess, "Revisiting Event Study Designs" (arXiv)](https://arxiv.org/pdf/2108.12419)
