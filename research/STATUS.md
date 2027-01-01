# Current research checkpoint — 1 January2027, after merged PR50

## Authority and integration
Live main was verified at **c88e1f514c78c2b01eb437ed920a7d6c497a6e8b**. [PR50](https://github.com/Vadiml1024/MFT/pull/50) was merged with explicit PI approval on1 January2027 at15:21 UTC; PR49 was previously merged at3d614e78bc0246d014e1a237b27ba35179ad76f3. PR45–50 are integrated. Integration accepts research contributions, NOT empirical-method approval, amendment activation or empirical execution.

MFT V0.8 remains authoritative in `theory/BASELINE.md` (blob dccc756af2f0b805f7e1f604e325034329dae04e). Frozen IV-B revision1 remains7bd91d7f59c067d4fb3b20b98113500b9d76aaa2. Proposed revision2 remainsf774ba98b08253d9e0ee73fdbfc287d8f914bc86 and **NOT EFFECTIVE**. Historical candidate-specification headers do not supersede the authoritative baseline.

## New branch contribution — unmerged, separate PI review required
Branch `research/mft-020-iv-b-boundary-readiness` begins at verified main. [Brief](MFT-020/iv-b-boundary-brief.md) and [bounded diagnostic protocol](MFT-020/protocol-iv-b-boundary-synthetic-r1.md) were committed at1a1418ce30fd5494fa7bcc494a75e2dc2fa8975a; source at8cf86cea7ea46e75e64c0354be188273eaa9d7ce before execution.

**New adverse finding:** two selected PR50 artificial H fits at tau0 have negative curvature and lower loss at positive tau, despite projected gradients below1e-6. First-order qualification alone is insufficient for a local minimum. No optimizer was rerun and old qualification flags/results were not overwritten. The other five zero-tau slices do not establish global or coupled-direction optimality. [Working paper](working_papers/MFT-020-tranche-4b-boundary.md); [review/objections](MFT-020/iv-b-boundary-review.md).

One local diagnostic attempt completed:11 fixed-parameter cases/99 slice evaluations,33 two-resolution reference checkpoints,18 Jacobian geometries,92 finite numerical checks and zero check failures. No new optimizer starts, refits or empirical fitting. Script7.5457s; outer wall9.28s; peak RSS131808KiB. Exact [archive](MFT-020/results/iv-b-boundary-r1.tar.xz), [manifest](MFT-020/results/iv-b-boundary-manifest.json), [summary](MFT-020/results/iv-b-boundary-summary.md). No GitHub run/job was submitted; no workflow/permissions changed. Synthetic numerical correctness is distinct from optimization, identification, human behavior and normative duties.

## Observation and next-study gates
[Source-specific matrix](MFT-020/iv-b-boundary-measurement.md): A/B/C remain **BLOCKED_OBSERVATION**; pairwise independence **UNKNOWN**. C's publication explicitly names its deposit, supporting that sublink only. Exact applicable instrument/coding/exclusion definitions remain incomplete. Thesis text was accessible, PDF screenshots failed; no visual verification claimed. Preserve B43/C36 switching/inconsistency disagreements and whole-participant versus consistent-task selection distinction. Candidate within-source counts A237/1510, B165/1072, C130/838 are not distinct-person totals across sources.

[Proposed method r3](MFT-020/protocol-iv-b-boundary-method-r3-proposed.md) is inactive; review objection PLAN01 identifies a near-zero screening-band mismatch requiring a separately versioned correction before any approval/execution. [Proposed scale-up r1](MFT-020/protocol-iv-b-scaleup-recovery-r1-proposed.md) is preparation only:20 artificial cases, maximum940 fits/2820 starts, tiny3-resample-per-case bootstrap pilot,8CPU-hour/24elapsed-hour/4GiB ceilings. **None executed or authorized.** Resolve boundary-method issues first. No full199 empirical bootstrap.

## Preserved findings and blocks
PR50's exact input archive checksum verified:9f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32. Its384 likelihood cases,2304 gradient comparisons,126 objective FD components,4766 primary and121 post-fit checks remain finite numerical evidence. Ten artificial participants/34 tasks,30 starts,two rejected starts,seven selected tau0,four amplitude6. Preserve PR50 initial45s timeout, PR49 initial90 failed checks and PR48 fixed-node discrepancies. No global optimization, stable identification, parameter-recovery or human-behavior claim follows.

Earlier13 dependent empirical configurations favored H in point score,12 above provisional.01; hierarchical marginal H2.2527648702 versus L2.2612764447, difference.0085115745 below margin. Different training objectives complicate hierarchical/nonhierarchical comparison. No independent replication or normative validation. Native Stata/MCA/scoring and coefficient discrepancies remain unresolved, as do earlier normative/coordination objections.

No empirical fitting, additional dataset acquisition, identity matching, raw participant publication, author/reviewer contact, recruitment, spending or foundational change. Same-assistant critical passes are not independent external review. This contribution's merge requires separate explicit PI approval; method changes and larger execution require additional explicit decisions.

## Historical records
Prior STATUS/BACKLOG preserved byte-for-byte in [status archive](STATUS-before-MFT020-IVB-boundary.md) and [backlog archive](BACKLOG-before-MFT020-IVB-boundary.md). Older papers/reviews/execution records saying PR49/50 pending are pre-merge snapshots. This register supersedes those integration labels, not their adverse findings. Earlier records and protected baseline/protocol files remain intact.
