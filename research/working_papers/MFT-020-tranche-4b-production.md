# MFT-020 IV-B supplement — integrated analytical gradients and bounded synthetic fitting
1 January 2027 · Descriptive numerical research · PI review pending

## Authority and abstract
The PI explicitly authorized merging PR49 and bounded synthetic production gradient, objective, fold and optimizer validation, plus documentary measurement review. PR49 merged at **3d614e78bc0246d014e1a237b27ba35179ad76f3**. No permission was granted to fit empirical models or activate the proposed protocol amendment. V0.8, frozen IV-B revision1 and proposed inactive revision2 remain byte-for-byte unchanged.

A standalone Python production candidate now integrates the participant joint likelihood and analytical posterior-score numerators simultaneously, with explicit probability and gradient tail assessments. A completed pinned GitHub Actions run passed 384 likelihood configurations, 2,304 conditional-gradient components, 126 complete-objective gradient components, weighted-score and fold checks, and independent post-fit reference comparisons. Ten H/L model-fold fits on a ten-participant, 34-task synthetic fixture each had a qualifying preplanned start. Two of thirty starts were rejected despite optimizer success flags; all failures are retained. This is bounded numerical evidence, not empirical evidence favoring H/L, global optimization, identification, parameter recovery, independent replication or external review.

## 1. Mathematical extension and implementation
The previous [joint supplement](MFT-020-tranche-4b-joint.md) derives J_i=integral phi(z) product_t p_it(z) dz. With h_i(z)=log phi(z)+sum_t log p_it(z), define normalized density q_i(z)=exp(h_i(z))/J_i. Let a=(L-m)/s, b=(U-m)/s, g=(U-L)/s, m=mu+tau*z and logistic sigmoid S. Interior log probability uses log S(b)+log S(-a)+log(-expm1(-g)); endpoints use stable log sigmoid. Conditional scores are u_t=(S(a)-S(-b))/s and v_t=a*S(a)-b*S(-b)-g/expm1(g), with the corresponding endpoint limits.

Differentiation under the integral gives d log J_i/d mu_it=E_q[u_t], d log J_i/d log(s)=E_q[sum_t v_t], and d log J_i/d tau=E_q[z sum_t u_t]. The candidate computes these score numerators and mass on one adaptive mesh. It does not finite-difference the production objective or differentiate the numerical mode/mesh: the score identity differentiates the original model. Normal tails and positive scale justify local dominated differentiation on the declared compact parameter region. At tau=0, J_i reduces exactly to the product of ordinary probabilities, and the tau score is exactly zero by symmetry.

For H/L, mu=X beta + A K and dmu/dlog(r)=A*n*K*(1-K), n=1/2 respectively. The parameter ordering is beta, log(s), A, log(r), tau. Chain through the full mean Jacobian before applying participant weights and the fixed ridge (.005 sum of squared non-intercept ordinary coefficients; derivative .01 beta). Participant-balanced joint loss is -mean_i(log J_i/n_i)+ridge. Task-weighted joint loss is -sum_i log J_i/sum_i n_i+ridge; unweighted negative log likelihood is -sum_i log J_i+ridge. These are different objectives for unequal task counts, not interchangeable interpretations.

Prediction for an unseen participant integrates the population PRIOR, with no supplied test-person random intercept or posterior adaptation. The prediction function deliberately has no outcome or identifier argument. Four distinct unpenalized scores are computed: participant-balanced/task-weighted marginal log loss and participant-balanced/task-weighted joint-per-task log loss. Marginal prediction does not multiply separately integrated probabilities to form the joint training likelihood. Synthetic labels are used only to score fixed predictions or the joint held-out vector.

