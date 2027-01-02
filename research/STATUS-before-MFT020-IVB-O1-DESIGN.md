# Current research checkpoint — 2 January 2027, RC1/Q2 finite completion

## Authority and integration
Starting integrated checkpoint: **3d1b7a9f0ff4c2551926c71d9cfdbdbdf2c2c8a3**, PI-approved PR #53 merge. PRs #49–53 are integrated research contributions, not method releases. The PI separately authorized RC1/Q2 execution and delegated current-cycle preparation, bounded corrective work and satisfactory integration. This register records the resulting research contribution; actual integration of its commit is established by GitHub merge state, not by a numerical PASS. Older pending/unauthorized labels retain their historical meaning.

MFT V0.8 blob dccc756af2f0b805f7e1f604e325034329dae04e, frozen empirical r1 blob 7bd91d7f59c067d4fb3b20b98113500b9d76aaa2, proposed numerical-method r2 f774ba98b08253d9e0ee73fdbfc287d8f914bc86 and boundary r3 45f5e4282dcc34e417168c614c4aa099d7258f52 remain byte-identical. Both proposed amendments remain NOT EFFECTIVE. Reference diagnostic r2, RC1 and Q2 are separate artifacts, not activation of empirical proposals.

## Completed current cycle
[Working paper](working_papers/MFT-020-tranche-4b-rc1-q2.md), [critical review/objections](MFT-020/iv-b-rc1-q2-review.md), [summary](MFT-020/results/iv-b-rc1-q2-summary.md), [archive manifest](MFT-020/results/iv-b-rc1-q2-manifest.json).

Q1 exact archive and sources audited: 3500 saved-byte/coverage/arithmetic checks plus 598 scalar cache-reassembly checks. These are not new model experiments. All 48 A cases and 17 complete B configurations remain eligible for explicitly reviewed reuse; the interrupted row's lone FD component is excluded from the composite count, not deleted.

RC1 precommitted source a4ff187e654d93440a3a0bf4d86b62e0c97687a0: eight artificial control cases passed. RES03 caveat: requested 128 MiB footprint not established because workers already had 218447872 bytes mapped. A separate RC1-M1 source 61d9747d41e39968a1a89d3d49741932489f8aef passed one mapping-rejection probe at the intended 1 GiB Q2 ceiling. Neither test establishes general adversarial containment, exact 40s enforcement or hard aggregate memory safety.

Q2 source eaf7b4d2e79270f7895482dc04d2278a3229ea2a: **46 objective+30 control+16 stub-driver checks passed**, one attempt per unit, no retries. New 92 checks plus 2424 A / 810 B reused checks give 3326 unique combined finite-design checks. All 126 unique full-objective FD components now covered. New last-row FD max 9.156871264907573e-10 scaled; full 18-config max 1.4625539534864072e-8, below 2e-6. All 24 band/projection and eight stub-driver cases passed in the NEW harness; the legacy fitting/empirical driver is not thereby repaired or qualified.

RC1/M1/Q2 outer wall 4.53/1.40/4.50s; CPU 3.48/1.39/4.71s. All Q2 workers below their declared budgets with no remaining recorded group. 218 post-run saved-results checks passed without model rerun. Numerical Python 3.13.5/NumPy 2.3.5/SciPy 1.17.0; single-thread numerical-library settings. Local execution run/job IDs null. Existing read-only transfer run 53341734056 is byte transport only, not a numerical experiment. Candidate **NOT_RELEASED_FOR_FITTING**.

## Historical adverse records and remaining gates
Original Q1 remains INCOMPLETE: A PASS, B TIMED_OUT, C NOT_RUN. Original B had 811 passing recorded checks before timeout, 17/18 complete rows, 120/126 FD components; stale raw B NOT_RUN and missing B-exit/C files preserved. Q2 does not rewrite it. RES01 remains OPEN: B resource log 42.72 CPU seconds versus configured 40; payload 41.947584. Different scopes and new small-control successes do not establish the historical cause.

Variance-r1 remains FAILED; later finer references did not erase its coarse heat-score discrepancy. PR #51 H fold 1/2 remain non-minima despite first-order qualification. PR #50 rejected starts,seven tau 0,four amplitude 6,initial timeout; PR #49 initial 90 failures and PR #48 fixed-node discrepancies remain. Amplitude 0 radius nonidentification, participant/task weighting and joint/marginal targets, inference/recovery/global optimization and external-review gaps remain. FD slopes are saved but separate plus/minus operands were not; hashes/receipts are not adversarial security or certified error bounds.

No new optimizer starts, empirical fits, bootstrap replicates, participant acquisition, identity matching, raw-record publication, author/reviewer contact, recruitment, spending or foundational changes. All 18 withheld starts,940-fit/2820-start proposal and bootstrap/empirical campaigns remain unexecuted; a future boundary-aware fitting protocol and method activation require separate decisions.

A/B/C remain BLOCKED_OBSERVATION; cohort independence UNKNOWN; B43/C36 flag disagreements and whole-person versus consistent-task selection distinctions persist. No new documentary verification of these datasets. Earlier 107-participant/642-task evidence unchanged: 13 dependent H-favoring point comparisons,12 above a provisional 0.01; hierarchical marginal delta 0.0085115745 below threshold. No new human-behavior or normative conclusions; dignity is not inferred from generosity or fit. Same-assistant critical/verification passes, not independent review.

## Historical registers
The immediately preceding STATUS and BACKLOG are preserved byte-for-byte at [status archive](STATUS-before-MFT020-IVB-RC1-Q2.md) and [backlog archive](BACKLOG-before-MFT020-IVB-RC1-Q2.md). All older archives remain. This register updates present dispositions without rewriting historical reports or failures.
