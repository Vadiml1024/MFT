# IV-B artificial-data scale-up, comparators and recovery — proposed protocol r1
1 January2027. **PREPARED, NOT AUTHORIZED, NOT EXECUTED.** This is a finite design for a separate PI decision, not a workflow trigger or amendment activation. The known boundary failures must be addressed by a separately implemented, precommitted and validated candidate before this campaign can begin. Frozen empirical revision1 and proposed inactive revision2 remain unchanged; [proposed boundary-method r3](protocol-iv-b-boundary-method-r3-proposed.md) is also inactive.

## Questions and interpretation
Test whether a declared implementation can complete realistic artificial participant/task scales, reject nonstationary/boundary-descent candidates, compare conventional prediction models, and expose parameter-recovery limitations. A very small bootstrap pilot tests pipeline operation only. One independent generator realization per design cell is a readiness study, not a Monte Carlo power, coverage or reliable bias estimate. No human records or source-specific fitted empirical parameters are inputs.

## Fixed artificial design and seeds
Ranks are [1,2,5,10,20,50,100]/100, in that order. Artificial participant index i is zero-based; two controls are i modulo2 and floor(i/2) modulo2. Core mean is .3 + .12*x1 - .08*x2 + 1.2*K(d;.2). Logistic residual scale is .25; each participant has one independent N(0,tau^2) intercept. Independent logistic errors conditional on that intercept generate continuous latent thresholds. Bin them at0,.2,.4,...,1.8 into labels [0,10,30,50,70,90,110,130,150,170,190]. This explicitly hypothetical monetary observation mechanism does not resolve any real-deposit semantics.

Core case IDs0–15 are the lexicographic Cartesian product n=[120,240], generator=[H,L,E,S], tau=[0,.4], in that order, last index varying fastest. H=1/(1+d/r); L=1/(1+(d/r)^2); E=exp(-d/r); S has seven fixed values [1,.95,.8,.55,.3,.1,0] at the seven ranks. All core participants have seven tasks (840 or1680 tasks). These scales approximate the order of magnitude of the candidate sources; they are not copies of those sources.

Four additional cases:

| ID | n | Generator / parameters differing from core | Task design |
|---|---:|---|---|
|16|240|H, tau=.05|All seven ranks|
|17|240|L, tau=.05|All seven ranks|
|18|120|H, tau=2, amplitude0; radius scientifically undefined|Participant i retains first1+(i modulo7) ranks; dependence and weighting stress|
|19|120|L, tau=.4, amplitude6, radius.001|All seven ranks; amplitude/radius boundary stress|

For case c use NumPy Generator(PCG64(20270102+1000*c)). Draw n standard normals first, then an n-by-7 uniform array in row-major order; logistic errors are .25*log(u/(1-u)). Clip u only to [nextafter(0,1),nextafter(1,0)] for representable endpoints, record any clip. Apply case18 task retention only after all potential errors are drawn. No inconsistent switches are generated: this study cannot test empirical selection ignorability. H/L-misspecification, alternative attenuation and a null curve are represented; nonnormal random effects and outcome-dependent missingness remain later questions, not covert extra cases.

Participant folds use the inherited participant_folds algorithm and seed2020. Before execution, commit the generator/runner and frozen case table, record every realized input and fold hash, verify participant separation, and retain every synthetic array or a deterministic reconstructible generator. Case execution order is0–19; model order is the list below; fold order0–4; starts0–2. The bootstrap comes last. No post-outcome case replacement.

## Models and scoring targets
Ten models on each core case, using the same rows, controls, observation intervals and participant folds:
1. Flat location X beta, tau0.
2. Six unrestricted rank indicators (rank1 reference), tau0; rank coefficients in[-6,6].
3. Monotone rank steps: X beta minus cumulative six nonnegative increments in[0,2], tau0.
4. H, tau0.
5. L, tau0.
6. Exponential E, tau0.
7. Gaussian exp(-(d/r)^2), tau0.
8. Free exponent 1/(1+(d/r)^p), p in[.25,4], tau0.
9. Hierarchical H, shared participant intercept tau in[0,2].
10. Hierarchical L, same heterogeneity.

Retain intercept[-5,5], ordinary control coefficients[-4,4], scale[.02,4], curved amplitude[0,6], radius[.001,10]. Rank factors/steps are additional rank effects, not extra controls given only to H/L. Ridge .005 times squared non-intercept coefficients applies to ordinary controls and linear rank/step coefficients; it does not penalize A,r,tau,p. Different model flexibility is disclosed, not described as an equal-degree-of-freedom contest.

Train the participant-balanced joint objective, with tau0 models nesting ordinary interval probabilities. Report all four held-out scores: participant-balanced/task-weighted marginal and joint-per-task. Integrate the prior for unseen participants; never estimate a test-person intercept from their outcomes. Do not select starts or models by a held-out score. Also report parameter errors in correctly specified full-data H/L fits, location-curve errors, boundary hits and all failed fits. Under E/S misspecification, H/L parameters are pseudo-parameters, not known-truth recovery. Radius recovery is NA at amplitude0. Sparse cells and a single realization prevent calibrated recovery-rate claims.

## Fixed fit/start budget
| Component | Calculation | Maximum fits |
|---|---:|---:|
| Core five-fold comparison |16 cases x10 models x5 folds|800|
| Core H/L full-data recovery |16 x2|32|
| Four stress cases, H/L only |4 x2 x(5 folds+1 full-data)|48|
| Bootstrap pipeline pilot |2 cases x3 resamples x2 models x5 folds|60|
| **Total** | |**940 fits /2820 preplanned starts**|

