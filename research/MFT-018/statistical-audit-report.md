# MFT-018B/C — Preliminary synthetic statistical audit
Baseline V0.6 unchanged. Main snapshot 9ac01c51b96a5c28b5450f8144ee25b95e3d2882.
Execution: OPENBLAS_NUM_THREADS=1 python statistical-audit.py > results.json. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, seed 18023. Native execution completed; original eight-repetition attempt timed out, so reduced to two repetitions, eight decisions per subject and two optimization starts. 60 datasets, 480 fitted model comparisons, 100 synthetic subjects per dataset, 70/30 participant split. Finite-loss and participant-disjointness assertions passed, as did nonlinear equivalence check. No human observations. Full JSON generated locally, not committed in this tranche; SHA256 196d27ed52430ed2476a5402c598a08d2b756d9e1861281632cef338b730a196. Executed source SHA256 9abfa33c7056bf461969b61d9870093645bd518e13a41fde0f0f5ae9fd57a491; repository source transcribed, byte-level remote comparison pending.
## Lorentzian generator: medians across two repetitions
True A=3,r=.35,p=2.
|Condition|A|r|p|lowest mean held-out loss|
|---|---:|---:|---:|---|
|clean|3.278|.295|2.085|lorentzian|
|measurement error|2.362|.472|3.353|exponential|
|restricted|2.810|1.427|5.111|generalized|
|heterogeneity|2.617|.400|2.189|monotone|
|distorted|2.870|.160|.974|generalized|
|missing|2.911|.357|2.720|generalized|
Clean mean held-out losses: flat .58455, hyperbolic .51202, lorentzian .50597, exponential .50709, gaussian .50809, generalized .50828, monotone .50981, profile .51197. Difference from exponential ~.00112 nats, below provisional .01 threshold. Clean winners for flat/hyperbolic/Lorentzian/exponential/Gaussian generators respectively profile/exponential/Lorentzian/monotone/Gaussian; not reliable selection frequencies.
## Identification
Lorentzian(d,r) = hyperbolic(d²,r²) exactly for positive r. Generalized exponent not coordinate invariant. Restricted support weakens practical identification. Under flat generator radius/exponent have no true finite target. Noise scale normalized to one; cannot claim its recovery. Heterogeneity not separately estimated, dependency/gratitude absent. Profile is a distance-derived indicator proxy, not genuine independent relational covariates. Exponential and Gaussian scales parameterized as half-weight radii here.
## Critical review and verification
Two repetitions inadequate for power, confidence intervals, or general claims about selection. No nested tuning, calibration, clustered uncertainty, multi-site or relationship holdout yet. Two starts do not certify global optimization. Missingness scenario depends on latent distance, not general MNAR. Independent review/reproduction outstanding. Binary likelihood is not the ordered crossover likelihood needed for Booysen data. This is a prototype, not final empirical implementation. Raw dataset access remains blocked; no empirical fitting. Next: larger predeclared Monte Carlo design with clustered paired losses, uncertainty and parameter recovery distributions; ordered-response implementation after schema verification. No change to normative claims or theoretical baseline. PI review required; no merge.
