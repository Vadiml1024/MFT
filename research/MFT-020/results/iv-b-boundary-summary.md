# IV-B boundary r1 — completed synthetic diagnostic

Source commit **8cf86cea7ea46e75e64c0354be188273eaa9d7ce**; protocol/brief commit **1a1418ce30fd5494fa7bcc494a75e2dc2fa8975a**, both before execution. Base c88e1f514c78c2b01eb437ed920a7d6c497a6e8b. One local attempt, no retries, exit0, COMPLETED. No GitHub Actions run/job: both null. No new optimizer starts, model refits or empirical fitting.

## Consequential adverse result
Two selected PR50 synthetic H fits have negative one-sided variance derivatives at tau=0. Holding every other parameter fixed gives lower loss at positive tau. These selected points are not local minima, notwithstanding numerical accuracy and first-order qualification. Fold numbers are zero-based.

| Selected archived fit | Projected gradient | Tau curvature at zero | Variance derivative at zero | Best tested tau | Loss change |
|---|---:|---:|---:|---:|---:|
| H fold1 | 6.291797064773841e-8 | -.4073750581224914 | -.2036875290612457 | .1 | -.0012342984754145636 |
| H fold2 | 3.582959078865175e-7 | -.44984020359043486 | -.22492010179521743 | .05 | -.0004104167661194147 |

Hfold2 also improves at tau=.1 by -.000169472188142894; that point, unlike .05, is among the independent-rule reference checkpoints. No rescue/refit was attempted. This is a fixed-nuisance slice, not a nuisance-reoptimized profile likelihood.

The other five selected zero-tau fits had positive curvature and no improvement on the finite slice. This does not establish joint local/global optimality. Constructed all-endpoint controls have projected gradient0 and curvature -.11982485508024354, with loss decrease -.16411570623890281 at tau2. All-central controls have projected gradient0 and curvature33.24028335395081, with no slice improvement. Controls are constructed parameter points, not fitted starts.

## Completed scope and numerical checks
Seven archived boundary fits plus four controls; nine tau values per case =99 slice evaluations,33 two-resolution reference checkpoints,18 Jacobian geometries, archived30-start/score summaries and a binary scoring-target counterexample. There were92 numerical check evaluations and zero failures; these are finite algorithmic checks, not independent scientific observations.

Maximum candidate/reference discrepancy1.0658141036401503e-14 nats; reference-refinement discrepancy1.3310258450971446e-9 (both thresholds1e-7). Scaled curvature finite-difference discrepancy .00046955121975361783 and gradient-ratio discrepancy .0009390521087672685 (threshold .001 at h=.001). No tolerance relaxation.

A=0 makes the radius Jacobian column exactly zero. Eighteen matrices illustrate weak amplitude/radius/intercept separation at extreme radii; singular values are coordinate-dependent diagnostics, not parameter recovery or Fisher-information inference.

Aggregated archived L-minus-H losses: participant-balanced marginal -.03194339752557358; participant-balanced joint -.01973941981586034; task-weighted marginal +.0022703515034280123; task-weighted joint +.010127488065132188. Weighting changes point rankings in this tiny artificial fixture; marginal versus joint does not reverse aggregate signs within a weighting here. The separate binary example does exhibit a marginal/joint reversal. No human-behavior or normative claim follows; selected-fit optimization limitations remain.

## Provenance
Start2027-01-01T15:50:26.451213Z; end15:50:33.996835Z. Script7.545678923999958s; outer wall9.28s. Peak RSS131808KiB. Python3.13.5, NumPy2.3.5, SciPy1.17.0; single BLAS/OpenMP thread. Not the pinned PR50 CI environment and not an empirical-size runtime estimate. Hard40s script budget, external43s process guard;512MiB RSS ceiling not exceeded.

Seed20270101, fold seed2020. Regenerated input/fold hashes matched PR50 exactly. PR50 archive SHA2569f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32 and all its manifest entries verified before evaluation. All30 archived starts, including the two previously rejected starts, are retained in the new exact payload. Previous45s timeout, PR49 initial90 failed checks and PR48 fixed-node discrepancies remain untouched.

Exact [archive](iv-b-boundary-r1.tar.xz), [checksum manifest](iv-b-boundary-manifest.json), [protocol](../protocol-iv-b-boundary-synthetic-r1.md), [implementation](../iv_b_boundary_diagnostics.py). Archive contains full JSON, stdout, resource stderr, exit record, exact source, summary JSON and internal manifest. Archive transfer via Git blob was hash-verified; no workflow, extra repository-write permission or automatic computation was created.
