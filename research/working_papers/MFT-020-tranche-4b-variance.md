# MFT-020 IV-B supplement — variance-coordinate score and a failed reference gate
1 January 2027. SYNTHETIC NUMERICAL RESEARCH; method release BLOCKED. Same-assistant investigation and review, not independent external review.

## 1. Authority and result
PR51 was explicitly approved and merged at **9a9ff4be3ada3f66dee8fca41508738184969ffb**. The PI then requested continued research. This tranche interprets that instruction narrowly as small boundary-method implementation/validation, not permission for the separately proposed 940-fit campaign, bootstrap, empirical fitting or amendment activation. The new branch starts at that verified main; no open PR existed at initialization. V0.8, frozen empirical r1 and inactive proposed r2/r3 remain unchanged.

A variance-coordinate candidate was implemented to avoid dividing a nearly zero tau score by tau. Its first precommitted test stage **failed a reference-gradient refinement gate and stopped**. There was one attempt, no retry and no optimizer execution. The contribution is a derivation, implementation, adverse numerical record and decision packet, not a successful release or a solution of PR51's optimization problem.

Four levels remain distinct: numerical evaluation, optimization/statistical identification, human behavior and normative duties. This tranche supplies no new human observations and no normative inference. Prior failures and results are not overwritten.

## 2. Derivation: a direct variance derivative
Let b be the single shared participant intercept, with b distributed N(0,v), v=tau^2. Under the existing hypothetical observation model define g_i(b)=product_t p_it(mu_it+b), J_i(v)=E[g_i(sqrt(v) Z)], and q_i(b)=g_i(b) phi_v(b)/J_i(v). The shared intercept is integrated once for the participant, not independently per task.

For v>0 the Gaussian density satisfies partial_v phi_v=(1/2) partial_b^2 phi_v. The conditional logistic interval probabilities are smooth and bounded; with positive scale, their needed derivatives are bounded and Gaussian tails remove integration-by-parts boundary terms. Therefore

    partial_v J_i = (1/2) integral g_i''(b) phi_v(b) db.
    D_i(b) = sum_t partial_mu log p_it(mu_it+b),
    H_i(b) = sum_t partial_mu^2 log p_it(mu_it+b),
    g_i''/g_i = D_i^2 + H_i,
    partial_v log J_i = (1/2) E_qi[D_i^2 + H_i].

This is the one-dimensional Gaussian heat/Price identity, applied here to the existing model, not a new general theorem. A rigorous general positive-covariance result is Felix Voigtlaender, *A General Version of Price's Theorem: A Tool for Bounding the Expectation of Nonlinear Functions of Gaussian Random Vectors*, Journal of Theoretical Probability 34, 1474–1485 (2021), published online 26 June 2020, DOI [10.1007/s10959-020-01017-w](https://link.springer.com/article/10.1007/s10959-020-01017-w), section 1.1/Theorem 1. Publisher HTML was inspected. That theorem's positive-definite covariance domain does not by itself establish the zero-variance endpoint.

Here the endpoint follows separately from Taylor expansion and bounded fourth derivatives at fixed positive scale: J_i(v)=g_i(0)+(v/2)g_i''(0)+O(v^2). Thus the right derivative of log J_i at zero is (D_i(0)^2+H_i(0))/2. It need not vanish. By contrast partial_tau log J_i=2 tau partial_v log J_i vanishes at tau=0 by symmetry. For the participant-balanced training loss, negate and weight each participant score by 1/(N n_i); the fixed ridge has no variance derivative. This preserves PR51's curvature result, but alone says nothing about optimizer performance.

The candidate integrates mass, location/log-scale score numerators and this variance score on a shared adaptive mesh. It does NOT calculate partial_tau/(2 sqrt(v)) near zero. That division is only a comparison away from zero in the validation harness.

For n tasks, |D|<=n/s and |H|<=n/(2s^2), giving the conservative exact-arithmetic bound |(D^2+H)/2|<=(n^2+n/2)/(2s^2). Combining this with the existing tangent mass-tail bound controls the omitted absolute score numerator. Floating denominators, mode derivatives and adaptive Simpson error estimates remain uncertified; no interval-arithmetic guarantee is asserted. The heat numerator can contain cancellation between D^2 and H, so a mathematically regular representation need not be numerically easy in every configuration.

