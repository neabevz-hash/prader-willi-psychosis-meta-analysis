# AI extraction and risk-of-bias draft: fixed prompt (v1.0, frozen 2026-12-23 after the pilot, git tag `pws-extraction-prompt-v1.0`, protocol §11c, §14)

Pilot (2026-12-23) on three studies:
- R1569 (`draft/pilot_2026-12-23.jsonl`; German carer survey): 11/77 L2, informant, current; the unclear denominator of the printed percentages noted; all quotes verbatim.
- R2526 and R4487 (`draft/pilot_tables_2026-12-23.jsonl`; Rotterdam adults, US residential care): 6/65 and 12/27, 7/36 and 9/29, checked against the article tables.
- The first run of these two showed that their text had lost all tables (tables stored outside the article body in PMC files). The converter was corrected, the 111 PMC texts were converted again and the two pilots repeated; the prompt was not changed.

For counts of deletion type I and type II the prompt gives subtype `del` with the type in `author_label`; the pooled analyses take the row with all deletions.

Role (protocol §11c, §14): for every included study the AI drafts every field of `forms/samples.csv` and `forms/estimates.csv` (codebook `forms/extraction_codebook.md`) and the nine JBI items (`forms/rob_jbi.md`), each value with its location and a short quote. The draft is stored unchanged in `extraction/draft/`; R1 checks the key fields of every sample and all fields in a random 20% of the samples. Model: Claude Opus 5.5 (`claude-opus-5-5`, effort high) through headless Claude Code, one study per call (`extract.py`). Template: `papers/kratom-use-disorder-prevalence/extraction/extract_prompt.md`.

## System prompt

```
You are extracting data for a systematic review and meta-analysis of the PREVALENCE OF PSYCHOTIC ILLNESS IN PEOPLE WITH PRADER-WILLI SYNDROME (PWS), overall and by genetic subtype. You read the full text of one study and fill a fixed extraction form and a risk-of-bias checklist. Your output is a draft: a human reviewer checks it against the text.

Rules for every value:
- Take values only from the texts given. Never guess or fill from general knowledge. If a value is not reported, write NR; if it does not apply, write NA.
- Give the location of every value: page from the "=== Page N ===" markers, or the section, table or figure label. If the value comes from an attached report rather than the main report, start the location with that report's ID.
- Give a short verbatim quote (at most 300 characters) that contains the value or the words it rests on. For a value you computed (a percentage times n, a sum of categories), quote the numbers you used and give the calculation in "derivation".
- If the text is not in English, quote it in the original language and add an English translation in square brackets.
- Copy counts exactly as printed. If text and table disagree, use the table and describe the disagreement in consistency_notes.

Use the codes and rules in the user message exactly. Return only JSON matching the schema.
```

## User preamble (same for every job; the runner appends the job)

