# Protocol: Psychotic illness in Prader-Willi syndrome — a systematic review and meta-analysis of prevalence by genetic subtype, age and case definition

**Version 1.2, frozen on 2026-12-22** (git tag `pws-prereg-v1.2`) before the final search and before any title/abstract screening. Versions 1.0 (2026-12-21) and 1.1 (2026-12-22) were never registered; what changed is listed in `deviations.md`. Structured by PRISMA-P 2015 (Moher et al., 2015; Shamseer et al., 2015); item numbers in brackets. Built on the kratom protocol (`papers/kratom-use-disorder-prevalence/protocol.md`, v1.0), which follows the sports-betting and misophonia protocols. Every reference is verified by DOI via Crossref (`registration/references.md`).

---

## Administrative information

**[1] Title.** Psychotic illness in Prader-Willi syndrome: a systematic review and meta-analysis of prevalence by genetic subtype, age and case definition.

**[2] Registration.** OSF Registries, registered on 2026-12-22 at 09:01 UTC: https://osf.io/f3cu6, DOI [10.17605/OSF.IO/F3CU6](https://doi.org/10.17605/OSF.IO/F3CU6). Generalized Systematic Review Registration form (van den Akker et al., 2023), with the frozen protocol and the registration package (protocol, forms, search and screening code, the AI screener prompt, the check-run logs); field texts in `registration/osf.md`. The final search starts after the registration. Adding the registration identifiers here is the only change made to this file after freezing.

**[3a] Author and contact.** Martin Rekhert, MA student in clinical psychology, Turan University, Almaty, Kazakhstan. ORCID 0009-0001-2402-2031. mrexert@gmail.com.

**[3b] Contributions.** Single author (R1): conceptualisation, eligibility criteria, the blind validation of the screening, eligibility decisions on full texts, verification of the extracted results, risk-of-bias judgements, interpretation, final manuscript. AI models are used as tools for the tasks in §9–§11 and §15:
- titles and abstracts are screened by two models of two companies, Claude Sonnet 5.5 (Anthropic) and DeepSeek V4.1 Flash (DeepSeek); R1 measures their errors on a blind sample and does not review every record (§11b);
- Claude Opus 5.5 (Anthropic, through Claude Code) drafts full-text proposals, data extraction and risk-of-bias ratings, and is the third screening model if the validation calls for it;
- Claude also drafts search code, analysis code, translations and text.
What a model decides alone and what R1 checks is stated at each step. The use of AI is disclosed in the Methods and in the AI declaration.

**[4] Amendments.** Any change after registration is dated, justified and logged in `deviations.md`, and reported in the registration and in the paper.

**[5] Support.** No funding, no sponsor, no conflicts of interest. The author has no ties to PWS patient organisations or to companies developing treatments for PWS.

---

## Introduction

**[6] Rationale.**

Prader-Willi syndrome (PWS) is a rare neurodevelopmental disorder (about 1 in 10,000–30,000 births) caused by the loss of expression of paternally expressed genes in the chromosome 15q11–q13 imprinted region. About 65–75% of cases are due to a paternal deletion, 20–30% to maternal uniparental disomy (mUPD) and 1–3% to an imprinting-centre defect (Cassidy et al., 2012). Beyond hyperphagia and obesity, PWS carries a high risk of psychiatric illness, and psychotic illness — often of acute onset, with affective and cycloid features — appears from adolescence onwards, more often in people with mUPD (Boer et al., 2002; Soni et al., 2008; Aman et al., 2024). Because the mUPD subtype doubles the expression of maternally expressed genes in 15q11–q13, the contrast between subtypes has made PWS a genetic model for psychosis (Aman et al., 2018; Abdeltawab et al., 2026). Clinicians, families and services need to know how often psychotic illness occurs, at which ages, and how much the risk differs by subtype.

One meta-analysis pooled odds ratios of psychiatric illness between deletion and mUPD (Yang et al., 2013: 13 studies to 2012, fixed-effect model, odds ratio for psychiatric illness 0.14 for deletion versus mUPD). It did not pool prevalence, reported psychiatric illness and bipolar disorder rather than psychotic illness, did not distinguish case definitions and did not model age. A systematic review of psychotic illness in PWS (Aman et al., 2024) described 18 cohort studies with 1,556 participants and 89 single cases and found higher rates with mUPD in 13 of 16 cohorts with known subtype, but did not pool the data. Other syntheses cover neighbouring questions: mental-health symptom scores in children with neurogenetic syndromes (Glasson et al., 2020), unipolar depression in PWS (Walton & Kerr, 2016), and health problems by genetic subtype in adults (Rosenberg et al., 2022, with a meta-analysis of body mass index). No PROSPERO or OSF registration of a meta-analysis on psychosis in PWS was found (`novelty/novelty.md`, 2026-12-21).

