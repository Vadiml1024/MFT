# RC1/Q2 preparation — revision 1

Base: 3d1b7a9f0ff4c2551926c71d9cfdbdbdf2c2c8a3 (merged PR53). PI authorized current-cycle preparation, bounded execution and satisfactory integration. No execution in this record.

## Outer archive audit
All six components fetched as base64 from the pinned base, decoded in JS, checked against manifest sizes, reported Git blob IDs and independently calculated SHA-256. All six matched. Concatenation in manifest order: 73548 bytes; SHA256 53b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7 matched. SHA implementation checked against standard abc vector ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad. Internal tar.xz extraction and payload audit remain outstanding; no claim of independent internal verification.

## Static findings
Executed validator at f16ecf02c6a8f41d9409aee6deeb993eca1e2d9d: RES02 measurement scopes differ; EXEC02 finalization follows alarm cancellation; EXEC03 final payload and receipt are separate writes without explicit fsync; CTRL04 prerequisite checks count and passing flags but not exact assertion identity coverage. These are source observations, not fault-injection results. RES01 CPU discrepancy unresolved. Preserve EXEC01 and Q1-01, PLAN01, CTRL01/02/03 and all historical objections.

## Proposed gates
RC1 eight artificial cases: normal, CPU, wall, memory, parent interruption, checkpoint interruption, child failure, duplicate attempt. Preliminary per-child CPU 2s, wall 5s, AS 128MiB; campaign CPU 30s, wall 90s; one attempt per case, no retries. Not frozen; require explicit supervisor/cleanup design and environment capability review before execution.

Q2 conditional on RC1 pass and internal archive audit. Reuse A and 17 complete B configurations only after source/input/environment and assertion identity compatibility review. Recompute final L/v=.16/likelihood row fully (46 assertions), 30 B controls and 16 C assertions; 92 proposed assertions excluding provenance and reference checks. Do not double-count interrupted row. Verify saved reference cache before reuse; otherwise separately budget reference recomputation. Preserve original thresholds and stencil conventions. No fitting, bootstrap, amendment activation or foundational changes. Q1 remains INCOMPLETE; candidate NOT RELEASED.

## Outstanding
Internal archive extraction, raw logs, primary documentation, full role/dependency review, frozen protocols, implementation, execution, results and register updates. This is a preparation record, not a qualification or execution contract.
