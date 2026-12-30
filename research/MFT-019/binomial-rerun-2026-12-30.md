# MFT-019 V — Exact binomial arithmetic rerun, 2026-12-30
Command: python -c (same math.comb sum as binomial-crosscheck.py; directly executed in container).
Runtime: 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0].
Output: n, critical count, one-sided null tail, exact independent strict-witness power at p=.65,.8,.95 respectively.
```
8 8 0.00390625 3.23534e-05 0.0047223665 0.2919890243
16 14 0.0020904541015625 9.16712e-05 0.043556143 0.8766382546
32 24 0.0035001833457499743 0.0039761012 0.5623231901 0.9999426646
64 43 0.004073451114349284 0.0698062965 0.9848207578 1.0
128 79 0.005045069904719288 0.5289066321 0.9999983285 1.0
```
Matches the earlier stored numerical arithmetic values; earlier stored runtime build time differs (10:25:40). Preserve historical record; this rerun establishes current execution only, not independent historical provenance or reproduction of the entire simulation. Same-session check, not external review.