Single-study estimates vary widely — from none or a few cases in samples of children to about half or more of adults with mUPD (Boer et al., 2002; Soni et al., 2008; Sinnema et al., 2011; Rosenberg et al., 2022). The variation probably reflects the genetic subtype, the age of the sample (psychotic illness usually starts in late adolescence or early adulthood), the case definition (reported psychotic symptoms versus a diagnosed psychotic illness; informant questionnaires versus psychiatric interviews), the time frame (current versus lifetime) and the sampling frame (population-based ascertainment, specialist clinics, residential care, family-association surveys). A pooled, definition-aware and age-aware estimate by subtype is missing.

**[7] Objectives.**

Review question (CoCoPop; Munn et al., 2015):
- **Condition:** psychotic illness (§13), and psychotic symptoms as a broader level.
- **Context:** any country, setting and year.
- **Population:** people with PWS of any age (§8), not selected because of psychiatric illness.

Objectives:
1. **Primary.** Estimate the lifetime prevalence of psychotic illness (level L2, §13) in people with PWS, separately for the deletion and mUPD subtypes.
2. Estimate the within-study odds ratio of psychotic illness for mUPD versus deletion.
3. Estimate the prevalence of psychotic illness in all people with PWS (subtypes combined) and in adult samples.
4. Estimate the prevalence of psychotic symptoms (level L1).
5. Examine sources of heterogeneity: age, method of case ascertainment, time frame, sampling frame, genetic confirmation, region, year of data collection, sex composition, risk of bias.

The review is descriptive and tests no confirmatory hypotheses. Expectations stated in advance, to be checked rather than tested: prevalence is higher in mUPD than in deletion; higher in adult samples than in samples that include children; higher at L1 than at L2; lifetime estimates exceed current estimates.

---

## Methods

### [8] Eligibility criteria

**Study designs.** Cross-sectional studies, cohort studies (baseline or follow-up), registry, record-review and survey studies, genotype–phenotype comparisons, and the baseline or screening data of trials — any design that reports how many people with PWS in a defined sample had psychotic illness or psychotic symptoms.

**Prader-Willi syndrome.** Diagnosed by genetic testing (methylation analysis, FISH, MS-MLPA, microsatellite or SNP analysis, chromosomal analysis) or by clinical criteria (Holm et al., 1993); genetic confirmation is coded. PWS-like phenotypes without a PWS diagnosis (Schaaf-Yang syndrome, 15q11–q13 duplication, 6q16 deletions, "Prader-Willi-like" syndromes) are not PWS.

**Inclusion criteria.**
- I1. A sample, or a reported subsample, of at least 10 people with PWS.
- I2. The sample was not selected because of psychiatric illness (§8, E1).
- I3. Psychotic illness or psychotic symptoms were assessed by psychiatric examination or diagnosis, a standardised or semi-structured interview (for example PAS-ADD, SCAN, SCID, K-SADS, MINI), review of case records, a structured informant questionnaire or checklist with a psychosis section, or an informant report of a diagnosis.
- I4. The study reports the number or proportion of people with PWS who met a case definition (§13), with the denominator, overall or by genetic subtype, or enough data to derive them.
- I5. Any language, any publication year, any publication status: journal article, preprint, thesis, conference abstract or report with sufficient data.

**Exclusion criteria.**
- E1. Samples selected because of psychiatric illness: psychiatric inpatients or outpatients with PWS, referrals to mental-health services, people with PWS selected because of psychosis or behaviour problems. Recorded, not pooled.
- E2. Case reports and case series (fewer than 10 people with PWS, or any series selected because of psychosis).
- E3. Reviews, editorials, commentaries, guidelines without primary data.
- E4. Animal, cellular and other preclinical studies; PWS-like phenotypes without PWS.
- E5. Psychiatric outcomes reported only as scale scores (means), behaviour without a psychosis category, or psychotropic medication use without a diagnosis — recorded, not pooled.
- E6. Duplicate reports of the same sample; reports are linked and the most complete one supplies the data (§11b).

