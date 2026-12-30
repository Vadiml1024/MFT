# Research status — current checkpoint 2026-12-30

**Authoritative reference: MFT V0.8**, baseline blob `dccc756af2f0b805f7e1f604e325034329dae04e`, promotion decision [2026-12-23](../theory/decisions/2026-12-23-V0.8.md). Strict UNKNOWN remains default; decision-relevant uncertainty certificates remain experimental. No V0.9 promotion, new human study or blanket acceptance of claims.

## Current integration and empirical-readiness reconciliation

Verified main at initialization: `5307b19840a017bba415bc3383a37bbe49a46990`. MFT-001–018 and MFT-019 tranches I–V are integrated; #35–39 are merged. In particular, the historical tranche-V proposal below is superseded by merged PR #39. MFT-019 VI is in **open, unmerged PR #40**, head `6e68c8fda19e22860bebee28b52bb6dd002646c8`; a same-session COMMENT review recommends provisional integration subject to explicit PI authorization. No merge performed.

**MFT-020 tranche I — proposed research integration:** [brief](briefs/MFT-020.md), [packet](MFT-020/README.md), [WP020](working_papers/MFT-020.md), [PI decision](MFT-020/review-and-decision.md). Branch `research/mft-020-tranche-1` starts independently from current main and references, but does not silently integrate, #40. Programme/secondary-analysis approval remains pending. Public discovery/acquisition and static preparation were undertaken under the continuation instruction.

**Actual new result:** Booysen V2 Stata data and analysis script acquired in completed public-runner execution, licence and SHA-256 recorded. Parsed release: 791 tasks, 55 fields, 113 participants; grouping and source selection checked, with 642 eligible tasks from 107 people. All 22 all-A tasks are retained; 44 further retained zero crossovers are distinct. Source codebook/script inspected; unknown proximity, endpoint coding, outcome-derived subject controls and full-sample index hazards recorded. These are acquired-data provenance/structure findings, **not an MFT behavioral effect estimate or validation**. No raw participant records published; no behavioral models fitted.

Reproducible acquisition/static inspection scripts, draft interval-likelihood/grouping utilities and eleven passed artificial unit tests are supplied. Local DNS and two cloud software failures are preserved alongside two successful runs. The acquisition workflow is manual-only; no recurring monitoring. Source regression reproduction, complete estimator/optimizer/inference, frozen analysis protocol, secondary-use/privacy determination, external review, transportability, pilot power/ethics and full historical re-audit remain open. Live Pages verification failed through the available web route; no deployment change claimed.

Historical 'zero empirical observations' and V0.6 labels below describe their original cycles. They are retained, not rewritten, and do not override this current checkpoint. Integration is distinct from foundational acceptance, empirical validation and authorization to conduct human research.

---

# Research status — 2026-12-23

**Latest PI decision:** V0.8 approved as reference specification, effective following merge of PR #34. V0.7 consolidation inherited; V0.6 historical. Earlier entries below preserve their status at the time of each cycle, not current baseline authority. Individual claims and experimental overlay remain subject to review. [Decision](../theory/decisions/2026-12-23-V0.8.md).
Merged is not synonymous with PI acceptance or empirical validation. Source: merged PR history #13–34. No empirical validation established by these records.
| ID | Research artifact | Integration | Formal acceptance |
|---|---|---|---|
| MFT-001 | Working paper 002 | merged #14 | not verified |
| MFT-002 | Working paper 001 | merged #13 | not verified |
| MFT-003 | Working paper 003 | merged #15 | not verified |
| MFT-004 | Working paper 004 | merged #16 | not verified |
| MFT-005 | Working paper 005 | merged #17 | decision pending |
| MFT-006 | Working paper 006 | merged #18 | decision pending |
| MFT-007 | Working paper 007; 88 synthetic assertions | merged #20 | decision pending |
| MFT-008 | Working paper 008; 9,186 synthetic assertions | merged #21 | decision pending |
| MFT-009 | Working paper 009; 230,406 synthetic assertions | merged #22 | decision pending |
| MFT-010 | Working paper 010; 2115 synthetic assertions | merged #23 | decision pending |
| MFT-011 | Working paper 011; 2821 synthetic assertions | merged #24 | decision pending |
| MFT-012 | Working paper 012; 8,748 synthetic assertions; comparative draft | merged #25 | decision pending |
| MFT-013 | Working paper 013; phase A: 648 fixtures / 5192 assertions; phase B: 1728 fixtures / 6152 assertions | merged #27 (proposal #19) | scope authorized; foundational decision pending |
| MFT-014 | Candidate V0.7; working paper 014; finite audit | merged #26 | consolidation adopted within V0.8; individual claims not blanket-approved |
| MFT-015 | WP015; V0.8 candidate; 22592 synthetic scenarios, 10188 comparisons | merged #28 | V0.8 promotion approved; experimental overlay and audit incomplete |
MFT-014 integrated through PR #26; candidate V0.7 approval pending. MFT-013 integrated through PR #27 by explicit PI authorization; foundational acceptance remains pending. V0.6 remains authoritative; V0.7 approval pending. MFT-012 integration confirmed; formal acceptance pending. Primary literature, stronger matched comparisons and independent verification outstanding. MFT-011 integration confirmed; formal acceptance remains pending. Update this register after integration and recorded PI decisions; preserve distinction between analytical, synthetic and empirical evidence.
MFT-015 scope authorized; foundational acceptance deferred recommendation. V0.6 authoritative.

