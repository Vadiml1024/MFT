# MFT-020 I — Retrospective comparison protocol and matched model specifications

**Draft 0.1, 30 December 2026. PI analysis authorization and protocol freeze pending.** Raw source hashes are frozen in [execution-record.json](execution-record.json); this protocol is not yet a registered or executed analysis. Published findings and schema/sample-flow checks are already known. Subsequent comparisons are retrospective validation, not a prospectively untouched confirmation. Baseline V0.8 is unchanged.

## 1. Estimand, eligible units and information boundaries

Primary proposed estimand: predictive probabilities for one social-discounting task from a previously unseen participant in the source-study population, conditional on observed task design and independently elicited relational information. No causal, universal-population or normative interpretation. The 791 rows are clustered within 113 `sid` participants. For the source-compatible main analysis, `sub_sample_1 == 1` retains 642 tasks from 107 people; all 22 all-A responses remain. The selection rule is defined by response behavior and therefore changes the target population to eligible tasks; it is not innocuous random missingness.

Use `sid`, never row-unique `pid`, for split and uncertainty units. Do not publish IDs or participant-level predictions. Distinguish original-analysis reproduction from predictive evaluation: source covariates `subject_switch` and `subject_zero` summarize outcomes and are prohibited as predictors for the unseen-participant estimand. `task_zero` may distinguish observed response categories; it is not an ex ante feature. No held-out responses may choose preprocessing, geometry, hyperparameters or stopping rules.

Retain source currency, session and explicitly recoded payment (1=no, 2=yes). Demographic descriptors may enter a prespecified matched sensitivity comparison, not a moral-worth score. Confirm allocation/task-order metadata before adding order effects; unrecorded order is a limitation, not an imputed fact. Each fold must contain independent participants, not pseudo-replicated tasks. No assertion that 107 people suffice for all flexible models.

## 2. Source reproduction, kept separate

After authorization, reproduce descriptive sample flow and source OLS/quantile specifications using the deposited `.do` and `crossover_2`. Preserve original subset contrasts, interactions, and precomputed MCA index. The OLS source explicitly clusters at `sid`; `sqreg` uses .25/.50/.75 and 1000 replications without an explicit cluster option or seed in the deposited source. Record native Stata/version availability. A translation into another package is a reproduction attempt, not native execution or automatically identical inference. Report numerical tolerances, missingness, sample sizes, point estimates, uncertainty and discrepancies against published tables. Cluster-aware reanalysis is a separate sensitivity, never a silent correction of the source.

The deposited script lacks import/cleaning and MCA-construction commands. No complete source-to-index reconstruction is claimed. Preserve failures and incomplete provenance. The source paper and data are credited to Booysen et al. (2018), doi:10.1371/journal.pone.0196175 and doi:10.17632/k2pj67kvzf.2, CC BY 4.0.

## 3. Outcome likelihood and censoring

Do not treat midpoint `crossover_1` as interchangeable with lower-bound `crossover_2`, and do not invent ten binary responses per released task. Proposed working model: latent willingness T has a logistic distribution with location mu and positive scale s in Rand. An interior first-B lower bound c in {0,20,...,160} corresponds to T in [c,c+20); all-B at 180 is right-censored [180,infinity). Documented all-A is left-censored (-infinity,0). These intervals follow a monotone latent-threshold response assumption, not direct observation of T. Noise, framing and nonmonotone choice can violate it.

For an interval [L,U), probability is F((U-mu)/s)-F((L-mu)/s), where F is logistic CDF. There are eleven distinguishable categories when the all-A flag is validated: all-A plus ten first-B levels. If that distinction is unavailable, combine all-A and switch-at-zero into (-infinity,20), giving ten categories; do not guess the split. Here the static audit found 22 flagged all-A and 44 other retained zero values. Verify questionnaire/flag semantics before finalizing the eleven-category primary endpoint; report the common ten-category coarsening as sensitivity. Compare models on exactly the same observation categories. A pooled ten-category score and an eleven-category score are not directly interchangeable.

