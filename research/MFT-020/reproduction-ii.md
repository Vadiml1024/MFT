# MFT-020 II — execution, archive and reproducibility

30 December 2026. All review/checking was performed within this assistant session. No independently operating external reviewer, native Stata replication or new human study is claimed.

## Actual completed execution

Run [52747600096](https://github.com/Vadiml1024/MFT/actions/runs/52747600096), job 163256169492, executed the frozen source at `d3e8bb9263805ff4f4e0a34857cefac04969ab0c` on a standard public Ubuntu 24.04 runner. Python 3.12.3; NumPy 2.1.3; pandas 2.2.3; SciPy 1.15.3; statsmodels 0.14.6. `requirements-ii.txt` records the installed package versions. BLAS/OpenMP thread variables were 1. Wheels were installed without persistent cache. Package and operating-system binary hashes were not fully locked; cross-platform bitwise equality is not guaranteed.

Eleven inherited unit tests and 561 artificial assertions passed. Additional checks compare interval probabilities with a separate standard-library implementation, central-difference derivatives, normalization and toy optimizers. The empirical pipeline verifies provider licence/version, frozen data/script bytes, source shape, eligibility, category supports and participant separation. No empirical analysis ran in the network-blocked local container; local software/output checks are distinct from the actual public-runner empirical execution.

Prior run [52747537285](https://github.com/Vadiml1024/MFT/actions/runs/52747537285), snapshot `c8e469f8016072e47c0ab7b7809296f03a19a838`, failed because the unittest shell command used a wrong relative virtual-environment path. Exit 127 preceded empirical fitting; its artifact contained only the environment. The workflow path correction did not alter model source or protocol. The failure is retained.

## Exact, durable aggregate output

The executed result JSON is 127,605 bytes, SHA-256 `0aeacb4c55fe9d5374e3cb6ac587aecd7e5c32cd6082bd5303d2ddef435a4a63`. Its complete contents are losslessly archived in git as four numbered base64/XZ parts in `results/`. Uploaded Git blob hashes were checked against the local archive. Restore and verify without network access:

```sh
python research/MFT-020/decode_results_ii.py
```

The decoder checks each part, compressed size, full output hash and core arithmetic, including a separate standard-library recomputation of the bootstrap interval. It writes `research/MFT-020/results/empirical-ii-results.json`, refusing to overwrite a different file. The archive retains all 65 fitted parameter vectors/diagnostics, fourteen translated OLS results, twelve quantile point fits, category masses, alternative score summaries and all 199 bootstrap differences. There are no participant records. Individual bootstrap-model coefficients and separate draw manifests are not archived; the reproducible seed/pipeline and all replicate contrasts are retained.

The original Actions artifact is ID 18239657957, ZIP SHA-256 `699c39b7ca04def07313e5780f2b82c9613a533f1ba3ac2ee063f94e93aaea4b`, with the JSON plus package-version record. Its 30-day expiry is 29 January 2027; the git archive does not rely on that artifact remaining accessible. `execution-ii.json` is a labelled summary, not a byte-exact workflow log.

## Re-run the frozen scientific analysis

From the repository root, in an environment permitted to retrieve the public provider files:

```sh
python3.12 -m venv .venv
PY="$(pwd)/.venv/bin/python"
"$PY" -m pip install --only-binary=:all: -r research/MFT-020/requirements-ii.txt
(cd research/MFT-020 && "$PY" -m unittest -v test_observation_model.py)
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "$PY" research/MFT-020/empirical_ii.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "$PY" research/MFT-020/empirical_ii.py --run
```

This processes existing public data within the documented approval scope, not new studies or expanded use. The historical docstring's `--self-test` flag is not implemented: invoke the source with no flags for artificial checks. `--run` requires the committed protocol beside the source and writes `empirical-ii-results.json` in the working directory. On rerun timestamps/snapshot metadata can differ: verify source/protocol/provider hashes, then compare scientific fields and runtime-specific numerical differences without replacing the archived original.

Source SHA-256 `414067617f6c9f41d51365c02daa24f6c09871412f71d96b53f554b547751f87`; Git blob `5997d2e8dc52efb76d05f52c34462d702015dbac`. Protocol SHA-256 `f44664698240852db58713edfa3415795e1a59e64fa3672993c4125ffe9fe938`, committed before fits at `410542217eb1124a7edaa9f21abcf09059328b84`.

## Blank source instruments

Run 52746445329 retrieved publisher S1/S2 DOCX and XML tables before fitting. S1 DOCX hash `c3952b7f9e6b3c9beaae47484dce616ccdad78593903f352d45b6285e019ffa7`; S2 `c225e307115a8b0ab99e925b948fe41e8545d3c5d3ddbc60005295b8bfbd2219`. Heading-only extraction was recorded as incomplete. Post-fit run 52748940929 extracted embedded images: S1 PNG hash `007e1b57ac19ec0ae8a7c0582d5b08a1792b265f3686fe8be092c9a909b2281e`; S2 EMF `d60e01212c5d00ac7c05828297aeb3f7f458dd1416f94a8f10e4b946f085c1f8`. S2 was rendered with Inkscape and visually inspected without OCR. This resolves endpoint wording, not scale validity. No post-fit recoding or refitting occurred.

## Limits

Source selection, a single sample, fixed grouped split/penalty/supports, finite bootstrap and assumed threshold likelihood limit inference. Rank is ordinal. No hierarchical random effects or additional cohort is included. Source OLS strict publication agreement failed; native Stata and original quantile-bootstrap/MCA reproduction remain unresolved. Mathematical equivalence, ethical bridges and earlier objections remain. Artifact integrity, software tests and same-session crosschecks do not establish normative truth, independent replication or MFT-wide empirical validation.