A fit is one model/training-set problem; each receives exactly three starts even for simpler models. No replacement start. For start k=0,1,2 use intercept [.4,.9,1.4], scale [.2,.6,1.2], ordinary controls0, amplitude [.5,1.5,3], radius [.02,.2,2], hierarchical tau [0,.25,1], free exponent [.5,1,2]. Rank-factor coefficients all0; monotone increments respectively0,.1,.2. Omit inapplicable parameters. These are exploratory synthetic starts, NOT revisions of empirical starts. If an alternative variance coordinate is later chosen, it needs a new protocol revision; this r1 specifies tau coordinates and an added diagnostic screen only.

Proposed optimizer: L-BFGS-B, analytic objective gradient, ftol1e-12, gtol1e-7, maxiter300, maxfun1000, maxls40. A success flag alone never qualifies. Require finite values and projected gradient<1e-4; apply separately approved boundary-descent screening. Select the lowest TRAINING objective among qualifying starts. No qualifying start means FIT_FAILED, not automatic fallback. Different qualifying objectives must remain visible. Successful local stopping is never reported as global optimization.

## Numerical verification and resource limits
Before any fit, a future committed harness must pass36 fixed-parameter checks: H/L x three scales [.02,.25,4] x tau[0,.05,2] x two seven-task patterns [all0, alternating0/190], with mu=.9. This is a new bounded preflight for that implementation, not a rerun in this tranche. Candidate/reference and reference-refinement absolute log probability errors must be<=1e-7; scaled analytic-gradient disagreement<=2e-6. Invalid inputs and budget exceptions fail closed. Add no uncounted parameter search during preflight.

Use candidate tolerance1e-10 and selected-fit verification1e-12; independent eight-point composite Gauss–Legendre resolutions .03125/.015625. At each selected fit, verify the complete training objective, gradient and held-out four scores: objective/score absolute difference<=1e-7 nats, scaled gradient error<=2e-6, refinement<=1e-7. Existing probability-tail<1e-12 and scaled gradient-tail<1e-10 requirements remain. All starts record endpoint flags, objective, full gradient, projected norm, solver message, calls, iterations and elapsed/RSS data.

For each candidate with tau<=1e-8, budget at most nine fixed-nuisance slice objectives plus the original fitted point, analytic zero curvature, and reference checks at0,.1,2. Up to six additional two-resolution reference objectives may verify other grid descents; no new fit is thereby permitted. Screening thresholds and classifications are those of proposed r3 only after separate authorization. Numerical disagreement stops the campaign; boundary descent rejects the point and is retained as a scientific failure. It does not justify a retry or relaxed threshold.

Maximum total compute: **8 CPU-hours,24 elapsed hours,4GiB peak RSS**, single numerical thread, no paid resources. Maximum start time120 seconds including start-specific boundary qualification; maximum selected-fit verification120 seconds; maximum job elapsed45 minutes. A watchdog must enforce caps and checkpoint before each unit. Version-pin Python3.12.3, NumPy2.1.3, SciPy1.15.3 unless a separately committed protocol revision justifies a different environment before execution. Store commands, exact commits, environment, CPU/machine metadata, source hashes and raw logs. Any implementation not able to enforce these caps is not ready to launch.

At the first exceeded global cap, stop and mark remaining units NOT_RUN_BUDGET. Per-start exhaustion is TIMED_OUT/FAILED and retained; later preplanned starts can proceed only within the global budget. Infrastructure failures stop the campaign. **Retry limit0**; any resumption requires a new PI decision and preserved prior payload. These limits are ceilings, not runtime forecasts or a promise to finish940 fits. No extrapolation from the ten-person smoke test. No automatic triggers; after an authorized bounded run, any temporary archive-write permission must be removed and workflow returned inert.

## Bootstrap pilot: pipeline only
Use core case9 (n240,H,tau.4) and case11 (n240,L,tau.4). Three cluster resamples per case, b=0,1,2; PCG64 seed20270103+100*c+b, sample n participant indices with replacement. All tasks of each sampled participant move together. Copies of the same original artificial participant stay in its original seed2020 fold; use multiplicity weights, not separate identities crossing folds. Training normalization counts multiplicities. Predict held-out vectors under the population prior and weight scores by multiplicities; no test-outcome adaptation. If any fold has no training or no test multiplicity, record INVALID_RESAMPLE and do not replace it. Refit H/L on each training fold with the same three starts. Record the full pipeline including failed bootstrap fits and loss contrasts.

Three resamples are insufficient for a confidence interval, coverage assessment, variance-component test or stable percentile estimate. This pilot neither launches nor authorizes the frozen199-replicate empirical program.

## Acceptance and authorization
Execution accounting must reconcile all planned/attempted/completed/rejected/failed/timed-out/not-run units. A finite completed run is operational evidence only. Numerical tolerances are hard acceptance gates, and all violations remain in the archive. Report fit qualification and boundary-failure fractions without conditioning away failures. No minimum predictive gain, H/L ordering, parameter-error cutoff or desired scientific outcome is a success criterion. Readiness is unresolved if reference checks, boundary screening, full-size runtime or necessary method review remain incomplete.

Before execution the PI must explicitly authorize the finite campaign, its budget, and the precise synthetic method candidate. Implementation and all relevant tests must be committed before execution. Approval of this proposal or its containing PR does not authorize empirical fitting, observation-gate release, new datasets, contact, spending or amendment activation. A separate larger replicated recovery/inference design would be needed after this pilot; none is silently included here.
