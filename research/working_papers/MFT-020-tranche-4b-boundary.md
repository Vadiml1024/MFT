# MFT-020 IV-B supplement — accurate likelihoods can stop at non-minima
1 January2027. Descriptive mathematical and synthetic research. Source main c88e1f514c78c2b01eb437ed920a7d6c497a6e8b. New contribution submitted for PI review; not automatically merged. No empirical fitting, new participant acquisition or foundational amendment.

## Abstract
Following merged PR50, a precommitted fixed-nuisance diagnostic was applied to its seven selected synthetic fits at zero random-intercept standard deviation. Two H fits have negative curvature in the heterogeneity direction and demonstrably lower loss at positive heterogeneity, despite small projected gradients. Their likelihood and gradient calculations remain accurate within the checked design; their first-order stopping qualification is insufficient for a local minimum. Eleven fixed-parameter cases, including four controls, passed92 finite numerical checks in one completed local execution with no optimizer starts or retries. Amplitude/radius geometry and distinct scoring targets were examined without claiming parameter recovery. Documentary review strengthens C's publication-to-deposit link but leaves A/B/C observation gates blocked. A separately versioned boundary-method proposal and a capped larger artificial-data protocol remain inactive and unexecuted.

## 1. Authority, checkpoint and evidence separation
Live main matched PR50's approved merge, c88e1f514c78c2b01eb437ed920a7d6c497a6e8b. PR49 and PR45–48 were already merged. The stale current STATUS/BACKLOG descriptions were superseded on a new branch, with prior registers preserved byte-for-byte. Older working-paper, review and execution-record headers saying PR50 pending retain their historical pre-merge meaning; they do not reverse the actual merge or grant empirical-method approval.

Authoritative V0.8 is `theory/BASELINE.md`, blob dccc756af2f0b805f7e1f604e325034329dae04e. Frozen IV-B revision1 remains7bd91d7f59c067d4fb3b20b98113500b9d76aaa2. Proposed revision2 remainsf774ba98b08253d9e0ee73fdbfc287d8f914bc86 and NOT EFFECTIVE. No core specification, empirical runner or existing integrator was altered.

Four evidence levels are distinct: numerical evaluation, optimization/statistical identification, human behavior and normative duties. This contribution changes an optimization-readiness assessment. It supplies no new human observations and no inference about moral dignity or obligations.

## 2. Why zero first derivative is not enough
Use the conditional observation probabilities and H/L means defined in the [joint paper](MFT-020-tranche-4b-joint.md) and [production paper](MFT-020-tranche-4b-production.md). For participant i, define

    g_i(b) = product_j q_ij(mu_ij + b),
    J_i(tau) = E[g_i(tau Z)],  Z ~ N(0,1).

The shared intercept is integrated once for the entire participant. The ordinary task marginal integrates one probability and is not interchangeable with J_i. For positive logistic scale and finite parameters, the needed derivatives are locally dominated by integrable Gaussian moments. Symmetry gives J_i(tau)=J_i(-tau), hence its first tau derivative is zero at0 regardless of whether zero heterogeneity is a minimum, maximum or saddle of the loss.

Let D_i=sum_j partial_mu log q_ij and H_i=sum_j partial_mu^2 log q_ij, evaluated at b=0. Differentiating a product yields g_i''/g_i=D_i^2+H_i. A Taylor expansion gives

    J_i(tau) = g_i(0) + (tau^2/2) g_i''(0) + O(tau^4).

For participant-balanced training loss L=-sum_i w_i log J_i + ridge, with w_i=1/(N*n_i),

    L_tau(0) = 0,
    L_tautau(0) = -sum_i w_i (D_i^2 + H_i),
    partial_v L(0+) = L_tautau(0)/2,  v=tau^2.

The fixed ridge is independent of tau. Conditional logistic log probabilities are concave in location, so H_i is nonpositive, but the squared aggregate score D_i^2 can dominate. A negative curvature therefore gives a feasible decreasing direction for sufficiently small positive tau. A correct tau gradient can be zero at a point that is not a local minimum. Moving to a variance coordinate exposes the right derivative but does not itself solve global optimization, weak identification or inference.

