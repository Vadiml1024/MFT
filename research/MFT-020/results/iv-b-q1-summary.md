# Q1 numerical qualification — INCOMPLETE; A PASS, B TIMED_OUT, C NOT_RUN
2 January 2027. Explicit PI authorization: "I authorize Q1 execution." Base9af20f097206e4157a6bae77fdbc6e3d9129b013 is merged PR52. Contract commit3d5109c95814ed05beeddb3703d49b7bfc4beb37; executed sourcef16ecf02c6a8f41d9409aee6deeb993eca1e2d9d. Protocol and all source files were committed before execution. Original candidate unchanged; no retry or numerical-source patch after results. This contribution requires separate PI merge approval.

## Actual stage outcomes
| Stage | Actual outcome | Completed numerical work | Withheld work |
|---|---|---|---|
| A | PASS within finite48-case design |48/48cases,96candidate calls,192reference integrals,4423680GLnodes,2424recorded checks all passing | No full-parameter-space accuracy claim |
| B | TIMED_OUT; exit1 in resource log |17/18complete objectives;18rows recorded;120/126FDcomponents;811checks all passing before timeout;120cached reference integrals/4423680GLnodes | Final L/v.16/unweighted objective incomplete; two strict controls,24band/projection checks,3invalid-input and1forced-budget tests NOT RUN |
| C | NOT RUN | No stub injections executed | All8driver-control injections withheld |

B's260counted candidate objective calls include any in-flight call interrupted by the timer; do not describe them all as completed. There were zero model-fitting starts, empirical fits, bootstrap replicates, participant records or new datasets. Scalar reference mode searches locate numerical integration peaks, not model parameters. No GitHub computation run/job exists; both IDs null. No workflow or permission change.

## Numerical evidence and retained adverse check
A maximum candidate/reference log difference4.547473508864641e-13nats, gradient4.023427111339621e-12scaled; final-two heat meshes3.408053221985054e-13scaled. Zero nesting maximum4.547473508864641e-13 (threshold1e-12). Eligible heat/moment agreement7.24654407230403e-13scaled; moment checks only atv>=.01. Exact zero/near-zero cases receive heat-reference checks, not moment confirmation.

Original coarse discrepancy remains in A case29: n7,allc0,means13,s.02,v4; first heat-mesh-pair signed variance difference-2.0731449308364347e-5, scaled3.2196700330013263e-6>2e-6. It is an adverse coarse diagnostic, not one of the passing final criteria. All four signed reference resolutions are archived; thresholds were not relaxed.

B partial maximum FD discrepancy1.4625539534864072e-8scaled; full-objective reference1.4210854715202004e-14nats across17complete configurations; gradient reference4.446815090597413e-14scaled. These partial successes do not cancel the timeout or qualify B. No reported numerical tolerance check failed, but the stage has a fatal timeout exception and Q1 is incomplete.

## Timing and resource-control adverse findings
A:12:39:02.775334–12:39:15.323615UTC; script12.548321s, process15.21s; peak166160KiB; exit0. B:12:39:18.820614–12:39:58.821560UTC; script40.001007s, process42.88s; peak163324KiB; resource logexit1. Python3.13.5/NumPy2.3.5/SciPy1.17.0; single-thread environment. These are small numerical-validation measurements, not fit/bootstrap runtime forecasts.

The surrounding container tool timed out despite the requested allowance for three sequential guarded stages. It interrupted the shell launcher while the existing B child continued under its original guards. B then ended under its40s internal wall timer; no later stage or repeat was started and no Q1 process remained. Raw `stage-status.txt` consequently still says B NOT_RUN. Keep it unchanged; B.json/logs and the separately dated execution.json reconcile the actual TIMED_OUT outcome. The incomplete last B row retains RUNNING inside an enclosing TIMED_OUT record; it is not a successful objective. No B-exit.txt was manufactured.

**CPU resource conformance is NOT ESTABLISHED.** Although the source configured RLIMIT_CPU=(40,40), B resource stderr reports40.49user+2.23system=42.72CPU seconds; its final payload already reports41.947584CPU seconds. Both exceed40. The cause/enforcement or telemetry semantics were not diagnosed. Do not claim a successfully enforced hard CPU cap. The wall stop worked; that does not erase the CPU discrepancy or launcher interruption. No extra resource experiment was run.

## Provenance and interpretation
Seeds20270101/2020; PR50 input/fold hashes matched and every ZIP-manifest entry verified.136subsequent saved-output/hash audit checks passed without numerical-model re-evaluation; audit explicitly retains resource nonconformance. Exact73548-byte archive SHA25653b08c9aac6d97d74c3c9d2dd249a4b86fa3295047f0b3ba7ba4c45ebcf674a7 is permanently stored as six consecutive chunks with [reconstruction instructions](iv-b-q1-archive/README.md) and [outer manifest](iv-b-q1-manifest.json).

Candidate remains NOT RELEASED. PLAN01 controls and CTRL01/02 negative-path tests remain unverified. Positive prerequisite acceptance was exercised before B, not the eight fault injections. PR51 non-minimum counterexamples remain unrepaired by fitting; variance r1 remains FAILED. A/B/C observation gates stay blocked, cohort independence unknown, amendments inactive, V0.8 unchanged. Same-assistant review only. Any follow-on execution needs a separately versioned protocol and explicit PI approval; no automatic continuation of B/C or withheld starts.
