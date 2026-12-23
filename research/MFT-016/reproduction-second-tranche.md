# Historical reproduction — second tranche
Frozen source ebeb8e626d6ebc8a21a381dbf131b63d3e504ccb. Actual V8 execution via Function; not native Node/Python execution. Console captured; filesystem calls substituted by in-memory callbacks for three scripts; imports removed, ledger dependency concatenated. Runtime version not exposed. Exact JSON.stringify equality to stored JSON confirmed for ten audits:
| audit | checks or other metric | result |
|---|---:|---|
| axiomatic_consistency | 5626 assertions | exact |
| moral_debt | 3373 checks | exact |
| moral_distance/mft003 | 31 checks | exact |
| love_sacrifice | 586 checks | exact |
| moral_waves | 0 energy violations; step halving error 5.040412531798211e-14 | exact |
| moral_interference | 88 checks | exact |
| moral_capital | 9186 checks | exact |
| artificial_societies | 230406 checks | exact |
| moral_frontier | 2115 checks | exact |
| moral_emergence | 2821 checks | exact |
Also reran MFT-012 (1458/8748), MFT-013A (648/5192), MFT-013B (1728/6152), MFT-014 (2304/18514), MFT-015 (22592/10188 comparisons), MFT-016 first tranche (596977/347202 comparisons). Observed outputs agree with previously reported figures; full field-by-field automated comparison not performed for these six. MFT-013 modules executed after removing export keywords, wrappers not run. Correlated false evidence passes and misclassified permission reproduced. MFT-012 nearWinFarLoss=153; unrestricted welfare blocked selections=1458 in deliberately stipulated fixtures. No independent reviewer. Native Node wrapper and Python crosschecks remain outstanding except prior MFT-015 run as recorded in first tranche. Distance compare.mjs and crosscheck scripts not run. No empirical evidence.