This explains a mechanism, not merely a tolerance failure. Tightening quadrature or asking for an even smaller first tau derivative cannot remove the symmetry. [SciPy1.15.3's L-BFGS-B documentation](https://docs.scipy.org/doc/scipy-1.15.3/reference/optimize.minimize-lbfgsb.html), options ftol and gtol, describes relative-objective and projected-gradient stopping tests; neither is a second-order certificate. The prior requirement for finite success plus projected gradient<1e-4 remains necessary and is not weakened.

## 3. Precommitted diagnostic and complete results
The [brief](../MFT-020/iv-b-boundary-brief.md) and [protocol r1](../MFT-020/protocol-iv-b-boundary-synthetic-r1.md) were committed at1a1418ce30fd5494fa7bcc494a75e2dc2fa8975a. The [implementation](../MFT-020/iv_b_boundary_diagnostics.py) was committed at8cf86cea7ea46e75e64c0354be188273eaa9d7ce before execution. The known PR50 findings motivated the design; this is not blinded external preregistration.

Regenerate only PR50's ten artificial participants and34 tasks, with seeds20270101 and2020. Verify the exact archived generator, inputs and folds. For each of the seven selected fits with exact tau0, hold all other parameters fixed and evaluate tau=[0,.001,.01,.05,.1,.25,.5,1,2]. This is a **fixed-nuisance slice, not a nuisance-reoptimized profile likelihood**. Compute analytic curvature, small-step finite differences and gradient ratios. At tau0,.1,2 compare complete objectives against the separate composite Gauss–Legendre calculation at two resolutions. No optimization or replacement starts occur.

### Archived zero-heterogeneity fits
Fold labels are zero-based. Lower loss is better. The table retains all seven selected boundaries, not only the adverse pair.

| Model/fold | Zero-tau curvature | Best tested tau | Best tested loss change |
|---|---:|---:|---:|
|H/1|-.4073750581|.1|-.0012342984754|
|H/2|-.4498402036|.05|-.0004104167661|
|H/3|+.5508754559|0|0|
|H/4|+.5683171326|0|0|
|L/1|+.0054219464|0|0|
|L/3|+.5570499088|0|0|
|L/4|+.0796510957|0|0|

H/1's archived projected gradient is6.291797064773841e-8; H/2's is3.582959078865175e-7. Their one-sided variance derivatives are-.2036875290612457 and-.22492010179521743. H/1 improves at the independently referenced tau.1 checkpoint. H/2's largest tested improvement at.05 is candidate-evaluated, not itself independently referenced; its tau.1 improvement of-.000169472188142894 is also confirmed at the independent-rule checkpoint. Thus the adverse conclusion does not depend exclusively on the unreferenced.05 value.

Negative analytic curvature and the small positive-tau decreases establish the local-minimum failure within the stated model and numerical evidence. For the other five, positive curvature and no decrease on this finite one-dimensional slice do NOT prove a joint local or global optimum. Nuisance reoptimization, coupled directions and untested parameter regions remain unexamined.

### Constructed controls
For both H and L, two artificial participants with seven ranks each and all lower versus all upper categories, intercept.9, scale4, amplitude0, radius.2, tau0 produce projected gradient0 but curvature-.11982485508024354. Loss falls by.16411570623890281 at tau2. All-central-category controls with scale.02 give projected gradient0, positive curvature33.24028335395081 and no tested improvement. These are constructed parameter points, not fitted starts and not examples of an optimizer reporting success. Their purpose is to distinguish boundary stationarity from curvature with known opposite signs.

### Numerical checks and execution
Seven archived fits plus four controls give99 slice evaluations,33 two-resolution reference checkpoints and18 Jacobian geometries. There were92 numerical check evaluations and zero failures. Maximum candidate/reference error was1.0658141036401503e-14 nats; reference-refinement difference1.3310258450971446e-9, both below1e-7. Maximum scaled curvature FD discrepancy was.00046955121975361783 and gradient-ratio discrepancy.0009390521087672685, below the predeclared.001 threshold at h=.001. The latter is close enough to the threshold that tighter near-boundary derivative work remains useful; no threshold was relaxed.

One local attempt completed, exit0, no retry. Start2027-01-01T15:50:26.451213Z; end15:50:33.996835Z. Script7.545678923999958 seconds; outer process9.28 seconds; peak RSS131808KiB. Python3.13.5, NumPy2.3.5, SciPy1.17.0, single numerical thread. These are not the pinned PR50 CI versions or empirical-size runtime measurements. Hard40-second script alarm and external43-second guard were used. RSS stayed below512MiB; the code polls this ceiling between cases rather than imposing an operating-system address-space cap. Local run/job IDs are null; no GitHub computation job was submitted.

The exact [archive](../MFT-020/results/iv-b-boundary-r1.tar.xz), [manifest](../MFT-020/results/iv-b-boundary-manifest.json) and [readable result summary](../MFT-020/results/iv-b-boundary-summary.md) preserve full payload, logs, resource/exit records and source. ZIP input SHA2569f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32 and all its manifest entries were verified. New tar.xz SHA256ed87528c155b85b7b31854d1ea0c03d5239989abf794bec7df4a28988fb65a3f; result JSON SHA256c90baade440d49b0aee132698d317d14fa8a748de97809c57f4a5ce77ba27283. Exact command and source/input hashes are retained. The archive was transferred as a Git blob with matching content hash, without a temporary workflow or permission change.

## 4. Amplitude/radius geometry and identification
For K=1/(1+(d/r)^n), n=1 for H and2 for L,

    partial_A mu = K,
    partial_log(r) mu = A*n*K*(1-K).

At A0, radius is exactly unidentifiable through the mean: its Jacobian column is zero. When r is small relative to all observed d, the curved component is approximately A*r^n*d^(-n), so changes in A and r can compensate. For large r, mu is approximately beta0+A-A*d^n/r^n, entangling the intercept, amplitude and radius. These are limiting algebraic observations, not proof that all tested intermediate cases are nonidentified.

The18 mean-Jacobian matrices cover H/L, A=[0,1,6], r=[.001,.2,10] on seven ranks. All A0 examples have an exactly zero radius column; the remaining matrices have full numerical column rank but some very small singular values. Singular values and normalized-column angles depend on parameter units and design. A mean-Jacobian diagnostic is not a Fisher-information matrix, a full likelihood Hessian, a parameter-recovery experiment or a validated uncertainty interval. PR50's four selected amplitude-upper-bound fits are retained as a warning, not interpreted as recovered population amplitudes.

## 5. Joint versus marginal scores and participant weighting
The archived fits were trained on participant-balanced joint loss. Reaggregating their stored held-out scores yields the following L-minus-H contrasts; negative favors L in that artificial point comparison:

| Score | L-minus-H |
|---|---:|
|Participant-balanced marginal|-.0319433975256|
|Participant-balanced joint per task|-.0197394198159|
|Task-weighted marginal|+.0022703515034|
|Task-weighted joint per task|+.0101274880651|

Weighting changes the sign in this small unequal-task fixture. Switching marginal to joint score does not reverse these aggregate signs within a weighting here. These are not new fitted results, and two selected fits now have a demonstrated optimization limitation. They must not be used as evidence that L or H better describes people, or that a model generated under H must be selected by every finite realized score.

A separate exact binary counterexample shows why the scoring target matters in principle. For outcomes(00,01,10,11), let A assign(.09,.21,.21,.49), B assign(.44,.01,.01,.54), and observe11. A has marginal loss.3566749439 versus B.5978370008, but joint-per-task losses are.3566749439 and.3080930697, favoring B. Both are valid probability distributions. This is one illustrative outcome, not the monetary model or an expected-risk claim. Joint training and marginal evaluation can be a deliberate design, but their different targets must be explicit; better joint fit need not imply better marginal prediction.

## 6. Documentary gates and inherited evidence
The [source-specific matrix](../MFT-020/iv-b-boundary-measurement.md) distinguishes direct deposit evidence, prior hash-recorded structural audits, contextual thesis evidence and access failures. C's publication explicitly names its deposit. That supported subclaim does not establish exact monetary coding, selection rules or cohort disjointness. A/B/C remain BLOCKED_OBSERVATION. B43 and C36 switching/inconsistency disagreements are not silently filtered. The thesis whole-person sensitivity and the proposed consistent-task target remain distinct. PDF screenshots failed; extracted text was not presented as visual verification. No identity matching occurred.

Earlier empirical evidence remains unchanged:13 dependent configurations favored H in point score,12 above the provisional.01 nats/task margin. The hierarchical marginal difference was.0085115745 (H2.2527648702, L2.2612764447), below that margin; different training objectives complicate comparison with nonhierarchical references. These are not13 independent replications or normative validation.

PR48's fixed-node discrepancies, PR49's initial90 failed checks before one bounded reference refinement, PR50's two rejected starts and boundary fits, and its unsuccessful initial45-second local timeout remain archived. The new finding does not invalidate the successful finite numerical comparisons. It invalidates treating first-order qualification alone as evidence of a minimum. No previous result payload was overwritten.

## 7. Review and decision
All mathematical, critical and verification roles in this contribution were performed by the same assistant. The [review packet](../MFT-020/iv-b-boundary-review.md) is prepared for an independent statistician/numerical analyst, but no external review or contact has occurred. The review retains limitations of shared libraries/observation assumptions, non-certified floating bounds, finite designs, source selection, variance-boundary inference and absent recovery/coverage studies.

The [r3 boundary-method proposal](../MFT-020/protocol-iv-b-boundary-method-r3-proposed.md) is inactive. The [scale-up proposal](../MFT-020/protocol-iv-b-scaleup-recovery-r1-proposed.md) caps an artificial-data campaign at20 datasets,940 fits,2820 starts, with only three bootstrap resamples on each of two cases and explicit global resource stops. None was executed or authorized by this tranche. The known boundary problem should be resolved in a separately approved bounded method study before substantive scale-up, not buried under more assertion counts.

Recommendation: review this bounded contribution for integration while keeping all empirical and amendment gates closed. Separate PI decisions are required for its merge, a boundary-aware synthetic fitting strategy, substantial scale-up and any later empirical method/execution. No conclusion about what people ought to do follows from these calculations.
