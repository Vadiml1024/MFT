# MFT-020 IV-B Q1 — full likelihood-grid agreement and an incomplete qualification pipeline
2 January 2027. Descriptive synthetic numerical research. Under PI review; not a released method. Main snapshot9af20f097206e4157a6bae77fdbc6e3d9129b013; executed sourcef16ecf02c6a8f41d9409aee6deeb993eca1e2d9d. Author/reviewer roles performed by the same assistant; no independent external review.

## Abstract and authority
The PI explicitly authorized Q1, a three-stage numerical-only qualification, after merging PR52. A separately committed execution contract and pinned implementation preceded all model evaluations. The unchanged variance-coordinate candidate passed the complete48-case likelihood design against finer fixed-reference meshes. Stage B completed17of18weighted H/L objective configurations before its40s internal wall timer expired; Stage C did not run. B's reported CPU consumption exceeded the configured40s ceiling, and a surrounding tool timeout interrupted launcher bookkeeping. Exact partial results and adverse control evidence are preserved. Q1 is INCOMPLETE; the candidate is not qualified for fitting. No optimizer start, empirical fit, bootstrap, new dataset or foundational change occurred.

## 1. Scientific question and mathematical scope
PR51 showed that two first-order-qualified artificial H fits at tau0 are not local minima. PR52 developed a variance coordinate v=tau^2, but its original validation failed a coarse-reference score refinement gate. A six-case follow-up supported coarse heat-integrand under-resolution without retroactively passing the failed study. Q1 asks whether the broader finite likelihood and objective design can be verified and whether stage controls behave as specified. It does not test optimizer repair, statistical recovery or human behavior.

For participant i with conditional task probabilities p_it(b), set g_i(b)=product_t p_it(b), J_i(v)=E[g_i(sqrt(v)Z)] with Z standard normal. Write D_i=sum_t partial_b log p_it and H_i=sum_t partial_b^2 log p_it. For v>0, differentiating the Gaussian density and integrating by parts gives

    partial_v log J_i = E_posterior[(D_i^2 + H_i)/2].

At zero the same right limit follows from J_i(v)=g_i(0)+v*g_i''(0)/2+O(v^2), under the declared smooth logistic observation model and locally dominated differentiation. The variance derivative is not forced to zero by the tau-coordinate symmetry. This is a model identity, not proof of correct software or an optimum.

For v>=.01, the reference additionally computes (E_posterior[Z^2]-1)/(2v). This is an algebraically different variance identity, not an independent generative assumption. It subtracts1and divides byv, so it is deliberately not used to confirm near-zero cases. Atv0 the reference still integrates the normal-weighted heat score rather than calling the candidate's exact branch.

The general reference retains separate bounded scalar peak search, alternative probability algebra and composite GL8 integration on mode+/-12. Shared libraries and finite windows remain. Concavity tangent bounds assess omitted mass, absolute first and second normal-coordinate moments, location/log-scale numerators and the heat numerator envelope (n^2+n/2)/(2s^2). Ratio-denominator perturbations are included. These are floating assessments of exact-arithmetic inequalities, not certified interval bounds; small reported tails do not certify every quadrature error.

Complete objective is -sum_i w_i log J_i plus .005*sum of squared nonintercept ordinary coefficients. Weights are1/(N*n_i),1/T or1for participant-balanced, task-weighted or unweighted criteria. The fixed ridge is retained for each. Reference mean/Jacobian assembly uses explicit H/L formulas independently of the candidate routine; dmu/dlog(r)=A*n*K*(1-K). Cached per-participant reference integrals at identical physical parameters are reused across weights as declared before execution. That reuse changes computational cost, not the objective or independent evidence count.

## 2. Precommitted design
[Authorized contract](../MFT-020/protocol-iv-b-variance-qualification-q1.md), commit3d5109c95814ed05beeddb3703d49b7bfc4beb37. The historical [Q1 proposal](../MFT-020/protocol-iv-b-variance-qualification-q1-proposed.md) remains unchanged. New reference, driver, launcher and source manifest were all committed before execution atf16ecf02. Static syntax/hash checks were not numerical preflights. Original candidate SHA25683e275a2622befb5a2f20d64f8e2d87aebdd0b8681b9497679d8d344c54bfeba unchanged.

A: n1/7 x two inherited outcome/mean patterns x s.02/4 x v0/1e-16/1e-12/1e-8/.01/4 =48cases. Two candidate tolerances1e-10/1e-12. Four fixed GL8 widths .03125,.015625,.0078125,.00390625. Moment estimates only for16positive-variance cases atv>=.01. Every signed vector and adjacent discrepancy saved. Final acceptance uses the two predeclared finest meshes; coarse mismatches remain diagnostics.

B: H/L x v0/1e-14/.16 x three weights =18objectives on PR50's10artificial participants/34tasks; seed20270101/folds2020.126FDcomponents; ordinary-coordinate centered step1e-5, variance step1e-6 with the predeclared lower-boundary one-sided formula. At most120unique per-participant reference integrals across six physical configurations/two meshes. Additional strict-sign, band/projection and invalid-input/budget tests follow. C: eight stub-only prerequisite/error-control injections, no real fitting stage.

Numerical thresholds unchanged: log/objective1e-7; scaled component2e-6; mass-tail<1e-12 and scaled derivative-tail<1e-10; zero-nesting1e-12. Stages sequential with source/protocol/input-linked PASS prerequisites. Each one attempt,40internal-wall seconds/43external-wall seconds/40CPU seconds/1GiB address space, one thread; no retries. A genuine failure or timeout withholds successors. No post-result stencil, mesh, threshold or limit change occurred.

