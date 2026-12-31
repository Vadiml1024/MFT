# IV-A2 — Observation-model audit
Source: [structural results](results/iv-a-structural.json), [label results](results/iv-a-labels.json), [provenance](iv-a-provenance.md). Successful runs 53033646306 (22ac2febb909c80176aacf4ee5854635596d7ae3) and 53033902766 (e2d628864b6d44cb476a279a90dd3012cd32f817).

| Quantity | A | B |
|---|---:|---:|
| Participants / tasks | 243 / 1701 | 168 / 1176 |
| Missing IDs / duplicate ID-rank rows | 0 / 0 | 0 / 0 |
| Participants not having seven records | 0 | 0 |
| Rank storage | 1–7 coded | 1,2,5,10,20,50,100 numeric |
| Missing crossover / switch | 0 / 0 | 1 / 1 |
| Switch=0 (once or less) | 1510 | 1072 |
| Switch=1 (multiple) | 191 | 103 |

A's raw-rank check flagged all 243 against the numeric grid; this is a coding mismatch, not failed task uniqueness. Stata dictionary proves mapping 1→1, 2→2, 3→5, 4→10, 5→20, 6→50, 7→100; each group contains seven unique codes. A ID and id bijective within file. B subject/task join complete with 168 unique subject IDs, no unmatched or duplicated subject IDs and no mismatches in 22 selected IND-COL fields (1176 task rows); no between-source linkage. Both order dictionaries: 0 descending, 1 ascending. Both switch dictionaries confirm interpretation. The missing crossover and missing switch in B need joint-row verification; do not assume same row or same participant from marginal counts.

Both deposits support exactly 0,10,30,...,170,190. This is **not** Booysen 2018's first-B lower-bound coding. Related thesis documents a 180-to-0 Rand self offer in 20 increments versus R160 to recipient, midpoint crossover (e.g. 170), all-A 0 and all-B 190, first switch if multiple. The old likelihood cannot be passed raw values unchanged. Conditional on source-specific confirmation of that instrument and midpoint rule, latent threshold T in Rand has categories 0: (-∞,0), m=10,30,...,170: [m-10,m+10), 190: [180,∞). Thus the original eleven interval probabilities are reusable with relabeling, not a reconstruction of choices or equivalent evidence of identical incentives. Full A/B source-specific outcome semantics still not proven by code values alone; both remain conditional, no fitting until sign-off. If any endpoint differs, block rather than guess.

Eligibility: only documented consistent (switch=0), nonmissing crossover, valid rank and ID; report attrition by reason and participant, complete-case participant sensitivity, no whole-subject elimination in primary. From margins A has 1510 such candidate tasks; B at most 1072, at least 1071 before other gates. A's original analytical exclusions and B's missing-value/extra inconsistency flag semantics remain open; do not substitute MFT's selection for original authors' analysis. Missingness is not zero generosity. No binary trials synthesized. No cross-dataset score pooling.
