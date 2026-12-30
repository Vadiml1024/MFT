# MFT-020 — Empirical Identification and Falsification of Moral Distance
## Working Paper 020, Tranche II: first bounded retrospective behavioral analysis

30 December 2026. **Provisional research, not peer-reviewed or independently verified.** Parent: [Tranche I](MFT-020.md). Source main `c3c0bf3f86257e8762183c721aa7b50172e728a3`; executed analysis `d3e8bb9263805ff4f4e0a34857cefac04969ab0c`. MFT V0.8 is unchanged, baseline blob `dccc756af2f0b805f7e1f604e325034329dae04e`.

## Abstract

The programme has moved from synthetic demonstrations and data acquisition to an executed secondary analysis of existing human observations. In the source-compatible sample of 642 tasks from 107 participants, thirteen prespecified prediction models were evaluated with five participant-separated folds. The primary rank-coordinate Lorentzian model had worse held-out log loss than the hyperbolic comparator: L minus H = 0.011278888 nats/task, with an approximate full-refit participant-bootstrap 95% percentile interval [0.004047319, 0.020476818]. This is adverse evidence for Lorentzian predictive superiority in this bounded pipeline, not a universal refutation of MFT. The interval does not establish that the difference exceeds the provisional 0.01 practical margin. A free exponent reached its lower bound in every fold. A large categorical interaction model performed poorly. A separate translation of fourteen original OLS analyses found a material coefficient discrepancy and failed the prespecified exact-publication agreement rule. All results, including unsuccessful execution and source mismatches, are retained. No new participants, raw-record publication, normative validation or baseline amendment occurred.

## 1. Authorization, provenance and estimand

The PI explicitly approved integration of PRs #40 and #41 and bounded retrospective secondary analysis. PR #40 merged at `11e92f0de0f564db52b3955977219cdfe60725c5`; PR #41 merged at `c3c0bf3f86257e8762183c721aa7b50172e728a3`. [Authorization and operational secondary-use assessment](../MFT-020/tranche-2-authorization.md) distinguishes PI permission from institutional ethics approval or a legal exemption.

