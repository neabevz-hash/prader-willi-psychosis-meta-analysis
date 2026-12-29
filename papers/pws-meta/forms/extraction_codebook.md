# Data extraction codebook (v1.2)

Two linked tables, as in the misophonia, sports-betting and kratom reviews. `samples.csv` has one row per independent sample of people with Prader-Willi syndrome. `estimates.csv` has one row per case definition × sample × subgroup (genetic subtype, age group, sex). Unknown = `NR` (not reported); not applicable = `NA`. The form is deliberately short: only the fields the analyses in protocol §15 use.

**Procedure (protocol §11c).**
- The AI assistant pre-fills every field from the full text with the source location (page, table or figure) and a short quote. The draft is stored unchanged in `extraction/draft/`.
- R1 checks the key fields (**[K]**) of every sample against the source table or text in Markdown files (`extraction/verify_md.py`) and accepts or corrects them. The other fields are AI drafts: R1 checks all of them in a random 20% of the samples and, if more than 1% of these values are wrong, in every sample. The resulting values go to `samples.csv` and `estimates.csv`.
- The share of AI-drafted values that R1 corrected and the share of AI quotes found verbatim in the source are reported.
- The form is piloted on three studies before use. Any rule added in the pilot goes to `deviations.md` with a date.

## samples.csv

| Field | Rule |
| --- | --- |
| `sample_id` | `S###`; one per independent sample of people with PWS |
| `study_id` | `ST###`; links multiple samples and reports |
| `report_ids` | `rec_id`s of all reports of this sample, `;`-separated; the first one supplies data |
| `first_author`, `year`, `doi` | of the main report |
| `pub_status` | journal / preprint / thesis / conference / report / other |
| `language` | language of the full text |
| `country` | ISO 3166 alpha-3; multi-country samples: `MULTI` + list in `notes` |
| `region` | Europe / North America / Asia / Oceania / other (filled from country) |
| `data_years` | years of data collection or recruitment, e.g. `1998-2000`; `NR` |
| `cohort_name` | named cohort or source, to link overlapping reports (e.g. UK population-based cohort; Dutch national cohort; Global PWS Registry) |
| `design` | cross-sectional / cohort / registry or survey / record review / trial baseline / other |
| `sampling_frame` **[K]** | population (population-based or national ascertainment) / clinic (specialist PWS clinic or hospital service) / residential (residential care) / registry_survey (family association or registry survey) / other |
| `sampling` **[K]** | census / consecutive / population ascertainment / volunteers / convenience / NR |
| `pws_confirmation` **[K]** | genetic (technique in `notes`) / clinical only / mixed / NR |
| `n_total` **[K]** | number of people with PWS analysed for the psychiatric outcome |
| `n_del`, `n_mupd`, `n_icd`, `n_nondel`, `n_other`, `n_unknown` **[K]** | numbers analysed by genetic subtype: deletion (type I and II together; types in `notes`); mUPD; imprinting-centre defect; "non-deletion" when mUPD and ICD are not separated; translocation or other; unknown |
| `response_rate` | as reported, or n participated / n identified or invited |
| `age_mean`, `age_sd`, `age_min`, `age_max` **[K]** | years, of the analysed sample |
| `adult_sample` | yes (all ≥ 18) / no / mixed with an adult subgroup reported |
| `pct_male` | 0–100 |
| `pct_gh_treated` | share ever treated with growth hormone, if reported |
| `iq_mean` | if reported |
| `method` **[K]** | interview (instrument in `notes`) / clinical / records / informant / questionnaire (L1 only) — as in protocol §13 |
| `diagnostic_system` | ICD-10 / ICD-11 / DSM-IV / DSM-5 / DC-LD / other / none |
| `psychosis_types` | types of psychotic illness reported (affective or bipolar with psychotic features / cycloid or acute polymorphic / schizophrenia-spectrum / unspecified), with counts if given |
| `onset_age` | mean or median age at onset of psychotic illness, by subtype if given |
| `jbi_1` … `jbi_9` | yes / no / unclear / NA (see `rob_jbi.md`) |
| `jbi_notes` | one line per item rated no or unclear |
| `notes` | anything else |

## estimates.csv

| Field | Rule |
| --- | --- |
| `estimate_id` | `E####` |
| `sample_id` | link |
| `subtype` **[K]** | all / del / mupd / icd / nondel / other / unknown |
| `age_group` | all / adults (≥ 18) / children and adolescents (< 18) / other band (state it) |
| `sex` | all / male / female |
| `level` **[K]** | L1 / L2 / L2-broad by protocol §13, whatever the authors' label |
| `method` **[K]** | interview / clinical / records / informant / questionnaire |
| `time_frame` **[K]** | lifetime / current / period (state it) / NR |
| `author_label` | authors' wording, e.g. "psychotic illness", "affective disorder with psychotic symptoms", "bipolar disorder" |
| `cases` **[K]** | integer; if only a % is given: round(% × n / 100), and `derived = yes` |
| `n` **[K]** | denominator for this estimate |
| `derived` | yes / no |
| `primary_for_authors` | yes, if the authors call this their main estimate |
| `location` | page, table or figure where the numbers are |
| `notes` | |

## Extraction rules

- **By subtype.** Extract every subtype-specific count reported, and the whole-sample count. When only subtype counts are given, the whole-sample estimate is their sum (`derived = yes`).
- **Separate psychotic categories.** If a study reports mutually exclusive categories with psychotic features (affective disorder with psychotic symptoms, non-affective psychosis), extract each and their sum as L2 (`derived = yes`).
- **Time frame.** No time frame stated: `lifetime` if the count rests on history, records or diagnoses ever made (say so in `notes`), otherwise `NR`.
- **L2-broad** is not part of the primary outcome. If a category combines psychotic illness with bipolar disorder, or reports "affective disorder" without saying whether psychotic features were present, code L2-broad and quote the wording.
- **Non-psychotic diagnoses** (non-psychotic depression, bipolar disorder without psychotic features, anxiety) are not extracted as estimates; note them in `samples.notes` if the study reports them alongside psychosis.
- If counts in the text and a table disagree, take the table and note it.
- **Longitudinal reports of one cohort:** the latest follow-up with the largest denominator enters; earlier waves are noted only.
- **Overlap:** cohorts reported in several papers (UK population-based cohort; Dutch national cohort; US multicentre cohorts) are linked by `cohort_name`, country, recruitment years, n and authors; the most complete report with subtype data supplies the data (protocol §11b).
