# Variance r1 — FAILED numerical gate, all later stages stopped
1 January 2027. Sourcec26cb1f88c8c011ba1015b6e786a883656e30548; brief/protocol8f1fdd539547ebdc15a681f1019da8499f94b4f6; verified base/main9a9ff4be3ada3f66dee8fca41508738184969ffb. Code/protocol were committed before execution. Exact [archive](iv-b-variance-r1.tar.xz) and [manifest](iv-b-variance-manifest.json).

## What ran and what did not
One local attempt of `numerics`, exit1, FAILED rather than timed out. No retry, reference refinement rescue, threshold relaxation, new optimizer start or empirical fit. No GitHub computation run/job submitted. Thirty likelihood cases recorded of48 planned:29 fully passing,30th failed,18 not attempted. The later18 complete-objective configurations, strict control/boundary tests and18 paired optimizer starts were NOT RUN. Invalid-input/budget tests after the likelihood loop were also not reached. All bootstrap execution remains NOT RUN.

351 check evaluations:350 passed,1 failed. These are finite dependent numerical checks, not independent observations. Failure blocks release regardless of the pass count.

| Evaluated check | Count | Maximum discrepancy | Threshold |
|---|---:|---:|---:|
| Candidate/fine-reference log likelihood |30|4.547473508864641e-13|1e-7|
| Coarse/fine-reference log likelihood |30|6.30890895081393e-11|1e-7|
| Candidate log refinement |30|1.7053025658242404e-13|1e-7|
| Candidate/fine-reference score components |126|2.5586346251112873e-10 scaled|2e-6|
| Coarse/fine-reference score components |126|**3.2196700338249727e-6 scaled — FAIL**|2e-6|
| Tau chain rule, v>=.01 |9|6.386367985991359e-15 scaled|2e-6|

Failed case zero-based29, component8: n7,all lower outcomes,all means13,s.02,v4. Candidate/fine/coarse logJ are -24.09749436737659/-24.097494367376584/-24.097494367313494. Candidate variance score5.438998125854461 versus fine5.4389981242069565, absolute difference1.6475043551622548e-9. Coarse/fine absolute score difference2.0731449308364347e-5, reconstructed from normalized error and fine value; its sign is not archived. The very good candidate/fine agreement does not permit ignoring the failed refinement gate. Cause unresolved; reference resolution/cancellation is a hypothesis, not a proof.

## Resources and provenance
Start2027-01-01T21:26:21.751244+00:00; end21:26:23.023206+00:00. Script1.272000247s; outer wall3.44s; peak RSS135732KiB. Python3.13.5,NumPy2.3.5,SciPy1.17.0; one thread.40s internal/43s external wall guards,40CPU-second OS limit,1GiB address-space cap. Not an empirical fit runtime estimate. Seeds20270101/2020; PR50 input/fold hashes and every input archive manifest entry verified before evaluation. No participant records acquired.

Archive8140bytes, SHA256b2185455a8bac42ea6ddff9077db7a5fda89c36ce9e1b0a93bb52805dbe9a77b. Contains exact result JSON, stdout, resource stderr, exit, summary JSON and manifest; source files are separately committed and hash-located in the manifest. All archive payload hashes were rechecked without running numerical code. Local clone DNS failure was an access failure, not another experiment. Connected GitHub operations used thereafter.

Theoretical heat-score derivation and a proposed shared physical boundary band are recorded, but full candidate qualification, corrected optimizer behavior, identification, recovery and inference are NOT established. No independent external review. A/B/C observation gates remain blocked, cohort independence unknown, amendments inactive, V0.8 unchanged. See [paper](../../working_papers/MFT-020-tranche-4b-variance.md), [review](../iv-b-variance-review.md) and [unexecuted follow-up proposal](../protocol-iv-b-variance-reference-r2-proposed.md).
