# Agent registry and operating protocol

Read [RESEARCH_CHARTER.md](RESEARCH_CHARTER.md) and the approved project brief before every role execution. Use the repository version/commit as a research snapshot, record it in outputs and do not silently substitute different assumptions.

| Role | Instructions | Level 1 status |
|---|---|---|
| DIRECTOR — Research management | [director.md](agents/director.md) | Core |
| LOGOS — Normative philosophy | [logos.md](agents/logos.md) | Core |
| AXIOM — Mathematics | [axiom.md](agents/axiom.md) | Core |
| WAVE — Dynamical systems | [wave.md](agents/wave.md) | On demand |
| PSYCHE — Moral psychology | [psyche.md](agents/psyche.md) | On demand |
| POLIS — Computational society | [polis.md](agents/polis.md) | On demand |
| ARCHIVIST — Literature research | [archivist.md](agents/archivist.md) | Core |
| SOCRATES — Adversarial review | [socrates.md](agents/socrates.md) | Core review pass |
| VERITAS — Independent verification | [veritas.md](agents/veritas.md) | Core review pass |
| EDITOR — Scientific documentation | [editor.md](agents/editor.md) | On demand (DIRECTOR covers initially) |

The initial core consists of DIRECTOR, LOGOS, AXIOM, ARCHIVIST and a review function performed in two separate passes (SOCRATES and VERITAS). Other roles are invoked on demand. No persistent or separately trained AI agents are provisioned.

## Manual operating procedure
1. PI chooses a backlog item and authorizes its scope.
2. DIRECTOR creates a research brief using the template, identifies dependencies and defines stopping/acceptance criteria.
3. ARCHIVIST prepares an evidence packet; specialists work in isolated chats where practical, receiving the brief and relevant sources but not one another's conclusions initially.
4. SOCRATES critiques the resulting drafts. VERITAS attempts independent checks using the original inputs, then audits the draft and objections.
5. Authors revise; unresolved critical objections block acceptance. After two revision cycles, escalate rather than looping indefinitely.
6. DIRECTOR/EDITOR synthesize, preserve disagreements and submit a decision request to the PI.
7. PI accepts, rejects or requests further work. Record the decision; only then update the baseline if authorized.

## Invocation pattern
> Act as [ROLE] for [MFT-ID] in Vadiml1024/MFT. Read RESEARCH_CHARTER.md, AGENTS.md, agents/[role].md and the approved brief. Use the relevant template. Cite the source snapshot and state what you actually checked. Return a draft and explicit limitations. Do not commit or change the authoritative theory unless I specifically authorize it.

Record handoffs in the issue or authorized research files, not private conversation history alone. Use [templates](research/templates/README.md). If an agent cannot retrieve a required file or source, mark the gap; do not invent its contents. Separate role executions are not guaranteed statistical independence.