### [9] Information sources

Turan University has no subscription access to Web of Science, PsycINFO or Embase. Coverage relies on open indexes, Scopus through its search API, non-English terms and citation searching:

- **PubMed**; **Europe PMC** (MEDLINE, PMC and preprints from medRxiv, Research Square, PsyArXiv, SSRN, Preprints.org); **OpenAlex**; **Semantic Scholar**; **Scopus** (Search API: titles and identifiers; abstracts come from the other sources); **Crossref** (posted content, reports, theses); **DataCite** (theses, OSF, Zenodo, figshare); **OpenAIRE Graph** and **CORE** (institutional repositories, theses, reports).
- **Non-English terms** in OpenAlex: Japanese, Chinese, Korean and Russian names of PWS (§10). Records in Latin-script languages are found through "Prader-Willi".
- **Citation searching:** the reference lists of the syntheses in §6 and of related reviews (Aman et al., 2024; Yang et al., 2013; Walton & Kerr, 2016; Rosenberg et al., 2022; Abdeltawab et al., 2026; Aman et al., 2018; Bonnot et al., 2016), through OpenAlex; after full-text screening, backward and forward citation searching of the included studies through OpenAlex. Records from citation searching are screened like the others.

**Recall checks.** Two sets of studies from the reference lists of Aman et al. (2024) and Yang et al. (2013), DOIs or PMIDs checked:
- `search/seed_set.csv`: 16 cohort studies whose titles name psychosis or psychiatric illness (built before the check run). Such titles are easy to find, so this set is a lenient test;
- `search/seed_hard.py`: 15 studies of behaviour, genetic subtypes, comorbidity and biology whose titles do not name psychosis (added after the check run). It tests the records that concept B could lose.
Both sets were chosen by title; whether a study counts psychotic illness is decided at full text. Recall on both is reported for the check run and for the final search, and for each screening model (how many of the 31 it keeps); misses are examined one by one.

### [10] Search strategy

Two concepts. **Concept A (Prader-Willi syndrome)** is searched in every source: Prader-Willi, Prader Willi, Prader-Labhart-Willi, Prader Labhart Willi, Prader-Willi-Labhart, Labhart-Willi, Prader-Labhart-Willi-Fanconi (PubMed adds the MeSH term Prader-Willi Syndrome and `prader*[tiab]`). No date or language limits. **Concept B (psychiatric, behavioural or health outcomes)** is applied locally to the retrieved title and abstract by `search/dedup.py`, identically for all sources, because the sources differ in Boolean support: psychosis and affective terms (psychos*, psychotic, schizo*, bipolar, mania, manic, hypomani*, affective, mood, depress*, cycloid, catatoni*, hallucinat*, delusion*, paranoi*), psychiatric terms (psychiatr*, psychopatholog*, psychotrop*, antipsychotic, neuroleptic, lithium, mood stabili*, antidepress*, mental health, mental illness, mentally ill, mental state or status, emotional disorder/problem/disturbance, DSM, ICD-10/11, PAS-ADD, CBCL, Developmental Behaviour Checklist), behaviour terms (behaviour problems/disturbances/disorders/phenotype/profile/features/characteristics/difficulties/symptoms/outcomes, maladaptive, challenging, aberrant or problem behaviour, temper outbursts), health-outcome and age terms (comorbid*, morbidity, health problems, medical problems, natural history, ageing, aging, older adults, elderly, mortality), and psychiatric terms in Spanish, Portuguese, French, Italian, German and Dutch. A record without an abstract passes if its title has a psychiatric, behavioural, age or follow-up term (psych*, mental, behavio*, emotion*, mood, affective, depress*, bipolar, schizo*, catatoni*, hallucinat*, delusion*, adult(s), ageing, aging, older, elderly, follow-up, longitudinal, natural history, morbid*, mortality). **Records with Prader-Willi syndrome in the title pass on a wider list as well**, because cohorts often report psychiatric diagnoses only in a table: anxiety, obsess*, compuls*, OCD, ritualis*, repetitive behaviour, autis*, ASD, skin picking, self-injury, self-harm, tantrum, outburst, aggressi*, neuropsychiatr*, psychological, psychosocial, names of common psychotropic drugs, clinical features/characteristics/profile/spectrum/course/outcomes/manifestations/presentation/findings, diagnoses, hospitali*, life expectancy, mental disorders or problems, genetic subtype(s), genotype–phenotype, adults, quality of life, health; without an abstract, also adolescen*, young adult, phenotyp*, genotyp*, subtype, clinical, outcome, cohort, survey, hospital in the title. Records in Japanese, Chinese, Korean or Cyrillic script pass on the same terms in their own language (psychiatric or mental, psychology, behaviour, emotion, depression, bipolar, mania, schizophrenia, hallucination, delusion, comorbidity, adult, prognosis, natural history, long-term follow-up); records found only through citation searching are kept without concept B. Exact strings: `search/search.py` and `search/dedup.py`; reported per PRISMA-S (Rethlefsen et al., 2021).