Source attribution: Booysen F, Guvuriro S, Munro A, Moloi T, Campher C (2018), *Putting a premium on altruism: A social discounting experiment with South African university students*, PLOS ONE 13(4):e0196175, [doi:10.1371/journal.pone.0196175](https://doi.org/10.1371/journal.pone.0196175). Data: Frederik Booysen, Mendeley Data V2, [doi:10.17632/k2pj67kvzf.2](https://doi.org/10.17632/k2pj67kvzf.2), provider-declared CC BY 4.0. Original study consent/ethics statements do not grant this project a new institutional approval. This is a new analysis of an existing study, not independent collection or replication of the experiment.

The executed pipeline rechecked V2/licence metadata and both frozen file hashes. The deposited release contains 791 tasks from 113 participants. The source rule excludes 149 multiple-switch tasks; 642 tasks from 107 participants remain, including 22 all-A responses. This selected-task estimand does not describe all responses of all original participants. Numeric `sid` groups people; row-unique `pid` is unsuitable for participant holdout. Raw records and original identifiers were not printed, committed or included in artifacts. The result archive contains aggregate model parameters, diagnostics, scores and bootstrap contrasts only.

The question is predictive: how well do rank and separately elicited relationship categories predict an unseen participant's summarized monetary choice pattern under a fixed observation model? It is not a causal effect, validation of a cardinal Moral Distance scale, or a test of binding moral duties.

## 2. Frozen methods and boundaries

[Protocol revision 1](../MFT-020/protocol-ii-frozen.md) was committed at `410542217eb1124a7edaa9f21abcf09059328b84` before behavioral fitting. Published effects and preceding structural checks were already known. This is an auditable retrospective freeze within the session, not external preregistration or blinded confirmation. [Executable](../MFT-020/empirical_ii.py) was committed before the run; no outcome-based model changes were made after fitting.

An eleven-category censored logistic threshold model distinguishes all-A from first-B-at-zero, then first-B at 20 through 160, and all-B at 180. Internal units are R100. The summarized outcomes are not expanded into fictitious independent binary trials. Five folds keep each person entirely in training or evaluation. Fold task/participant counts are 129/22, 128/22, 120/21, 125/21 and 140/21. Each participant contributes equal total weight; tasks within a participant have equal weight. Shared nuisance predictors are session and payment treatment.

The rank-only lane R uses numeric social rank divided by 100. Its eight models are flat, hyperbolic H, Lorentzian L, exponential E, Gaussian G, generalized free exponent, unrestricted rank factors and decreasing rank steps. This rank coordinate is not a justified psychological ratio scale. H/L/free use `1/(1+(d/r)^n)`; H fixes n=1 and L n=2. E/G use an exponential form with n=1/2 and matched half-weight radius semantics.

The rank/profile lane RP adds categorical emotional closeness, acquaintance duration, communication frequency and geographic context. Geography code 6 is an unknown-location category, not greatest distance. Profile-only, H-plus-profile, L-plus-profile, ordinal-plus-profile and ordinal-plus-profile-interaction models receive the same raw information. All pairwise categorical interactions among the three relational components enter the last model. Models have different effective flexibility; matching information does not mean matching complexity. Cross-lane improvement is an extra-information comparison, not kernel superiority.

Category coding deliberately avoids claiming equal intervals, exact months, MDMI reconstruction or quantitative relational distance. No outcome-derived subject-switch controls or supplied full-sample MCA transformation enter prediction. Those source variables are used only in the separate explanatory reproduction.

The ridge penalty, supports, three nonlinear starts, optimizer tolerances and stopping criteria were fixed in the protocol. Thirteen models times five folds produced 65 model-fold fits; all had an acceptable solution, with no failed starts recorded in these 65 fits. Success is not proof of global optimality. The single primary contrast is R.L minus R.H participant-balanced held-out log loss. The 199 bootstrap replicates resample participant clusters within their original folds and refit both models across all five folds, giving 1,990 additional model-fold fits. All 199 replicates succeeded. The percentile interval is approximate, conditional on fixed folds, selection, the pipeline and limited resampling; it does not address measurement validity or population transportability. Other model rankings are exploratory and not multiplicity-adjusted inferential conclusions.

## 3. Actual empirical predictive results

Lower log loss and Brier score are better. Parameter counts are per fold, before considering the effect of regularization. Scores are participant-balanced out-of-fold summaries, not training fit.

| Lane/model | Parameters | Log loss, nats/task | Multiclass Brier |
|---|---:|---:|---:|
| R: flat | 4 | 2.386852923 | 0.906316251 |
| R: hyperbolic | 6 | 2.220875531 | 0.880534535 |
| R: Lorentzian | 6 | 2.232154419 | 0.882778756 |
| R: exponential | 6 | 2.228272953 | 0.882213891 |
| R: Gaussian | 6 | 2.241928941 | 0.884759843 |
| R: free exponent | 7 | 2.215533900 | 0.879545754 |
| R: ordinal factors | 10 | 2.217101940 | 0.880239250 |
| R: monotone steps | 10 | 2.215287937 | 0.879599797 |
| RP: profile-only | 30 | 2.216712753 | 0.878836707 |
| RP: hyperbolic plus profiles | 32 | 2.207049806 | 0.876905119 |
| RP: Lorentzian plus profiles | 32 | 2.209097204 | 0.877305328 |
| RP: ordinal plus profiles | 36 | 2.207805250 | 0.877396806 |
| RP: ordinal plus profile interactions | 179 | 2.444908765 | 0.912086899 |

**Primary contrast:** `loss(R.L) - loss(R.H) = +0.011278888004834476`. Approximate full-refit participant-bootstrap 95% percentile interval: **[+0.004047319458882192, +0.02047681835896617]**. Positive values favor H. Thus this analysis does not support Lorentzian superiority; the estimated direction is the reverse. The interval includes differences below and above the provisional 0.01-nat practical margin. Do not claim a confidently greater-than-0.01 advantage, an externally confirmed discovery, or a universal best curve.

The monotone rank model has the lowest point loss in R. H plus profiles has the lowest point loss among all thirteen tested candidates. The latter improves the point score over R.H by about 0.013826 nats, but no separately frozen uncertainty contrast was computed for that difference. These results do not prove every relational dimension is necessary, that a vector universally outperforms every scalar, or that additivity holds as a measurement axiom.

The 179-parameter interaction model has substantially worse held-out scores. This is an adverse result for this implementation and fixed regularization, not evidence that real interactions never matter. Limited sample size, flexibility, penalty and likelihood are competing explanations; no post-result retuning was used to rescue it.

**Boundary warning:** free n reached the lower bound **0.25 in all five folds**; its radius also hit the lower bound 0.001 in fold 0. RP.H hit the radius lower bound in fold 0; RP.L hit its amplitude upper bound in fold 0. A boundary optimum is not a validated exponent estimate or an interior identification result. In particular, n=0.25 has not been discovered as a law. The pre-existing power-coordinate equivalence remains untouched.

A predefined coarsening check combined all-A with first-B-at-zero probabilities after the eleven-category fits. H/L losses became 2.129760 and 2.140596 respectively, retaining the adverse direction for L. This is not a ten-category refit, and absolute scores across different outcome resolutions are not directly comparable. Full task-weighted losses, category masses, coefficients and fold diagnostics are retained in the archive. Aggregate category masses alone are not a complete calibration assessment.

## 4. Source reproduction: successful computation, incomplete publication agreement

Fourteen deposited OLS contrasts were translated with their original sample rules, supplied closeness index, numeric controls and participant-clustered covariance. An additional twelve quantile point estimates were computed for four primary contrasts at q=.25/.50/.75. The quantile solver returned without recorded warnings; its original Stata `sqreg` bootstrap standard errors were not reproduced. Native Stata was not executed, and the original questionnaire-to-MCA build remains unavailable in the deposited analysis script.

The NumPy least-squares crosscheck differed from statsmodels coefficients by at most 2.558e-13; a separately written cluster sandwich differed in covariance elements by at most 3.331e-8. These checks reduce implementation uncertainty but do not constitute independent external verification.

All thirteen displayed publication sample sizes matched. The frozen three-decimal comparison tolerance was 0.00051. Across 52 checked contrast/interaction coefficients and standard errors, **22 satisfy that tolerance and 51 are within 0.001**. None of the thirteen complete four-number sets satisfies the original strict rule. Many sub-0.001 differences are compatible with differing display conventions, but that is an explanation to investigate, not permission to change the acceptance threshold after seeing results.

One discrepancy is materially larger: the published Table 2 kin-versus-others coefficient is **42.277**, while the deposited-data/script translation gives **43.27730574839608**, a difference of **1.00030574839608 Rand**. The associated sample is 486 tasks and the computed clustered standard error is 7.611708106. The cause is unresolved: possible table transcription, source/data version, or implementation differences require investigation. Do not silently correct the article or claim exact reproduction. This source explanatory coefficient is not used as a parameter in the new held-out comparisons.

## 5. Instrument-source verification

A source-only run retrieved publisher S1/S2 DOCX and article XML before fitting. Text extraction found only DOCX headings; the protocol recorded the unresolved embedded-image wording and used categorical predictors. A later source-only run, **52748940929**, extracted the embedded PNG/EMF. Both were visually inspected; S2 was rendered with Inkscape, without OCR. S1 shows self-offers R180 down to R0 and a fixed R160 recipient offer. S2 confirms emotional closeness 1 is the least-close endpoint and 10 the most-close endpoint, unequal acquaintance-duration/communication categories, and location code 6 as unknown. These post-fit documentation checks did not change coding, eligibility, models, the protocol or results. They resolve endpoint documentation, not interval/ratio-scale validity or causal independence from choice outcomes.

## 6. Claim and objection register

| ID | Classification | Conclusion | Limit |
|---|---|---|---|
| E020-II-01 | Empirical reanalysis | H predicts better than L for the frozen rank-coordinate primary pipeline | Selected source sample; approximate interval; not global MFT falsification |
| E020-II-02 | Empirical reanalysis, exploratory | Profile and monotone alternatives have competitive point scores | No omnibus superiority claim or new cardinal scale |
| E020-II-03 | Empirical reanalysis, adverse | The high-dimensional interaction implementation generalizes poorly | Does not reject all interactions |
| E020-II-04 | Numerical diagnostic | Free exponent is lower-bound limited in every fold | No identified universal exponent |
| E020-II-05 | Reproduction audit | Published OLS agreement fails the frozen strict criterion; one material mismatch | Native Stata and cause of discrepancy unresolved |
| V020-II-01 | Software verification | Eleven prior tests and 561 artificial checks passed in the successful workflow | Does not validate the behavioral likelihood or normative bridges |
| N020-II-01 | Normative boundary | No dignity, rights or binding duty follows from observed choices | V0.8 and prior objections remain unchanged |

SOCRATES: challenge selection from inconsistent tasks, fixed single-site sample, reuse of known published outcomes, ordinal coordinate arbitrariness, likelihood misspecification, fixed ridge, parameter bounds, no hierarchical person effects, and limited bootstrap coverage. VERITAS: preserve exact source/results hashes and negative comparisons; separate arithmetic verification from truth of assumptions. PSYCHE: explicit categories do not establish an additive or ratio measure; questionnaire responses need not be causally independent of helping decisions. LOGOS: descriptive generosity is not deserved care, permission or moral worth. These are same-session perspectives, not independently operating reviewers.

Keep all earlier adverse findings, including distant-recipient harm, generic robust-Pareto equivalence, correlated false evidence, harmful inaction, measurement nonidentification and the absence of a demonstrated physical moral field. Nothing here resolves them.

## 7. Reproducibility and next decision

[Reproduction record](../MFT-020/reproduction-ii.md), [machine-readable execution summary](../MFT-020/execution-ii.json), [archive decoder](../MFT-020/decode_results_ii.py). The complete executed 127,605-byte aggregate JSON is preserved losslessly in four base64/XZ parts in git, including all 65 fitted parameter vectors, diagnostics, source-regression results and 199 bootstrap differences. It is not merely an expiring Actions artifact or a manually copied summary. The decoded SHA-256 is `0aeacb4c55fe9d5374e3cb6ac587aecd7e5c32cd6082bd5303d2ddef435a4a63`. No raw participant records are included.

Recommend provisional integration of this result packet after PI review, not promotion to V0.9. Next scientific priorities are independent statistical/code review, investigation of the source coefficient discrepancy, and a separately frozen sensitivity tranche covering penalties, boundaries, grouped splits, observation-model choices and hierarchical alternatives before another compatible cohort. New recruitment remains outside authorization. There is now genuine retrospective behavioral evidence, including evidence adverse to the preferred Lorentzian form; empirical validation of MFT as a whole remains unestablished.
