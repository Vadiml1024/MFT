# Moral Field Theory V0.6 — Research Plan

*From normative geometry to dynamic moral systems*

**MFT V0.6 → V1.0   |   Proposed 18-month program**

**December 2026**

A multidisciplinary research program based on Krzysztof Szczawinski’s “For a new ethical framework” (28 November 2026) and the subsequent development of numerical Moral Field Theory in this project. [1]

## Purpose

Develop a coherent, testable account of how universal human dignity, particular responsibilities, Moral Debt and the propagation of moral concern interact. The project will separate the ethics of what people ought to do from the science of what they actually do and from the institutional conditions that enable care.

## Central research question

Under what conditions can free individuals, acting through differentiated but bounded moral fields, generate sustainable cooperation and protection for every person, including those with weak support networks?

| Research stream | Principal output |
| --- | --- |
| Foundations | Five-axiom specification, explicit duty rules and a casebook. |
| Moral metrology | Identifiable parameters, measures and tested static models. |
| Dynamic field mechanics | Comparison of wave, diffusion and relaxation models. |
| Social organization | Reproducible agent-based simulations and institutional tests. |
| Synthesis | MFT V1.0 specification, data/code and limitations report. |

## Standard of success

A successful program may validate, revise or reject individual MFT hypotheses. It must not infer moral truth from popularity, treat people as numerical assets, or interpret a physical analogy as evidence of a physical moral force.

Planning assumption: a small interdisciplinary team, adult volunteer studies and simulation-first development. Staffing, financing, dates and sample sizes require approval; no studies have yet been conducted.

## 01 — Axioms and normative architecture

Retain the five axioms of V0.5. V0.6 adds a descriptive dynamic layer rather than a sixth moral axiom. Treat the rules below as proposed interpretations to be tested for logical coherence, not deductions from physics.

| Axiom | Operational research interpretation |
| --- | --- |
| I. Dignity and sovereignty | Equal dignity of recognized persons; universal protection against wrongful harm and instrumentalization. |
| II. Positional responsibility | Particular care claims arise from relationships, dependency and entrusted roles. |
| III. Causality and memory | Generosity, promises and wrongdoing create distinct historical responsibilities. |
| IV. Responsible freedom | Distinguish required, forbidden, permissible and beyond-duty actions; capacity constrains what may be demanded. |
| V. Continuity and moral order | Evaluate coverage of essential needs, cooperation, autonomy and intergenerational stewardship. |

### Work package 1 — Resolve normative conflicts

Build an explicit decision protocol: (1) establish feasible alternatives and role; (2) screen for rights violations and justified exceptions; (3) resolve essential and ordinary binding duties; (4) compare discretionary benefits without making optimization compulsory. If rights conflict without an admissible option, record a tragic or unresolved case and its moral remainder.

Test emergency redirection, causal responsibility, bodily sovereignty, parental sacrifice and fair allocation under identical facts but different roles. Compare absolute constraints with defeasible duties. Document all supplementary assumptions, including the scope of consent and authority.

### Acceptance criteria

A machine-readable decision table must classify all benchmark cases or explicitly identify unresolved premises. Independent reviewers must be able to reproduce the classifications from the stated rules. A change in private affection or debt must never, by itself, reduce another person’s basic protection against wrongful harm.

Intellectual anchors: special obligations, doing versus allowing harm and double effect [2–4]. These debates inform the framework but do not validate its conclusions.

## 02 — Static field and ethical metrology

### Work package 2 — Identify the simplest adequate field

For distinct individuals i and j, retain the consolidated V0.5 reference equation. Reciprocity, attachment and durable commitments enter relational distance rather than independent attraction multipliers.

```text
Oᵢⱼ = (1 + βDᵢⱼ) / [1 + (dᵢⱼ/r)²] + δQᵢⱼ/(Q₀ + Qᵢⱼ)
```

Normalize Oᵢᵢ = 1 MOU. D is particular dependency, not general urgency; Q is outstanding gratitude debt. Distance d and radius r share a dimensionless scale. Geography affects access and effectiveness; temporal discounting, if justified, applies only to specified discretionary benefits.