### Mode, integration and tails
Strict concavity h''<=-1 and |u_t|<=1/s give a unique mode and root bracket +/- (n_i*|tau|/s+1). The Python candidate uses a bracketed Brent root, not the old JavaScript bisection. Scale by exp(h-h_mode); integrate mode +/-12 with vector adaptive Simpson. Initial unit panels plus near-mode points based on a curvature-width bound help resolve narrow peaks. Integrate likelihood and all scores together; refine using componentwise sums of absolute Simpson error estimates normalized by mass plus absolute numerator (mass only for the probability component). Default/tight tolerances 1e-10/1e-12; evaluation cap200000, depth24 and outer refinement25. Nonfinite, nonpositive, invalid-domain, tail or budget failures are explicit errors, never a fixed-node fallback.

For endpoint e=l/u let r_l=h'(l)>0, r_u=-h'(u)>0. Concavity gives scaled omitted mass M0 <= sum_e exp(h(e)-h_mode)/r_e, and omitted absolute first moment M1 <= sum_e exp(h(e)-h_mode)(|e|/r_e+1/r_e^2). Divide by computed central mass to get T0,T1. Location score tails are bounded by T0/s; tau score by n_i*T1/s. For log(s), use B0*T0+B1*T1 with B0=sum_t[2(|mu_t|+1.8)/s+1] and B1=2*n_i*|tau|/s. A ratio perturbation bound also includes |estimated gradient|*T0. Require T0<1e-12 and maximum scaled gradient-tail assessment<1e-10. This extends PR49's probability-tail assessment to derivative numerators. These inequalities are exact-arithmetic mathematical bounds; evaluated derivatives, denominator and Simpson errors are floating estimates, not certified interval arithmetic.

Input allows a slightly extended scale/tau range and signed tau for boundary finite-difference verification only. Physical fit bounds remain unchanged: tau [0,2], s [.02,4], beta intercept [-5,5], ordinary coefficients [-4,4], A[0,6], r[.001,10]. The standalone candidate is not wired into the old empirical runner. No silent replacement of fixed64/128, no protocol activation.

## 2. Bounded design and reference
[Protocol](../MFT-020/protocol-iv-b-production-synthetic-r1.md) was committed at e3aa986d881727a883a1425438b89fabc1a16582. Existing PR49 findings were known; this is not blinded external preregistration. The 336 PR49 configurations are retained and compared directly with its archived independent-rule values. An additional48 cover n=1/7, endpoint/mixed patterns, means -13/19, s=.02/4, tau=1e-8,1e-4,.01,2. Thus length1–7, endpoints/interiors, small/large scales, near-zero/strong heterogeneity and extreme binary-control mean combinations are represented, but not every admissible design.

Reference: separately searched mode, algebraically different probability formula and composite eight-point Gauss–Legendre quadrature; panel widths .03125/.015625 must agree. This is a different numerical algorithm, not another tolerance of the candidate. It shares the observation assumptions, floating-point libraries and finite mode-centered range; it is not external scientific review.

Full-objective tests: H/L x3 parameter settings x3 weighting schemes=18 objectives, 126 five-point finite-difference components; compare independently accumulated reference objectives and gradients. Includes zero-amplitude/radius boundaries, scale/tau boundaries, unequal task counts, permutation, duplicated participants, singleton groups, score aggregation and exact zero-tau nesting. Production/reference log tolerance1e-7 nats, scaled gradient tolerance2e-6; fitted objective and held-out refinement tolerance1e-4; projected-gradient qualification<1e-4. Thresholds not relaxed after failures.

Synthetic fixture: PCG64 seed20270101, ten artificial participants, lengths cycling1–7 (34tasks), two binary participant controls and fixed seven ranks. Normal random-intercept SD.4, logistic residual scale.25 and declared H mean generate observations; these are not human data or AI-generated survey opinions. Five folds use the inherited participant_folds seed2020. Identical H/L rows/controls/train-test hashes; exact fold implementation equality checked in CI. Outcome-mutation test verifies held-out labels do not change the training arrays. The API excludes test outcomes; these are concrete firewall checks, not a proof against every future caller error.

