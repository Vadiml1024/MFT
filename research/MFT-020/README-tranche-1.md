# MFT-020 — Empirical Identification and Falsification of Moral Distance

## Tranche I: public data acquired; behavioral analysis not yet authorized or executed

30 December 2026. **MFT V0.8 is unchanged.** Booysen V2 data and analysis source were acquired and hashed in completed public-runner executions. The 791-task, 113-participant release was inspected; source-compatible sample flow is 642 tasks from 107 participants. These are provenance/structure findings, not evidence that MFT predicts behavior better than its rivals. No participant rows are in this repository. No new human study, model fitting, baseline change or merge has been performed.

| Requested deliverable | Current artifact and scope |
|---|---|
| Research brief | [MFT-020 brief](../briefs/MFT-020.md), proposed programme with approval gates |
| Discovery, provenance and literature | [Source packet](discovery-and-provenance.md), scoped primary-source review and alternatives |
| Data dictionary/source compatibility | [Static audit](static-audit.md), actual grouping, coding and exclusions; source .do inspected, not executed |
| Retrospective protocol, models and falsification | [Draft protocol](retrospective-protocol.md), not frozen or preregistered; optimizer/inference details remain gates |
| Reproducible implementations | [Acquisition](acquire_public.py), [static inspector](inspect_protocol.py), [observation contracts](observation_model.py), [tests](test_observation_model.py); no estimator claimed |
| Actual execution and verification | [Record](execution-record.json), [local failure](acquisition-local.json), [test output](observation-tests.txt); failures retained |
| MDMI recommendations / pilot and ethics | [Measurement packet](measurement-and-pilot.md), not approval or a complete institution-specific application |
| Critical review / objections / PI decision | [Review and decision](review-and-decision.md), same-session perspectives, not independent reviewers |
| Working paper | [WP020](../working_papers/MFT-020.md), provisional tranche-I consolidation |
| Status and integration | [Research status](../STATUS.md); research branch/PR only until explicit PI merge authorization |

## Reproduction within the approved preparation scope

Use Python 3.12 with pandas 2.2.3 and NumPy 2.1.3 for the recorded Stata-reading environment. The actual dependency installation is recorded in workflow logs; transitive dependencies were not fully hash-locked. The basic observation tests use only the standard library and also passed on local Python 3.13.5.

```sh
python -m pip install pandas==2.2.3 numpy==2.1.3
python research/MFT-020/acquire_public.py --dataset k2pj67kvzf --version 2
python research/MFT-020/inspect_protocol.py
(cd research/MFT-020 && python -m unittest -v test_observation_model.py)
```

Acquisition obtains public provider bytes in memory and prints metadata/schema, never participant records. The inspector requires the frozen raw-file hashes and displays public analysis source without executing it. Recheck licence/privacy/provider schema before reuse; these are bounded research scripts, not a hardened general data-ingestion service. No original raw records are included in this branch or download packet. The completed cloud runs establish actual access even though local DNS failed.

The workflow is now **manual dispatch only**, with no scheduled or push-triggered acquisition. Completed runs: 52737442110 (embedded-file parser failure), 52739019871 (acquisition success), 52739522311 (JSON key failure), 52739779569 (static inspection success). The JSON record is a labelled summary/excerpt, not a byte-exact archive of all logs.

## Next decision

PI authorization is needed separately for PR #40 integration and MFT-020's bounded retrospective secondary analysis. Finalize questionnaire mapping, secondary-use/privacy determination, optimizer/inference settings and a frozen protocol before fitting. Preserve matched information, participant holdout, all negative results and nonidentification. New recruitment and baseline promotion are not part of that proposed authorization.
