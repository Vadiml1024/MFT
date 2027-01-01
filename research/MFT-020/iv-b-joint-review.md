# IV-B joint numerical critical and verification record
Snapshot aa9d8af6c18703e61f3098d517bf7f468f2f0e6a; 1 January 2027. AXIOM/DIRECTOR mathematical synthesis and SOCRATES/VERITAS same-session review, not isolated independently staffed agents or external statistical review.

| Check / objection | Status / severity | Evidence and required action |
|---|---|---|
| J-01 single vs joint factorization | VERIFIED WITHIN MODEL | Shared latent intercept integrated once; exact tau=0; reference computed even at zero. No claim of conditional independence in human data. |
| J-02 fixed-node reliability | OPEN / critical | PR48 adverse results retained; frozen method cannot be silently replaced. |
| J-03 r1 reference precision | FAILED then bounded r2 PASS / historical adverse | 90 failed checks, no suppression. r2 grid only refined; 0 failures. Different integration methods but shared binary64, model, normal truncation, same AI. |
| J-04 tails | PARTIAL / high | Exact-arithmetic concavity/tangent derivation; numerical bound small on tested grid; Simpson error estimator and floating mass not rigorous; reference shares truncated interval and no independently certified tail. |
| J-05 gradient | PARTIAL / high | 576 finite-difference versus posterior-score components, scaled max 7.58e-9 after refinement; no production analytic gradient, optimizer, H/L chain-rule Jacobian or projected-gradient qualification yet. Boundary stencils use extended domain only. |
| J-06 coverage | PARTIAL / high | Lengths 1–7, endpoint/interior/mixed, extreme location, s/tau bounds; finite grid not exhaustive, no full admissible mean/design sweep, no small positive tau continuation, no all 11^7 normalization. Two-task and prefix checks performed. |
| J-07 weighting and score semantics | DERIVED, implementation integration NOT RUN | III-C3 weighted joint objective and separate held-out marginal scores preserved. Full fold disjointness, calibration, loss aggregation and synthetic optimizer smoke tests pending. |
| J-08 runtime | OPEN / high | Tight candidate ~7554 evaluations/nonzero case, excluding FD, reference, optimizer. Exact engine version unavailable for initial tool executions; repository CI succeeded on Node v22.23.5/V8 12.4.254.21-node.57; actual validation wall time 13.083 s, no production optimizer budget. No bounded empirical budget established. |
| J-09 measurement and cohort | BLOCKED / critical | A/B/C exact instrument and provenance gaps; B/C inconsistency disagreements 43/36; unknown independence; no identity linkage. |
| J-10 descriptive identifiability | OPEN / high | s/tau confounding, near-flat amplitude/radius, rank scale ambiguity, selection, misspecification. No general H/L result or normative validity. |
| J-11 external review | NOT OBTAINED / high | Independent numerical algorithm is not independent external scientific review. |
| J-12 inherited objections | OPEN | Native Stata discrepancy, MCA/scoring, baseline normative bridges, distant vulnerable recipient harms, correlated evidence, safe fallback remain untouched. |

Verification: main SHA verified via GitHub; PR45–48 all merged, exact prior JSON and successful PR48 job 164529296547 (run 53131648250) inspected, historical serialization failure recorded in prior document. STATUS/BACKLOG IV-A overlay stale; corrected without deleting historical content. Acquisition archives read under results/ (initial root-relative paths returned 404, corrected by inspecting merged changed filenames). No raw records retrieved/published for this pass. Initial reference resolution failure preserved. Numerical thresholds not weakened. No source-specific monetary semantics established by support alone. No empirical training or normative promotion.

Recommendation: draft PI review of amendment, not empirical release. CI numerical result verified with exact hash; production integration, source documentation, fold and optimizer gates still require explicit evidence; do not merge without PI approval.
