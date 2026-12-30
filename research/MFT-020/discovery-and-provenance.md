# MFT-020 I — Dataset discovery, source review and acquisition provenance

**30 December 2026 · Research preparation, not an empirical validation report.** Baseline MFT V0.8 is unchanged. Sources were checked through the connected repository and public publication/provider records. This is a targeted discovery review, not a systematic literature review or a claim that the listed datasets exhaust the field.

## 1. Acquisition result and evidence hierarchy

The previous Booysen access blocker was overcome in an authorized public GitHub-hosted execution environment. Actual bytes of the version-2 Stata data and analysis script were downloaded, cryptographically hashed and inspected without publishing participant records. The conversational container still cannot resolve the provider; no raw observations have been copied into this repository or into the downloadable research packet.

**Attribution:** Booysen, Frederik (2018), *Altruism premiums in South African University Students*, Mendeley Data, V2, [doi:10.17632/k2pj67kvzf.2](https://doi.org/10.17632/k2pj67kvzf.2). Related article: Booysen, Guvuriro, Munro, Moloi and Campher (2018), *Putting a premium on altruism: A social discounting experiment with South African university students*, PLOS ONE 13(4), e0196175, [doi:10.1371/journal.pone.0196175](https://doi.org/10.1371/journal.pone.0196175).

The provider's version-specific metadata identifies **CC BY 4.0**. Attribution, a licence reference and indication of modifications remain required; the licence warns about separately owned third-party content. This public licence is not an institutional secondary-use or ethics determination and does not authorize participant reidentification or unrestricted republication. Original article ethics approval UFS-HUM-2015-74 is a source-study fact, not approval of MFT-020.

| Acquired file | Bytes | SHA-256 |
|---|---:|---|
| `PLoS ONE - altruism premium - revision - new data.dta` | 175780 | `005626ec7f866d60af1719753d1c9f8ef9f68f97d01ea3a79080bb9601668a45` |
| `PLoS ONE - altruism premium - revision II - do file.do` | 9957 | `8509bcc1e451ae378252be132057e6c6d4c20c7671dd2b674762d26122c5ba9f` |

Acquisition evidence is [run 52739019871](https://github.com/Vadiml1024/MFT/actions/runs/52739019871), job `163227260853`, snapshot `5bcb650f2c1a236c4091d1b1062555e730a9ced0`. The script blob was `a7a88ff725f9ce63fca79c3b6715ccbc4f07794d`. The recorded acquisition started at 2026-12-30T11:19:06.959264Z. Runtime: Python 3.12.3, pandas 2.2.3, NumPy 2.1.3, Ubuntu 24.04 runner image 20261129.29.1. Installation also reported python-dateutil 4.0.0, pytz 2026.6 and tzdata 2026.6. Source archive contents, not package-version recency, are the relevant scientific provenance.

The metadata response was 2703 bytes, SHA-256 `36a607bfe4e29b3c74cb82c32b36e39c8b8b742193d90035636ef2a6deee90ec`. The separate version-specific file listing was 1496 bytes, SHA-256 `6d42e07bf7e8be9adf2ecb9a8502562ebac7d4e734024ace35f3afbfd0d0c916`. Download URLs were supplied by the provider, not guessed object-storage filenames. No credentials or access-control bypass were used. Raw buffers were held in memory; no raw-data artifacts were uploaded.

### Failed attempts are retained

1. Local acquisition at 11:08:22Z: both public metadata routes failed with temporary DNS resolution errors. See `acquisition-local.json`.
2. [Run 52737442110](https://github.com/Vadiml1024/MFT/actions/runs/52737442110), snapshot `37db8f184eff7afdb65a7b6183bb0a29cd95c6cb`: the public runner reached version/licence metadata but the first script wrongly assumed the metadata object would embed its files. The empty embedded list was **not evidence that the deposited files were unavailable**. The report exited 2. Installing older pinned libraries under Python 3.14.4 also compiled source distributions; the later workflow uses Python 3.12 and binary-only installation to avoid that unnecessary delay.
3. The acquisition script was corrected to request `/public-api/datasets/k2pj67kvzf/files?folder_id=root&version=2`. Run 2 acquired both files successfully; the conditional alternative-dataset fallback did not run.
4. [Run 52739522311](https://github.com/Vadiml1024/MFT/actions/runs/52739522311) was an additional static codebook inspection, not a behavioral analysis. It failed while serializing NumPy integer value-label keys to JSON. No static-audit results from that failed output are treated as verified. The correction converts codebook keys to strings; subsequent execution is recorded separately in `execution-record.json`.

No network failure or software bug has been rewritten as a scientific negative result.

## 2. Verified schema versus published study claims

The successful byte-level schema audit found **791 records and 55 fields**, with **113 distinct `sid` values** and 113 distinct original `id` values. `pid` has 791 distinct values. These counts match the article's source-reported total sample, but **791 records are not 791 independent people**. `sid` is the candidate participant grouping key; `pid` must not be used to create apparently independent participant holdouts. Grouping and uniqueness checks are separate from mere distinct-value counts. The later successful [static audit](static-audit.md) verified the id/sid bijection and seven records per participant.

The acquired file contains `crossover_1` labelled *crossover point (midpoint)* and `crossover_2` labelled *crossover point (lower bound)*. They have 11 and 10 observed distinct values respectively. The outcome definition must be tied to the original script and questionnaire; the two columns are not interchangeable. The release contains summarized crossovers and switching indicators, not a documented set of ten original binary responses per task. Never manufacture binary observations from these summaries.

`task_switch`, `task_zero`, `task_inconsistent`, `subject_switch`, `subject_zero` and `subject_inconsistent` are present. `sub_sample_1` has 149 missing entries and 642 nonmissing entries; `sub_sample_2` has 171 missing entries. These are selection-coded fields, not grounds for blanket imputation. The article reports excluding 149 multiple-switch tasks and retaining 642 tasks from 107 people, including 22 all-A responses. The subsequent successful [static audit](static-audit.md) verified those counts and the selection identity; its results are recorded separately from these original article claims.

The independently elicited relational fields are present: `sd_psych` (emotional/psychological closeness), `sd_know` (known duration), `sd_comm` (communication frequency) and `sd_distance` (living proximity). Their observed category counts are 10, 6, 8 and 6. `closeness` is labelled a normalized solidarity MCA index. No pandas missing values were reported in these five fields. **This does not prove that there are no coded nonresponses, unknown categories, ambiguities or measurement errors.** The later codebook audit confirmed that `sd_distance=6` is an explicit unknown location, not maximum geographic distance; see [static-audit.md](static-audit.md).

The article describes 113 university undergraduates, seven ranked social positions (1, 2, 5, 10, 20, 50, 100), ten monetary rows per task, own offers from R180 down to R0 and a fixed R160 recipient amount. Questionnaire variables were elicited separately from generosity. Independent elicitation does not imply statistical independence, causal identification or ratio-scale validity. Payment treatment and session differ and must be retained. These procedure facts come from the article, not from inference based solely on the 55 field names.

## 3. Dataset discovery register

| Priority and record | Verified provenance and advertised contents | Compatibility and unresolved checks | Acquisition in this tranche |
|---|---|---|---|
| 1 — Booysen 2018, `10.17632/k2pj67kvzf.2`; V2, 19 March 2018 | Matched PLOS paper; CC BY 4.0; Stata and `.do` | Independently elicited relational characteristics; no justified ratio scale; crossovers, selection, single-site generalization and derived index require care | Actual data and script bytes acquired and hashed; schema inspected; no fitted models |
| 2 — Familial/social proximity, `10.17632/hyshck7g5d.2`; V2, 24 March 2025 | Provider advertises Stata and scripts, CC BY 4.0. Matched publication: Campher, Guvuriro & Booysen (2026), *Review of Behavioral Economics* 13(1), 81–96, published 14 April 2026, `10.1108/RBE-03-2025-0221` | Relational characteristics and mixed-effects modeling are relevant. Sample size, raw schema, missingness and overlap with Booysen 2018 unresolved. Not an established independent replication | Metadata/publication discovery only; fallback not executed |
| 3 — Giving and IND-COL, `10.17632/p43r5wfd9t.1`; 8 November 2019 | Provider reports 168 UFS students/staff, SDT and 14-item IND-COL; CC BY 4.0; task/subject files and script advertised | Potential heterogeneity comparator. Recipient-level independent relational measures and matched publication still unverified | Metadata only |
| 4 — Giving/taking frames, `10.17632/mmtmsmv4wy.3`; V3, 24 September 2024 | Provider reports South African adults 18–24, eight ranked positions; CC BY 4.0. V3 advertises table/figure-specific Stata files plus script; V2 advertises long/wide files | Useful framing/transportability test. Latest version must not be assumed to contain the same files or rawness as V2. Resolve unit of observation, transformations, and relational predictors | Metadata/version comparison only |
| Measurement-only alternative — Gächter, Starmer & Tufano (2015), `10.1371/journal.pone.0129478` | PLOS paper and S1 Excel dataset advertised; article reports 772 US online respondents across three studies | Useful IOS/RCI/PAM convergent-validity reference. Not automatically a social-discounting prediction dataset or validation of MDMI | Article methods inspected; raw supplement not acquired |
| Adverse-evidence alternative — Amormino et al. (2024), `10.1038/s44271-024-00181-7` | Primary article reports 260 people in complete close-other dyads: 59 altruistic donors + 59 partners, 71 controls + 71 partners; preregistration `osf.io/g7xc6` | Directly relevant to claims that impartial altruism necessarily damages close relations. Requires dyad grouping; donor status is sensitive. Raw archive licence, access and suitability need separate checks | Article inspected; no raw acquisition or new analysis |

Provider comparison pages sometimes say “metadata only” while version landing pages advertise files. That interface discrepancy is logged, not interpreted as proof of absence. The Booysen acquisition demonstrates why actual byte retrieval is the decisive gate. No authors or participants were contacted and no alternative records were pooled.

## 4. Scoped scientific literature review

**Conventional baseline.** Jones & Rachlin (2006), *Social Discounting*, [doi:10.1111/j.1467-9280.2006.01699.x](https://doi.org/10.1111/j.1467-9280.2006.01699.x), reports decreasing generosity with ranked social distance and a hyperbolic description. The primary abstract establishes a prior conventional competitor, not universal hyperbolic truth. MFT must compete against it with matched likelihoods and information, rather than relabel it as novel MFT evidence.

**Independent relational indicators.** Booysen et al. (2018) supply monetary choices plus separately collected relationship descriptors. Their published altruism-premium associations are author-reported findings; this tranche has not reproduced the OLS or quantile estimates. Their observational relational comparisons do not randomize affection, kinship, dependency or obligations. A conventional rich profile model is therefore mandatory, and neither a kinship coefficient nor a distance fit constitutes a moral permission rule.

**Psychometric precedent.** Gächter, Starmer & Tufano (2015), [doi:10.1371/journal.pone.0129478](https://doi.org/10.1371/journal.pone.0129478), reports positive convergence between IOS and other closeness measures. Its methods distinguish perceived overlap, activity/frequency and relationship history. This supports evaluating multiple operationalizations and reporting reliability. It does not establish a true relational zero, meaningful ratios or the MDMI weighting convention.

**Recent relational-profile competitor.** Campher, Guvuriro & Booysen (2026), [doi:10.1108/RBE-03-2025-0221](https://doi.org/10.1108/RBE-03-2025-0221), reports mixed-effects analysis involving kinship, psychosocial closeness, socioeconomic inequality, communication and gender. Only publisher metadata/abstract and provider description were inspected, not the full paper or raw data. This is a stronger candidate comparator than a deliberately weak distance-only model. Dataset publication in 2025 and article publication in 2026 must remain distinct dates.

**Adverse evidence retained.** Amormino et al. (2024), [doi:10.1038/s44271-024-00181-7](https://doi.org/10.1038/s44271-024-00181-7), reports no statistically significant association between impartial altruism and relationship quality in its studied sample, alongside greater impartiality among donors and their close others. This challenges a necessary tradeoff claim; it is not proof of zero cost in every population or a causal effect of donor status. The selected dyadic sample and uncertainty limit transportability. This source is retained even though it does not support advocacy for relational partiality.

**What the literature cannot settle here.** Descriptive helping patterns do not establish equal dignity, rights, binding duties, physical moral fields, universal attenuation exponents or a unique advantage of MFT. The project still requires independently justified measurement restrictions, matched out-of-participant comparisons, critical review and normative arguments kept separate from behavioral fit.

## 5. Source access ledger

Primary publication HTML was inspected for Booysen 2018, Gächter et al. 2015 and Amormino et al. 2024 (PMC full text). Jones & Rachlin was checked at primary abstract level; Campher et al. 2026 at publisher abstract/metadata level. Mendeley version records and comparison views were checked; raw byte access is claimed only for the two Booysen files verified above. No PDFs were analyzed. Dates of this review and executions are 30 December 2026.

The live GitHub Pages homepage and plain-language explainer could not be opened through the web tool in this session. That is a verification blocker, not evidence that the site is down. No successful public deployment or updated live page is claimed.
