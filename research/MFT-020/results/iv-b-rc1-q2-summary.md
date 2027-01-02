# RC1 / RC1-M1 / Q2 — completed bounded studies
2 January 2027. Numerical-only research, not a fitting or empirical-method release.

- RC1: eight artificial resource/orchestration cases passed; one attempt. The original 128 MiB footprint claim remains unestablished because existing mappings exceeded that limit.
- RC1-M1: separately versioned one-case probe at the intended 1 GiB AS ceiling passed, without touching the requested pages. No retrospective alteration of RC1 or Q1.
- Q2: 46 objective+30 control+16 stub-driver checks passed, one attempt per unit. 17 new candidate-objective calls, one legacy-tau objective call, four rejection-path joint calls, zero new reference integrals, optimizer starts, empirical fits or bootstrap replicates.
- Reuse: 2424 Q1 A assertions plus 810 B assertions (17 complete configurations and all reference-tail checks). Exclude one interrupted-row FD component from the combined count; original bytes remain unchanged. New 92 checks yield 3326 unique combined checks, not 3326 new experiments.

New last-row maximum scaled FD discrepancy 9.156871264907573e-10; candidate/reference gradient 2.28684066510805e-14; objective/reference floating difference 0. Complete 18-configuration FD maximum 1.4625539534864072e-8, below 2e-6. All 126 unique FD components covered. Strict-sign variance controls -.05991242754012177 and +16.620141676975404; 24 band/projection, 3 invalid-input and 1 forced-budget controls passed. All eight stub cases behaved as declared; only the valid one reached dummy completion.

Outer process wall/CPU/peakRSS: RC1 4.53s/3.48s/97172 KiB; M1 1.40s/1.39s/97680 KiB; Q2 4.50s/4.71s/127420 KiB. These are different from stage-body measurements and not fit/bootstrap cost forecasts. All actual Q2 workers finished below their declared budgets with no remaining group. Numerical Python 3.13.5/NumPy 2.3.5/SciPy 1.17.0; single-thread numerical-library settings; Linux 6.18.64. run_id/job_id=null for all local experiments.

Pre-execution commits: RC1 a4ff187e654d93440a3a0bf4d86b62e0c97687a0; M1 61d9747d41e39968a1a89d3d49741932489f8aef; Q2 eaf7b4d2e79270f7895482dc04d2278a3229ea2a. Raw Q2 final SHA256 51a58b1816b5e725df5c45c9b516e3d9f607959be257c6bf6b059f505ce21824. Source manifests were committed and remote blobs checked before execution.

Audits: 3500 Q1 saved-byte/coverage/arithmetic checks; 598 scalar cache reassembly checks; 218 new saved-results checks. They perform no model evaluation and are not independent experiments. Original Q1 archive SHA256 53b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7 remains unchanged.

**Still unresolved:** historical Q1 CPU overrun 42.72s vs configured 40s; general/adversarial process containment and aggregate hard-memory enforcement; certified interval error bounds; FD operand archival limitation; PR51 non-minimum fits; parameter recovery, identification, boundary inference and independent external review. Original Q1 remains INCOMPLETE, variance-r1 FAILED, and coarse heat-reference adverse results remain. No human-data or normative conclusions changed.

[Working paper](../../working_papers/MFT-020-tranche-4b-rc1-q2.md) · [Review/objections](../iv-b-rc1-q2-review.md) · [Archive manifest](iv-b-rc1-q2-manifest.json). Candidate NOT_RELEASED_FOR_FITTING. MFT V0.8 and all protected protocols unchanged; proposed empirical amendments remain NOT EFFECTIVE.
