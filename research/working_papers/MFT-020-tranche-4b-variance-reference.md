# MFT-020 IV-B supplement — resolving a variance-reference discrepancy within six synthetic cases
2 January 2027. Descriptive numerical research; draft PR52, NOT merged. Same-assistant derivation, implementation, critical and verification passes, not independent external review.

## Abstract and authority
The PI authorized the recommended six-case reference-only follow-up after the failed variance-r1 study. Main remains the approved PR51 merge9a9ff4be3ada3f66dee8fca41508738184969ffb; research snapshot958f73afe1999b164f57b69b7145c7f67b988445. Neither PR52 integration, empirical method activation nor model fitting was authorized. The [execution contract](../MFT-020/protocol-iv-b-variance-reference-r2.md) and [driver](../MFT-020/iv_b_variance_reference_r2.py) were committed before execution. Historical r1 code, results and proposed protocols remain untouched.

A four-resolution study compares a heat-identity variance score with a normal-prior moment identity. The original coarse-mesh failure reappears. At the two prespecified finest meshes, both identities and the unchanged candidate agree in all six stress configurations. This localizes a reference-resolution weakness within the test design; it does not qualify the full candidate or its optimizer. No new human-behavior or normative evidence is produced.

## 1. Model identities and what is independent
Let g(b)=product_t p_t(mu_t+b) for one participant's conditional logistic interval probabilities; v=tau^2>0. The joint probability is J(v)=integral g(b) phi_v(b) db, with phi_v the N(0,v) density. Let D=partial_b log g and H=partial_b^2 log g. Smooth bounded probabilities at positive residual scale and Gaussian tails justify the following integrations by parts in this finite-task model:

    partial_v J = (1/2) integral g''(b) phi_v(b) db,
    partial_v log J = (1/2) E_posterior[D^2 + H].

Alternatively, differentiate the normal density itself:

    partial_v phi_v(b) = (b^2/v^2 - 1/v) phi_v(b)/2,
    partial_v log J = (E_posterior[Z^2] - 1)/(2v), Z=b/sqrt(v).

These are two expressions for the SAME derivative, not alternative observation models. Gaussian expectation differentiation is established mathematics; see Felix Voigtlaender, A General Version of Price's Theorem, Journal of Theoretical Probability34(2021),1474–1485, DOI10.1007/s10959-020-01017-w, https://link.springer.com/article/10.1007/s10959-020-01017-w and author preprint https://arxiv.org/abs/1710.03576 . The positive-variance theorem must not be used as automatic boundary-inference justification. This diagnostic restricts the moment identity to v>=.01 and does NOT test its numerical conditioning as v approaches zero. The earlier variance paper's zero-boundary limit remains a separate derivation.

The heat expression can involve cancellation between positive D^2 and negative H. The moment expression avoids those specific derivatives but can suffer cancellation in E[Z^2]-1 near zero. Neither expression is uniformly preferable without checking its regime. Complete vectors share the individual-location and log-scale components; only their variance component is algebraically distinct. Both references share their quadrature nodes, mode, binary64 and NumPy/SciPy. Candidate versus reference uses different quadrature/mode/probability algebra, not independent scientific reviewers or independent assumptions.

### Finite integration domains and tails
The identities above concern the full real line. One must not differentiate moving mode-centered endpoints and call the result a full likelihood derivative. In z coordinates with G(z)=g(sqrt(v)z), the exact finite-interval heat-minus-moment numerator difference is

    [phi(z) G(z) (sqrt(v) D(z) + z)]_lower^upper / (2v).

This follows from two integrations by parts and is a boundary term, not proof of an algebra error. After dividing by central mass, omitted numerator and denominator contributions must be assessed separately. Concavity of h=log(phi G) gives tangent bounds for omitted mass and first/second absolute moments. For endpoint e and outward rate r>0, the scaled second moment is bounded by exp(h(e)-peak)(e^2/r+2|e|/r^2+2/r^3). The moment-score ratio perturbation is at most (T2+|estimated E[Z^2]|T0)/(2v), where Tk are tail integrals divided by central computed mass. Heat scores use the envelope (n^2+n/2)/(2s^2), plus denominator perturbation; location/log-scale tails are also assessed. These exact-arithmetic inequalities are evaluated in floating arithmetic, not interval-certified bounds.

