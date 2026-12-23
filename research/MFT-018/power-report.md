# MFT-018D — Clustered Monte Carlo sensitivity
Native execution: OPENBLAS_NUM_THREADS=1 python power.py > power-results.json. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0; seed 18024. 2400 synthetic datasets, 4800 fits; 100 replicates per cell, 8 binary decisions per participant; half participants held out. Two fixed exponents, free amplitude and radius, common cost coefficient and logistic noise scale. True amplitude 3, radius .35; uniform distance [0,1], cost [0,4]. Error SD .15 clipped to [0,1]; distortion x=d²; heterogeneous lognormal amplitude SD .55 on log scale, mean 3. Paired held-out participant mean loss difference (hyperbolic minus Lorentzian), two-sided 95% t intervals conditional on trained fits.
## Actual outcomes
Each row: n, condition, generating exponent, mean gap, counts significantly favoring MFT/hyperbolic (out of 100), counts exceeding practical threshold +/−.01 with interval.
```
100 clean 1 -.00390 0 18 0 0
100 clean 2 .00454 14 0 0 0
100 error 1 -.00235 0 7 0 0
100 error 2 .00546 19 0 0 0
100 distorted 1 -.00790 0 44 0 3
100 distorted 2 -.00639 0 23 0 1
100 heterogeneity 1 -.00226 1 11 0 0
100 heterogeneity 2 .00467 19 0 0 0
400 clean 1 -.00284 0 31 0 0
400 clean 2 .00525 52 0 0 0
400 error 1 -.00113 0 11 0 0
400 error 2 .00448 48 0 0 0
400 distorted 1 -.00732 0 93 0 0
400 distorted 2 -.00557 0 54 0 0
400 heterogeneity 1 -.00158 1 19 0 0
400 heterogeneity 2 .00465 48 0 0 0
1600 clean 1 -.00274 0 82 0 0
1600 clean 2 .00556 98 0 0 0
1600 error 1 -.00091 0 22 0 0
1600 error 2 .00427 95 0 0 0
1600 distorted 1 -.00707 0 100 0 0
1600 distorted 2 -.00545 0 100 0 0
1600 heterogeneity 1 -.00192 0 63 0 0
1600 heterogeneity 2 .00476 98 0 0 0
```
## Findings
Distorted Lorentzian generator is exactly hyperbolic in measured coordinate; assertion passed. More observations do not resolve structural nonidentification. Clean discrimination at n=1600 is 98/100 and 82/100 respectively; not a universal sample size. No clean interval established advantage beyond .01 nats; practical threshold remains provisional. Random error especially reduces hyperbolic-generator discrimination (82 to 22 at n=1600). No human observations or normative validation.
## Limitations and gates
Director selected scenario values without empirical estimates; only two rival models, one radius/amplitude, one split, one optimizer start; no general calibration, ordered crossover likelihood, null-size audit, site effects or independent reproduction. 100 repetitions give Monte Carlo standard errors up to .05; conditional t intervals not proof of unconditional coverage. Actual E1 power requires compatible measurement and pilot information, broader model suite, prespecified falsification rule and ethics approval. Full raw output generated locally, SHA256 d04a1ec45852360fb1c932f961c522c1f7ad162980cde03afaf15b45e0cb9629; source SHA256 806ffc6d60e62dbd9681bcba3054afdd040c09ae36bc8020f492cb7bba34b8bd. Remote byte comparison pending. Prior historical audit outstanding; V0.6 unchanged; no merge. PI recommendation: proceed to E1 readiness protocol and independent measurement specification while empirical acquisition remains blocked.
