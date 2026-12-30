# MFT-020 I — Static data and source-script audit

30 December 2026. **Actual acquired-data structure was checked; no behavioral model was fitted.** Evidence: [completed run 52739779569](https://github.com/Vadiml1024/MFT/actions/runs/52739779569), job 163229791874, source snapshot `711ac6c756acc4577c3a44111c8728a5fbb773de`. Both provider file hashes matched the first successful acquisition. [execution-record.json](execution-record.json) preserves selected verified outputs, not a byte-for-byte full log. Attribution: Frederik Booysen (2018), Mendeley Data V2, [10.17632/k2pj67kvzf.2](https://doi.org/10.17632/k2pj67kvzf.2), CC BY 4.0; related [PLOS article](https://doi.org/10.1371/journal.pone.0196175).

## Verified structure and sample flow

The file contains 791 task records, 55 fields and 113 participants. Each `sid` occurs seven times; original `id` and `sid` are one-to-one. `pid` is unique for each of the 791 rows. Holding out `pid` would therefore hold out tasks, not participants. No participant identifiers or row records were printed.

`sub_sample_1 == 1` selects exactly the rows with `task_switch == 0`: 642 tasks from 107 participants. There are 149 multiple-switch tasks. All 22 `task_zero == 1` records are retained and have `crossover_2 == 0`. Another 44 retained tasks also have `crossover_2 == 0` but are not flagged `task_zero`. These are data-audit results, now distinguished from the same counts previously only reported in the article. Removing every zero would conflate two response types and change the source sample.

`crossover_2` has grid 0,20,...,180 and is labelled a lower bound. `crossover_1` has grid 0,10,30,...,190 and is labelled a midpoint. The deposited analysis script uses **crossover_2**, agreeing with the article's first-B definition. There is no discovered outcome-column discrepancy; the need is to avoid silently using the other column. A midpoint of 190 does not demonstrate a measured willingness of exactly R190. Endpoint observations remain censored under a latent-threshold model.

## Codebook findings that change the analysis plan

- `sd_distance == 6` means **do not know where person lives**, not greater geographic distance than another country. Treat it as unknown/context category, never maximum distance or an interval score of six.
- `payment` is coded **1=no, 2=yes**, not the 0/1 coding used by some switching flags. Retain the source codebook and explicit categorical conversion.
- `sd_know` uses six unequal duration bins (<1 year, 1–2, 2–3, 3–5, 5–10, >10); the last bin is open-ended. It does not supply exact months for MDMI.
- `sd_comm` ranges from daily to no contact in eight ordered, unequal-frequency categories. It is not the six-domain activity count in MDMI v0.1.
- The 10-level `sd_psych` field measures reported emotional/psychological closeness. Its direction/end labels must be checked against the recipient questionnaire before index coding is frozen; numeric levels alone are not interval/ratio evidence.
- Physical missingness was zero in these four fields, yet the explicit unknown proximity category proves that zero physical missingness is not complete substantive information.

## Original script inspection, not execution

The complete deposited 114-line `.do` source was printed in the completed audit and inspected. It uses `crossover_2`, `sub_sample_1 == 1`, relationship contrasts and their interaction with the precomputed `closeness` MCA index. OLS commands explicitly include `robust cluster(sid)`. `sqreg` commands specify quantiles .25, .50, .75 and 1000 replications, without an explicit cluster option or seed in the deposited source. Do not claim that its quantile uncertainty is participant-clustered merely because the OLS uncertainty is. Reproduce the original choices separately from any improved cluster-aware sensitivity analysis; native Stata execution and package/version matching remain outstanding.

The source controls for `subject_switch` and `subject_zero`, computed from the participant's responses across tasks. These can be retained when reproducing the original explanatory analysis, but **must not be predictors for the primary unseen-participant task-prediction estimand**: those flags require outcomes unavailable before prediction. Task flags may determine observed outcome category or eligibility; they are not ex ante predictor features. This is a proposed leakage safeguard, not an accusation that the original explanatory paper attempted held-out prediction.

The deposited script begins with analysis rather than data import or MCA construction and does not contain a random seed. It therefore is not a complete raw-questionnaire-to-results build. Preserve the supplied index for faithful reproduction; do not silently treat it as a training-only measurement transformation. The initial acquisition command-count scanner missed `xi:`-prefixed regressions, so its counts are not a complete analysis inventory.

## Scope and next gate

These checks confirm accessibility, grouping, coding and sample flow. They do not reproduce coefficient estimates, test attenuation families, establish causality or validate MFT. The release has summarized crossovers rather than a documented ten-choice sequence for each task. Original choice order and some preprocessing provenance remain unresolved. The next authorized tranche should freeze the outcome mapping and retrospective protocol, then reproduce source analyses and perform matched participant-held-out comparisons. No original data were modified or republished.