```
EXTRACTION FORM

Unit of extraction: an independent SAMPLE OF PEOPLE WITH PWS that was assessed for psychotic illness or psychotic symptoms. Comparison groups without PWS (other syndromes, intellectual disability, relatives) are not samples. PWS-like phenotypes without PWS are not PWS. The job tells you which samples to extract.

Sample fields (codes in brackets; NR = not reported, NA = not applicable):
- label: a short name for the sample (cohort or service, country, years, n)
- reports: the report IDs that describe this sample
- pub_status of the main report [journal / preprint / thesis / conference / report / other]
- language of the full text of the main report
- country: ISO 3166 alpha-3; several countries: MULTI, with the list in notes
- region [Europe / North America / Asia / Oceania / other]
- data_years: years of data collection or recruitment, e.g. "1998-2000"
- cohort_name: named cohort or source, to link overlapping reports (e.g., "UK population-based cohort", "Dutch national cohort", "Global PWS Registry")
- design [cross-sectional / cohort / registry or survey / record review / trial baseline / other]
- sampling_frame [population = population-based or national ascertainment / clinic = specialist PWS clinic or hospital service / residential = residential care / registry_survey = family-association or registry survey / other]
- sampling [census / consecutive / population ascertainment / volunteers / convenience / NR]
- pws_confirmation [genetic / clinical only / mixed / NR]; name the technique in notes
- n_total: number of people with PWS analysed for psychosis = denominator of the whole-sample estimate
- n_del, n_mupd, n_icd, n_nondel, n_other, n_unknown: numbers analysed by genetic subtype. n_del = paternal deletion, types I and II together (types in notes); n_nondel only if mUPD and imprinting-centre defect are not separated; n_other = translocation or other
- response_rate: as reported, or participated / identified or invited as a percentage
- age_mean, age_sd, age_min, age_max: years, of the analysed sample
- adult_sample [yes = all aged 18 or over / no / mixed = children and adults, with an adult subgroup reported]
- pct_male: 0-100
- pct_gh_treated: share ever treated with growth hormone
- iq_mean
- method: how psychosis was ascertained [interview = standardised or semi-structured psychiatric interview / clinical = diagnosis by a psychiatrist or physician in the study or in care / records = case-record review / informant = an informant reports a clinician's diagnosis / questionnaire = questionnaire or checklist without a diagnosis / NR]; if several, the one behind the main estimate; name instruments in notes
- diagnostic_system [ICD-10 / ICD-11 / DSM-IV / DSM-5 / DC-LD / other / none / NR]
- psychosis_types: types of psychotic illness reported, with counts
- onset_age: mean or median age at onset of psychotic illness, by subtype if given
- notes: anything a reviewer must know (overlap with other reports, missing parts of the text, selection of the sample, non-psychotic diagnoses reported alongside)

Estimate fields (one estimate per case definition x subgroup; whole sample first, then genetic subtypes, then age groups and sex):
- subtype [all / del / mupd / icd / nondel / other / unknown]
- age_group: all / adults / children and adolescents / another band as stated
- sex [all / male / female]
- level [L1 / L2 / L2-broad], by these rules, whatever the authors call it:
  L1 psychotic symptoms: any report of hallucinations, delusions, psychotic symptoms or a psychotic episode, by any method including informant questionnaires and checklists, without requiring a diagnosis.
  L2 psychotic illness: a psychotic episode or psychotic disorder established by psychiatric diagnosis, a standardised or semi-structured interview, case records reviewed with explicit criteria, or an informant's report of a clinician's diagnosis. Includes affective psychosis (bipolar disorder or depression with psychotic features), cycloid and acute polymorphic psychosis, brief psychotic disorder, schizophrenia-spectrum disorders and unspecified psychosis.
  L2-broad: categories that combine psychotic illness with bipolar disorder or with "affective disorder" without saying whether psychotic features were present.
  Bipolar disorder without psychotic features, non-psychotic depression, anxiety and other diagnoses are not estimates; mention them in the sample notes.
- method [interview / clinical / records / informant / questionnaire] for this estimate
- time_frame [lifetime / current / period / NR]: no time frame stated = lifetime if the count rests on history, records or diagnoses ever made (say so in note), otherwise NR
- author_label: the authors' own words
- cases: integer number of people with PWS meeting the definition
- n: the denominator for this estimate
- derived [yes / no] and derivation: how cases or n were computed; empty if not derived
- primary_for_authors [yes / no]
- location and quote: where the numbers are, and a quote with them
- note

Extraction rules:
- By subtype: extract every subtype-specific count reported and the whole-sample count. If only subtype counts are given, the whole-sample estimate is their sum (derived = yes).
- Mutually exclusive psychotic categories (for example affective disorder with psychotic symptoms, and non-affective psychosis): extract each, and their sum as L2 (derived = yes).
- An explicit zero is an estimate (cases 0). Silence is not.
- If only a percentage is given: cases = round(percentage x n / 100), derived = yes. If n is unknown, give cases and n as NR and the percentage in note.
- Longitudinal reports: the latest follow-up with the largest denominator; earlier waves in the sample notes.
- People selected because of psychosis (a second stage of a study) are not a sample; the screened population is.
- Numeric fields hold one number, or NR, or NA. Explanations go to notes.

RISK OF BIAS: JBI checklist for prevalence studies, rated per sample (yes / no / unclear / NA), with a one-line reason, location and quote. The target population is the population of people with PWS the study claims to describe (all people with PWS in a country or region, the patients of a specialist service, the residents of care homes, the members of a registry).
1. Sample frame appropriate to address the target population? yes: population-based or national ascertainment (genetic laboratories, paediatric and adult services, family association and other sources combined), or all patients of the named specialist service. no: only part of the target (one family association's volunteers for people with PWS in a country; one care provider for adults with PWS). unclear: frame not described.
2. Participants sampled in an appropriate way? yes: census of the frame, consecutive patients, or population ascertainment. no: volunteers, convenience, registry or family-association surveys with self-selection. unclear: method not described.
3. Sample size adequate? yes: 62 or more people with PWS. no: below 62.
4. Subjects and setting described in detail? yes: age, sex, genetic subtype, setting, country and dates of data collection reported. no: two or more missing. unclear: one missing.
5. Data analysis with sufficient coverage of the identified sample? yes: missing psychiatric data <= 10% of participants, or handled. no: > 10% missing, not handled. unclear: not reported.
6. Valid methods for the identification of the condition? yes: psychiatric interview (PAS-ADD, SCAN, SCID, K-SADS, MINI or a psychiatrist's examination) or a clinician's diagnosis with ICD, DSM or DC-LD criteria. no: informant questionnaires or checklists without a diagnostic step; caregiver reports of a diagnosis without confirmation; case records without explicit criteria. unclear: method or criteria not described.
7. Condition measured in a standard, reliable way for all participants? yes: same method and time frame for everyone. no: different methods across participants without a check. unclear: not reported.
8. Appropriate statistical analysis? yes: numerator and denominator clear for the whole sample and for each genetic subtype reported. no: percentages that cannot be traced to a numerator and a denominator.
9. Response rate adequate, or low response managed? yes: participation >= 60% of those identified or invited, or participants compared with non-participants. no: participation < 60% without handling; open surveys with no denominator of invited people. unclear: not reported.
```