Optimizer: L-BFGS-B, inherited bounds/ridge/ftol1e-12/gtol1e-7/maxls40; synthetic-only maxiter300/maxfun1000 versus the unchanged empirical protocol's larger caps. Thirty preplanned starts: H/L x5folds x radii .05,.2,.8 paired with tau .1,.4,.8. Select minimum qualifying TRAINING objective only. One preplanned deterministic repeat (Hfold0/start1), one maxiter0 exhaustion injection. No replacement starts. Maximum recorded calls73/start, 1261 across the primary30starts. No bootstrap, conventional comparator fitting or empirical data.

## 3. Completed results
[Primary exact JSON](../MFT-020/results/iv-b-production-ci/production.json), [post-fit exact JSON](../MFT-020/results/iv-b-production-ci/postfit.json), [logs/manifest](../MFT-020/results/iv-b-production-ci/), [complete exact ZIP](../MFT-020/results/iv-b-production-ci.zip).

| Check | Count | Maximum discrepancy | Threshold |
|---|---:|---:|---:|
| Joint likelihood vs independent quadrature |384|4.547473508864641e-13 nats|1e-7|
| Reference mesh refinement |384|1.6370904631912708e-10 nats|1e-7|
| Candidate refinement |384|4.334310688136611e-13 nats|1e-7|
| Posterior score components vs reference |2304|5.922282611096421e-12 scaled|2e-6|
| PR49 archived reference |336|4.547473508864641e-13 nats|1e-7|
| Full-objective FD components |126|1.2926911280429178e-9 scaled|2e-6|
| Full-objective independent reference |18|1.1368683772161603e-13 nats|1e-7|
| Full-gradient independent reference |18|1.2820326942241466e-12 scaled|2e-6|
| Selected fitted-objective reference |10|1.509903313490213e-14 nats|1e-7|
| Selected fitted-gradient reference |10|1.1253609170710712e-13 scaled|2e-6|
| Selected held-out four-score reference |40|4.263256414560601e-14 nats|1e-7|

4766 primary check evaluations and121 post-fit check evaluations passed. Check totals count vector components and repeated configurations, not independent evidence. Probability-tail maximum3.57730622610598e-33; scaled gradient-tail maximum5.631335839363568e-29. Zero-tau objective nesting, input/budget rejection, score normalization, fold disjointness and inherited fold equality passed. No failure arrays in either final validation stage. Synthetic optimization is reported separately below, including its rejected starts.

### Adverse optimization findings preserved
All10model-fold fits had a qualifying start, but **2/30 starts failed qualification**. Both were Hfold2 and reported SciPy success based on relative objective reduction. Their projected gradients were .0005977481423256256 and .0005234460237973962, both exceeding1e-4. They were rejected without rescue; the third preplanned start qualified. Success flags alone are insufficient. The selected fits' maximum projected gradient was9.71014691347749e-7. The deliberate exhaustion injection was rejected as intended and is not one of the two unexpected rejected starts.

Seven selected fits reached tau=0 and four reached amplitude6. Multiple starts produced distinct objectives, sometimes appreciably different; no global-optimum or stable-identification claim. A zero-tau boundary has zero first derivative by symmetry and can be numerically stationary; this small smoke test cannot adjudicate variance-component inference. No held-out H/L direction is interpreted as behavioral evidence. All30start records, selected vectors, boundaries and four-score outputs are archived, rather than only the winning fits.