| Quantity | Definition / measurement plan |
| --- | --- |
| MOU | Relative positive obligation; independently elicit distance and compare assistance choices. Not intrinsic worth. |
| MDU | Qualifying unreciprocated generosity; calibrate receipt, repayment and forgiveness separately. |
| LBU | Additional life-serving benefit or loss; start with domain-specific measures. No forced equivalence between health and autonomy. |
| EVU | Obligation-weighted expected net benefit in a comparable domain; otherwise use a vector. |
| Care units | Actual delivered assistance (e.g., hours/week); compare with needs in identical units. |

### Candidate models and identification

```text
wₙ(d) = 1 / [1 + |d/r|ⁿ]
```

Compare n = 1, n = 2, free n, exponential, flat and flexible monotone alternatives. Fix a distance anchor or radius before estimation to avoid scale non-identifiability. Estimate debt saturation against linear and no-debt alternatives; normalize self-weight consistently. Use separate measurements of closeness, trust, need and perceived debt.

For admissible actions, assess ΔEᵢ = Σⱼ Oᵢⱼ E[ΔBⱼ] relative to a common baseline; include actor losses and effects on dependents. Binding duties remain constraints. The study estimates subjective weights, not the normative parameters by fiat.

Gate: retain a parameter only if it is identifiable, improves held-out prediction and has a distinct conceptual interpretation. [5, 6]

## 03 — Wave mechanics and moral propagation

### Work package 3 — Test the wave hypothesis

For a specified moral event, let u(t) be the vector of deviations in subjective concern across a measured social network. Let L be the weighted graph Laplacian, initially on a symmetric communication graph. Normative obligations remain separate from this signal.

```text
u″ + 2γu′ + ω₀²u + cₘ²Lu = s(t)
```

With time measured in days and dimensionless graph weights, γ, ω₀ and cₘ have units day⁻¹; the source s has units of signal/day². Measured concern is baseline plus u, using a bounded observation model when necessary. Compare with simpler dynamics:

| Model | Testable distinction |
| --- | --- |
| Independent relaxation | u′ = −αu + b(t). No transmission after controlling for common exposure. |
| Graph diffusion | u′ = −αu − κLu + b(t). Network-mediated smoothing without second-order inertia. |
| Damped graph wave | Delayed peaks, mode-dependent responses and possible overshoot or oscillation. |
| Discrete-time contagion | Exposure-driven adoption with individual thresholds; alternative to continuous signals. |

For Laplacian eigenvalue ℓ ≥ 0, the free wave mode obeys y″ + 2γy′ + (ω₀² + cₘ²ℓ)y = 0. Underdamped modes require γ² < ω₀² + cₘ²ℓ. This supplies a precise prediction to test rather than assuming every response oscillates.

### Experimental design

Randomize the initial recipient and timing of a low-stakes help request in consenting small groups. Record exposure, concern, response times and real token transfers repeatedly. Separate common external stimuli from network influence. Compare model predictions on unseen events and whole held-out groups; report uncertainty in propagation and damping.

### Secondary mechanisms

Study alignment of contributions with task-specific timing, persistence of attachment after repayment, and downstream benefit transmission. Phase coherence is optional and meaningful only for genuinely phase-defined signals; it is not a measure of virtue. The Lorentzian identity ∫₀∞ e⁻ᵏ cos(kx) dk = 1/(1+x²) is exact but does not establish a wave mechanism.

Gate: if wave models fail to improve held-out prediction over diffusion or relaxation, retain the simpler model. No conservation law of moral energy is assumed.

## 04 — Measurement and behavioral experiments

All sample sizes below are planning estimates, not power calculations. Use pilot estimates, simulation-based power analysis, ethics review and preregistration before confirmatory recruitment.

| Study / planning N | Design and primary outcome |
| --- | --- |
| E1 • Distance<br>Pilot 60; main 400 | Incentivized allocation between self and recipients at independently assessed relational distances. Outcome: held-out prediction of transfers. |
| E2 • Debt and gratitude<br>Main 400 | Randomize size of voluntary help and repayment opportunities, including a no-favor control. Outcome: reciprocal transfers; separately record gratitude, indebtedness and trust. |
| E3 • Dependency and love<br>Main 400 | Factorial vignettes vary particular responsibility, actual need, other available care and cost. Outcome: assistance choice; analyze parents and nonparents without treating affection as moral status. |
| E4 • Dynamic network<br>30 groups × 8 adults | Repeated, timed low-stakes requests with randomized exposure. Outcome: out-of-group predictive error for concern and helping trajectories. |
| E5 • Replication<br>Main 400 per site | Replicate core effects in at least two linguistic or cultural settings, conditional on funding and measurement equivalence. |