| Source | Query form |
| --- | --- |
| PubMed | concept A terms in `[tiab]`, `prader*[tiab]`, `"Prader-Willi Syndrome"[Mesh]` |
| Europe PMC | `TITLE_ABS:"…"` with concept A |
| OpenAlex | `title_and_abstract.search` with concept A |
| OpenAlex, non-English | プラダー・ウィリー, プラダーウィリー, プラダー・ウィリ, 普拉德-威利, 普拉德威利, 小胖威利, 普瑞德威利, Прадера-Вилли, Прадера–Вилли, Прадера — Вилли, 프라더-윌리, 프래더-윌리, 프라더윌리 |
| Semantic Scholar | bulk search with concept A |
| Scopus | `TITLE-ABS-KEY("Prader-Willi" OR "Prader Willi" OR "Prader-Labhart-Willi" OR "Labhart-Willi")`, in three publication-year slices (before 2006, 2006–2015, after 2015), because start-based paging stops at 5,000 records |
| Crossref | relevance-sorted `query.bibliographic` queries (Prader-Willi syndrome; … psychosis; … psychiatric; … mental health; … behaviour; … adults), kept while title or abstract contains a PWS term |
| DataCite | concept A in titles, descriptions and subjects |
| OpenAIRE (Graph API v2), CORE | Prader-Willi, Prader Labhart Willi |
| Citation searching | reference lists of seven syntheses (OpenAlex `referenced_works`), records with a PWS term |

**Check run (2026-12-21; de-duplication and concept B revised on 2026-12-22; `search/runs/2026-12-21-check/`).**

| Source | Records |
| --- | --- |
| OpenAlex | 9,290 |
| Semantic Scholar | 8,566 |
| OpenAIRE | 8,252 |
| Scopus | 7,702 |
| PubMed | 5,557 |
| Europe PMC | 5,025 |
| Crossref | 3,039 |
| DataCite | 762 |
| Citation searching (references of seven syntheses with a PWS term) | 231 |
| OpenAlex, non-English | 112 |
| CORE | 0 (server error 500 on every request on 2026-12-21) |
| **Total** | **48,536** |

- After de-duplication: 13,492 unique records; removed before screening: 192 non-study records and 8,996 records outside concept B (4,138 of them without an abstract); **4,304 to screen** (2,060 passed concept B on title and abstract, 679 on the title alone, 1,469 on the wider list for records with PWS in the title, 96 in non-Latin script; 933 have no abstract or almost none; 346 come only from Scopus, 166 only from pointer sources).
- All 231 records from citation searching were also found by the database searches.
- Recall in the screening list: **16 of 16** and **15 of 15**.
- Two faults were found on this run and corrected before freezing:
  - the first version of concept B dropped studies of anxiety, compulsions and behaviour by genetic subtype in PWS (one of the 15 studies of the second set); the wider list for records with PWS in the title was added;
  - records were merged on identical titles, and dozens of different works are titled "Prader-Willi syndrome": one merged record held 49 DOIs, and one study of the second set was hidden under another title. Titles now join records only if their DOIs and PMIDs do not contradict each other, and generic titles also need the same first author. Merged records that hold more than one PubMed article fell from 38 to 11; these share a DOI.
- CORE answered every request with a server error; it is run again with the final search, and its absence is reported if it is still down. The OpenAIRE Graph API moved from v1 to v2 in December 2026; the v2 endpoint is used.
- Stand test of the screener prompt (`screening/llm/stand_test_2026-12-21-check_*.jsonl`, `screening/stand_test_ids.py`): 14 records chosen to cover the decision types (four seed studies, a 2026 mental-health cohort, three studies of behaviour or compulsions by subtype, a systematic review, a mouse study of Schaaf-Yang syndrome, a case report, a growth-hormone study, a commentary without abstract, a Russian-language record). Claude Sonnet 5.5, DeepSeek V4.1 Flash and Claude Opus 5.5 each gave an expected label on all 14.