## 3. Implementation and boundary-band proposal
[Candidate](../MFT-020/iv_b_variance.py) uses parameter order beta, log(s), amplitude, log(radius), v in [0,4], with the same physical family, observations, ridge and participant/task/likelihood weighting as PR50. It retains the vector Simpson/mode-centered strategy; the extra derivative changes the refinement criterion and integrand even though the likelihood model is unchanged. Original `iv_b_production.py` is untouched and the candidate is not connected to empirical execution.

The synthetic contract specifies one physical tau band B=1e-7: in variance coordinates the lower band is v<=B^2 and the upper band is v>=(2-B)^2. The same helper is used for the new projection and planned boundary screen. Finite optimizer success and inherited tau projected gradient<1e-4 remain required; the exploratory comparison additionally requires variance projected gradient<1e-4 and the declared boundary assessment. Magnitudes in different coordinates are not interchangeable. This is a proposed reconciliation of PLAN01, not an activated r3 correction. Boundary-band, strict-control and optimizer tests were NOT REACHED, so PLAN01 is not closed as verified.

The [actual-runtime SciPy 1.17.0 L-BFGS-B documentation](https://docs.scipy.org/doc/scipy-1.17.0/reference/optimize.minimize-lbfgsb.html), options ftol and gtol, describes relative-objective and projected-gradient stopping tests. These are not second-order or global certificates. No new optimizer result is reported in this tranche.

## 4. Precommitted design and actual stopping point
The [brief/protocol r1](../MFT-020/protocol-iv-b-variance-synthetic-r1.md) was committed at **8f1fdd539547ebdc15a681f1019da8499f94b4f6**. Candidate and [harness](../MFT-020/validate_iv_b_variance.py) were committed before execution, final source **c26cb1f88c8c011ba1015b6e786a883656e30548**. Known PR50/51 results motivated the study; it is not blinded external preregistration.

The first stage planned 48 likelihood cases: n=1/7, all-lower/opposed positive mean or mixed endpoint/interior/alternating means, s=.02/4, v=0,1e-16,1e-12,1e-8,.01,4. Candidate adaptive integration is compared with separately searched composite eight-point Gauss–Legendre reference calculations at panel widths .03125/.015625 and alternate probability/curvature algebra. Log tolerance1e-7; scaled component derivative and reference-refinement tolerance2e-6. Candidate and reference share the model, finite mode-centered range, NumPy/SciPy and binary64 arithmetic; algorithmic difference is not independent scientific review.

Later stages planned 18 complete objectives and 18 paired synthetic optimizer starts on three selected training subsets. They were contingent on the first stage passing. **All later stages were withheld.** Of 48 likelihood configurations, 30 were recorded: 29 passed their full encountered checks, the 30th failed, and 18 were not attempted. The failure occurred before the 30th case's tau-chain check. Invalid-input/budget checks at the end of the first stage were also not reached.

| Check evaluated before stop | Evaluations | Maximum error | Threshold | Failures |
|---|---:|---:|---:|---:|
| Candidate/fine-reference log likelihood |30|4.547473508864641e-13|1e-7|0|
| Coarse/fine-reference log likelihood |30|6.30890895081393e-11|1e-7|0|
| Candidate log refinement |30|1.7053025658242404e-13|1e-7|0|
| Candidate/fine-reference score components |126|2.5586346251112873e-10 scaled|2e-6|0|
| Coarse/fine-reference score components |126|3.2196700338249727e-6 scaled|2e-6|1|
| Tau chain rule, away from zero |9|6.386367985991359e-15 scaled|2e-6|0|

There were 351 check evaluations:350 passed and1 failed. These counts include dependent components/configurations, not independent observations. A failed gate takes precedence over the other passing checks.

### Exact adverse case
Zero-based case29: seven lower-endpoint observations, all location means13, logistic scale .02, variance4 (tau2). The failed component is index8, the variance derivative.

| Quantity | Value |
|---|---:|
| Candidate log J | -24.09749436737659 |
| Fine-reference log J | -24.097494367376584 |
| Coarse-reference log J | -24.097494367313494 |
| Candidate variance score | 5.438998125854461 |
| Fine-reference variance score | 5.4389981242069565 |
| Absolute candidate/fine variance-score difference | 1.6475043551622548e-9 |
| Absolute coarse/fine variance-score difference | 2.0731449308364347e-5 |
| Scaled coarse/fine difference | 3.2196700338249727e-6 |
| Required scaled maximum | 2e-6 |

The absolute coarse/fine difference above is reconstructed from the archived normalized discrepancy and fine score; its sign is not recorded. The harness preserves candidate and fine-reference vectors but not the complete coarse vector. No coarse score sign is invented.

The tight candidate/fine agreement is compatible with inadequate coarse-reference resolution or cancellation, but is not a diagnosis or proof that the fine reference/candidate is correct. The derivative-integral refinement requirement was predeclared and failed. No mesh was refined again, threshold relaxed or failing point excluded. This does not invalidate the earlier PR50 likelihood/tau-gradient checks; it is an additional derivative integrand and gate. Nor does it establish improved optimization, stable identification, parameter recovery, heterogeneity inference or H/L superiority.

## 5. Execution and reproducibility
One local attempt, stage `numerics`, status FAILED, exit1; not timed out. Start2027-01-01T21:26:21.751244+00:00; end21:26:23.023206+00:00. Script1.272000247s; outer wall3.44s; peak RSS135732KiB. Python3.13.5, NumPy2.3.5, SciPy1.17.0, single BLAS/OpenMP thread. A40s internal alarm,43s external guard,40CPU-second OS limit and1GiB address-space cap were installed. This is not the PR50 pinned CI environment or an empirical-size runtime benchmark. No GitHub run or job was submitted: IDs are null. A local Git clone failed DNS resolution; connected repository operations and existing mounted archives were used. That access error was not an experimental attempt.

PR50 ZIP SHA256 **9f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32**, all manifest entries, synthetic input hash9dfc0cba5d2b89ad684c142723cb4efe6dbcd44213001fad5c112d1bd154a26a and fold hash82c681da1724c4905a76da1805571d5da8d5b15c4b4c2ed07ff0b12600f9ee8b were verified. Generator seed20270101, fold seed2020. No participant records were acquired for this work.

Exact [result/log archive](../MFT-020/results/iv-b-variance-r1.tar.xz),8140bytes,SHA256 **b2185455a8bac42ea6ddff9077db7a5fda89c36ce9e1b0a93bb52805dbe9a77b**. [Manifest](../MFT-020/results/iv-b-variance-manifest.json) and [readable summary](../MFT-020/results/iv-b-variance-summary.md). The archive contains exact JSON, stdout, resource stderr, exit record, summary JSON and internal manifest. Exact source/protocol files are separately committed, not duplicated in the tar; their commit/hash locators are explicit. Tar payload hashes and committed-source hashes were checked without rerunning calculations. No workflow or temporary permission was created.

Reproduction instructions, NOT another executed attempt:

```sh
# Use the exact source commit above and the declared versions/one-thread environment.
mkdir -p /tmp/mft-variance-input
unzip -q research/MFT-020/results/iv-b-production-ci.zip -d /tmp/mft-variance-input
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
/usr/bin/time -v timeout 43s python research/MFT-020/validate_iv_b_variance.py \
 --stage numerics --archive-dir /tmp/mft-variance-input \
 --archive-zip research/MFT-020/results/iv-b-production-ci.zip \
 --source-commit c26cb1f88c8c011ba1015b6e786a883656e30548 \
 --output numerics.json > numerics.log 2> numerics-resource.log
printf '%s\n' "$?" > numerics-exit.txt
```

The archived outcome is failure, not a promise of a passing reproduction. Software/platform changes can affect numerical thresholds; any repeat must have a new execution record. Do not execute later stages from this stopped study.

## 6. Next decision and unchanged source gates
An alternative reference identity, derived by differentiating the N(0,v) density at fixed b, is partial_v log J=(E_q[Z^2]-1)/(2v), v>0, where Z=b/sqrt(v). It is algebraically distinct from the heat numerator and may be useful at moderate/large variance. Subtracting nearly equal moments and dividing by v can be unstable near zero; it is not a universal replacement. This alternative was **not implemented or executed**. A [six-case reference-only proposal](../MFT-020/protocol-iv-b-variance-reference-r2-proposed.md) is prepared, not authorized or run. It requires a separately committed implementation and explicit PI execution decision; no replacement optimizer starts.

[Documentary refresh](../MFT-020/iv-b-variance-measurement.md) resolves no new source observation requirement. A/B/C remain BLOCKED_OBSERVATION and cohort independence UNKNOWN. C's publication/deposit link remains supported; instrument applicability, crossover/endpoints, exclusions, extra inconsistency definitions and cohort relationships remain incomplete. PDF screenshot failures are disclosed; no visual verification claimed.

Recommendation: review this contribution as a transparent failed numerical study. Before any optimizer comparison, assess the bounded dual-identity reference proposal and fix the unexecuted harness control-flow limitations in the [review](../MFT-020/iv-b-variance-review.md). Do not activate r2/r3, launch the larger campaign, infer moral duties from generosity or merge without PI approval.
