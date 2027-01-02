# MFT-020 Q1 — critical assessment and verification record
2 January 2027. Source main9af20f097206e4157a6bae77fdbc6e3d9129b013; executed sourcef16ecf02c6a8f41d9409aee6deeb993eca1e2d9d. DIRECTOR/AXIOM/SOCRATES/VERITAS are passes by the same assistant, not independently staffed researchers or external review. No authors or reviewers contacted.

## Verdict
**Q1 INCOMPLETE; candidate NOT RELEASED.** Stage A passed the complete finite48-case likelihood design. Stage B timed out during its18th objective, after17complete configurations and120/126FDcomponents. Stage C and the later B control tests were not run. No numerical tolerance failure occurred among saved checks, but this is not a full numerical PASS. CPU resource conformance was not established and launcher reporting was interrupted. Stop condition was respected: no rerun, rescue, modified tolerance, larger budget, fitting or bootstrap.

## Performed verification
| Check | Verdict | Scope and evidence |
|---|---|---|
| Authority/base | VERIFIED | Explicit "I authorize Q1 execution"; PR52 merged at9af20f. Merge alone was not execution authority |
| Precommit | VERIFIED | Contract3d5109c9 and complete pinned sourcef16ecf02 preceded12:39:02UTC execution |
| Inputs/candidate | VERIFIED | PR50 ZIP and manifest; exact fixture/fold hashes; unchanged variance candidate83e275a2...; local Git hashes matched precommitted files |
| A likelihood/reference | PASS WITHIN GRID |48/48cases,96candidate calls,192reference integrals,2424recorded passing checks; signed coarse/fine values retained |
| Historical coarse failure | REPRODUCED | Original n7/s.02/v4 coarse heat discrepancy3.21967e-6 remains above2e-6. Final acceptance used predeclared two finest meshes, not post-hoc resolution selection |
| B full objective | INCOMPLETE |17/18complete;811passing check evaluations, then StageTimeout. Last row incomplete,120/126FDcomponents. Partial agreement does not qualify whole stage |
| PLAN01/control assertions | NOT RUN | Two strict controls,24band/projection checks,3invalid inputs and forced-budget rejection after B objectives not reached |
| Driver prerequisite positive path | EXERCISED | B verified A source/protocol/input/status/complete-count/payload receipt before running |
| C negative driver paths | NOT RUN | All8stub fault injections withheld; typed implementation is not tested behavior |
| Wall stopping | OBSERVED WITH ORCHESTRATION FAILURE | B internal40s timer saved TIMED_OUT; process wall42.88s. Surrounding tool timeout interrupted launcher; raw status stale |
| CPU limit | NOT ESTABLISHED / ADVERSE | Code requested40s hard CPU limit; final B payload41.947584s and resource log42.72s exceed40. No proven enforcement or diagnosis |
| Memory | OBSERVED UNDER CEILING | A166160KiB/B163324KiB peak RSS; configured1GiB address limit. Observed usage alone does not demonstrate all enforcement paths |
| Archive and audit | VERIFIED FOR SAVED BYTES | Exact outputs/logs/receipts retained;136saved-output/hash checks, no model rerun; six Git chunks reconstruct exact73548-byte archive |
| Scientific/empirical release | BLOCKED | No fitting, recovery, inference, source-gate release, external review, amendment activation or normative conclusion |