## 2. Committed design and execution
Contract commit4101c92acbaa5935a3573b657c2c3a749b7809c6. Executed source8cf628fae616a6a9d71022753e96c2d202ad9ce1, committed09:49:12UTC before the09:49:24.721752UTC start. All times2January2027. This is a result-informed follow-up, not blinded external preregistration.

The six cases are n={1,7} crossed with v={.01,1,4}, every category0, every mean13, residual scale.02. These are deterministic extreme artificial configurations, not participant data. No RNG, folds or new dataset. Each case evaluates the unchanged r1 candidate once at tolerance1e-10. A separately searched mode and GL8 rule use four FIXED widths .03125,.015625,.0078125,.00390625 over mode+/-12. The reference mode-search settings and probability/conditional-score algebra follow r1. Nodes are shared between the two derivative calculations. Signed complete vectors, mass, posterior moments, cancellation diagnostics and every adjacent discrepancy are retained.

The predeclared two-finest-mesh, finest-identity and candidate-versus-finest comparisons use log tolerance1e-7 and componentwise scaled gradient tolerance2e-6. All within-case score denominators are1+abs(finest heat reference component). Mass-tail<1e-12 and scaled derivative-tail<1e-10 are required at every reference resolution and in the candidate. A final numerical or tail failure would stop the stage. Coarse mismatches are diagnostic observations under this NEW contract and do not retroactively alter r1's failed acceptance rule.

One local process completed, exit0, no retry. Limits:40s internal wall,43s external guard,40CPU seconds,1GiB OS address space,one BLAS/OpenMP thread. There is no model-fitting stage in this driver; bounded scalar searches locate integration peaks only. Exact previous failed archive and every internal manifest entry were verified. Candidate bytes match r1 SHA25683e275a2622befb5a2f20d64f8e2d87aebdd0b8681b9497679d8d344c54bfeba. New driver SHA256d0ffecb879b6a69029b65a9a5653eca86c854843384afd5762c504b627489d99; deterministic case hash24e8519a80d1799a806e24d0c6ae660e53d088fc3a3ef830ab7a986bea454594.

## 3. Results, including the reproduced adverse pair
[Readable results](../MFT-020/results/iv-b-variance-reference-r2-summary.md), [exact archive](../MFT-020/results/iv-b-variance-reference-r2-results.tar.xz), [manifest](../MFT-020/results/iv-b-variance-reference-r2-manifest.json).

| Original failing case n7,v4 | Heat score | Moment score |
|---|---:|---:|
|Width.03125|5.438977392757648|5.438998125898403|
|Width.015625|5.4389981242069565|5.438998125854188|
|Width.0078125|5.438998125854221|5.438998125854192|
|Width.00390625|5.4389981258541615|5.438998125854194|
|Unchanged candidate|5.438998125854461|Not a second candidate calculation|

The original coarse/fine heat difference is reproduced exactly in raw units: -2.0731449308364347e-5. Its scaled value3.2196700330013263e-6 still exceeds2e-6. The small difference from r1's3.2196700338249727e-6 comes from the explicitly declared finest-reference denominator, not a threshold change. Subsequent heat adjacent differences are2.5582621935775433e-10 and9.241803298710293e-15 scaled. The coarsest moment variance difference is6.866659850941748e-12 scaled. Signed coarse vectors were missing in r1; their signs are now observed in a NEW run, not inserted into the old payload.

At the finest resolution in this case, E[D^2/2]=77.71406430258558 and E[H/2]=-72.2750661767314; their net is approximately5.43899812585418. The absolute-to-net ratio is27.5766100684. This documents cancellation and sensitivity to resolving the heat integrand. It does not prove that floating roundoff, rather than quadrature discretization, caused the coarse discrepancy. The joint evidence of mesh convergence, a stable alternative identity, tiny assessed tails and candidate agreement supports under-resolution of the coarse heat calculation in this case. A general proof excluding shared errors has not been obtained.

