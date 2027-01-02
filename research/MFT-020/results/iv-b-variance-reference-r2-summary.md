# Variance reference r2 — completed within six-case scope
2 January 2027. One PI-authorized local attempt; source8cf628fae616a6a9d71022753e96c2d202ad9ce1, contract4101c92acbaa5935a3573b657c2c3a749b7809c6, both before execution. Draft PR52 remains unmerged; main9a9ff4be3ada3f66dee8fca41508738184969ffb.

## Decision-relevant result
The original coarse heat-score discrepancy was reproduced, with its sign now recorded in a NEW run. The two prespecified finest meshes, the alternative normal-moment identity and the unchanged candidate agree in all six configurations. This supports inadequate coarse heat-integrand resolution as the explanation in these cases. It does not certify universal accuracy, establish roundoff as the sole cause, or retrospectively turn variance r1 into a passing study.

Original failing configuration: seven lower-endpoint outcomes, means13, residual scale.02, variance4. All observations artificial. Scores are derivatives of log joint probability with respect to variance, not fitted effects.

| Panel width | Heat variance score | Normal-moment variance score |
|---|---:|---:|
|.03125|5.438977392757648|5.438998125898403|
|.015625|5.4389981242069565|5.438998125854188|
|.0078125|5.438998125854221|5.438998125854192|
|.00390625|5.4389981258541615|5.438998125854194|

Unchanged candidate:5.438998125854461. First heat-mesh-pair signed difference -2.0731449308364347e-5; scaled3.2196700330013263e-6, still ABOVE2e-6. Subsequent heat-pair scaled differences2.5582621935775433e-10 and9.241803298710293e-15. R1's slightly different normalized number used its fine rather than r2's finest denominator; the raw coarse/fine difference is identical.

## Scope and maxima
Six fixed n/v cases,24 GL8 reference integrals/48 variance-score estimates,6 unchanged-candidate calls.552960 GL nodes,138 scalar mode-search evaluations,6 peak and48 endpoint evaluations;47500 candidate integrand evaluations. Mode searches locate integration peaks; they are not model fits.126 final/tail check evaluations passed. One coarse-pair discrepancy is deliberately retained as an adverse diagnostic, NOT counted as a passing coarse check.

| Final criterion | Maximum discrepancy | Threshold |
|---|---:|---:|
|Candidate/reference log probability|1.5631940186722204e-13|1e-7|
|Two finest log probabilities|0|1e-7|
|Two finest heat vectors, scaled|9.241803298710293e-15|2e-6|
|Two finest moment vectors, scaled|4.179663151530035e-15|2e-6|
|Finest heat/moment vectors, scaled|9.384347219155545e-15|2e-6|
|Candidate/finest heat vectors, scaled|3.9679488983236757e-13|2e-6|
|Candidate/finest moment vectors, scaled|3.963021809459863e-13|2e-6|

Maximum mass-tail assessment3.577306226173979e-33; maximum scaled derivative-tail assessment2.816868610716017e-32. Floating assessments, not certified interval bounds. The two identities share nonvariance score calculations and quadrature nodes; they are algebraically distinct variance checks, not independent researchers.

Execution09:49:24.721752–09:49:25.918513UTC on2January2027, exit0; script1.196802469s, outer2.52s, peak163424KiB. Python3.13.5/NumPy2.3.5/SciPy1.17.0, single thread,40s internal/43s external/40CPU-second/1GiB caps. No retry, new fit, bootstrap, empirical record or GitHub computation run/job. No workflow/permission change.75 subsequent saved-output/hash audit checks passed without re-evaluating the numerical model; they are not additional experiments.

Exact [results archive](iv-b-variance-reference-r2-results.tar.xz),10708bytes, SHA25633d6ff844f0368d516e37aabb0a75d48ebd8a361bc2e452f3ab063dfdf644e81. Internal manifest covers exact JSON, stdout, resource stderr, exit, audit and summary. Exact source files are separately committed and hash-located in the [outer manifest](iv-b-variance-reference-r2-manifest.json).

**R1 remains FAILED; candidate NOT RELEASED.** Full48-case validation,18 objective configurations, near-zero/band/control tests and18 planned optimizer starts remain withheld. No scale-up/bootstrap or empirical approval. Source A/B/C gates stay BLOCKED_OBSERVATION; independence UNKNOWN. See [paper](../../working_papers/MFT-020-tranche-4b-variance-reference.md) and [review](../iv-b-variance-reference-r2-review.md).
