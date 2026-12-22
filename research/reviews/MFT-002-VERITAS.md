# VERITAS — Verification — MFT-002
Date: 2026-12-22; source snapshot 5fbf45a978bf6c00b33b6c123db7c499354cfe4f. Verification used separate numerical implementation (Python/SciPy) and analytical checks; not an independent AI model or human reviewer.

| Check | Method / evidence | Result |
|---|---|---|
| V1 origin and half-weight anchors | JS and Python evaluations, each model w(0)=1 and w(1)=0.5 | PASS |
| V2 monotonicity and range | JS four 1,000-interval grid checks; Python independent monotonicity check; analytic derivative signs | PASS within scope |
| V3 slopes | Analytic differentiation and second-order one-sided finite differences, tolerance 1e-8 | PASS |
| V4 curvature uniqueness | Expansion 1−xⁿ+O(x²ⁿ); central first derivative and second derivative limits | PASS analytical |
| V5 integrals and shell behavior | SciPy quad on 1D integrals and six finite shell cases; tail comparison test | PASS |
| V6 spectral identity | Evaluate real part of integral of exp(−(1−ix)k); independent quadrature at six x, tolerance 1e-8 | PASS |
| V7 L/E crossing | SciPy brentq on [4,5]: 4.257461914; all models meet at x=1 | PASS |
| V8 literature | DOI metadata and reported findings checked against public publisher/index content; R1/R2/R4 abstract scope, R3 methods/results | PASS within access scope; raw data NOT RUN |
| V9 identifiability | Scale invariance and explicit distance reparametrization algebra | PASS analytical |
| V10 Node wrapper / cross-machine reproducibility | computational JS function run in V8; Node filesystem wrapper not run | PARTIAL |
| V11 external data fit and independent agent/human review | no data or independent reviewer | NOT RUN |

See [captured Python output](../../experiments/moral_distance/verification_output.txt) and [reproduction instructions](../../experiments/moral_distance/README.md).

Verdict: VERIFIED WITHIN STATED MATHEMATICAL AND COMPUTATIONAL SCOPE. Empirical superiority, normative validity and external independent replication remain unverified. Draft only; PI approval pending.