## 3. Completed and partial results
| Quantity | Actual evidence | Interpretation |
|---|---|---|
| A grid |48/48 complete;2424checks pass | Finite likelihood/score qualification only |
| A candidate/reference log | max4.547473508864641e-13nats | Below1e-7 |
| A candidate/reference gradient | max4.023427111339621e-12scaled | Below2e-6 |
| A two-finest heat gradient | max3.408053221985054e-13scaled | Below2e-6 |
| A heat/moment eligible cases | max7.24654407230403e-13scaled | Not a near-zero moment result |
| A zero nesting | max4.547473508864641e-13 | Below1e-12 |
| B objectives |17/18complete;120/126FDcomponents | Stage incomplete, not qualified |
| B FD, partial | max1.4625539534864072e-8scaled | No completed FD check failed |
| B objective/reference, partial | max1.4210854715202004e-14nats | Across17complete configurations |
| B gradient/reference, partial | max4.446815090597413e-14scaled | Not complete-stage evidence |
| B later controls / C injections | NOT RUN | No closure of PLAN01 or negative-path CTRL01/02 |

A case29reproduces the original adverse coarse heat difference: signed-2.0731449308364347e-5, scaled3.2196700330013263e-6>2e-6. One coarse-pair diagnostic remains above tolerance. It is not hidden in the2424passing final/tail checks. Original variance-r1 failure is unchanged. Check counts include repeated/component-dependent evaluations, not scientific replications.

B's final row is L,v.16,unweighted objective. Only its first FD component completed before timeout. The row-level RUNNING label remains in the raw payload; enclosing stage TIMED_OUT determines disposition. Its811recorded numerical checks passed, followed by one fatal timeout exception. The260candidate-objective counter includes the interrupted call. The two strict controls,24band/projection checks,three invalid inputs and forced-budget check were never reached. C has no process or result.

## 4. Resource outcome and orchestration failure
A ran12:39:02.775334–12:39:15.323615UTC on2January2027: script12.548321s, process15.21s, peak166160KiB, exit0. B ran12:39:18.820614–12:39:58.821560UTC: script40.001007s, process42.88s, peak163324KiB, resource logexit1. Python3.13.5/NumPy2.3.5/SciPy1.17.0; single-thread environment. A192and B120reference integrals each used4423680GLnodes because their mesh sets differ. These timings do not estimate empirical fitting or bootstrap cost.

The outer tool call requested allowance for all three individually guarded stages but itself timed out. The shell launcher was interrupted while the already-started B process remained under its original guards. B subsequently saved TIMED_OUT under its internal wall timer and exited. No later stage or repeat started, and process inspection found no remaining Q1 process. Raw launcher status consequently says B NOT_RUN; it is stale, not evidence that B was absent. execution.json adds a reconciliation without replacing the original file. B-exit.txt was not produced; exit1 is supported by resource stderr, not an invented shell receipt.

**CPU guard compliance cannot be claimed.** Code set RLIMIT_CPU=(40,40), yet the B final payload reports41.947584CPU seconds and resource stderr40.49user+2.23system=42.72seconds. This exceeds the40s stage ceiling. It is unresolved whether enforcement or runtime telemetry semantics explain the discrepancy. No extra resource test was launched. Observed wall stopping and memory below the ceiling do not establish that all resource limits were successfully enforced.

These are consequential execution-control failures, not new mathematical counterexamples. They still block the overall qualification contract. No allowance was increased to finish the last objective. A future study must resolve orchestration/resource accounting and predeclare any partitioning or implementation changes; it may not silently rerun B/C under this consumed authorization.

## 5. Reproducibility and review
Exact archive73548bytes, SHA25653b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7, stored losslessly as six consecutive Git blobs. [Reconstruction](../MFT-020/results/iv-b-q1-archive/README.md), [outer manifest](../MFT-020/results/iv-b-q1-manifest.json), [readable result](../MFT-020/results/iv-b-q1-summary.md). Internal manifest pins exact final/progress payloads, logs, receipts, static preflight, additive execution record and saved-output audit.136audit checks inspect existing numbers/bytes only; no candidate/reference re-execution. All six uploaded Git blob hashes match the locally calculated pieces, and concatenation matches the original archive. Source snapshots and exact commands are pinned; local paths and timing fields are evidence, not portable constants.

No GitHub computation run/job was submitted, so IDs are null. No workflow activation or elevated permission. No original source, result archive, baseline or inactive empirical-method proposal was modified. Current registers reconcile merged PR52; preceding register blobs are preserved byte-for-byte. [Same-assistant review and objections](../MFT-020/iv-b-q1-review.md) distinguish source inspection, actually completed checks and withheld tests.

## 6. Scientific conclusion and PI decision
The broader finite likelihood design now supplies stronger numerical evidence than the six-case reference diagnostic alone, including exact-zero and very small variance cases. It does not complete whole-objective/boundary/control qualification. Neither the old nor new coordinates have been demonstrated here to repair PR51's selected non-minima. Radius nonidentification at amplitude0, shared numerical mechanisms, distinct weighting/prediction targets and unvalidated boundary inference remain.

No new source-document inspection or human observations occurred. A/B/C remain BLOCKED_OBSERVATION and independence UNKNOWN. Preserve B43/C36 flag disagreements, selection distinctions, earlier107-person/642-task dependent empirical findings, PR48/49 failures, PR50 adverse starts/boundaries/timeout, failed variance r1 and all normative objections. Nothing here determines dignity, duties or legitimate coercion. MFT V0.8 remains unchanged.

Submit this incomplete qualification and execution-control evidence for PI review, not method release. Recommend a separately versioned resource/orchestration and B/C-completion plan before considering fitting. No repeat,18withheld optimizer starts, scale-up, bootstrap or empirical execution is authorized by this paper or its merge. Separate explicit PI approval is required to merge the next PR.
