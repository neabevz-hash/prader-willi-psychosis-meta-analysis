# Регистрация на OSF: пошагово и тексты полей

Шаблон — **Generalized Systematic Review Registration** (van den Akker et al., 2023, https://doi.org/10.1186/s13643-023-02281-7), тот же, что у мизофонии, ставок и кратома. Тексты полей ниже на английском, вставляются как есть.

## Шаги

С 16.11.2026 OSF не создаёт новые проекты. Регистрацию создают **без проекта**, а файлы загружают прямо в поля формы.

1. **Новая регистрация без проекта.** https://osf.io → *My Registrations* → **Add a Registration** (или сразу https://osf.io/registries/osf/new):
   - на вопрос «Do you have content for registration in an existing OSF project?» — **No**;
   - шаблон — **Generalized Systematic Review Registration** → *Create Draft*.
2. **Метаданные:** Title — `Psychotic illness in Prader-Willi syndrome: systematic review and meta-analysis of prevalence by genetic subtype, age and case definition`; Description — ниже; License — *CC-By Attribution 4.0 International*; Subjects — *Social and Behavioral Sciences → Psychology → Clinical Psychology* и *Medicine and Health Sciences → Psychiatry*; Tags — ниже; Contributors — только вы.
3. **Поля формы** — по разделам ниже.
4. **Файлы** — из `registration/osf_package/`, прямо в поля с файлами:
   - поле после *Screener instructions*: `llm_screener_prompt.md`, `Rekhert_pws_psychosis_protocol_v1.2.pdf` и `pws-prereg-v1.2.zip` (весь пакет);
   - поле после *Extractor instructions*: `extraction_codebook.md`.
   - Если поле берёт только один файл — в Screening загрузите `pws-prereg-v1.2.zip`: в нём есть и протокол, и промпт.
5. **Отправка.** *Review* → *Register* → **Make registration public immediately**.
6. **Мне:** ссылку (`https://osf.io/xxxxx`) и DOI (`10.17605/OSF.IO/XXXXX`). Я впишу их в протокол и README и запущу финальный поиск и отбор моделями; после них — слепая проверка 200 записей.

---

## Metadata

**Description.** Protocol (v1.2) of a systematic review and meta-analysis of the prevalence of psychotic illness in people with Prader-Willi syndrome (PWS). Lifetime prevalence is pooled separately for the paternal deletion and the maternal uniparental disomy (mUPD) subtypes, together with the within-study odds ratio for mUPD versus deletion, at two case-definition levels (psychotic symptoms; psychotic illness established by psychiatric diagnosis, interview, case records or an informant report of a diagnosis), with age and the method of ascertainment as moderators in a three-level model. Titles and abstracts are screened by two AI models of two companies; the author measures their errors on a blind sample of 200 records, decides the full texts and checks the extracted results.

**Tags.** Prader-Willi syndrome; psychosis; psychotic illness; bipolar disorder; uniparental disomy; genomic imprinting; genetic subtype; prevalence; meta-analysis; systematic review; intellectual disability; LLM-assisted screening

---

## Review Methods

**Type of review**
Systematic review and meta-analysis of prevalence (proportions) and of a within-study odds ratio, with random-effects binomial–normal GLMMs on the logit scale, a three-level moderator model and meta-regression. The protocol follows PRISMA-P 2015; the review will be reported per PRISMA 2020 and PRISMA-S. Review question framed with CoCoPop (condition: psychotic illness and psychotic symptoms; context: any country and year; population: people with PWS of any age, not selected because of psychiatric illness).

**Review stages**
Preparation (novelty check, protocol, check run of the search, pilot of the second screening model) → Registration (OSF) → Final search → Title/abstract screening by two AI models on all records → Blind validation sample of 200 records labelled by the reviewer → Full-text screening (open-access texts and copies the reviewer obtains; AI proposal; the reviewer decides reports proposed as eligible or unclear and a blind random 30 of the rest) → Citation searching of included studies → Linking of overlapping cohorts → Data extraction (AI draft, key fields checked by the reviewer) → Risk of bias (JBI prevalence checklist; AI draft, reviewer decision) → Synthesis → GRADE → Manuscript.

**Current review stage**
Protocol frozen on 22 December 2026 (v1.2, git tag pws-prereg-v1.2); the files uploaded here are built from that tag, unchanged. Versions 1.0 (21 December 2026) and 1.1 (22 December 2026) were never registered; the changes are listed in deviations.md in the package. A check run of the search code gave 48,536 records, 13,492 unique, 4,304 to screen; recall 16 of 16 and 15 of 15 on two sets of known studies; CORE returned server errors and will be run again with the final search. In a stand test of the screener prompt on 14 records of the check run each of the three models gave the expected labels. DeepSeek V4.1 Flash was piloted on records of the author's earlier reviews. The final search, screening and all later stages start after this registration. Apart from the 14 stand-test records, no record has been screened.

**Start date**
Work on this review (topic choice and novelty check) started on 2026-12-21.

**End date**
Not fixed in advance.

**Background**
Prader-Willi syndrome (PWS) is a rare imprinting disorder of chromosome 15q11–q13, caused by a paternal deletion (about 65–75% of cases), maternal uniparental disomy (mUPD, 20–30%) or an imprinting-centre defect (1–3%). People with PWS have a high risk of psychiatric illness; psychotic illness, often acute and affective or cycloid in form, appears from adolescence and is more frequent with mUPD, which has made PWS a genetic model for psychosis. The only meta-analysis (Yang et al., 2013) pooled odds ratios of psychiatric illness between deletion and mUPD with a fixed-effect model in 13 studies to 2012; it did not pool prevalence, separate psychotic illness or model age. A 2024 systematic review (Aman et al.) described 18 cohort studies without pooling. No registration of a meta-analysis of psychosis in PWS was found. Single-study estimates range from none or a few cases among children to about half or more of adults with mUPD; a subtype-, age- and definition-aware pooled estimate is missing.

**Primary research question(s)**
What is the pooled lifetime prevalence of psychotic illness (a psychotic episode or disorder established by psychiatric diagnosis, interview, case records or an informant report of a clinician's diagnosis) in people with PWS due to paternal deletion and in people with PWS due to maternal uniparental disomy?

**Secondary research question(s)**
(1) The within-study odds ratio of psychotic illness for mUPD versus deletion. (2) The prevalence of psychotic illness in all people with PWS and in adult samples. (3) The prevalence of psychotic symptoms (any report, including informant questionnaires). (4) Prevalence by method of ascertainment (interview, clinical diagnosis, case records, informant report). (5) Sources of heterogeneity: age, time frame, sampling frame, genetic confirmation, region, year of data collection, sex composition, growth-hormone treatment, risk of bias.

**Expectations / hypotheses**
Expectations stated in advance, to be checked rather than tested as confirmatory hypotheses: prevalence is higher in mUPD than in deletion; higher in adult samples than in samples that include children; higher for psychotic symptoms than for psychotic illness; lifetime estimates exceed current estimates.

**Dependent variable(s) / outcome(s) / main variables**
Proportion of people with PWS meeting a case definition (cases / N), recorded for every case definition × sample × subgroup (genetic subtype, age group, sex). Levels fixed in the protocol (§13): L1 psychotic symptoms; L2 psychotic illness; L2-broad, categories that combine psychotic illness with bipolar or unspecified affective disorder. Primary outcome: lifetime L2 by subtype; L2-broad and current-only estimates are left out of it and added in sensitivity analyses.

**Independent variable(s) / intervention(s) / treatment(s)**
Genetic subtype of PWS: paternal deletion; maternal uniparental disomy (with "non-deletion" groups, mostly mUPD, pooled with it and tested in a sensitivity analysis); imprinting-centre defect and translocations tabulated.

**Additional variable(s) / covariate(s)**
Moderators (protocol §15b): genetic subtype, mean age and method of ascertainment (pre-specified multivariable model); time frame; sampling frame; genetic confirmation; region; year of data collection; percentage male; share treated with growth hormone; JBI items 2, 6 and 9; publication status.

**Software**
Python 3.12 (search via the PubMed E-utilities, Europe PMC, OpenAlex, Semantic Scholar, Scopus Search, Crossref, DataCite, OpenAIRE and CORE APIs; de-duplication; validation sample) — search/search.py, search/dedup.py, search/recall.py, search/seed_hard.py, screening/validation_sample.py, screening/validation_stats.py. Screening models (screening/llm_screen.py): Claude Sonnet 5.5 (claude-sonnet-5-5) in headless Claude Code and DeepSeek V4.1 Flash (deepseek/deepseek-v4.1-flash-1214) through OpenRouter; Claude Opus 5.5 (claude-opus-5-5) for the escalation, full-text proposals and drafts of extraction. R 4.6.1 with metafor, lme4 and clubSandwich for the analysis.

**Funding**
None. The review is unfunded.

**Conflicts of interest**
None. The author has no relationship with PWS patient organisations, with companies developing treatments for PWS, or with the developers of any instrument. The AI models used as tools are produced by Anthropic and DeepSeek; the author has no relationship with either company beyond paying for access.

**Overlapping authorships**
None. The author has not authored or co-authored any study likely to be included.

---

## Search Strategy

**Databases**
PubMed; Europe PMC (MEDLINE, PMC and preprints from medRxiv, Research Square, PsyArXiv, SSRN, Preprints.org); OpenAlex (including Japanese, Chinese, Korean and Russian terms); Semantic Scholar; Scopus (Search API: titles and identifiers, no abstracts); Crossref (posted content, reports, theses); DataCite (theses, OSF, Zenodo, figshare); OpenAIRE Graph; CORE. No subscription access to Web of Science, PsycINFO or Embase.

**Interfaces**
PubMed — NCBI E-utilities; Europe PMC — REST API (searchPOST); OpenAlex — API (title_and_abstract.search; openalex: filter for citation searching); Semantic Scholar — Graph API bulk search; Scopus — Elsevier Search API (STANDARD view, start-based paging); Crossref — REST API (query.bibliographic, sorted by score); DataCite — REST API; OpenAIRE Graph — API v2 (researchProducts); CORE — API v3. All run from search/search.py.

**Grey literature**
Reports and theses through Crossref, DataCite, OpenAlex, OpenAIRE and CORE; preprints through Europe PMC, OpenAlex, Crossref and DataCite.

**Inclusion and exclusion criteria**
Framework: CoCoPop. Inclusion: (I1) a sample or reported subsample of at least 10 people with PWS (genetic or clinical diagnosis, coded); (I2) not selected because of psychiatric illness; (I3) psychotic illness or symptoms assessed by psychiatric examination or diagnosis, a standardised or semi-structured interview, case-record review, a structured informant questionnaire with a psychosis section, or an informant report of a diagnosis; (I4) number or proportion meeting a case definition with the denominator, overall or by genetic subtype; (I5) any language, year and publication status. Exclusion: (E1) samples selected because of psychiatric illness (recorded, not pooled); (E2) case reports and case series (fewer than 10 people, or selected because of psychosis); (E3) reviews, editorials, guidelines; (E4) preclinical studies and PWS-like phenotypes without PWS; (E5) psychiatric outcomes only as scale scores, behaviour without a psychosis category, or medication use without a diagnosis (recorded, not pooled); (E6) duplicate reports.

**Query strings**
Concept A (Prader-Willi syndrome), searched in every source: Prader-Willi, Prader Willi, Prader-Labhart-Willi, Prader Labhart Willi, Prader-Willi-Labhart, Labhart-Willi, Prader-Labhart-Willi-Fanconi.
PubMed: each term in [tiab] OR "Prader-Willi Syndrome"[Mesh] OR prader*[tiab].
Europe PMC: TITLE_ABS:"TERM" for each term, joined by OR.
OpenAlex: title_and_abstract.search with the terms joined by |.
OpenAlex, non-English: プラダー・ウィリー, プラダーウィリー, プラダー・ウィリ, 普拉德-威利, 普拉德威利, 小胖威利, 普瑞德威利, Прадера-Вилли, Прадера–Вилли, Прадера — Вилли, 프라더-윌리, 프래더-윌리, 프라더윌리.
Semantic Scholar: bulk search with the terms joined by |.
Scopus: TITLE-ABS-KEY("Prader-Willi" OR "Prader Willi" OR "Prader-Labhart-Willi" OR "Labhart-Willi"), run in three publication-year slices (before 2006, 2006–2015, after 2015) because start-based paging stops at 5,000 records.
Crossref: queries Prader-Willi syndrome; Prader-Willi syndrome psychosis; … psychiatric; … mental health; … behaviour; … adults; records kept while title or abstract contains a PWS term; a query stops at the first page of 1,000 with fewer than five such records.
DataCite: titles, descriptions and subjects with the terms.
OpenAIRE Graph and CORE: Prader-Willi, Prader Labhart Willi (CORE: title or abstract, one query per term).
Concept B (psychiatric, behavioural or health outcomes), applied to title and abstract after retrieval by search/dedup.py, identically for all sources: psychosis and affective terms (psychos*, psychotic, schizo*, bipolar, mania, manic, hypomani*, affective, mood, depress*, cycloid, catatoni*, hallucinat*, delusion*, paranoi*), psychiatric terms (psychiatr*, psychopatholog*, psychotrop*, antipsychotic, neuroleptic, lithium, mood stabili*, antidepress*, mental health, mental illness, mentally ill, mental state or status, emotional disorder/problem/disturbance, DSM, ICD-10/11, PAS-ADD, CBCL, Developmental Behaviour Checklist), behaviour terms (behaviour problems/disturbances/disorders/phenotype/profile/features/characteristics/difficulties/symptoms/outcomes, maladaptive, challenging, aberrant or problem behaviour, temper outbursts), health-outcome and age terms (comorbid*, morbidity, health problems, medical problems, natural history, ageing, aging, older adults, elderly, mortality), and psychiatric terms in Spanish, Portuguese, French, Italian, German and Dutch. Records without an abstract pass on a title list (psych*, mental, behavio*, emotion*, mood, affective, depress*, bipolar, schizo*, catatoni*, hallucinat*, delusion*, adult(s), ageing, aging, older, elderly, follow-up, longitudinal, natural history, morbid*, mortality). Records with Prader-Willi syndrome in the title also pass on a wider list: anxiety, obsess*, compuls*, OCD, ritualis*, repetitive behaviour, autis*, ASD, skin picking, self-injury, self-harm, tantrum, outburst, aggressi*, neuropsychiatr*, psychological, psychosocial, common psychotropic drugs, clinical features/characteristics/profile/spectrum/course/outcomes/manifestations/presentation/findings, diagnoses, hospitali*, life expectancy, mental disorders or problems, genetic subtype(s), genotype–phenotype, adults, quality of life, health; without an abstract, also adolescen*, young adult, phenotyp*, genotyp*, subtype, clinical, outcome, cohort, survey, hospital in the title. Records in Japanese, Chinese, Korean or Cyrillic script pass on the same terms in their own language; records found only by citation searching skip concept B.

**Search validation procedure**
Recall is checked against two sets of studies from the reference lists of Aman et al. (2024) and Yang et al. (2013): 16 cohort studies whose titles name psychosis or psychiatric illness (search/seed_set.csv, built before the check run; a lenient test, because such titles are easy to find) and 15 studies of behaviour, genetic subtypes, comorbidity and biology whose titles do not (search/seed_hard.py, added after the check run). Both sets were chosen by title; whether a study counts psychotic illness is decided at full text. Check run: 16 of 16 and 15 of 15 in the screening list, after concept B was widened and title merging was corrected (before that, two of the 15 were lost). Recall is reported again for the final search and for each screening model; any miss is examined.

**Other search strategies**
Backward citation searching of seven syntheses on psychiatric illness in PWS (search/search.py, source "citations"); after full-text screening, backward and forward citation searching of the included studies through OpenAlex, with the same screening procedure.

**Procedures to contact authors**
Authors are not contacted (the author's decision, as in the author's previous reviews). Studies without extractable counts are listed as such.

**Results of contacting authors**
Not applicable.

**Search expiration and repetition**
If more than six months pass between the final search and submission, the search is updated with the same strings and code; only new records are screened, by the same procedure. No living review is planned.

**Search strategy justification**
The check run gave 13,492 unique records with a PWS term, dominated by genetics, endocrinology, obesity and growth-hormone research. Concept A alone is therefore used in the databases; concept B, applied identically to title and abstract of every record, removes records that mention no psychiatric, behavioural or health outcome, so that the models screen only records that could report psychotic illness. The health-outcome terms and the wider list for records with PWS in the title keep cohort studies of adults and of comorbidities, where psychosis often appears only in a table. Records without abstracts pass on a title list, and non-Latin-script records pass on native terms. Two sets of known studies check recall.

**Miscellaneous search strategy details**
All automated searches run from search/search.py, which logs query strings, dates, record counts and timings (search_log.json). De-duplication (search/dedup.py, from the author's earlier reviews) merges records on DOI (ignoring version suffixes), PMID and exact normalised title with years within ±1, unless DOIs or PMIDs contradict each other (generic titles such as "Prader-Willi syndrome" also need the same first author); pointer sources are attached to the database record with the same title; records typed as non-study records by every source and records outside concept B (rule 7) are removed before screening and listed with the reason.

---

## Screening

**Screening stages**
(1) Title and abstract: Claude Sonnet 5.5 and DeepSeek V4.1 Flash independently label every record include / unsure / exclude; a record kept by at least one model goes to full text, a record excluded by both is excluded. The reviewer labels a blind sample of 200 records (150 excluded by both, 50 kept). (2) Full text: open-access texts and copies the reviewer obtains; Claude Opus 5.5 drafts a proposal (eligible, unclear or not, reason, location of the counts); the reviewer decides every report proposed as eligible or unclear and a blind random 30 of those proposed as not eligible. If one of the 30 is eligible, Claude Sonnet 5.5 reads all reports proposed as not eligible and the reviewer decides those it calls eligible or unclear.

**Screened fields / blinding**
The models see title, year, venue, record type and abstract, not the record ID or authors. In the validation sample the reviewer sees title, abstract, year, venue, record type, language and DOI link, but no author names, no AI labels and no information on which group a record comes from; the reviewer knows the composition of the sample. The sample is drawn after the hashes of both label files are committed.

**Used exclusion criteria**
At title and abstract: 1 review, meta-analysis, commentary or guideline; 2 preclinical study or PWS-like phenotype without PWS; 3 no psychiatric outcome (endocrine, growth, obesity, sleep, surgical or genetic-diagnostic outcomes only); 4 case report or case series; 5 sample selected because of psychiatric illness; 6 not PWS; 7 other, with a note. At full text: the criteria E1–E6 above.

**Screener instructions**
The AI screener prompt is uploaded (llm_screener_prompt.md); it is the same for all models. Reviewer instructions sit at the top of the Markdown decision files (screening/screen_md.py): + include, ? unsure, - exclude; "in doubt — unsure".

**Screening reliability**
Agreement of the two models on all records (κ, share of disagreements). From the blind sample: the share of double exclusions that the reviewer would have sent to full text, with a Clopper–Pearson 95% CI and the projected number of records (with no miss among 150 the upper limit is 2.4%); sensitivity, specificity and κ of the rule against the reviewer, weighted by the size of the two groups, with bootstrap 95% CIs (screening/validation_stats.py). Also how many of the 31 known studies each model keeps.

**Screening reconciliation procedure**
A record kept by either model goes to full text without reconciliation. Records that the reviewer labels include or unsure in the validation sample go to full text even if both models excluded them. If at least one double exclusion is a clear include for the reviewer, Claude Opus 5.5 labels all double exclusions with the same prompt and what it keeps goes to full text. No outcome leads to a second round of manual screening.

**Sampling and sample size**
Validation sample: 200 records, 150 drawn at random from the records excluded by both models and 50 from the records kept by at least one, seed 20261221, shown in random order (screening/validation_sample.py). Full texts: 30 random reports proposed as not eligible, seed 20261222.

**Screening procedure justification**
Single-reviewer screening misses about 13% of eligible studies (Waffenschmidt et al., 2019); LLM screeners reach high sensitivity on titles and abstracts (Oami et al., 2024). In the author's earlier reviews one miss in a blind calibration sent the AI exclusions back to manual screening: 7,141 records were re-screened in four reviews and 2 were eligible, both in the review with a single AI pass. A blind sample that measures the miss rate replaces that step. Models of two companies are used because models of one family can share their errors. In a pilot with a criterion set in advance, DeepSeek kept 194 of 200 eligible reports of three earlier reviews (97.0%, 95% CI 93.6–98.9) and Sonnet or DeepSeek kept all 200, as Sonnet did alone; across four reviews the pair would have lost 2 of 570. Misses common to all models cannot be seen in these data.

**Data management and sharing**
Decision files, AI label files (with SHA-256 hashes committed before the validation sample is drawn), the prompt hash and the model version for every AI label are kept in git and released with the data on GitHub and Zenodo at submission.

**Miscellaneous screening details**
Reports of one cohort are linked and counted once (country, recruitment source and years, sample size, authors); for partly overlapping samples the larger sample with subtype data is kept and the alternative is tested in a sensitivity analysis. Full-text, extraction and risk-of-bias prompts are written before full-text screening, piloted on three studies, frozen with git tags and committed before use. Non-English full texts are machine-translated by the AI assistant; the reviewer checks numbers against the original tables.

---

## Extraction

**Entities to extract**
Per sample: report details, country and region, years of data collection, cohort name, design, sampling frame and method, method of PWS diagnosis, n analysed by genetic subtype, age (mean, SD, range), adult sample, percentage male, growth-hormone treatment, IQ, method of ascertainment, diagnostic system, types of psychotic illness, age at onset, JBI items. Per estimate: genetic subtype, age group, sex, level (L1, L2, L2-broad), method, time frame, authors' label, cases, denominator, location in the report. Codebook uploaded (extraction_codebook.md).

**Extraction stages**
(1) AI draft of every field with source location and quote, stored unchanged. (2) The reviewer checks the key fields of every sample against the source (denominators by subtype, case counts, method of ascertainment, time frame, age, sampling frame, genetic confirmation) and all fields in a random 20% of the samples; if more than 1% of the values of the other fields are wrong there, all samples are checked in full.

**Extractor instructions**
Codebook uploaded (extraction_codebook.md): field rules, extraction rules for subtypes, L2-broad categories, non-psychotic diagnoses, disagreements between text and tables, longitudinal reports and overlapping cohorts.

**Extractor masking**
None.

**Extraction reliability**
Single reviewer checking an AI draft. Reported: share of AI values corrected by the reviewer (key and other fields) and share of AI quotes found verbatim in the source.

**Extraction reconciliation procedure**
The reviewer's value is final. Automatic checks: cases ≤ n; subtype counts add up to the total; L2 ≤ L1 within a sample; percentages match counts within rounding; retractions checked through Crossref.

**Extraction procedure justification**
The fields that enter the results are checked in every sample. In three of the author's earlier reviews the reviewer corrected 10 of 24,558 values drafted by the AI, so the other fields are checked in a sample.

**Data management and sharing**
AI drafts, verification files and final tables (forms/samples.csv, forms/estimates.csv) are kept in git and released on GitHub and Zenodo at submission.

**Miscellaneous extraction details**
The form is piloted on three studies; any rule added in the pilot goes to deviations.md with a date.

---

## Synthesis and Quality Assessment

**Planned data transformations**
Whole-sample counts derived as the sum of subtype counts where needed (flagged); cases derived from percentages and denominators where needed (flagged); logit transformation within the GLMM.

**Missing data**
Samples without extractable counts are listed, not imputed. Missing moderator values are coded as not reported; moderator analyses use the samples with data.

**Data validation**
Automatic consistency checks (see Extraction reconciliation) and the reviewer's check of the key fields against the source.

**Quality assessment**
JBI Critical Appraisal Checklist for Studies Reporting Prevalence Data (Munn et al., 2014, 2015), nine items, decision rules adapted to PWS (forms/rob_jbi.md; sample size n ≥ 62 for ±10 percentage points at an expected 20%); genetic confirmation of PWS coded separately. AI draft with quotes; reviewer decision. No summary score. GRADE adapted for event rates (Iorio et al., 2015) and GRADE for the odds ratio.

**Synthesis plan**
Random-effects binomial–normal GLMM on the logit scale (metafor::rma.glmm, measure = "PLO") for deletion, mUPD and all people with PWS, at each level, with at least three independent samples; within-study odds ratio for mUPD versus deletion with a random-effects logistic model with fixed study effects (rma.glmm, measure = "OR", model = "UM.FS"; studies without cases in either group carry no information on it and are listed); 95% CI and 95% prediction interval; τ² and I². One estimate per sample per analysis by a fixed priority (interview; clinical; records; informant; then the authors' primary; then the median logit; lifetime estimates only in the primary analysis; latest follow-up with the largest denominator). Three-level moderator model using all estimates (lme4::glmer, binomial; check with metafor::rma.mv and cluster-robust inference): pre-specified multivariable model with subtype, mean age and method, with the prevalence it predicts at mean ages of 15, 25 and 35 years for each subtype; exploratory moderators one at a time when k ≥ 10.

**Criteria for conclusions / inference criteria**
The review is descriptive: estimates are interpreted through their CIs and prediction intervals and graded with GRADE; differences between subtypes and subgroups are described with their CIs and moderator tests, without confirmatory hypothesis tests.

**Synthesist blinding**
None.

**Synthesis reliability**
Analysis code is released; results are reproduced from a clean copy of the repository before submission.

**Synthesis reconciliation procedure**
Not applicable (single author).

**Publication bias analyses**
Funnel-plot asymmetry tests are not used as inference for proportions (Hunter et al., 2014); logit prevalence is plotted against its standard error, prevalence is regressed on 1/√n, and peer-reviewed estimates are compared with grey literature. For the odds ratio, a funnel plot is shown when k ≥ 10.

**Sensitivity analyses / robustness checks**
On the primary outcome and the odds ratio: (1) adding L2-broad estimates; (2) interview or clinical ascertainment only; (3) genetically confirmed samples only; (4) mUPD only, without "non-deletion" groups; (5) adult samples only; (6) population-based, census or consecutive samples only; (7) the alternative report for partly overlapping samples; (8) adding current-only estimates; (9) excluding preprints, theses, conference abstracts and reports; (10) inverse-variance REML pooling of logits and log odds ratios with Hartung–Knapp (0.5 continuity correction for zero cells), and for the odds ratio also a model with random study effects and all studies kept (UM.RS); (11) leave-one-out and influence diagnostics.

**Synthesis procedure justification**
GLMMs avoid the problems of transformed-proportion pooling and Freeman–Tukey back-transformation and handle zero cells, common in small PWS samples (Stijnen et al., 2010; Schwarzer et al., 2019; Lin & Chu, 2020). One model for the odds ratio is fixed in advance and others are shown as sensitivity analyses, as Jackson et al. (2018) suggest; prediction intervals convey heterogeneity (IntHout et al., 2016; Migliavaca et al., 2022); three-level models use all estimates without double counting samples (Van den Noortgate et al., 2013).

**Synthesis data management and sharing**
Analysis scripts, data and results are released on GitHub with a Zenodo DOI at submission.

**Miscellaneous synthesis details**
Fewer than three samples in a stratum: estimates are tabulated and shown in forest plots without a pooled value.
