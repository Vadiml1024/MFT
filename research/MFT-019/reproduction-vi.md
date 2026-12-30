# Reproducibility VI — execution and provenance
Snapshot 5307b19840a017bba415bc3383a37bbe49a46990. 2026-12-30. Same-session checks, no external reviewer. The source blobs were fetched from the pinned snapshot. No historical records overwritten.

| Source | Source blob | Stored result blob | Rerun |
|---|---|---|---|
| metrology.py | 5d90a6985fe022cb35f3b4824ea7428da7b5fbc2 | 739282e8a85584b0374a3d22399cad07d1e267a8 | Exact file hash |
| recovery.py | 374259de3629c0b58862f03d8dbab6ac5310f41f | 58090547d44a5a42813a86eb8a02a48f9dcbf9bb | Exact hash after exponent-format normalization |
| profile-audit.mjs | 11aebb605e7b6b9f1271f0201ffe094e629261b2 | 676dd1cc87ba976c5ec489ae7a21370fec542079 | Exact JSON value serialization |
| conjoint-noise-audit.mjs | 4cd7cb24da5b86eab5be6d5a106225369af1d9eb | d261f34ef1c86d7dfc1993698c2ca9b0ec95ba9e | Exact JSON value serialization |
| comparison-audit.mjs | 4fbdf67f3d5b93fa61b426f739107c7c0cd1f07d | dbd406190635f172c6b0cf582b65eaa1aef32b34 | Exact JSON value serialization |

Python environment: Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0], NumPy 2.3.5, SciPy 1.17.0. Transcribed fetched sources into container; git hash-object verified both match repository blobs exactly. Commands executed: python metrology.py > metrology-rerun.json; OPENBLAS_NUM_THREADS=1 python recovery.py > recovery-rerun.json. Metrology output blob matched. Recovery raw blob 8d11b9d0af231e825b108fba118f2941fe8960a1 (4096 bytes); stored file 4095 bytes. Python regex re.sub(rb'e-0([0-9])',rb'e-\\1',raw) removed one leading zero in e-08, giving exact stored blob 58090547d44a5a42813a86eb8a02a48f9dcbf9bb. No numerical change. Metrology SHA256 010f63bdfca50f20067b22a309504c062fee48ceb72cafa6ed5d75fbabc98f01; raw recovery SHA256 b1a3a72f3443fbd351bd245d402d5e66899c697f77bca19ab303c9ea2ec9c8cd. 360 fits, all converged, 50 boundary hits reproduced.

For three JS files, source inspected and blob checked. Executed fetched audit function in V8 by replacing only trailing console.log(JSON.stringify(audit(),null,2)); with return audit(); using new Function; compared JSON.stringify(actual) to JSON.stringify(JSON.parse(stored)). All three comparisons true (includes all fit records, summaries, seeds and stored numerical values). Runtime version not exposed. Native Node rerun not performed, no byte-for-byte raw output comparison claimed. Commands for native follow-up are node profile-audit.mjs, node conjoint-noise-audit.mjs and node comparison-audit.mjs. Historical version discrepancies in binomial check remain documented. Complete historical raw observations, provenance and external replication not established.

Browser test: python browser-check.py. Chromium 144.0.7559.96, viewport 320x750. Initial file:/// navigation blocked by admin; revised harness uses set_content with exact local HTML source; no claim direct file launch passed. Result:
```json
{"chromium":"144.0.7559.96","viewport":[320,750],"checks":"all assertions passed","requests":0,"external_requests":0,"page_errors":[],"empirical_observations":0}
```
Browser and source hashes verified in tranche report. No external verification.
