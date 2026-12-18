# Staggered-adoption DiD: how the new estimators differ, and what I could and couldn't establish about adoption in AER, QJE and JPE

## 1. Summary

- **What I could not establish:** I found no source that counts which estimator AER, QJE and JPE papers used in labor and health economics from 2020 to 2024. I also found none that counts how many of those papers justify the choice with Monte Carlo simulations or sensitivity analyses. I therefore can't name a "dominant" estimator with evidence. The one relevant hit was a 2026 arXiv meta-analysis of ten general-interest journals. I only saw an excerpt, so I can't tell you what it measures ([arXiv](https://arxiv.org/pdf/2610.39995)).
- **What I can say from the methods literature:** The estimators differ mainly in which comparison group they use and which identifying assumptions they impose. None of them removes the parallel-trends assumption. They only stop heterogeneity in treatment effects from contaminating the estimate.
- **On Roth (2022):** The new estimators do not answer his critique. The follow-up tools do: the HonestDiD sensitivity analysis of Rambachan and Roth, and power calculations for pre-trends.

Most of the methodological content below comes from my background knowledge of these papers, not from pages I retrieved. Only the Roth (2022) and survey points are tied to sources I opened.

## 2. The problem

Goodman-Bacon (2021) shows that the two-way fixed effects (TWFE) coefficient is a weighted average of all 2×2 DiD comparisons. Some of these use already-treated units as controls. With dynamic or heterogeneous effects, those comparisons can get negative weights, so the coefficient need not be a sensible average of treatment effects. The practitioner's guide by Baker, Callaway, Cunningham, Goodman-Bacon and Sant'Anna in the *Journal of Economic Literature* gives the current consensus ([JEL](https://www.aeaweb.org/doi/10.1257/jel.20251650)).

## 3. How the solutions differ

| | Callaway–Sant'Anna (CS) | Sun–Abraham (SA) | Borusyak–Jaravel–Spiess (BJS) imputation |
|---|---|---|---|
| Idea | Estimate group-time ATT(g,t) from clean 2×2 comparisons, then aggregate (the "two-step" approach). | Saturated event-study regression with cohort × relative-time interactions, then a weighted average (an "interaction-weighted" estimator). | Fit untreated potential outcomes using only untreated observations, impute the counterfactual for treated observations, then average the differences. |
| Comparison group | Never-treated or not-yet-treated. | Never-treated or last-treated cohort. | All untreated observations, through a unit and time fixed-effects model. |
| Heterogeneity | Allowed across cohort and time. | Allowed across cohort and relative time. | Allowed. |
| Parallel trends | Conditional versions are allowed, with covariates through outcome regression, inverse-probability weighting or doubly robust methods. | Unconditional, between the treated cohort and the comparison cohorts. | Stronger: a parametric untreated-outcome model, typically additive unit and time effects. |
| Efficiency | Less efficient. | Moderate. | Most efficient if the model holds and errors are homoskedastic. |
| Anticipation | Handled by shifting the reference period, assuming a known window. | Needs a known window. | Needs a known window: anticipation periods are dropped from the untreated sample. |

- **Two-stage DiD (Gardner 2022):** This is a close relative of BJS. If you meant "two-stage" in that sense, it belongs in the imputation column. The "two-stage aggregation" phrasing in your question could also refer to CS's two-step structure, so I treated the two as separate.
- **Efficiency versus robustness:** BJS gains efficiency by assuming more structure. CS is more flexible and less efficient. Simulations in the literature generally show this trade-off, but I did not retrieve a specific benchmark.
- **Treatment-effect homogeneity:** None of the three needs it. All three need no anticipation, or an explicit known window.
- **De Chaisemartin–D'Haultfœuille (DCDH):** This estimator also belongs in the set. It allows treatment to switch on and off, which the other three do not cover as directly.

## 4. Roth (2022) and the new estimators

Roth shows two problems. Conventional pre-trends tests often have low power, and conditioning on passing them can distort estimates and make confidence intervals undercover ([AEA](https://www.aeaweb.org/doi/10.1257/aeri.20210236)). He gives a quantified example: violations that a test detects only half the time can produce bias about as large as the estimated effect ([Harvard working paper](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_pretrends_testing.pdf)).

The new estimators address this only partly:

- **No fix for low power or pretest bias.** They change how treatment effects are averaged, not how powerful the pre-trends test is.
- **A cleaner pretest in BJS.** BJS estimates untreated outcomes only from untreated observations, so pre-period coefficients are not contaminated by treatment-effect heterogeneity. BJS pairs this with a pretest on untreated observations. This addresses the contamination of leads, which is separate from Roth's power and selection points.
- **Better event-study plots in CS and SA.** The leads in standard TWFE event studies can be contaminated by effects from other periods. CS and SA remove this, so a visual pre-trend check is more interpretable.
- **The tools aimed at Roth's concerns are:**
  - HonestDiD (Rambachan and Roth) builds confidence sets that stay valid under bounded violations of parallel trends. These bounds are set relative to the pre-period violations or by smoothness restrictions. It works with CS and SA output. I did not retrieve the paper itself, only a documentation page that recommends pairing it with power analysis ([diff-diff docs](https://diff-diff.readthedocs.io/en/latest/api/_autosummary/diff_diff.PreTrendsPower.html)).
  - Pre-trends power analysis (Roth 2022) asks which violations your test could have detected.

## 5. Adoption in AER, QJE and JPE, labor and health, 2020–2024

I could not establish this.

- **The one directly relevant source:** The 2026 arXiv meta-analysis searched about 16,000 records from ten general-interest economics journals since 2000 and tracks whether papers report TWFE alongside CS or BJS-style estimators. I saw roughly 0.23–0.24 for the "reports both" category. I could not tell whether that is a share of all papers or of a subset ([arXiv](https://arxiv.org/pdf/2610.39995)). It is also not restricted to labor and health, or to the three journals you named.
- **A related source outside economics:** Baker, Larcker and Wang found that 49% of DiD papers in top finance and accounting journals from 2000 to 2019 used staggered designs ([ECGI](https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf)). This is not evidence about your three journals.
- **My impression, unverified:** In my background knowledge, CS is the most commonly cited of the new estimators in applied work, and papers often report several estimators side by side as robustness. I did not check this against any count, so treat it as a hypothesis. It would also not by itself show "dominance".
- **Justification by simulation or sensitivity analysis:** I found no data. Applied papers usually cite the methods papers' own simulations instead of running their own. How often they run HonestDiD is also unmeasured here.

A direct count would answer this. Take the AER, QJE and JPE papers from 2020 to 2024 that use DiD, restrict them to labor and health by JEL code, and code the estimator, any robustness estimators, and HonestDiD or other sensitivity analyses. I did not do that.

## 6. Recommendation on method

- **Matching the estimator to the assumptions:** If you have a clear never-treated or not-yet-treated group and worry about effect heterogeneity or covariates, CS is the safer choice. If you trust additive unit and time effects and want precision, BJS is better. SA is a good fit when you want a regression-based event study.
- **Pre-trends:** Whichever estimator you use, report HonestDiD sensitivity bounds and a power analysis, not only a pretest.

## Sources

- Roth (2022), AER: Insights: https://www.aeaweb.org/doi/10.1257/aeri.20210236
- Roth working paper: https://scholar.harvard.edu/sites/scholar.harvard.edu/files/jroth/files/roth_pretrends_testing.pdf
- diff-diff documentation (pre-trends power and HonestDiD): https://diff-diff.readthedocs.io/en/latest/api/_autosummary/diff_diff.PreTrendsPower.html
- Baker, Callaway, Cunningham, Goodman-Bacon, Sant'Anna, JEL: https://www.aeaweb.org/doi/10.1257/jel.20251650
- Baker, Larcker and Wang: https://ecgi.global/sites/default/files/working_papers/documents/bakerlarckerwangfinal.pdf
- Ten-journal DiD meta-analysis (arXiv): https://arxiv.org/pdf/2610.39995

I did not retrieve the original papers by Goodman-Bacon, Callaway and Sant'Anna, Sun and Abraham, Borusyak et al., Gardner, or Rambachan and Roth. The details in section 3 come from my background knowledge, so check them against those papers before citing.
