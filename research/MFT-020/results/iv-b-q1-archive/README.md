# Exact Q1 execution archive — A passed, B timed out, C not run
2 January 2027. These six files are consecutive binary pieces of one exact tar.xz archive, not separate experiments or transformed numerical summaries. Chunking was used only for connector transfer. Every returned Git blob matched its locally calculated blob hash. Concatenation was checked against the original archive bytes.

Read [summary](../iv-b-q1-summary.md) and [outer manifest](../iv-b-q1-manifest.json). Reconstructed archive:73548bytes; SHA256 `53b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7`.

From repository root, reconstruct and verify without running any numerical model:

```sh
cat research/MFT-020/results/iv-b-q1-archive/archive-part-0[1-6].bin > /tmp/iv-b-q1-results.tar.xz
printf '%s\n' '53b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7  /tmp/iv-b-q1-results.tar.xz' | sha256sum -c -
mkdir -p /tmp/mft-q1-archive
tar -xJf /tmp/iv-b-q1-results.tar.xz -C /tmp/mft-q1-archive
```

The internal `manifest.json` hashes the exact A/B JSON envelopes, progress files, stdout, resource stderr, receipts, attempt locks, raw launcher status, static preflight, execution reconciliation and saved-output audit. Source snapshots are the files pinned by `q1-source-manifest.json` at executed commit `f16ecf02c6a8f41d9409aee6deeb993eca1e2d9d`; the outer manifest pins that source manifest and protocol. Exact PR50 ZIP/manifest inputs were verified before evaluation.

**Read execution.json before interpreting launcher labels.** The surrounding tool timeout interrupted the launcher, leaving raw `stage-status.txt` with B NOT_RUN. B actually executed and its own timer saved TIMED_OUT; resource stderr records exit1. No B-exit.txt was produced. These original files remain untouched. No C process ran. Configured CPU limits were not demonstrated to enforce the40s ceiling; B telemetry exceeds it. All these adverse facts are retained.

A/B results and the saved-output audit are different activities:136 audit checks cover existing bytes/arithmetic only, not a second model execution. An archived audit pass does not establish resource conformance or complete Q1 qualification. Do not execute the launcher again without a new separately authorized protocol.