The final search runs with the frozen code after registration and before screening; dates, counts and software versions go to `search_log.json`. Raw exports are archived with the data release.

### [11] Study records

**[11a] Data management.** As in the kratom review, with the corrected title rule (§10): git repository with dated commits; de-duplication on DOI (version suffixes ignored), PMID and normalised title with years within ±1 (`search/dedup.py`); pointer sources attached to the database record with the same title; records that every source types as a non-study record removed automatically. Rule 7: concept B (§10). Records removed by rules 5 and 7 stay in `records_unique.jsonl` with the reason and are reported as "removed before screening". Data and code are released on GitHub with a Zenodo DOI at submission.

**[11b] Selection process.**
- **Title and abstract: two AI models of two companies, validated by R1 on a blind sample.**
  1. **Two passes.** Claude Sonnet 5.5 (`claude-sonnet-5-5`, effort high, headless Claude Code) and DeepSeek V4.1 Flash (`deepseek/deepseek-v4.1-flash-1214`, snapshot of December 2026, through OpenRouter with the provider pinned to DeepSeek, default parameters, up to two retries after an off-schema reply) label every record independently with the same frozen prompt (`screening/llm_screener_prompt.md`): include / unsure / exclude, a reason code and a one-sentence note, "unsure" whenever in doubt. The models see title, year, venue, record type and abstract.
  2. **Rule.** A record goes to full text if at least one model labels it include or unsure. A record that both models label exclude is excluded. The list of double exclusions, with reason codes and notes, is part of the open data.
  3. **Blind validation.** After both passes are finished and the SHA-256 hashes of both label files are committed, `screening/validation_sample.py` draws 200 records with a fixed seed (20261221): 150 double exclusions and 50 kept records, mixed in random order. R1 labels them include / unsure / exclude from title, abstract, year, venue, record type and link, without seeing any AI label or the group a record comes from. R1 knows the composition of the sample.
  4. **What follows from it.** Records that R1 labels include or unsure go to full text even if both models excluded them. If at least one double exclusion is a clear **include** for R1, Claude Opus 5.5 labels all double exclusions with the same prompt, and every record it keeps goes to full text. Misses that R1 labels unsure are reported and do not trigger this step. No outcome of the validation leads to a second round of manual screening.
  - **Tool:** Markdown decision files (`screening/screen_md.py`): `+` include, `?` unsure, `-` exclude. The files are committed blank before R1 starts and again when R1 finishes.
  - **Reported** (`screening/validation_stats.py`): agreement of the two models on all records (κ, share of disagreements); the share of double exclusions that R1 would have sent to full text, with a Clopper–Pearson 95% CI and the projected number of records; sensitivity, specificity and κ of the rule against R1, weighted by the size of the two groups, with bootstrap 95% CIs; whether the third model was used and what it added. With no miss among 150 records the upper limit of the share is 2.4%.
  - **Rationale.** Single-reviewer screening misses about 13% of eligible studies (Waffenschmidt et al., 2019); LLM screeners reach high sensitivity on titles and abstracts (Oami et al., 2024). The author's earlier reviews used Claude Opus and Claude Sonnet and a rule by which one miss in a blind calibration sent the AI exclusions back to R1. In four reviews R1 re-screened 7,141 AI exclusions blind; 617 went to full text, 212 of these could be read, and 2 were eligible, both in the review that used a single AI pass. Of 570 eligible reports with labels from both models, Sonnet alone would have lost 3. Re-screening by hand is therefore replaced by a sample that measures the miss rate. Models of two companies are used because models of one family can share their errors.
  - **Pilot of DeepSeek** (`screening/pilot_deepseek/report.md`, 2026-12-22, criterion set in advance): on 200 eligible reports of three earlier reviews DeepSeek kept 194 (97.0%, 95% CI 93.6–98.9) and Sonnet or DeepSeek kept all 200. Sonnet alone had also kept all 200, so this shows no loss, not a gain. Across four reviews the pair would have lost 2 of 570 eligible reports. All six reports that DeepSeek missed were ones that Sonnet had labelled unsure, so on unclear abstracts the pair relies on Sonnet. On 300 random records its κ with Sonnet was 0.87. Eligible reports are known only among records that passed the earlier screening, so misses common to all models cannot be seen in these data.