MFT-015 integrated through PR #28 by explicit PI authorization; integration only, not foundational acceptance. V0.7 and V0.8 remain candidates; independent reproduction and primary-literature review outstanding.

MFT-016: first tranche merged #29 by explicit PI authorization (integration only). Exact MFT-015 Node reproduction matched. Pointwise certificate theorem and finite audit (596977 fixtures, 347202 certified comparisons, zero mismatches). Other historical runs, continuous solver, matched comparisons and independent review outstanding. No foundational acceptance.

MFT-016 second tranche: merged #30 by PI authorization (integration only); exact rational one-dimensional affine certification, 15625 scalar cases plus nine named fixtures, no mismatches; ten historical V8 audit outputs exactly matched stored JSON, six further audits rerun with reported figures reproduced. Native runtime reproduction, multidimensional implementation, matched comparisons and independent review remain outstanding. V0.6 unchanged.

MFT-016 third tranche: merged #31 by PI authorization (integration only); exact planar affine solver (6859 scalar fixtures, nine targeted cases, zero mismatches), conditional polytope arrangement theorem, matched robust Pareto comparison (531441 repeated grid fixtures, identical certificate coverage, 35378 certified fixtures without common frontier member). No distinct advantage established; native runtime, general multidimensional implementation, independent review and empirical validation outstanding. V0.6 unchanged.

MFT-017: merged #32 by explicit PI authorization (integration only). Measurement/falsification register, draft E1 preregistration supplement, targeted literature check and synthetic expected-risk design audit (75 model comparisons, 15 generator/radius rows; no human data or power estimate). Final analysis code, pilot, power, ethics and external review outstanding. V0.6 unchanged.

MFT-018: merged PR #33 by PI authorization on 2026-12-23. Publication-level audit, preliminary synthetic modeling and power sensitivity, MDMI and E1 readiness draft and WP018. Raw data acquisition, full outputs, exact reproduction, final pipelines, pilot power, ethics and external review outstanding. Historical experiments used V0.6; current reference V0.8. No empirical validation or automatic normative acceptance.

MFT-019: authorized scope; brief prepared; research results pending. V0.8 authoritative.

MFT-019 first tranche merged PR #35 by PI authorization, integration only. Tranche II proposed: 360 synthetic recovery fits, 50 boundary hits, no empirical observations. V0.8 unchanged. Full reproduction, matched profile comparisons, literature and independent review outstanding.


MFT-019 tranche II integration confirmed via merged PR #36 on current main snapshot a7e7bc084fda8c734da1a061ede665656dcc8e23; prior status was stale. Tranche III proposed (not merged): exact cancellation tests, scalar collision and conditional identification results, 124 synthetic datasets / 496 matched-information fits, full fit records, provisional WP019 and PI decision request. Zero empirical observations; no foundational changes. Historical reproduction, full primary literature audit, empirical scale validation, raw data access and external review remain outstanding. V0.8 authoritative.

MFT-019 tranche III: PR #37 confirmed open and mergeable at 2026-12-29 review; no merge performed. Tranche IV proposed on stacked branch: operational measurement-only conjoint protocol, T019-12/13, 60,000 synthetic single-witness replications and 864 ratio closure cases; analytic binomial threshold and Python arithmetic crosscheck. Persistent correlated bias adverse result retained; zero empirical observations. No recruitment, registration or baseline changes. Prior blockers and independent review remain open.

MFT-019 tranches III and IV integrated on 2026-12-30 by PI authorization ('Follow your recommendation'): PR #37 merge 0e39205f925a2b6b6996f76bd406d7755bf7ffff; PR #38 retargeted to main and merged 4d285864d7ef91fd012921bcd48f17de616f01d6. V0.8 blob dccc756af2f0b805f7e1f604e325034329dae04e unchanged. Integration only, not foundational acceptance. Tranche V authorized and proposed: offline instrument preview, 72 synthetic datasets / 216 fits, T019-14 and 16,000 simulated single-edge block tests, arithmetic rerun and ethics-review preparation. No human data, pilot or deployment; all prior objections preserved. External review, full statistical modeling and historical reproduction remain outstanding.

MFT-019 tranche V integrated by PI authorization ('Follow your recommendation') on 2026-12-30 through PR #39, merge 5307b19840a017bba415bc3383a37bbe49a46990. V0.8 blob dccc756af2f0b805f7e1f604e325034329dae04e unchanged. Tranche VI proposed: 14 conditional results consolidated, five primary audits reproduced within scope (two native Python, three V8), adverse six-witness diagnostic-family audit, instrument v2 with limited Chromium browser checks and review-ready empirical protocol. No empirical observations or human-study authorization; scale identification, diagnostic sensitivity, stochastic modeling, external review, Booysen access and historical MFT-001–018 reproduction remain open. No baseline changes or formal acceptance implied. Tranches I–V merged; VI pending PI review.