## Updated unresolved objections
| ID | Severity / status | Consequence |
|---|---|---|
| Q1-01 | HIGH, OPEN | B budget exhausted; sixth FD component group and controls incomplete; C withheld. A PASS cannot stand in for all Q1 stages |
| RES01 | CRITICAL FOR EXECUTION CONTROL, OPEN | Reported B CPU exceeds configured40s. Require a separately approved resource-control assessment and defensible telemetry/enforcement interpretation before claiming bounded CPU compliance |
| EXEC01 | HIGH, OPEN | Surrounding tool timeout killed launcher while already-started B continued under original guards. Raw stage-status says B NOT_RUN incorrectly; child payload/log establishes TIMED_OUT. Future orchestration must preserve accurate final dispositions across parent interruption |
| VAR01 | FINITE GRID ADVANCE, BROADER OPEN | Four predeclared reference widths now checked across48cases, final pair/candidate agreement passed. Original coarse failure and failed r1 remain; not universal certified accuracy |
| VAR02/REF01/02 | HIGH, RETAINED | Signed heat cancellation and shared mode/window/libraries/model assumptions remain; floating tail assessments are not interval enclosures |
| REF03 | LIMITATION | Moment identity restricted to v>=.01; zero/near-zero checks compare heat reference and candidate only. Do not claim independent moment confirmation there |
| PLAN01 | OPEN / UNVERIFIED | Physical band specified1e-7 in tau, but endpoint/projection assertions not reached. Prior proposed empirical boundary method unchanged/inactive |
| CTRL01/02 | PARTIAL IMPLEMENTATION, OPEN | Typed errors, attempt locks, source/protocol-linked receipts implemented. B accepted a valid A record. All negative-path injections NOT RUN; old fitting harness remains unmodified |
| CTRL03 | LIMITATION | Read-only files and hashes detect accidental alteration against pinned expectations, not an adversary permitted to rewrite sources and receipts. No security proof |
| BND01/02/03 | RETAINED | Two archived Hfits not minima; other positive slices not optimality certificates; radius unidentified at amplitude0. Q1 performed no fitting |
| BND04/INF01 | RETAINED | Participant/task weighting and joint/marginal targets differ; no established boundary inference, population recovery or interval coverage |
| M01/M02/M03 | BLOCKED | A/B/C instruments, observation coding, exclusions and cohorts unresolved; B43/C36 flag disagreements retained. No documentary reinspection or identity matching here |
| HIST01/02/NORM01 | RETAINED | PR48 discrepancies; PR49 initial90 failures; PR50 rejected starts/boundaries/timeout; failed variance r1; coefficient/Stata/MCA/scoring; dignity/duties and earlier vulnerable-recipient/correlated-evidence/fallback objections |

## Critical synthesis
AXIOM checked the general conditional score/heat algebra, weighted objective assembly and zero-limit interpretation. SOCRATES challenged finite-grid overgeneralization, partial-stage promotion, shared-reference mechanisms and resource claims. VERITAS audited saved outputs, source/input hashes, stage counts, actual logs and archive bytes. These are same-assistant passes. The136audit checks concern existing payloads and arithmetic, not additional numerical-model experiments or independent replication.

The internal wall timer produced an explicit unsuccessful B record. Nevertheless it would be misleading to state that every configured resource guard worked: CPU telemetry contradicts the40s ceiling and the launcher failed to finalize its status. The exact misleading raw status and incomplete row were retained rather than retrospectively rewritten. execution.json is an additive reconciliation. No B-exit.txt or C result was invented.

## Next decision and reviewer questions
Read [paper](../working_papers/MFT-020-tranche-4b-q1.md), [contract](protocol-iv-b-variance-qualification-q1.md), [results](results/iv-b-q1-summary.md), [manifest](results/iv-b-q1-manifest.json) and exact sourcef16ecf02. Questions: are general/near-zero score and tail formulas appropriate? Is cached participant-level assembly equivalent across declared weights? How should process CPU limits be verified in this runtime? How should parent-interruption recovery avoid stale state and unauthorized restart? Which results may be reused with explicit source/protocol lineage in a future separately versioned completion design?

Recommend a separately reviewed resource/orchestration and B/C-completion proposal, not an immediate repeat or a larger time cap. Splitting work into smaller predeclared stages or reducing checkpoint I/O may be considered only before a new execution; neither was tested here. Any changed source invalidates automatic reuse of old prerequisite hashes unless an explicit reviewed compatibility rule is supplied. No follow-on execution is authorized by this report. Keep all18withheld optimizer starts, scale-up, bootstrap and empirical work blocked. Separate PI approval to merge this contribution.