- **Full text.** Open-access versions (Unpaywall, PMC, repositories, preprint servers); reports without an open version are listed for R1, who may add copies obtained through library or personal access; authors are not contacted. Non-English texts are machine-translated by the AI assistant (Jackson et al., 2019); R1 checks the numbers against the original tables. Claude Opus 5.5 drafts a proposal per report: eligible, unclear or not eligible, the primary exclusion reason, and where the counts of psychotic illness are (table, page, quote). R1 decides every report proposed as eligible or unclear. Of the reports proposed as not eligible, R1 reads a random 30 (seed 20261222; all, if fewer) without seeing the proposal; if one of them is eligible, Claude Sonnet 5.5 reads all reports proposed as not eligible, and R1 decides those it calls eligible or unclear. The other proposals of ineligibility stand, are marked as AI decisions and are listed with their reasons. Reports not obtained are listed as "reports not retrieved".
- **Linking reports.** Several cohorts are reported more than once (for example the UK population-based cohort and the Dutch national cohort). Reports of one sample are linked and the sample is counted once; overlap is judged from country, recruitment source and years, sample size and authors. For partly overlapping samples the larger sample with genetic-subtype data is kept and the alternative is tested in a sensitivity analysis (§15c).
- **AI prompts after screening.** Full-text, extraction and risk-of-bias prompts are written before full-text screening, piloted on three studies, frozen with git tags and committed before use.

**[11c] Data collection process.**
- **Forms.** Two linked tables: `forms/samples.csv` (one row per independent sample of people with PWS) and `forms/estimates.csv` (one row per case definition × sample × subgroup: genetic subtype, age group, sex). Codebook: `forms/extraction_codebook.md`.
- **AI draft.** The AI assistant pre-fills every field with its source location (table, page or quote); the draft is stored unchanged (`extraction/draft/`).
- **Verification.** R1 checks the key fields of every sample against the source table or text in Markdown files (`extraction/verify_md.py`): denominators by subtype, case counts at each level, method of ascertainment, time frame, age, sampling frame, genetic confirmation. The other fields are AI drafts; R1 checks all of them in a random 20% of the samples and, if more than 1% of these values are wrong, in every sample. The share of values that R1 corrected and the share of AI quotes found verbatim in the source are reported.
- **Checks.** Cases ≤ n; subtype counts add up to the total; L2 ≤ L1 within a sample; percentages match counts within rounding; retractions and expressions of concern checked through Crossref.

### [12] Data items

Per sample: report details; country and region; years of data collection; design; sampling frame (population-based or national ascertainment / specialist PWS clinic or hospital service / residential care / family-association or registry survey / other); recruitment of the whole sample or a consecutive series; method of PWS diagnosis (genetic, by technique; clinical only); n analysed, by genetic subtype (deletion, with type I and type II when given; mUPD; imprinting-centre defect; translocation; non-deletion not further specified; unknown); age (mean, SD, range; minimum age); percentage male; growth-hormone treatment (share ever treated); intellectual level if reported; method of case ascertainment (§13); time frame (lifetime, current, period); diagnostic system (ICD-10, ICD-11, DSM-IV, DSM-5, DC-LD, other, none); for every case definition: number of cases and denominator, overall, by genetic subtype, by age group and by sex; type of psychotic illness reported (affective psychosis or bipolar disorder with psychotic features, cycloid or acute polymorphic psychosis, schizophrenia-spectrum, unspecified); age at onset by subtype if given; funding.

### [13] Outcomes and prioritisation

**Outcome.** Proportion of people with PWS meeting a case definition (cases / N), overall and by genetic subtype.

**Case-definition levels.** Fixed with the protocol and applied regardless of the label used by study authors.

| Level | Definition |
| --- | --- |
| L1 psychotic symptoms | any report of psychotic symptoms (hallucinations, delusions) or of a psychotic episode, by any method, including informant questionnaires and screening checklists with a psychosis section, without requiring a diagnosis |
| L2 psychotic illness | a psychotic episode or psychotic disorder, ever (or in the stated time frame), established by psychiatric diagnosis, a standardised or semi-structured interview, review of case records with explicit criteria, or an informant report of a diagnosis made by a clinician. Includes affective psychosis (bipolar disorder with psychotic features, depression with psychotic features), cycloid and acute polymorphic psychosis, brief psychotic disorder, schizophrenia-spectrum disorders and unspecified psychosis. |
| L2-broad | categories that combine psychotic illness with bipolar disorder or with "affective disorder" without saying whether psychotic features were present. Not part of the primary outcome; added in a sensitivity analysis |

