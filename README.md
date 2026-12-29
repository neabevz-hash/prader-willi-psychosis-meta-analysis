# Psychotic illness in Prader-Willi syndrome by genetic subtype: data and code

Records, decisions, extracted data and analysis code for

> Rekhert, M. (2026). *Lifetime prevalence of psychotic illness in Prader-Willi syndrome by genetic subtype: a systematic review and meta-analysis* [Manuscript submitted for publication].

- Protocol (OSF Registries, registered 22 December 2026 before the final search): https://doi.org/10.17605/OSF.IO/F3CU6
- Preprint (Zenodo, not peer reviewed): https://doi.org/10.5281/zenodo.25752080
- Archived release (Zenodo): https://doi.org/10.5281/zenodo.25749952
- Author: Martin Rekhert, Higher School of Psychology, Turan University, Almaty, Kazakhstan (ORCID [0009-0001-2402-2031](https://orcid.org/0009-0001-2402-2031))

## The review in brief

- **Question.** How common is psychotic illness over the lifetime in people with Prader-Willi syndrome (PWS), separately for the deletion and for maternal uniparental disomy (mUPD)?
- **Search.** Ten databases and indexes and seven reference lists, 22 and 29 December 2026: 62,306 records, 5,184 screened by two language models of two companies, 1,048 reports sought, 364 read, 40 eligible (37 samples, 30 independent studies).
- **Decisions.** The reviewer decided on every report proposed as eligible or uncertain, checked the main values of every sample, and measured the misses of the models on a blind sample (none clearly eligible among 150 double exclusions).
- **Main results.** Lifetime prevalence 9.2% (95% CI 5.7-14.7) with a deletion and 24.8% (13.2-41.8) with mUPD, 12 samples each; odds ratio 4.0 (1.8-9.2). In adult samples 13.4% and 46.3%, odds ratio 6.4 (3.9-10.7).

## Repository layout

All study files are under `papers/pws-meta/`.

| Path | Contents |
| --- | --- |
| `protocol.md`, `deviations.md` | registered protocol (v1.2) and every later change with its date |
| `search/` | search, de-duplication and recall scripts; `runs/`: logs with every query, records without abstracts |
| `screening/` | prompt, labels of both models with checksums, blind validation sample and its statistics |
| `fulltext/` | prompt, proposals, decisions, counts for the flow diagram, retrieval log |
| `extraction/` | prompt, jobs, drafts with quotations, verification files, corrections |
| `forms/` | `samples.csv` and `estimates.csv` (the data), codebook, rules for risk of bias |
| `analysis/` | data selection, R and Python scripts, results, figures; `first_analysis_2026-12-25/`: results before the later additions |
| `manuscript/` | tables, references, supplementary files and the scripts that build them |
| `harness/` (top level) | runner for the language models |

Some working notes and decision files are in Russian; codes, data and results are in English.

## Reproducing the analysis

R 4.6.1 with `metafor`, `lme4`, `clubSandwich`, `ggplot2` and `jsonlite`; Python 3.12 (standard library). From the top folder:

```
python papers/pws-meta/extraction/finalize.py --run 2026-12-22
python papers/pws-meta/analysis/build_data.py
Rscript papers/pws-meta/analysis/analysis.R
python papers/pws-meta/analysis/grade.py
Rscript papers/pws-meta/analysis/check_main.R
Rscript papers/pws-meta/analysis/figures.R
python papers/pws-meta/manuscript/make_tables.py
python papers/pws-meta/manuscript/make_supplement.py
```

Not redistributed: abstracts and raw exports of the databases, and the full texts of the reports. The searches and the model runs need the keys named in `.env.example`; the analysis does not.

## License

Data and documents: CC BY 4.0 (`LICENSE-DATA.md`). Code: MIT (`LICENSE`).