`observation_model.py` implements stable interval log-probabilities, endpoint mapping and deterministic participant grouping. Its eleven tests use artificial fixtures only. There is no optimizer, empirical fit, convergence result or fitted likelihood comparison in this tranche.

## 4. Matched models and predictor lanes

For scalar kernels use mu = b + z'gamma + A f(d;r,n), with A>=0, r>0 and s>0; b, A and s are measured in Rand where appropriate. Shared design covariates z, observation likelihood, eligible tasks, folds and nuisance complexity are identical within a comparison. The recipient benefit is fixed at R160: do not introduce separately free A and an additional multiplicative benefit coefficient. The flat model has one location rather than two redundant b+A terms and no meaningless radius/exponent.

| Family | Specification or restriction |
|---|---|
| Flat | No distance effect, shared design controls |
| Hyperbolic | f=1/(1+d/r) |
| Lorentzian | f=1/(1+(d/r)^2) |
| Exponential | f=exp(-log(2)*d/r) |
| Gaussian | f=exp(-log(2)*(d/r)^2) |
| Free exponent | f=1/(1+(d/r)^n), n>0; contains H and L |
| Ordinal | Free or ordered effects for observed distance levels, regularized within training data |
| Flexible monotonic | Monotone step/spline predictor; knots and penalty chosen using training folds only |
| Additive profiles | Separate category effects for relational dimensions; no assumed equal bin spacing |
| Interactions | Prespecified pairwise relational interactions with regularization; no exhaustive test-fold search |
| Hierarchical overlay | Participant variation applied comparably across eligible families; integrate the unseen participant effect rather than estimating it from evaluation responses |
| Conventional comparator | Standard social-discounting kernel and rich relational/relationship-type regression, using matched information and the same predictive observation model |

**Lane R (rank only):** all kernels, ordinal and monotone alternatives receive the same seven social ranks and design controls. Rank is an ordinal coordinate; a curve fitted to numeric ranks cannot identify a psychologically true exponent.

**Lane P (independent profiles):** preserve emotional closeness, duration bins and communication categories. A prespecified three-component numerical proxy may be compared with profile-preserving models, but is not MDMI v0.1: exact months and six activity-domain counts are absent. First verify emotional-scale direction from the questionnaire. Equal-category coding and L1/L2 weights are conventions and must be fixed without target choices, not advertised as ratio geometry. Physical proximity is a separate shared contextual predictor: code 6 is unknown, not maximum distance. All competing models receive the same raw information, even if a scalar model deliberately compresses it. A profile advantage then measures compression cost relative to that index, not superiority of a particular branded theory.

**Lane R+P:** conventional and MFT-inspired models receive ranks, profiles and the same relationship-type/context covariates. Separate extra-information gains from functional-form gains. The supplied full-sample `closeness` MCA index is reserved for source reproduction or an explicitly transductive sensitivity. Primary out-of-participant evaluation either uses raw categories or rebuilds a documented transform using training data only, including unseen-category rules. No hidden test-fold calibration.

## 5. Validation, optimization and uncertainty

Proposed outer validation: five participant-grouped folds, deterministic seed 2020; a three-fold inner participant split for tuning when feasible. Publish code and aggregate fold sizes, not raw identifier manifests. Freeze final split logic and a private manifest hash before model fitting. Outcome-independent grouping code is tested, but no actual-data split or fit is claimed here. The data are small and from one institution; external replication remains a distinct requirement. Resolve sample overlap before treating alternative South African datasets as new cohorts.

Before execution, freeze model-specific parameter bounds/prior scales, initializations, convergence tolerances, regularization grids, maximum evaluations and failure handling. Match computational opportunity rather than forcing identical parameter counts. Positive parameters use log coordinates; nonidentification checks include profiles/multiple starts, boundary hits and amplitude-near-zero or radius-outside-support behavior. Do not select only converged favorable runs. Failure must be reported and scored under a prespecified common fallback or declared unevaluable. These optimizer details remain an explicit freeze blocker, not fabricated completed implementation.

