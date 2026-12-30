# MFT-020 — Empirical Identification and Falsification of Moral Distance

## Current checkpoint: Tranche II, 30 December 2026

The PI authorized integration of PRs #40 and #41; both are merged. A bounded retrospective behavioral analysis has now executed on public Booysen V2 observations. The new results are on `research/mft-020-tranche-2` for separate PI review, not automatically merged. **MFT V0.8 remains unchanged.** No new participants or raw-record publication.

**Main result:** on 642 selected tasks from 107 people, held-out Lorentzian rank loss exceeds hyperbolic rank loss by 0.011278888 nats/task; approximate 199-full-refit participant-bootstrap interval [0.004047319,0.020476818]. This is adverse to Lorentzian superiority in the frozen pipeline, not global MFT falsification. Free-exponent bounds and publication-reproduction discrepancies are explicitly retained.

| Artifact | Scope |
|---|---|
| [Working Paper 020, Tranche II](../working_papers/MFT-020-tranche-2.md) | Empirical results, negative findings, interpretations and limits |
| [Authorization / secondary-use assessment](tranche-2-authorization.md) | PI decision, actual merges, operational boundaries; not IRB/legal approval |
| [Frozen retrospective protocol](protocol-ii-frozen.md) | Committed before fitting; not externally preregistered |
| [Empirical implementation](empirical_ii.py) | Matched censored likelihood, source translation, group holdout and full-refit bootstrap |
| [Execution record](execution-ii.json) | Actual run IDs, source/output hashes and retained failed attempt |
| [Reproduction instructions](reproduction-ii.md) | Environment, commands and scope |
| [Archive decoder](decode_results_ii.py) | Restores exact full aggregate JSON from four lossless parts under results/ |
| [Critical review / PI decision](review-ii.md) | Same-session review; open objections and requested integration decision |
| [Original Tranche I README](README-tranche-1.md) | Exact historical preparation checkpoint, not current authorization status |

Restore the full recorded aggregate output without network access or empirical data:

```sh
python research/MFT-020/decode_results_ii.py
```

This produces `research/MFT-020/results/empirical-ii-results.json` and checks its SHA-256. It preserves all 65 fitted parameter vectors, diagnostics, translated source analyses, aggregate calibration quantities and 199 bootstrap differences. It contains no participant rows. Follow [reproduction-ii.md](reproduction-ii.md) to rerun fits under the documented scope. The historical docstring's `--self-test` spelling is not an implemented option; run `python empirical_ii.py` with no arguments for artificial checks, or `--run` for the bounded empirical analysis.

Historical acquisition, static audit, MDMI, pilot and ethics-preparation documents remain unchanged. The frozen protocol recorded a source-image wording gap; the post-fit visual check resolved the emotional-scale endpoint documentation without creating a valid ratio scale or changing any fit. New participant-facing research, deployment, expenditure and baseline amendment remain outside authorization.
