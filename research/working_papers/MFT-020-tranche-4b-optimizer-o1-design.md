# MFT-020 IV-B O1 design — qualification is not an optimum
2 January 2027. Source snapshot: `1662564342c06c2e78d3b0afa1a3b19e908e9ab9` (actual PR #54 merge). **Design contribution; no new model evaluations or optimizer starts.** Same-assistant mathematical, critical and verification passes, not independent review.

## DIRECTOR brief and authority
Continue from the completed finite RC1/Q2 research, not from stale pre-execution labels. The present task is to design a small boundary-aware optimizer study, derive its rejection rules, inspect the existing implementations and prepare reusable policy helpers. Integration, execution and empirical-method activation are distinct. O1 is proposed, not executed or authorized by a numerical PASS. The prior broad delegation was applied to RC1/Q2; this contribution does not infer a new fitting mandate from it.

Deliverables: this derivation/source assessment, the [proposed O1 protocol](../MFT-020/protocol-iv-b-optimizer-o1-proposed.md), a no-model policy module and 14 authored software tests, a reproducible static/exact-arithmetic audit, review/objection register and reconciled STATUS/BACKLOG with byte-identical historical copies. A fitting runner and raw-evidence binder remain execution blockers; the policy module is not represented as a complete driver.

Four levels remain separate: arithmetic; optimization/identification/inference; observations about people; normative duties. Nothing here changes V0.8, the frozen empirical r1, inactive amendments r2/r3, observation gates or participant records.

## 1. Verified checkpoint and source basis
Live main and the Git commit object confirm PR #54 at the source snapshot, with parents PR #53 main `3d1b7a9f0ff4c2551926c71d9cfdbdbdf2c2c8a3` and research head `3f1e1ef14ac02eff5a214973be1f53b03ca524cc`. Current registers still describe their pre-merge starting checkpoint; new registers explicitly reconcile PR #54 without editing their historical copies.

Read at that snapshot: AGENTS/charter, DIRECTOR/AXIOM/SOCRATES/VERITAS instructions, V0.8, STATUS/BACKLOG, boundary paper/review/manifest, variance and production candidates, production and variance validators, and the Q1 reference's domain/mesh definitions. The RC1/Q2 review and summary previously fetched at this same immutable snapshot supply the completed-cycle dispositions. Historical numerical values below are quoted from the pinned boundary paper; this contribution does **not** claim a new raw-payload re-audit or re-execution. A binary archive fetch was truncated and a raw download was unavailable; neither is counted as a checksum verification.

Relevant source blobs:
- `iv_b_variance.py`: `a3570d3020e6d87cb22a1293332aafb8eff63f60`.
- `iv_b_production.py`: `639ac3b29d8a1eda6f12859065ebdd05f07c8ff6`.
- `validate_iv_b_production.py`: `ba4654265cf6d3fce08ec00ea3d4d9f4828f6aca`.
- `validate_iv_b_variance.py`: `018307859116d0d2b9ddd596a25d858653814357`.
- `iv_b_q1_reference.py`: `377f5687101f14757a6410b536bfafe9ba31c9e8`.
- Boundary working paper: `1ab5426158926753887c70134642246aceeeac6e`.

These are Git blob IDs, not SHA-256 values. The inherited variance candidate SHA-256 remains `83e275a2622befb5a2f20d64f8e2d87aebdd0b8681b9497679d8d344c54bfeba` as recorded by Q1/Q2; no candidate edit is proposed.

## 2. Coordinate singularity: a necessary distinction, not a new likelihood
Let F(eta,v) be the minimized loss, with v>=0, and L(eta,tau)=F(eta,tau^2). Assuming the indicated one-sided derivatives exist,

    L_tau = 2 tau F_v
    L_tautau = 2 F_v + 4 tau^2 F_vv
    L_tautau(eta,0) = 2 F_v(eta,0+).

Consequently every exact tau=0 point has zero tau gradient. A negative F_v at zero is nevertheless a feasible descent derivative. This is the mechanism already established by PR #51; O1 does not claim to discover it anew. Its role is to make the mechanism a mandatory rejection rule in a new driver.

The pinned boundary paper records H/fold1 and H/fold2 derivatives -0.2036875290612457 and -0.22492010179521743, while their old tau projected-gradient norms were about 6.29e-8 and 3.58e-7. The correct variance lower-bound sign for minimizing F is F_v>=0. These points cannot be rescued by making the old first-order tolerance smaller. At positive variance, the coordinate mapping is locally invertible; at zero it is not a differentiable inverse. No general improvement in conditioning or global optimization follows from changing coordinates.

## 3. A reporting band is not an exact active constraint
For a box l<=x<=u, componentwise first-order necessary conditions are:

    x_j=l_j: g_j>=0;   l_j<x_j<u_j: g_j=0;   x_j=u_j: g_j<=0.

The variance helper correctly implements its declared physical tau band, lower v<=1e-14 and upper v>=(2-1e-7)^2. Q2 tested that implementation. The helper also clips outward gradients inside the band. Such a number is a tolerance-aware diagnostic, not exact KKT stationarity at an interior point.

Exact counterexample: F(v)=v on [0,4], at v=10^-15. The lower reporting band applies and its outward-gradient clipping gives zero, yet decreasing v to v/2 is feasible and decreases F by 5*10^-16. The improvement is tiny; this does not demonstrate a materially bad fit or invalidate Q2. It demonstrates that an exact-minimum claim cannot follow from the reporting band. O1 will report the inherited band separately and use an exact-box residual. A future snapping operation would require a separately recorded point and objective check; no implicit snapping is permitted.

The new residual is not asserted identical to SciPy's internal projected-gradient definition, and no numerical equivalence test has been performed. It is intentionally conservative near bounds.

## 4. Why coordinate slices and even pairwise slices are insufficient
At an exact first-order stationary point, let T be the feasible tangent cone and C={d in T: g^T d=0} the critical cone. Under twice continuous differentiability, local minimality requires d^T H d>=0 for all d in C. Strict positivity on nonzero critical directions is a sufficient condition under the usual box-constrained smooth setting. Neither statement turns noisy finite Hessians into certified bounds.

For f(x,y)=x^2+y^2-4xy at (0,0), both coordinate second derivatives are +2, but the feasible direction (1,1) has quadratic form -4. Positive one-coordinate curvature can miss mixed descent.

There is a stronger warning against treating pair tests as a certificate. In three dimensions take H with diagonal 1 and every off-diagonal -3/5. Every 2x2 principal block is positive definite (determinant 16/25), yet for d=(1,1,1), d^T H d=-3/5. Thus every coordinate plane can look favorable while a three-way direction descends. These are exact mathematical counterexamples, not new MFT simulations. The accompanying rational-arithmetic audit verifies the displayed quantities.

O1 therefore proposes a full symmetric Hessian estimate on the non-strictly-active coordinate subspace, a mesh/refinement assessment and direct feasible-decrease confirmation. Full-space positivity on this subspace is a conservative screen stronger than positivity only on a one-sided critical cone; ambiguity leads to INCONCLUSIVE. A finite-screen pass is never named a local/global-minimum certificate. Semidefiniteness alone is not sufficient: -x^4 has zero gradient and Hessian at zero but decreases away from zero.

## 5. Static driver findings: do not run the withheld driver unchanged
**O1-IMP01:** `iv_b_production.fit_start` catches ArithmeticError/ValueError and returns an ordinary unqualified start. The withheld variance validator similarly catches these errors around `minimize`, records OPTIMIZER_ERROR and continues to another start. Quadrature-budget exhaustion also uses ArithmeticError. Consequently numerical failure and ordinary optimizer exhaustion are not safely separated in those paths.

**O1-IMP02:** the withheld variance validator builds coordinate selections with `default=None`, then marks the stage COMPLETED and returns exit zero when its numerical failure list is empty. Static control flow permits completion with no qualified selected point. This is an unexecuted path analysis, not a claim that the 18 withheld starts ran or that an actual archived stage produced it.

The new policy helper uses a distinct OptimizationBudgetExhausted exception, treats numerical errors as fatal, rejects empty/missing/reordered campaign coverage and allows no successor after a nonpassing start. The legacy files and historical results are left unchanged. The helper itself has only been parsed/compiled, not executed against test cases; its caller must bind and verify real evidence, not merely supply favorable booleans.

## 6. Primary documentation, accessed 2 January 2027
The exact-version SciPy 1.17.0 L-BFGS-B documentation defines ftol by relative loss reduction and gtol by projected gradient; iteration/function limits can terminate without success. OptimizeResult documents success as the optimizer's exit flag and hess/hess_inv as potentially approximate. These definitions support retaining raw termination reasons and not treating hess_inv as either a local-minimum or inferential covariance certificate. The mathematical critique is our derivation, not a claim that SciPy promises such certificates.

- https://docs.scipy.org/doc/scipy-1.17.0/reference/optimize.minimize-lbfgsb.html
- https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.optimize.OptimizeResult.html

HTML pages were directly inspected; no PDF or external empirical source inspection is claimed. No versions were installed or upgraded.

## 7. Decision and limitations
Prepare a separately frozen runner/evidence binder for the proposed three archived-start cases H1, H2 and L1. The proposal is deliberately smaller than the 18-start comparison, uses the same participant-balanced target and preserves every earlier failure. Its cases are selected because their behavior is already known; it is a debugging design, not an unbiased model-performance experiment.

Runtime tests, fitting runner, supervisor integration, raw-operand archiving and source/input/environment-bound coverage manifests remain prerequisites. No starts, fault injections, new quadrature or empirical work were executed here. The exact-arithmetic/static audit is not model qualification. The proposed O1 contribution is suitable for design review as a draft, not execution approval. Candidate NOT_RELEASED_FOR_FITTING; Q1 remains historically INCOMPLETE; RES01/RES03 and all inherited scientific/normative objections remain open as previously recorded.