### Analysis plan

Preregister primary contrasts, outcome definitions, exclusion rules, missing-data strategy, model families and multiplicity correction. Randomize scenario order; record comprehension; use participant/group-level splits to avoid leakage. Fit hierarchical models with individual and site effects; report uncertainty, calibration and predictive log loss (choice) or error (continuous outcomes).

Reserve an untouched test set and preregister a minimum practically meaningful improvement over baselines. If the estimated improvement is uncertain or negligible, do not claim superiority. Validate measures for test–retest reliability, convergent/discriminant validity and cross-language comparability.

Controls: resources, perceived cost, opportunity to help, prior relationship, common stimuli and order effects. An observed behavioral pattern cannot establish a binding moral duty.

## 05 — Casebook and boundary conditions

A shared casebook will distinguish moral permissibility, binding duty, preferred discretionary action and legal enforceability. Numerical scores may compare otherwise permissible outcomes; they may not manufacture permission to harm.

| Case family | Question to resolve |
| --- | --- |
| Trolley variants | Switch, loop, instrumentalization, uncertainty and role reversal. Test necessity, impartial harm reduction, newly imposed risk and authority. Do not treat 2:1 proportionality as established. |
| Parental sacrifice | Compare ordinary support, substantial voluntary sacrifice and conflicts between dependents. Model self-weight as a reference, not a maximum; preserve freedom beyond duty. |
| Gratitude and restitution | A benefactor asks for help or an injustice; repayment exceeds outstanding debt; a distant victim requires repair. Distinguish gratitude, promises and justice. |
| Bodily sovereignty and pregnancy | Cross prenatal-status assumptions with bodily burdens, causal responsibility, emergency necessity and parental duties. Compare moral and legal questions independently. |
| Moral isolation | An abandoned individual faces unmet essential needs. Test minimum rescue duties and institutional coverage without double-counting vulnerability. |
| Entrusted authority | A professional must choose between an intimate and an equally eligible stranger. Separate private resources from mandated responsibilities. |
| Future generations | Compare discretionary investment, stewardship and foreseeable harm. Test temporal attenuation only where normatively justified. |

### Evaluation method

Create matched cases in which one factor changes at a time; include adversarial counterexamples and cases with no unique answer. A multidisciplinary panel independently reviews the rule trace and identifies disagreement over premises, not merely outcomes. Record revisions in a public change log.

Pregnancy and abortion are a philosophical stress test, not a clinical triage tool. The current axioms do not determine the onset of prenatal rights or the limits of compulsory bodily support; wave dynamics cannot decide those normative questions. Avoid assigning numerical human-worth scores.

## 06 — Agent-based simulation laboratory

### Work package 4 — Test moral self-organization

Construct a reproducible artificial society of agents with resources, needs, relationship graphs, dependencies, debt balances, trust, preferences and binding responsibilities. Use the same initial populations, shock sequences and resource budgets across architectures.

| Architecture | Simulation rule |
| --- | --- |
| Self-centered | Agents prioritize own discretionary benefit; maintain common rights floor. |
| Flat concern | Equal discretionary weights; identical rights and duty rules. |
| Personalist MFT | Relational attenuation and debt; role-specific duties and protected freedom. |
| Hybrid institutional | MFT local fields supplemented by different care-coverage and coordination rules. |

Initial design: 1,000 agents, multiple graph structures and at least 50 independent random seeds per configuration, adjusted after convergence checks. Introduce caregiver loss, resource scarcity, opportunism and network disruption. Calibrate only with defensible data; use parameter sweeps where evidence is absent.

### Outcome measures — report separately

- Essential-care coverage and the distribution of unmet need, especially among isolated agents.
- Resource feasibility, caregiver workload, autonomy, rights violations and duty failures.
- Trust, sustained cooperation, resilience after shocks and intergenerational preservation.
Maintain care accounting: Sⱼ = Σᵢ xᵢⱼ; Fⱼ = max(0, Nⱼ − Sⱼ). Actual assistance and essential needs must share units and period. Enforce each provider’s time and resource budget. Track displacement and complementarity rather than assuming institutions necessarily weaken or strengthen relationships.

### External validation

Test preregistered predictions against independent longitudinal survey or administrative indicators where accessible. Use matched comparisons and quasi-experimental designs where credible; report confounding, selection and measurement limitations. Simulation demonstrates consequences of specified assumptions, not the superiority of a political system.