All six cases satisfied the final prespecified criteria. Maximum candidate/reference log difference1.5631940186722204e-13 nats; two-finest heat gradient difference9.241803298710293e-15 scaled; two-finest moment gradient4.179663151530035e-15; finest-identity disagreement9.384347219155545e-15; candidate/finest heat3.9679488983236757e-13 and candidate/finest moment3.963021809459863e-13. Maximum assessed mass tail3.577306226173979e-33; maximum assessed scaled derivative tail2.816868610716017e-32. Exact zero reported for finest log differences is floating equality, not proof of exact integration.

There were24 reference integrals/48 variance-score estimates,6 candidate calls,552960 GL nodes,138 mode evaluations,6 extra peak and48 endpoint evaluations,47500 candidate integrand evaluations.126 final/tail check evaluations passed; ONE coarse adverse mesh pair remains. Counts are dependent computational checks, not scientific replications. A separate75-check audit recomputed comparisons FROM SAVED NUMBERS and verified source/payload hashes; it performed no additional numerical model run.

## 4. Reproducibility and boundaries
Script1.196802469s; outer wall2.52s; peak163424KiB. Python3.13.5/NumPy2.3.5/SciPy1.17.0. Completed09:49:25.918513UTC. These are six-case diagnostic resource measurements, not optimizer, empirical-size or bootstrap estimates. GitHub run/job IDs null; no Actions computation submitted, trigger or permission changed. Container public-raw-file DNS lookup failed during source access, not during the numerical experiment; connected GitHub reads and Git-blob/hash verification supplied the exact source.

Repository archive10708bytes, SHA25633d6ff844f0368d516e37aabb0a75d48ebd8a361bc2e452f3ab063dfdf644e81, contains exact result JSON, stdout, resource stderr, exit, summary, audit and internal manifest. Exact source files remain at the recorded execution commit. The transfer's Git blob equals localb4ce94f7d2b4203d1d00c40535e12e5773180ba5. A future reproduction is another execution requiring its own authorization and provenance; do not promise byte-identical timings.

```sh
# In a checkout at the recorded execution commit, after separate run authorization:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
/usr/bin/time -v timeout --signal=TERM --kill-after=2s 43s \
python research/MFT-020/iv_b_variance_reference_r2.py \
  --source-commit 8cf628fae616a6a9d71022753e96c2d202ad9ce1 \
  --prior-archive research/MFT-020/results/iv-b-variance-r1.tar.xz \
  --output reference.json
```

## 5. Critical assessment and decision
**Variance r1 remains FAILED. The production candidate remains UNQUALIFIED.** This passing six-case reference investigation does not complete the original48-case grid,18 full-objective configurations, invalid-input/control/band tests or18 paired optimizer starts. It does not test v=0, near-zero moment conditioning, general categories, parameter recovery, inference or human behavior. PR51's two non-minimum counterexamples remain unrepaired by fitting evidence. All old rejected starts, boundaries, PR48/49 numerical failures and PR50 timeout remain intact.

The standalone reference-only driver makes numerical exceptions fatal and cannot launch later fitting stages. It does NOT repair or verify the old fitting harness's CTRL01/CTRL02 objections. A source/protocol-linked prerequisite-PASS mechanism and distinct numerical/nonconvergence handling must be implemented and tested before future fitting. PLAN01 remains unverified. No independent external reviewer was contacted.

No documentary source was newly acquired in this reference-only scope. Existing [measurement assessment](../MFT-020/iv-b-variance-measurement.md) remains inherited: A/B/C BLOCKED_OBSERVATION, cohort independence UNKNOWN, B43/C36 inconsistency discrepancies, whole-person versus consistent-task selection and unverified visual instrument evidence remain. No new gate release or normative bridge follows.

Recommendation: review this additional contribution in draft PR52, without merging automatically. Separately consider [numerical-only qualification proposal Q1](../MFT-020/protocol-iv-b-variance-qualification-q1-proposed.md) and the [updated objection register](../MFT-020/iv-b-variance-reference-r2-review.md). No withheld optimizer start, large campaign, bootstrap, empirical fit, acquisition, contact, spending or amendment activation is authorized by this result.
