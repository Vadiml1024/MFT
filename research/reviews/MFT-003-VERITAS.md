# VERITAS — MFT-003 verification
Snapshot d5ce9e559d34123d97548dfd2351bc6721aa3003. Same assistant session; separate implementation in Python and V8. Not independently staffed review.

| Check | Evidence | Result |
|---|---|---|
| V1 | Norm properties via standard weighted Lp rescaling; no assertion of person metric. | PASS analytical |
| V2 | Exact log-linear two-distance solution under known normalized weights. | PASS analytical; recovered n=2,r=.35 in both implementations |
| V3 | Common scaling and squared-distance invariance; collinear profile counterexample. | PASS analytic/JS; Python squared transform |
| V4 | Full-rank conditional coefficient recovery when n,p known; normalization fixes common weight scale. | PASS algebra; actual empirical rank NOT RUN |
| V5 | Two norm/weight ranking reversals computed. | PASS JS/Python |
| V6 | Fisher derivatives and determinants in known-amplitude example, positive semidefinite and zero exponent info at r. | PASS JS/Python within scope |
| V7 | JS 31 assertions; Python code executed in Python 3.13.5, standard library. | PASS within scope |
| V8 | Literature identifiers and limited reported findings verified using public abstracts/selected text; 2026 paper date verified at publisher. | PASS within source scope; raw data NOT RUN |
| V9 | Protocol review: independent measurement, no leakage, candidate incentives, privacy, power criteria, measurement failure paths. | DESIGN REVIEW ONLY |
| V10 | Human data, empirical reliability, identifiability, power simulation, external independent review. | NOT RUN / OPEN |

[Results](../../experiments/moral_distance/mft003/results.json), [Python output](../../experiments/moral_distance/mft003/crosscheck_output.txt), [instructions](../../experiments/moral_distance/mft003/README.md). Node filesystem wrapper not executed; primary pure JS calculation executed. Python independently calculates geometry and information entries, not independently judges morality; it does not assert every JS invariant. No empirical or normative validation. Ready for PI consideration, not accepted or peer-reviewed.
