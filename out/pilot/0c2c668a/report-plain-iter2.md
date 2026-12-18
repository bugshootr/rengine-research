# Staggered-adoption DiD: how the new estimators differ, how often top journals use them, and how they bear on Roth (2022)

## Status of this report
No new searches or source fetches were run for the five listed gaps. This version restates the earlier draft and marks which claims rest on a cited source and which on unverified background knowledge. All five gaps remain open (see Section 6).

## Summary
- **Established, from cited sources:** Roth's (2022) two pretesting points, and the absence of any located count of estimator use in AER, QJE or JPE.
- **Not established:** which estimator dominates in AER, QJE or JPE labor and health papers from 2020 to 2024, and how many authors justify their choice with Monte Carlo simulations or sensitivity analyses. Any "dominance" ranking here is impression, not evidence.
- **Unverified background knowledge:** the estimator comparison table, the efficiency ranking, BJS's pre-trend recommendation, and the description of HonestDiD. These come from my memory of the original papers, which I did not re-check.

## 1. The problem
Goodman-Bacon (2021) shows that the two-way fixed effects (TWFE) DiD coefficient is a variance-weighted average of all 2×2 comparisons. Some of those comparisons use already-treated units as controls. With dynamic or heterogeneous effects, these "forbidden comparisons" can produce negative weights and even a wrong-signed estimate. The alternatives below all avoid using already-treated units as implicit controls.

## 2. Comparison of the solutions (unverified background knowledge)

| | Callaway–Sant'Anna (CS) | Sun–Abraham (SA) | Borusyak–Jaravel–Spiess (BJS) imputation |
|---|---|---|---|
| Building block | Group-time ATT(g,t), then aggregated (the "two-stage aggregation" approach) | Cohort-specific effects from a saturated event-study regression, then an interaction-weighted (IW) average | Fit untreated potential outcomes on untreated observations only, impute the counterfactual for treated units, then average the differences |
| Comparison group | Never-treated or not-yet-treated | Never-treated or last-treated cohort | All not-yet-treated observations, via the fitted fixed effects |
| Parallel trends | Conditional or unconditional, among the chosen controls | Parallel trends across cohorts, plus no anticipation | Untreated potential outcomes follow the specified fixed-effects model. This is a stronger functional-form restriction, but it buys efficiency. |
| Effect heterogeneity | Unrestricted across cohort and time | Unrestricted across cohort and relative time | Unrestricted for the treated observations |
| Anticipation | No anticipation by default. It can be handled by shifting the base period. | No anticipation, which is needed for the reference period | No anticipation. Pre-periods can be excluded from the imputation sample. |
| Efficiency | Less efficient. Controls are limited to those not yet treated. | Moderate | Most efficient under homoskedastic, serially uncorrelated errors |

I did not re-check any entry in this table against the original papers.

**Practical contrast.** CS and SA are robust to richer violations of the outcome model but use less information. BJS is more efficient but more model-dependent. The three agree when effects are homogeneous. They diverge when there is heterogeneity, few never-treated units, or noisy data.

## 3. Roth (2022) and pre-trends
Roth's "Pretest with Caution" (AER: Insights 4(3): 305–22) makes two points:
- Conventional pre-trend tests can have low power. Violations that a test would catch only half the time can still bias estimates by about as much as the estimated effect.
- Conditioning on passing the pretest distorts the point estimates and the confidence intervals ([AER: Insights](https://www.aeaweb.org/doi/10.1257/aeri.20210236); [IDEAS](https://ideas.repec.org/a/aea/aerins/v4y2022i3p305-22.html)).

**How the new estimators respond.** They do not solve this problem. They fix the *weighting* problem, not the *identification* problem.
- **BJS** is the closest to a direct response. It estimates the untreated model only on untreated observations, so pre-period coefficients are not contaminated by treated-period heterogeneity. From memory, it also recommends testing pre-trends in a separate regression, which avoids pretest-induced conditioning on the same sample. I did not verify that recommendation here.
- **CS and SA** still produce event-study pre-coefficients. These carry the same low-power problem Roth describes.
- **Rambachan and Roth's HonestDiD** is the main complement. From memory, it bounds the post-treatment effect under restrictions on how large post-period violations can be, either relative to pre-period violations or through smoothness limits on how the trend can change. I did not verify the paper's restrictions or how it works with CS, SA and BJS. The only supporting source I have is software documentation, which confirms that pre-trend power diagnostics exist ([diff-diff docs](https://diff-diff.readthedocs.io/en/latest/_sources/api/pretrends.rst.txt)).

## 4. Adoption in AER, QJE and JPE (2020–2024)
**Not established.** My earlier searches turned up no study that counts estimator use in these three journals.
- A survey of highly cited AER papers from 2015 to 2019 found 26 papers estimating a TWFE regression, but only 4 had a binary, staggered treatment. It does not report use of the newer estimators ([arXiv 2201.01194](https://arxiv.org/pdf/2201.01194)).
- A 2026 meta-analysis covers other journals, not AER, QJE or JPE ([arXiv 2610.39995](https://arxiv.org/pdf/2610.39995)).
- A 2026 paper covers business research, not these journals ([arXiv 2611.11003](https://arxiv.org/pdf/2611.11003)).

I suspect CS has been the most commonly cited and used estimator, because its software is easy to use and it handles covariates. I have no data for this, so it is a hypothesis only. Authors often report several estimators side by side as robustness checks rather than choosing one, which would make "dominance" ill-defined.

## 5. Justification by simulation or sensitivity analysis
Not established. I found no evidence on how often authors justify their estimator choice with Monte Carlo simulations, HonestDiD or other sensitivity analyses. The methodological papers themselves contain simulations, but that is a different matter from applied authors justifying their choice.

## 6. What remains open
1. **Adoption counts.** No count of CS, SA, BJS or TWFE use in AER, QJE or JPE labor and health papers from 2020 to 2024.
2. **Justification practice.** No evidence on how often authors support their estimator choice with simulations or sensitivity analyses.
3. **Table verification.** The comparison table has not been re-checked against the original CS, SA and BJS papers.
4. **BJS claims.** The efficiency claim and the separate-regression pre-trend recommendation lack a cited source.
5. **HonestDiD.** Its restrictions and its compatibility with CS, SA and BJS lack a primary-source check.

To answer the adoption question, you would need to code the papers directly:
1. Pull all AER, QJE and JPE articles from 2020 to 2024 with JEL codes J (labor) and I (health).
2. Flag staggered-adoption designs.
3. Code the estimator used.
4. Code whether the paper reports simulations, HonestDiD or other sensitivity analyses.

## Sources
- [Roth (2022), AER: Insights](https://www.aeaweb.org/doi/10.1257/aeri.20210236)
- [IDEAS record for Roth (2022)](https://ideas.repec.org/a/aea/aerins/v4y2022i3p305-22.html)
- [de Chaisemartin and D'Haultfœuille, "What's Trending in Difference-in-Differences?" (arXiv 2201.01194)](https://arxiv.org/pdf/2201.01194)
- [Meta-analysis of DiD specifications (arXiv 2610.39995)](https://arxiv.org/pdf/2610.39995)
- [Modern DiD estimators in business research (arXiv 2611.11003)](https://arxiv.org/pdf/2611.11003)
- [diff-diff pre-trends documentation](https://diff-diff.readthedocs.io/en/latest/_sources/api/pretrends.rst.txt)