Primary score: participant-balanced mean held-out negative log probability per task; also report task-weighted score, per-category calibration, Brier score and predicted category frequencies. Paired loss differences use the same participants. Report participant-cluster uncertainty, distinguishing a bootstrap of already computed out-of-fold predictions (conditional on fitted models) from a full participant bootstrap rerunning preprocessing/tuning/fitting. At least the primary contrast needs a defensible uncertainty procedure reviewed before execution. Do not imply seven tasks yield seven independent people. Calibration in tiny subgroups is descriptive and privacy-limited.

A candidate practical margin is 0.01 nats per task, inherited only as a planning convention and requiring PI/statistical review; it is not validated and must not silently inherit the meaning of 0.01 nats per binary trial. Primary contrasts and multiplicity must be frozen before fitting. No superiority declaration based solely on p<.05, point-estimate rank, or an interval overlapping zero.

## 6. Exclusions, missingness and sensitivity

Preserve all source records. Primary reproduction follows source exclusions; held-out prediction must explicitly state its selected-task estimand. Analyze sensitivity to non-switch coding, full-sample availability and selection by participant/context. Multiple-switch tasks do not reveal full choice sequences; do not fit a binary lapse model by manufacturing their missing rows. An all-task crossover-summary model may be exploratory but cannot be called a monotone-threshold reconstruction. Investigate selection and worst-case/identified bounds where feasible, not unsupported inverse-probability correction.

Separate structural contrast-variable missingness, unknown geographic category, skipped responses and genuine numeric missingness. No zero imputation. Any imputation or rare-category grouping is trained within folds and propagated consistently to all models. Sensitivity to ordinal codings, scalar weights, chosen distance norm, payment/session and shared latent heterogeneity must preserve exact power-coordinate equivalence.

## 7. Falsification register

| Proposition | Evidence against / suspension condition | What a favorable result would not prove |
|---|---|---|
| Fixed scalar index is adequate | Matched raw-profile predictions improve beyond the frozen practical margin, or scalar results change materially under equally defensible codings | No finite comparison rejects every possible scalar encoding |
| Relational dimensions admit additive measurement | Valid independently elicited cancellation violations, context reversals, or incompatible measurement-only models | Outcome-scale interactions alone do not refute ordinal additivity; no violation detected does not establish it |
| Cardinal/ratio distance exists | No defensible independent zero/unit/scale restriction; systematic anchor or invariance failure | Reliable scores, reciprocal ratios and good prediction are insufficient |
| Lorentzian is predictively superior | Reproducibly inferior held-out score, no practical advantage, or model nonidentification | A source-specific win is not a universal law or uniquely MFT result |
| Exponent is stable | No common justified scale, insufficient support, or prespecified cross-context instability | Numeric rank exponents cannot establish psychological invariance |
| MFT adds distinctive value | Matched conventional models reproduce predictions/complexity or MFT loses out of sample | The same weighted predictions cannot establish a physical field or normative authority |

If admissible transformations include d'=d^q, r'=r^q, n'=n/q, exact predictions are invariant. Larger samples do not remove that obstruction. Report nonidentification, practical equivalence, nulls and adverse findings as legitimate outcomes. Dignity, rights and binding responsibilities are never regressed into distance-dependent moral status.

## 8. Go/no-go

Go for PI and methodological review of this draft and the acquired-data audit. Before fitting: written secondary-use/privacy determination, approved bounded analysis scope, questionnaire/coding reconciliation, complete optimizer/uncertainty specification, protocol commit/hash and private grouped split manifest. Stop if provenance, licensing, privacy, source coding or participant grouping fails. No new human study, registration of a finalized protocol, raw-data republication or baseline promotion is authorized by preparing this file.