Method of ascertainment is coded for every L2 estimate: **interview** (standardised or semi-structured psychiatric interview with the person and an informant), **clinical** (diagnosis by a psychiatrist or physician in the study or in care), **records** (case-record review), **informant** (an informant reports a clinician's diagnosis in a questionnaire). Bipolar disorder without psychotic features, non-psychotic depression and other psychiatric diagnoses are recorded but are not psychotic illness.

**Primary outcome.** Lifetime prevalence of L2 psychotic illness, by genetic subtype: deletion and mUPD. L2-broad and current-only estimates are left out of it and added in sensitivity analyses. If a study reports separate, mutually exclusive categories with psychotic features (for example affective disorder with psychotic symptoms and non-affective psychosis), they are summed. Estimates for "non-deletion" groups (mUPD and imprinting-centre defect together, mostly mUPD) are pooled with mUPD and tested in a sensitivity analysis. Imprinting-centre defects and translocations are tabulated.

**Secondary outcomes:** odds ratio of L2 for mUPD versus deletion within studies; L2 prevalence in all people with PWS and in adult samples; L1 prevalence; prevalence by method of ascertainment.

**One estimate per sample for each analysis.**
- Within a level, in this order: interview; clinical; records; informant; if several remain, the estimate the authors designate as primary; otherwise the median logit prevalence (with an even number, the lower of the two middle values).
- Time frame: lifetime (ever). An estimate without a stated time frame counts as lifetime if it rests on history, records or diagnoses ever made. Current or period estimates are coded as such.
- For longitudinal reports of one cohort: the latest follow-up with the largest denominator.
- Whole-sample or whole-subtype estimates in all pooled analyses; age-group and sex subgroups only in the analyses that need them.

All estimates enter the multilevel moderator analysis (§15b).

### [14] Risk of bias in individual studies

JBI Critical Appraisal Checklist for Studies Reporting Prevalence Data, nine items (Munn et al., 2014, 2015), rated yes / no / unclear with decision rules adapted to PWS (`forms/rob_jbi.md`):
- item 1 — sampling frame appropriate to the target population of people with PWS (population-based or national ascertainment, all patients of a specialist service = yes);
- item 2 — sampling: census, consecutive or population ascertainment = yes; volunteers from family associations or convenience = no;
- item 3 — sample size against the precision for an expected prevalence of 20% ± 10 percentage points (n ≥ 62);
- item 6 — valid identification: interview or psychiatric diagnosis with ICD, DSM or DC-LD criteria = yes;
- item 9 — response rate ≥ 60%, or non-response handled.

Genetic confirmation of PWS is coded separately and used in a sensitivity analysis. The AI drafts each rating with a supporting quote; R1 verifies and decides. No summary score; items 2, 6 and 9 drive the sensitivity analyses.

### [15] Data synthesis

**[15a] Narrative synthesis.** Study characteristics by sampling frame and age; an evidence map of methods × time frames × subtypes; types of psychotic illness and ages at onset by subtype; estimates excluded under E1 and E5 listed, not pooled.

**[15b] Meta-analysis.**
- **Prevalence.** Random-effects binomial–normal generalised linear mixed model on the logit scale (`metafor::rma.glmm`, `measure = "PLO"`, ML), preferred over inverse-variance pooling of transformed proportions and over the Freeman–Tukey back-transformation (Stijnen et al., 2010; Schwarzer et al., 2019; Lin & Chu, 2020), separately for deletion, mUPD, and all people with PWS.
- **Subtype contrast.** (a) Within-study odds ratio of L2 for mUPD versus deletion: random-effects logistic model with fixed study effects (`rma.glmm`, `measure = "OR"`, `model = "UM.FS"`, ML; Stijnen et al., 2010; Jackson et al., 2018). Studies with cases in one group only enter without a continuity correction; studies without cases in either group carry no information on the odds ratio and are listed. As the choice of model matters with small samples, other models are fitted in the sensitivity analyses, as Jackson et al. (2018) suggest; (b) the subtype as a moderator of prevalence in a model on all subtype-specific estimates.
- **Reported:** pooled prevalence and odds ratio with 95% CI and 95% prediction interval (IntHout et al., 2016); τ² on the logit scale; I², interpreted through the prediction interval (Migliavaca et al., 2022).
- **Minimum data:** at least three independent samples per pooled estimate.
- **Subgroups:** genetic subtype; level (L1, L2); adult samples (all participants ≥ 18 years, or an adult subgroup) versus samples that include children; method of ascertainment.
- **Moderator analysis using all estimates.** Three-level model (estimates in samples in studies): `lme4::glmer`, binomial likelihood, nested random intercepts; as a check, `metafor::rma.mv` on logits with cluster-robust inference (Van den Noortgate et al., 2013; Pustejovsky & Tipton, 2022).
  - Pre-specified multivariable model: genetic subtype, mean age (of the subtype group if reported, else of the sample), method of ascertainment (interview or clinical versus records or informant). The prevalence predicted by this model at mean ages of 15, 25 and 35 years is reported for each subtype, because a lifetime prevalence pooled over samples of different ages understates the risk in adults.
  - Exploratory moderators, one at a time, each only when k ≥ 10: time frame; sampling frame; genetic confirmation; region; year of data collection; percentage male; share treated with growth hormone; JBI items 2, 6 and 9; publication status.
  - If a variance component is estimated at zero, that level is dropped and the simpler model reported.

**[15c] Sensitivity analyses** (on the primary outcome and the odds ratio):
1. adding L2-broad estimates;
2. only interview or clinical ascertainment;
3. only genetically confirmed samples;
4. mUPD only (excluding "non-deletion" groups);
5. only adult samples;
6. only population-based, census or consecutive samples (JBI item 2 = yes);
7. the alternative report for partly overlapping samples (§11b);
8. adding current-only estimates;
9. excluding preprints, theses, conference abstracts and reports;
10. other models: inverse-variance random-effects pooling of logits and of log odds ratios (REML, Hartung–Knapp; 0.5 continuity correction for zero cells) instead of the GLMMs; for the odds ratio also random study effects with all studies kept (`model = "UM.RS"`, `drop00 = FALSE`);
11. leave-one-out and influence diagnostics.

**[15d] If pooling is not appropriate** (fewer than three samples in a stratum), estimates are tabulated and shown in forest plots without a pooled value.

**Software.** R 4.6.1 with metafor, lme4 and clubSandwich; versions in `analysis/sessionInfo.txt`. Python 3.12 for search, de-duplication, decision files and the AI runner; Claude Code (headless) for AI drafts, with the version stored with every output. Windows 11.

### [16] Meta-biases

- Funnel-plot asymmetry tests are unreliable for proportions (Hunter et al., 2014) and are not used as inference; logit prevalence is plotted against its standard error, prevalence is regressed on 1/√n, and peer-reviewed estimates are compared with grey literature. For the odds ratio, a funnel plot is shown when k ≥ 10.
- Selective reporting within studies: psychiatric outcomes announced in the methods compared with those reported; studies of psychiatric illness that report psychosis only for one subtype are flagged.

### [17] Confidence in cumulative evidence

GRADE adapted for event rates (Iorio et al., 2015) for the prevalence estimates, and GRADE for the odds ratio: risk of bias (share of weight from samples with "no" on JBI items 2, 6 or 9), inconsistency (prediction interval width), imprecision (CI half-width above 10 percentage points for prevalence; CI crossing 1 or spanning both a small and a large effect for the odds ratio), indirectness (samples far from the target population; few countries), publication bias. Summary-of-findings table.

---

## Load for the human reviewer (fixed in advance; one round)

Based on the check run; the final numbers are reported in the PRISMA flow diagram.

| Stage | Who | Approximate volume |
| --- | --- | --- |
| Title and abstract | two AI models | 4,304 records each |
| Title and abstract, blind validation | R1 | 200 records, once |
| Full texts | AI proposal; R1 decides those proposed as eligible or unclear and a blind random 30 of the rest | several hundred reports sought, about 100–300 expected to be open; about 50–80 decisions by R1 |
| Data extraction | AI draft; R1 checks the key fields | about 20–30 samples, 2–8 estimates each |
| Risk of bias | AI draft; R1 decides | 9 items per included study, each with a quote |

No author contacts and no further rounds of human coding. Limitations: there is no second human reviewer; most records are excluded at title and abstract by two models without a human reading them, and most ineligible full texts by one model. The validation samples measure these errors but do not remove them.

---

## References

`registration/references.md` (built from Crossref by `registration/make_refs.py`).