Gate: require reproducible code, accounting invariants, sensitivity analysis and transparent failure cases. Treat evidence of worse care coverage or resilience under MFT as substantive counterevidence. [7]

## 07 — Roadmap, governance and decision gates

Proposed 18-month schedule from project approval. Work packages overlap only where prerequisites are met; no future work is presumed funded or authorized.

| Period | Work and deliverables | Decision gate |
| --- | --- | --- |
| M1–3 | WP1: axiom specification, casebook; WP2: measures and pilot protocols. | Independent rule audit; ethics submission. |
| M4–6 | E1 pilot; power analysis; static model implementation; simulation prototype. | Measurement/identifiability review; preregister main studies. |
| M7–10 | E1–E3 main studies; refine debt ledger and field model. | Held-out evaluation; drop unsupported parameters. |
| M9–13 | WP3: E4 network experiment; compare dynamic models. | Retain wave layer only with predictive evidence. |
| M12–16 | WP4: simulations, external checks and E5 replication if feasible. | Reproducibility and sensitivity review. |
| M17–18 | Synthesis: MFT V1.0, casebook, papers, open materials and limitations. | Independent review; publish null and adverse findings. |

### Team and resources

Proposed roles: research lead (normative philosophy); mathematical/modeling lead; behavioral scientist/statistician; software and data researcher; independent ethics and domain advisers. Budget categories: personnel, participant compensation, translation, recruitment, computing, data governance and dissemination. Obtain actual quotes and institutional rates before committing funds.

### Governance and safeguards

Obtain human-subjects approval before recruitment. Use informed consent, fair compensation, opt-outs for sensitive topics, pseudonymization, restricted data access and a deletion/retention policy. Recruit adults initially; do not experimentally induce serious distress or real danger. Report aggregate findings, not moral rankings of identifiable individuals.

Publish preregistrations, versioned models, synthetic example data, code and aggregate results where privacy permits. Assign an independent reviewer to check counterevidence, conflicts of interest and changes made after data inspection.

## 08 — First 30 days and reading foundations

### Immediate actions after approval

- Create a version-controlled MFT V0.6 specification and glossary; freeze the reference equations and separate normative from descriptive assumptions.
- Draft 20 matched benchmark cases and a rule-trace schema; request independent philosophical review.
- Implement candidate distance functions, debt accounting and graph dynamics with unit tests and synthetic trajectories.
- Design E1 pilot materials, recruitment and consent; estimate costs and initiate ethics review.
- Create a risk register and preregistration template; agree on baseline models, primary outcomes and criteria for revision.

### Core references

[1] Szczawinski, K. (2026, 28 November). For a new ethical framework. Project source: Ethics-Framework.txt. Foundational concepts and research ambition.

[2] Stanford Encyclopedia of Philosophy. Special Obligations. https://plato.stanford.edu/entries/special-obligations/

[3] Stanford Encyclopedia of Philosophy. Doing vs. Allowing Harm. https://plato.stanford.edu/entries/doing-allowing/

[4] Stanford Encyclopedia of Philosophy. Doctrine of Double Effect. https://plato.stanford.edu/entries/double-effect/

[5] Jones, B., & Rachlin, H. (2006). Social discounting. Psychological Science, 17(4), 283–286. https://doi.org/10.1111/j.1467-9280.2006.01699.x

[6] Gratitude endures while indebtedness persuades: investigating the unique influences of gratitude and indebtedness in helping (2022). Cognition and Emotion. https://doi.org/10.1080/02699931.2022.2118237

[7] Nowak, M. A. (2006). Five rules for the evolution of cooperation. Science, 314(5805), 1560–1563. https://doi.org/10.1126/science.1133755

[8] Awad, E., et al. (2018). The Moral Machine experiment. Nature, 563, 59–64. https://doi.org/10.1038/s41586-018-0637-6. Methodological precedent for large-scale dilemma studies, not normative validation.

### Status and limitations

This is a proposed research program, not a completed study. The five-axiom consolidation and wave layer come from the project discussion; the experiments, schedule, sample targets, model comparisons and gates are new planning decisions. No claim is made that MFT’s coefficients, LBU scale, emergency exceptions or wave mechanisms are validated. The selected references are a starting bibliography, not a systematic literature review.