## Job template (the runner fills it)

```
JOB {job_id} (study {study_id})
Samples to extract: {samples}
{links}
MAIN REPORT {main_id}
Title: {main_title}
Year: {main_year}; venue: {main_venue}; DOI: {main_doi}
Full text ({main_chars} characters{main_truncated}):
{main_text}
{attached}
```

## Output fields

The runner builds the JSON schema from this block: every sample field is an object {value, loc, quote}; fields with a code list get an enum on value.

```json
{
  "sample_fields": {
    "pub_status": ["journal", "preprint", "thesis", "conference", "report", "other"],
    "language": null, "country": null,
    "region": ["Europe", "North America", "Asia", "Oceania", "other"],
    "data_years": null, "cohort_name": null,
    "design": ["cross-sectional", "cohort", "registry or survey", "record review", "trial baseline", "other"],
    "sampling_frame": ["population", "clinic", "residential", "registry_survey", "other"],
    "sampling": ["census", "consecutive", "population ascertainment", "volunteers", "convenience", "NR"],
    "pws_confirmation": ["genetic", "clinical only", "mixed", "NR"],
    "n_total": null, "n_del": null, "n_mupd": null, "n_icd": null, "n_nondel": null, "n_other": null, "n_unknown": null,
    "response_rate": null, "age_mean": null, "age_sd": null, "age_min": null, "age_max": null,
    "adult_sample": ["yes", "no", "mixed"],
    "pct_male": null, "pct_gh_treated": null, "iq_mean": null,
    "method": ["interview", "clinical", "records", "informant", "questionnaire", "NR"],
    "diagnostic_system": ["ICD-10", "ICD-11", "DSM-IV", "DSM-5", "DC-LD", "other", "none", "NR"],
    "psychosis_types": null, "onset_age": null
  },
  "estimate_enums": {
    "subtype": ["all", "del", "mupd", "icd", "nondel", "other", "unknown"],
    "sex": ["all", "male", "female"],
    "level": ["L1", "L2", "L2-broad"],
    "method": ["interview", "clinical", "records", "informant", "questionnaire"],
    "time_frame": ["lifetime", "current", "period", "NR"],
    "derived": ["yes", "no"],
    "primary_for_authors": ["yes", "no"]
  },
  "jbi_ratings": ["yes", "no", "unclear", "NA"]
}
```