## 4. Execution, provenance and reproducibility
Primary [Actions run53146776328](https://github.com/Vadiml1024/MFT/actions/runs/53146776328), job164576685590, completed/success, exact source bafb19f545717139ffed9fc816e30e5fb238950b. Python3.12.3, NumPy2.1.3, SciPy1.15.3, one BLAS/OpenMP thread. Primary script50.095350613s; post-fit reference1.245116423s (not complete job wall time and not empirical budget). Source hashes, exact commands, parameters, logs and frozen protocol are in the ZIP and manifest. Input SHA2569dfc0cba5d2b89ad684c142723cb4efe6dbcd44213001fad5c112d1bd154a26a; fold hash82c681da1724c4905a76da1805571d5da8d5b15c4b4c2ed07ff0b12600f9ee8b.

Exact primary JSON SHA256 fa00eff8a18e06fa93e9ad0da403481b2edadf2412f9cc10ea1f3d10f504f54a (275145bytes); post-fit6fadf6718fd6c7fdf876d3e0f51d1c967de5feebfbd9efba8788b3af48688072. Artifact ZIP SHA2569f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32. All manifest entries and ZIP digest independently recomputed after download. Artifact18404478300 has temporary Actions retention; the identical ZIP and expanded results/logs have therefore also been committed to the research branch by bounded archive-only run53147205450/job164578044019. That second job ran no model or numerical experiment; only download, checksum verification and archival. Its temporary branch-write permission and trigger were removed after success. Both new workflows are now inert manual archive messages.

Local preflight initially hit a45-second tool timeout before an aggregate result; it is not a successful experiment. Checkpointing every24cases enabled a bounded continuation without changing candidate numerics, grid or thresholds. Completed local stages used Python3.13.5/NumPy2.3.5/SciPy1.17.0; checks49.400s, fitting13.648s, post-fit1.650s. Canonical CI also completed the two locally unavailable checks (PR49 archive and inherited fold import). All30start parameter vectors/objectives and qualifications matched local results exactly; differences in other low-order reference quantities are below tolerances. Local harness differs from committed harness by inlining the singleton-score expression only; hashes must not be conflated. Local timeout record and cross-environment summary are [archived separately](../MFT-020/results/iv-b-production-local-record.json); initial local stdout was empty. Local code/output ZIP is supplied with the conversation, distinct from canonical CI archive. No claim that local runtime itself was pinned or externally independent.

Reproduce in a clean Python3.12 environment with numpy2.1.3/scipy1.15.3, thread variables set to1, from repository root:

```sh
python research/MFT-020/validate_iv_b_production.py --stage all --output production.json
python research/MFT-020/verify_iv_b_fit_reference.py production.json postfit.json
```

These scripts execute synthetic tests only, not the empirical runner. Verify archived files against manifest; extract exact source/protocol snapshots from the ZIP for long-term reproduction. Floating platform/software changes can perturb stopping paths and must be recorded.

## 5. Critical review, documentary gates and decision
Same-assistant mathematical, critical and verification passes, not separately staffed independent agents. [Review/objections](../MFT-020/iv-b-production-review.md), [documentary update](../MFT-020/iv-b-production-measurement.md). Tests support analytical gradients, objective assembly, basic folds and bounded optimization within this fixture; they do not prove global numerical error control, optimizer globality, statistical recovery, selection ignorability, full-size bootstrap cost or model adequacy. No empirical participant record was read for this tranche. Prior PR49's90failures and PR48'sfixed-node failures remain unchanged; no retroactive re-fit of III-C3.

All A/B/C observation gates remain blocked. Documentary cohort disjointness, source-linked monetary semantics and extra inconsistency definitions remain unresolved. Whole-person exclusion in a thesis sensitivity differs from IV-B consistent-task selection and needs explicit lineage, not inference. Conventional model coverage, calibrated heterogeneity inference and large synthetic/bootstrapped execution are not claimed completed. Existing original coefficient discrepancy, native Stata/MCA/scoring issues, distant-recipient harm, correlated evidence, safe fallback and normative bridges remain open.

Recommendation: integrate this bounded numerical contribution only after PI review. Keep proposed amendment r2 inactive and empirical execution prohibited. Merging this report is not permission to change foundational theory, deploy MFT, infer duties from generosity, or represent related datasets as independent replication.
