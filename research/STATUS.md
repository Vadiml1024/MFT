# Current checkpoint — 1 January 2027, MFT-020 IV-B joint numerical supplement (proposed integration)
Verified main aa9d8af6c18703e61f3098d517bf7f468f2f0e6a, PR45/46/47/48 merged. V0.8 baseline blob dccc756af2f0b805f7e1f604e325034329dae04e unchanged. IV-A integrated (not still branch-only); IV-B structural/source gates and PR48 ordinary, fixed-node and adaptive single-task numerical evidence integrated. A/B/C candidate tasks/participants 1510/237, 1072/165, 838/130; source-specific monetary semantics unresolved, all BLOCKED_OBSERVATION, cohort independence UNKNOWN, B/C may overlap. No new empirical fitting.
New branch-only [joint supplement](working_papers/MFT-020-tranche-4b-joint.md): 336 cases, initial 90 failed checks preserved, one finer reference run with 0 failures, 576 gradient components, 84 tau-zero cases, 8 normalization/marginalization checks, 336 permutation checks, 6 invalid-input checks. Max r2 joint reference difference 9.379164112033322e-13 nats, scaled gradient difference 7.579307312563586e-9; no global correctness, independent external review, or evidence of H/L superiority. Exact local V8 results archived. One-shot CI verification requested; do not infer completion. [Proposed protocol r2](MFT-020/protocol-iv-b-amendment-r2-proposed.md) NOT EFFECTIVE; remaining gates include production gradients, full objective/fold/optimizer verification, cost, measurement and PI approval. No baseline change, identity linkage, new acquisition or raw records. Earlier status preserved; conflicting pending descriptions superseded.

---

# Current checkpoint — 31 December 2026, MFT-020 IV-A
V0.8 unchanged. PR43 and PR44 merged; verified main e52cee8c6fed175d5462e30d52b3a4bd80294d8b. III-C1/C2/C3 completed: 13 dependent configurations/130 fits, all H-favoring, 12 above .01; hierarchical marginal .0085115745 below margin. IV-A branch only, not merged: successful source acquisition plus bounded structural and codebook audits (53033646306, 53033902766); 171 aggregate assertions, zero failures. 243/1701 and 168/1176; A rank recoding needed; both midpoint-looking outcome supports; all pairwise independence unknown; 150/168 complete IND-COL items. [WP IV-A](working_papers/MFT-020-tranche-4a.md). Conditional protocol frozen, IV-B execution blocked on exact observation semantics and PI review. No fits, cross-dataset linkage, independent external review or normative promotion. Earlier status preserved below; conflicting pending descriptions superseded.

---

# Research status — 30 December 2026, MFT-020 Tranche II

## Authority and integration

**MFT V0.8 remains authoritative and unchanged**, baseline blob `dccc756af2f0b805f7e1f604e325034329dae04e`. [Promotion decision](../theory/decisions/2026-12-23-V0.8.md). Strict UNKNOWN remains the default; the decision-relevant uncertainty overlay remains experimental. Integration is not foundational acceptance or empirical validation.

MFT-001–018 and all six MFT-019 tranches are integrated. The PI answered **yes** to the explicit recommendation to integrate PRs #40 and #41 and conduct bounded secondary analysis. PR #40 merged at `11e92f0de0f564db52b3955977219cdfe60725c5`; PR #41 merged at `c3c0bf3f86257e8762183c721aa7b50172e728a3`. That latter commit is the source main for the current tranche. Earlier pending descriptions are superseded, not erased.

The complete immediately preceding status file, including every historical entry, is preserved byte-for-byte at [STATUS-before-MFT020-II.md](STATUS-before-MFT020-II.md), blob `8c6aa65d7f92fe3379f124f064419a66862f9729`. Earlier V0.6 labels and zero-empirical-observation statements describe their historical cycles; they do not override the current checkpoint. Individual claim acceptance and external review are not blanket-approved.

## MFT-020 II — actual empirical reanalysis; integrated

[Packet](MFT-020/README.md), [WP020 continuation](working_papers/MFT-020-tranche-2.md), [authorization](MFT-020/tranche-2-authorization.md), [frozen protocol](MFT-020/protocol-ii-frozen.md), [reproduction](MFT-020/reproduction-ii.md), [PI review](MFT-020/review-ii.md).

Merged branch `research/mft-020-tranche-2` contains a bounded retrospective analysis of existing public Booysen V2 observations, not a new experiment. Analysis snapshot `d3e8bb9263805ff4f4e0a34857cefac04969ab0c`, successful run 52747600096. Source-compatible sample: 642 tasks from 107 participants. Thirteen models, five participant-separated folds, 65 primary model-fold fits and 199 full-refit participant bootstrap replicates (1,990 further model-fold fits). Primary L-minus-H held-out log-loss difference +0.011278888 nats/task; approximate 95% percentile interval [+0.004047319,+0.020476818], adverse to Lorentzian superiority on the fixed rank coordinate. The interval crosses the provisional 0.01 practical margin. Free exponent hits n=.25 lower bound in every fold. Large profile interaction model performs poorly. No universal exponent, causal mechanism or normative validity established.

Fourteen original OLS analyses translated, twelve quantile point estimates attempted without recorded warnings; native Stata and original quantile bootstrap uncertainty not reproduced. Source sample counts match, but publication agreement fails the frozen strict criterion: 22/52 numbers within .00051, 51/52 within .001, plus kin coefficient 43.277305748 versus published 42.277. Cause unresolved. Same-session NumPy and cluster-sandwich crosschecks are not independent external review.

Eleven inherited tests and 561 artificial software checks passed in the successful workflow. Exact aggregate output, including fitted coefficients and all bootstrap differences, is preserved losslessly in repository archive parts and restored by `decode_results_ii.py`; no raw participant records or person-level predictions published. Failed workflow path attempt preserved. Blank source instrument images were visually checked after fitting without changing the frozen analysis.

## Open gates and decision

The PI separately authorized integration of the result packet. PR #42 merged at `ff853c25bd0ff8702d292494ddec8c56b97786d5`. This is provisional research integration, not foundational acceptance. See the [updated backlog](BACKLOG.md) for proposed next work. No baseline promotion, recruitment, expenditure, author contact, participant-record republication or live site update is implied. Institution-specific secondary-use determination, independent statistical/code review, source coefficient reconciliation, stronger sensitivity analyses, hierarchical alternatives and an additional compatible cohort remain open. No new human-study ethics approval was obtained.

All prior objections remain: arbitrary scale and model equivalence, distant-recipient harm, correlated false evidence, unsafe fallback/inaction, limited comparator scope, unresolved normative bridges and artificial-agent status. Retain all original files and adverse results. Genuine behavioral secondary evidence is now available; MFT as a whole is not empirically validated.
