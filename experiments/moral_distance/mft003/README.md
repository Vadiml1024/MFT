# MFT-003 synthetic identification laboratory
Run `node audit.mjs` (modern Node.js, no packages) and `python crosscheck.py` (standard library). Pure JS audit executed in the available V8 runtime: 31 assertions passed; runtime version not exposed. Node file-writing wrapper not executed. Separate Python 3.13.5 implementation actually executed; captured output included. Its determinants, geometry and two-point recovery agree with JS to displayed precision. It checks formulas, not data. No random seed required, no synthetic respondent sample, no fitted human observations or power estimate.

| Profile (synthetic) | Gaps A,H,I | L1 equal | L2 equal | L2 alternative |
|---|---|---:|---:|---:|
| remote_close | 0.05, 0.1, 0.9 | 0.350000 | 0.523609 | 0.292404 |
| frequent_coworker | 0.7, 0.5, 0.1 | 0.433333 | 0.500000 | 0.608276 |
| one_large_gap | 0, 1, 0 | 0.333333 | 0.577350 | 0.547723 |
| balanced_gaps | 0.5, 0.5, 0.5 | 0.500000 | 0.500000 | 0.500000 |

| Distances | Information determinant | Conditional information for n per trial |
|---|---:|---:|
| 0.35 | 0.000000000 | 0.000000000 |
| 0.3, 0.35, 0.4 | 0.067182246 | 0.005013512 |
| 0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9 | 0.639179904 | 0.024306918 |

Fisher information uses a fixed synthetic logistic model with known amplitude and noise. Conditional information per trial is the Schur complement for n with log radius as nuisance, divided by number of trials. This is a local design diagnostic, not general proof that these distance levels or sample sizes are optimal. All profile names and feature values are illustrative; not universal family/colleague distances.
