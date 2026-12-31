# MFT-020 III-C3 — hierarchical comparison preparation
31 December 2026. PI authorized merge of PR 43 and continuation. Source main 7dfee50e7b9bc5a27a431e1b11ddb854c3566b9b. Prior C1/C2 integrated as provisional research; independent review and original-study discrepancy remain open.

## Model
For participant i and task j, latent threshold location is b + z_ij gamma + A W_n(d_ij;r) + u_i, where u_i ~ Normal(0,tau²), n=1 (H) or 2 (L), and conditional logistic scale s. Preserve II's eleven outcome categories, rank coordinate, eligible tasks, shared controls and bounds. Compare matched random-intercept models, not participant-specific fitted test effects. Random slopes deferred.

Training objective: negative sum of log integrated participant joint likelihoods divided by number of training participants, with each participant's joint log likelihood divided by its task count before averaging, plus the same .01 ridge on shared linear slopes. Integrate the joint product before dividing its log by task count. This is a participant-balanced composite estimation criterion, not ordinary marginal maximum likelihood. Evaluate held-out marginal task probabilities integrating the prior random effect without conditioning on any held-out outcomes. Joint participant predictive score is secondary, not directly comparable to task score.

Proposed quadrature: Gauss-Hermite 32 nodes, check 64 and 128 nodes at fitted parameters and refit at higher resolution if tolerance fails; logsumexp for integration. Include tau=0 nested check, artificial normalization and finite-difference derivative checks, multiple starts, projected gradient diagnostics. Exact quadrature tolerances, tau bounds, starts and failure rules must be frozen before empirical fitting. Use five grouped folds seed 2020, original nonhierarchical pair as control. Report both hierarchical scores and paired L-H difference, no new confidence interval unless separately frozen. No test-person adaptation, raw rows or IDs published. Recheck source hashes and privacy boundary. No new recruitment, spending, baseline change or external review claim.

This is preparation only; no implementation or empirical execution yet.
