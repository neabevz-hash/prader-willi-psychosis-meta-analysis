# Проверка выписанных цифр, часть 1 из 2

Черновик заполнил Opus 5.5, у каждого значения есть место и цитата. Вы проверяете **главные числа** каждой выборки: откройте статью и сверьте таблицу «Главные оценки» и строку «Ключевые поля».

- Всё верно: напишите `да` после «Проверено:».
- Есть ошибка: строка в «Правки», по одной на строку, потом тоже `да`.
  - `E2.cases = 7` или `E2.level = L2` — исправить оценку E2;
  - `n_del = 14` или `age_mean = 21.5` — исправить поле;
  - `E3 удалить`;
  - `+ оценка: subtype=del; age_group=all; sex=all; level=L2; method=clinical; time_frame=lifetime; cases=3; n=20; location=Table 2`;
  - `jbi_6 = no`; `выборка удалить: причина`; после `#` — комментарий.
- **«Проверено отдельно»** — что я уже сверил или предлагаю решить. Согласны — ничего писать не нужно.
- **«Проверить всё»** стоит у 5 случайных выборок из 25: там смотрим все поля и риск смещения. У остальных прочие оценки даны одной строкой, их сверять не обязательно.

**Уровни:** L1 — психотические симптомы без диагноза; L2 — психотическое заболевание (диагноз, интервью, истории болезни с критериями, рассказ близких о диагнозе врача); L2-broad — вместе с биполярным или аффективным расстройством. **NR** — не указано, **NA** — неприменимо.

---

### ST001-1 · Baker 2027 · R0003

**Mental health outcomes in Prader-Willi Syndrome: An Australian cohort study.**

[PDF](../../fulltext/pdf/R0003.pdf) · [текст](../../fulltext/text/R0003.txt) · [онлайн](https://doi.org/10.1016/j.jpsychires.2026.09.029)

> **Проверено отдельно:** Подтипы сгруппированы: «не делеция» = 14 mUPD + 2 с дефектом импринтинга. По протоколу такая группа считается вместе с mUPD.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | NR | **5 / 30** | Page 3, Table 1 | Psychosis ... No 25 83.3 26 86.7 ... Yes 5 16.7 4 13.3 |
| E2 | вся выборка | all | L2 | informant | lifetime | **4 / 30** | Page 3, Table 1 | Psychosis ... Yes 5 16.7 4 13.3 |
| E3 | делеция | all | L1 | questionnaire | NR | **4 / 14** | Page 3, Table 1 | Deletion ... Psychosis ... Yes 4 28.6 3 21.4 |
| E4 | делеция | all | L2 | informant | lifetime | **3 / 14** | Page 3, Table 1 | Deletion ... Psychosis ... No 10 71.4 11 78.6 Yes 4 28.6 3 21.4 |
| E5 | не делеция | all | L1 | questionnaire | NR | **1 / 16** | Page 3, Table 1 | Non-Deletion ... Psychosis ... No 15 93.8 15 93.8 Yes 1 6.25 1 6.3 |
| E6 | не делеция | all | L2 | informant | lifetime | **1 / 16** | Page 3, Table 1 | Non-Deletion ... Psychosis ... Yes 1 6.25 1 6.3 |

**Ключевые поля:** sampling_frame = **other** (Page 2, 1.1 Participants); sampling = **NR**; pws_confirmation = **genetic** (Page 2, 1.1 Participants); n_total = **30** (Page 3, Table 1); n_del = **14** (Page 2, 1.1 Participants; Table 1); n_mupd = **14** (Page 2, 1.1 Participants); n_icd = **2** (Page 2, 1.1 Participants); n_nondel = **16** (Page 2, 1.1 Participants; Table 1); n_other = **0** (Page 2, 1.1 Participants); n_unknown = **0** (Page 2, 1.1 Participants); age_mean = **18.32** (Page 2, 1.1 Participants); age_sd = **13.69** (Page 2, 1.1 Participants); age_min = **3** (Page 2, 1.1 Participants); age_max = **45** (Page 2, 1.1 Participants); method = **informant** (Page 2, 1.2.2 Mental health)

Расхождения в самой статье: The Discussion (p.4) says psychosis 'was confirmed in 3 out of 4 individuals'. Table 1 shows 5 parent-reported or confirmed and 4 confirmed in the whole sample. The '3 of 4' matches only the deletion group (4 and 3), so the Table 1 figures were used. Table 1 subtype counts add up to the whole-sample counts (1+4=5; 1+3=4). Not about psychosis: for suicidality, Table 1 shows 3 confirmed (n=30) but only 2 parent-reported or confirmed (n=29), although confirmed cases should be a subset. pct_male is derived: (30-17)/30 = 43.3%.

Правки:
- 

Проверено: 

---

### ST002-1 · Mahmoud 2027 · R0009

**Influence of Molecular Genetic Classes on Behavior in Prader-Willi Syndrome.**

[PDF](../../fulltext/pdf/R0009.pdf) · [текст](../../fulltext/text/R0009.txt) · [онлайн](https://doi.org/10.1002/ajmg.b.70034)

> **Проверено отдельно:** Случаи посчитаны из процентов; в тексте и таблицах статьи они местами расходятся, взяты таблицы. Та же выборка RDCRN, что в R4031, но больше: в общий расчёт пойдёт она.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | lifetime | **25 / 292** (расчёт: Table 1: 7+3+15=25; same as Table 2: 12+13=25) | Table 1 (page 5); Table 2 (page 6) | Visual hallucinations 7 (5%) 3 (5%) 15 (16%) 0.016 |
| E2 | вся выборка | all | L1 | questionnaire | lifetime | **23 / 292** (расчёт: Table 1: 10+3+10=23; same as Table 2: 15+8=23) | Table 1 (page 5); Table 2 (page 6) | Delusion 10 (7%) 3 (5%) 10 (11%) 0.508 |
| E3 | делеция | all | L1 | questionnaire | lifetime | **16 / 182** (расчёт: Table 3 deletion GH-treated 9 + non-GH-treated 7 = 16; n from Results) | Table 3 (page 7); Results page 5 | Visual hallucinations 9 (5%) 7 (6%) 0.792 3 (2%) 6 (5%) 0.741 |
| E4 | делеция | all | L1 | questionnaire | lifetime | **15 / 182** (расчёт: Table 3 deletion GH-treated 11 + non-GH-treated 4 = 15) | Table 3 (page 7) | Delusion 11 (6%) 4 (3%) 0.571 4 (2.5%) 4 (4%) 0.470 |
| E5 | mUPD | all | L1 | questionnaire | lifetime | **9 / 99** (расчёт: Table 3 UPD GH-treated 3 + non-GH-treated 6 = 9) | Table 3 (page 7) | Visual hallucinations 9 (5%) 7 (6%) 0.792 3 (2%) 6 (5%) 0.741 |
| E6 | mUPD | all | L1 | questionnaire | lifetime | **8 / 99** (расчёт: Table 3 UPD GH-treated 4 + non-GH-treated 4 = 8) | Table 3 (page 7) | Delusion 11 (6%) 4 (3%) 0.571 4 (2.5%) 4 (4%) 0.470 |
| E9 | вся выборка | adults (>18 years) | L1 | questionnaire | lifetime | **15 / 92** | Table 1 (page 5) | Visual hallucinations 7 (5%) 3 (5%) 15 (16%) 0.016 |
| E12 | вся выборка | adults (>18 years) | L1 | questionnaire | lifetime | **10 / 92** | Table 1 (page 5) | Delusion 10 (7%) 3 (5%) 10 (11%) 0.508 |

Прочие оценки: E7 вся выборка, 3-12 years, L1: 7/139; E8 вся выборка, 12-18 years, L1: 3/61; E10 вся выборка, 3-12 years, L1: 10/139; E11 вся выборка, 12-18 years, L1: 3/61.

**Ключевые поля:** sampling_frame = **clinic** (Page 4, Methods); sampling = **NR**; pws_confirmation = **genetic** (Page 4, Methods); n_total = **292** (Page 4, Methods; Page 5, Results); n_del = **182** (Page 5, Results); n_mupd = **99** (Page 5, Results); n_icd = **NA**; n_nondel = **NA**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **3** (Page 4, Methods); age_max = **NR**; method = **questionnaire** (Page 4, Methods; Page 9, limitations)

Расхождения в самой статье: 1) Text vs tables (tables used): the text gives visual hallucinations 10% and delusion 8.6%. Tables 1 and 2 give 25/292 (8.6%) for hallucinations and 23/292 (7.9%) for delusion, so the text's 8.6% seems to belong to hallucinations. 2) Subtype counts 182 deletion + 99 UPD = 281, not 292; 11 people have no stated subtype, even though the Methods say all 292 had DEL or mUPD. 3) Table 3 percentages seem to use GH-group totals (181/111) as denominators (e.g. deletion anxiety 67=37% of 181). The text's subtype percentages (VH 6% vs 3%, delusions 5% vs 3%) match counts over 292. Subtype estimates here use n=182 and n=99. 4) Table 3 subtype sums match the Table 2 totals (VH 16+9=25; delusion 15+8=2…

Правки:
- 

Проверено: 

---

### ST003-1 · Saavedra 2026 · R0415 · Проверить всё

**Cognitive and behavioural correlates of psychosis in genetic subtypes of Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R0415.pdf) · [текст](../../fulltext/text/R0415.txt) · [онлайн](https://doi.org/10.1016/j.jpsychires.2026.06.054)

> **Проверено отдельно:** Уровень. В статье только «documented history of psychosis», без диагноза и критериев. По §13 протокола истории болезни дают L2, только если названы критерии, поэтому в черновике L1. Предлагаю оставить L1, а L2 проверить в анализе чувствительности. То же в R4458 и R1178: правило должно быть одно на все три.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | records | lifetime | **6 / 30** | Page 3, 2.1 Participants | Of the 30 hospital dataset participants, 6 had a documented history of psychosis (4 mUPD, 2 deletion). |
| E2 | mUPD | all | L1 | records | lifetime | **4 / 13** | Page 2-3, 2.1 Participants | (13 mUPD, 16 deletions, 1 unknown subtype) ... 6 had a documented history of psychosis (4 mUPD, 2 deletion) |
| E3 | делеция | all | L1 | records | lifetime | **2 / 16** | Page 2-3, 2.1 Participants | (13 mUPD, 16 deletions, 1 unknown subtype) ... 6 had a documented history of psychosis (4 mUPD, 2 deletion) |

**Ключевые поля:** sampling_frame = **other** (Page 2, 2.1 Participants); sampling = **convenience** (Page 2, 2.1 Participants); pws_confirmation = **genetic** (Page 2, 2.1 Participants); n_total = **30** (Page 3, 2.1 Participants); n_del = **16** (Page 2, 2.1 Participants); n_mupd = **13** (Page 2, 2.1 Participants); n_icd = **0** (Page 2, 2.1 Participants); n_nondel = **NA**; n_other = **0** (Page 2, 2.1 Participants); n_unknown = **1** (Page 2, 2.1 Participants); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **records** (Page 3, 2.1 Participants)

Расхождения в самой статье: The abstract (13 mUPD, 16 deletions, 1 unknown; n=30) matches Methods 2.1. The psychosis counts 4+2=6 match the total, which implies 0 cases in the unknown-subtype participant. Age, sex, IQ and GH data are said to be in the Supplementary Material, which was not provided.

**Все остальные поля**

- pub_status: journal — Page 1: «Journal of Psychiatric Research 201 (2026) 498–506»
- language: English — Page 1: «Cognitive and behavioural correlates of psychosis in genetic subtypes of Prader-Willi syndrome»
- country: GBR — Page 2, 2.1 Participants: «Individuals with PWS were recruited via NHS Trusts, residential care settings, and the UK PWS Association.»
- region: Europe — Page 2, 2.1 Participants: «assessed in person at Addenbrooke's Hospital between 2018 and 2023»
- data_years: 2018-2023 — Page 2, 2.1 Participants: «who were assessed in person at Addenbrooke's Hospital between 2018 and 2023»
- cohort_name: Cambridge PWS hospital-based cognitive cohort (Addenbrooke's Hospital) — Page 2-3, 2.1 Participants: «The first set (hospital dataset) included 30 individuals with genetically confirmed PWS ... All participants with PWS in the online sample were drawn from the …»
- design: cross-sectional — Page 2, 2.1 Participants: «who were assessed in person at Addenbrooke's Hospital between 2018 and 2023»
- response_rate: NR — NR: «NR»
- adult_sample: no — Page 3, 2.1 Participants: ages not reported; 'no' means adu…: «Age and gender were recorded for all participants.»
- pct_male: NR — Page 3, 2.1 Participants: «Age and gender were recorded for all participants.»
- pct_gh_treated: NR — Page 3, 2.1 Participants: «another participant was taking a growth hormone alongside an antidepressant»
- iq_mean: NR — Page 4, 3.2 (in Supplementary Table S2, not available): «On WASI-II indices, no subtype differences remained significant following correction for multiple testing (Table S2).»
- diagnostic_system: NR — NR: «NR»
- psychosis_types: NR (only 'documented history of psychosis' given; no type breakdown) — Page 3, 2.1 Participants: «6 had a documented history of psychosis (4 mUPD, 2 deletion)»
- onset_age: NR — NR: «NR»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **no** — Recruited through NHS Trusts, residential care and the UK PWS Association. This is not population ascertainment or all patients of one service.
- jbi_2, способ отбора: **no** — Recruitment and consent through services and the association. No census or consecutive sampling is described, so people likely selected themselves.
- jbi_3, размер выборки: **no** — n = 30, which is below 62.
- jbi_4, описание выборки: **no** — Subtype, setting, country and dates are reported. Age and sex distribution are not reported in the main text (two items missing).
- jbi_5, охват (пропуски): **yes** — Psychosis history is reported for all 30. Missing data concern cognitive measures only.
- jbi_6, как определяли случай: **unclear** — 'Documented history of psychosis' with no description of the source, the diagnosing clinician or the criteria.
- jbi_7, одинаково у всех: **unclear** — How psychosis history was ascertained for each participant is not reported.
- jbi_8, числитель и знаменатель: **yes** — Numerators and denominators are clear for the whole sample and for the mUPD and deletion groups.
- jbi_9, отклик: **unclear** — Number invited or identified is not reported.

Правки:
- 

Проверено: 

---

### ST004-1 · Cintra 2024 · R1178

**Investigating the correlation between genotype and phenotype in Prader-Willi syndrome: a study of 45 cases from Brazil.**

[текст](../../fulltext/text/R1178.txt) · [онлайн](https://doi.org/10.1186/s13023-024-03157-2)

> **Проверено отдельно:** Уровень: строка «Psychosis» из историй болезни, без критериев. Правило то же, что для R0415: L1.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | records | lifetime | **1 / 45** (расчёт: Sum of subtype counts: deletion 1 + UPD 0 = 1; n = 29 + 16 = 45) | Table 1 | Psychosis / 3,4% / 1 / 0% / 0 / P(2)=1,000 |
| E2 | делеция | all | L1 | records | lifetime | **1 / 29** | Table 1 | Pacients with deletion (n=29) ... Psychosis / 3,4% / 1 |
| E3 | mUPD | all | L1 | records | lifetime | **0 / 16** | Table 1 | Pacients with UPD (n=16) ... Psychosis / ... / 0% / 0 |

**Ключевые поля:** sampling_frame = **clinic** (Methods, Patients and samples); sampling = **NR**; pws_confirmation = **genetic** (Abstract; Results); n_total = **45** (Table 1); n_del = **29** (Table 1; Results); n_mupd = **16** (Table 1; Abstract); n_icd = **0** (Discussion); n_nondel = **NA**; n_other = **0** (Results); n_unknown = **0** (Table 1); age_mean = **9** (Discussion); age_sd = **NR**; age_min = **1** (Discussion); age_max = **28** (Discussion); method = **records** (Methods, Analysis of medical records; R…)

Расхождения в самой статье: (1) Sex: the text says 21 boys and 24 girls, but the Table 1 male-genital items imply 22 males (del 6/37.5% → 16; UPD 1/16.7% → 6) and the female items imply 23 females (5/38.5% → 13; 2/20% → 10). pct_male is taken from the text (21/45). Separately, the MS-MLPA subgroup is 18 female and 15 male. (2) Results say '45 (40%)' confirmed and '121 (60%)' normal out of 166; the true shares are 27% and 73%. (3) The Discussion says deletions were found in '58%' and not found in '52%' of patients (adds up to 110%). Elsewhere the text gives 29/45 (64%) deletions and 19/33 (58%) in the in-house MS-MLPA. (4) Table 1 'Night-awakening' UPD 6,1% for 1/16 should be 6.3%; this does not affect psychosis. (5) A…

Правки:
- 

Проверено: 

---

### ST005-1 · Dykens 2024 · R1211

**The Prader-Willi syndrome Profile: validation of a new measure of behavioral and emotional problems in Prader-Willi syndrome.**

[текст](../../fulltext/text/R1211.txt) · [онлайн](https://doi.org/10.1186/s13023-024-03045-9)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | period | **229 / 873** (расчёт: 26.2% x 873 / 100 = 228.7 -> 229; the denominator is not stated, so the combined sample o…) | Table 4 | Sees or talks to people who are not there. 26.2% |
| E2 | вся выборка | all | L1 | questionnaire | period | **85 / 873** (расчёт: 9.7% x 873 / 100 = 84.7 -> 85; the denominator is not stated, so the combined sample of 8…) | Table 4 | Reports hearing voices that others do not (could be scary or friendly voices). 9.7% |

**Ключевые поля:** sampling_frame = **registry_survey** (Phase 4: Large-scale profile administra…); sampling = **volunteers** (Informed consent); pws_confirmation = **mixed** (Participants); n_total = **873** (Participants; Table 1); n_del = **460** (Table 1); n_mupd = **290** (Table 1); n_icd = **27** (Relations with IQ, adaptive behavior an…); n_nondel = **NA**; n_other = **17** (Table 1); n_unknown = **78** (Table 1); age_mean = **18.00** (Table 1); age_sd = **10.81** (Table 1); age_min = **5** (Participants); age_max = **61** (Participants); method = **questionnaire** (Phase 3: Preliminary pilot data analyses)

Расхождения в самой статье: The share with deletions is 53.7% in the Participants text but 52.7% in Table 1; the table value was used. Age SD is 10.87 in the text and 10.81 in Table 1; the table value was used. ICD is 3.2% in Table 1 (= 28 of 873) but n = 27 in the text; the text count was used for n_icd. The regional split (9 participants = 1.2%) implies a denominator of about 750-761, so the region data probably cover the registry only. The subtype t-tests have df = 759 (n = 761), which does not match the 777 people with deletion, mUPD or ICD derived from Table 1. Table 4 gives no denominator; the hair-pulling item is from the pilot only, and the other items are from the large-scale study and/or the combined sample.

Правки:
- 

Проверено: 

---

### ST006-1 · Feighan 2024 · R1228

**Exploring Neurocognitive Factors Underlying Autism and Hyperphagia in Prader-Willi Syndrome**

[PDF](../../fulltext/pdf/R1228.pdf) · [текст](../../fulltext/text/R1228.txt) · страницы PDF: 52–80

> **Проверено отдельно:** Считается из процентов. По полу (2 + 4) и по подтипам (3 + 0 + 2 + 1) выходит 6 из 38, по возрасту (1 + 4) выходит 5. Берём 6.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | делеция | 12-52 years (>=12) | L2 | informant | lifetime | **3 / 17** (расчёт: 18% x 17 = 3.06, rounded to 3) | p.47, Table 3.2, DEL column | DEL n 17 ... Psychosis % 18 |
| E3 | mUPD | 12-52 years (>=12) | L2 | informant | lifetime | **0 / 5** (расчёт: 0% x 5 = 0) | p.47, Table 3.2; p.47 Section 3.3.2 | mUPD n 5 ... Psychosis % 0 ... none were reported as having a clinical diagnosis of psychosis. |
| E4 | дефект импринтинга | 12-52 years (>=12) | L2 | informant | lifetime | **2 / 2** (расчёт: 100% x 2 = 2) | p.47, Table 3.2, IC column | IC n 2 ... Psychosis % 100 |
| E5 | подтип неизвестен | 12-52 years (>=12) | L2 | informant | lifetime | **1 / 14** (расчёт: 7% x 14 = 0.98, rounded to 1) | p.47, Table 3.2, NK column | NK n 14 ... Psychosis % 7 |
| E7 | вся выборка | adults >=18 years | L2 | informant | lifetime | **4 / 21** (расчёт: 19% x 21 = 3.99, rounded to 4) | p.47, Table 3.2 | ≥18 years n 21 ... Psychosis % 19 |

Прочие оценки: E1 вся выборка, 12-52 years (>=12), L2: 6/38; E6 вся выборка, adolescents 12-17 yea…, L2: 1/17; E8 вся выборка, male, L2: 2/14; E9 вся выборка, female, L2: 4/24; E10 вся выборка, children 4-11 years, L2: 0/15; E11 вся выборка, 4-52 years (all who c…, L2: 6/53.

**Ключевые поля:** sampling_frame = **registry_survey** (p.45, Section 3.2); sampling = **volunteers** (p.45, Section 3.2); pws_confirmation = **NR**; n_total = **38** (p.47, Table 3.2); n_del = **17** (p.47, Table 3.2); n_mupd = **5** (p.47, Table 3.2); n_icd = **2** (p.47, Table 3.2); n_nondel = **NA**; n_other = **NR**; n_unknown = **14** (p.47, Table 3.2); age_mean = **NR**; age_sd = **NR**; age_min = **12** (p.46, Table 3.1; p.47 Table 3.2); age_max = **52** (p.46, Section 3.3; p.49 Table 3.5); method = **informant** (p.45, Section 3.2)

Расхождения в самой статье: 1) Table 3.2 gives psychosis as 16% of 38 (= 6), and the subtype counts (3+0+2+1) and sex counts (2+4) also sum to 6. But the age bands give 6% of 17 = 1 and 19% of 21 = 4, which sums to 5 (5/38 = 13%). The table total of 6 is used. 2) The four subtype counts for all 61 (25+17+2+18) sum to 62, not 61, and 17/61 is 28%, not the printed 26%. 3) Psychotropic medication is 16/38 in the results but 12/38 in the discussion (16/38 = 42%). 4) Onset of any psychiatric disorder is given as range 6-23 y, yet the text says no one under 12 had a psychiatric diagnosis. 5) Speech and language therapy attendance is 92% (56/61) in the results but 97% in the discussion. 6) The response rate of 94% is 61/65 p…

Правки:
- 

Проверено: 

---

### ST007-1 · González-Domenech 2024 · R1253

**Prader-Willi syndrome in a large sample from Spain: general features, obesity and regular use of psychotropic medication.**

[текст](../../fulltext/text/R1253.txt) · [онлайн](https://doi.org/10.1111/jir.13123)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | informant | lifetime | **6 / 177** | Results, General characteristics (p. 7) | Among them, there were 6 participants with an F2 diagnosis (non-affective psychosis), 9 with an F3 (affective disorder) |

**Ключевые поля:** sampling_frame = **registry_survey** (Methods, Participants and procedure); sampling = **volunteers** (Methods, Participants and procedure); pws_confirmation = **genetic** (Methods, Participants and procedure); n_total = **177** (Methods; Table 1); n_del = **127** (Table 1); n_mupd = **45** (Table 1); n_icd = **5** (Table 1 footnote); n_nondel = **NA**; n_other = **NR**; n_unknown = **0** (Methods, Participants and procedure); age_mean = **20.7** (Table 2); age_sd = **9.2** (Table 2); age_min = **6** (Table 2); age_max = **48** (Table 2); method = **informant** (Methods, Data collection)

Расхождения в самой статье: Table 1 subtype counts (127 + 45 + 5 imprinting defect) add up to 177. Text and Table 1 agree: 30/177 (16.9%) had any psychiatric diagnosis (PD 23, mUPD 6). The age comparison sentence for people with a diagnosis is repeated word for word in the text. Table 4 gives the mood stabiliser figure as '33.7% (11/30)'; 11/30 is 36.7%. Table 1 alcohol cell for PD reads '2/0 (1.6%)', which looks like a typo. None of these affect the psychosis estimate.

Правки:
- 

Проверено: 

---

### ST008-1 · Wieting 2024 · R1569

**Psychiatric care for people with Prader-Willi syndrome-characteristics, needs and barriers.**

[текст](../../fulltext/text/R1569.txt) · [онлайн](https://doi.org/10.1111/jar.13266)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | informant | current | **11 / 77** | p.2, 4.1 Comorbid diagnoses; Figure 1b | The most common was impulse control disorder in 25% (n = 13), followed by psychotic episodes in 21.2% (n = 11) and depression in 15.4% (n = 8) of comorbid psychiatric individuals with PWS. |

Прочие оценки: E2 вся выборка, male, L2: 8/44; E3 вся выборка, female, L2: 3/33.

**Ключевые поля:** sampling_frame = **registry_survey** (p.2, Methods); sampling = **volunteers** (p.2, Methods); pws_confirmation = **NR**; n_total = **77** (p.2, Demographics; p.4, Table 1); n_del = **27** (p.4, Table 1); n_mupd = **20** (p.4, Table 1); n_icd = **6** (p.4, Table 1); n_nondel = **NA**; n_other = **NR**; n_unknown = **24** (p.4, Table 1 (derived 77-27-20-6); p.5,…); age_mean = **23.1** (p.2, Demographics); age_sd = **NR**; age_min = **3** (p.2, Demographics); age_max = **58** (p.2, Demographics); method = **informant** (p.2, Methods; p.2, 4.1)

Расхождения в самой статье: 1) The Figure 1b percentages are shares of about 52 current psychiatric diagnoses (13/52=25%, 11/52=21.2%, 8/52=15.4%), but the text says they are shares of 'comorbid psychiatric individuals' (n=34; 11/34=32.4%). 2) Subtype known: text says 68.9%, but Table 1 gives 27+20+6=53/77=68.8%. 3) Antipsychotics: 24.6% (n=19), but 19/77=24.7%. 4) The chi-square values for ambulatory vs hospital treatment by age are swapped between the text (hospital 12.341, ambulatory 11.541) and Table 1. 5) Table 1 accommodation sums to 76/77. 6) Table 1 age groups are '<18' and '>18'.

Правки:
- 

Проверено: 

---

### ST009-1 · Rice 2023 · R1991 · Проверить всё

**The relationship between endogenous oxytocin and vasopressin levels and the Prader-Willi syndrome behaviour phenotype.**

[текст](../../fulltext/text/R1991.txt) · [онлайн](https://doi.org/10.3389/fendo.2023.1183525)

Та же выборка в R1466: [PDF](../../fulltext/pdf/R1466.pdf) · [текст](../../fulltext/text/R1466.txt) · [онлайн](https://doi.org/10.1016/j.ijpsycho.2024.112429)

> **Проверено отдельно:** Подтипы. В тексте Methods: 15 с делецией и 11 с mUPD. Табл. 1 этой же статьи и табл. 2 второй статьи (R1466) дают наоборот. По нашему правилу при расхождении берём таблицу, так и сделано: mUPD 3/15, делеция 2/11. Обратный вариант (3/11 и 2/15) проверим в анализе чувствительности.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | informant | lifetime | **6 / 30** | Methods, Participants | Six participants with PWS had a history of psychosis, three with mUPD, two with deletion and one with an imprinting centre defect. |
| E2 | mUPD | all | L2 | informant | lifetime | **3 / 15** | Methods, Participants; Table 1 | three with mUPD ... Genetic subtype / mUPD / 15 (25%) |
| E3 | делеция | all | L2 | informant | lifetime | **2 / 11** | Methods, Participants; Table 1 | two with deletion ... Deletion / 11 (18.3%) |
| E4 | дефект импринтинга | all | L2 | informant | lifetime | **1 / 1** | Methods, Participants | one had an imprinting centre defect. Six participants with PWS had a history of psychosis, three with mUPD, two with deletion and one with an imprinting centre defect. |

**Ключевые поля:** sampling_frame = **registry_survey** (Methods, Participants; R1466 p.4 1.1); sampling = **volunteers** (Methods, Participants); pws_confirmation = **mixed** (Methods, Participants; R1466 p.4 1.1); n_total = **30** (Methods, Participants; Table 1); n_del = **11** (Table 1); n_mupd = **15** (Table 1); n_icd = **1** (Methods, Participants); n_nondel = **NA**; n_other = **0** (Methods, Participants); n_unknown = **3** (Methods, Participants); age_mean = **22.57** (Table 1); age_sd = **6.17** (Table 1); age_min = **NR**; age_max = **NR**; method = **informant** (R1466 p.4 1.2.6; R1466 p.5 2.1)

Расхождения в самой статье: Genetic subtype: the main-report text (Participants) says 15 deletion, 11 mUPD, 1 ICD, 3 unknown. Main-report Table 1 says mUPD 15 and Deletion 11. Table 6 correlation ns (Deletion 15, UPD 11) agree with the text. R1466 (text and Table 2) says 15 mUPD, 11 deletion, 4 unknown, with no ICD. Following the table rule, I used n_mupd=15 and n_del=11; n_icd=1 and n_unknown=3 come from the main-report text. Psychosis cases: the main-report Participants section says 6 (3 mUPD, 2 deletion, 1 ICD). The main-report Discussion says 'only five'. R1466 says 5 (3 mUPD, 2 deletion), 24 without, which totals 29. I used 6 as the main-report Results value. Growth hormone in Table 2 is printed as 8 (22%), but 8…

**Все остальные поля**

- pub_status: journal — Header: «Year: 2023; venue: Frontiers in endocrinology»
- language: English — Full text: «The relationship between endogenous oxytocin and vasopressin levels and the Prader-Willi syndrome behaviour phenotype»
- country: AUS — Methods, Procedure: «The study was conducted at The University of Sydney's Brain and Mind Centre and the Royal Children's Hospital in Melbourne.»
- region: Oceania — Methods, Procedure: «The University of Sydney's Brain and Mind Centre and the Royal Children's Hospital in Melbourne»
- data_years: NR — Methods: «NR»
- cohort_name: Australian PWS oxytocin/vasopressin and cardiac activity study (University of Sydney; Rice et al.) — Methods, Participants; R1466 p.4 1.1: «Participants included 30 people with PWS (11 female/19 male) and 30 typically developing age-matched controls»
- design: cross-sectional — Abstract; Procedure: «We compared plasma oxytocin and vasopressin and saliva oxytocin levels in 30 adolescents and adults with PWS to 30 typically developing age-matched controls.»
- response_rate: NR — Methods, Participants: «Participants were invited into the study via a flyer»
- adult_sample: no — Abstract: «30 adolescents and adults with PWS»
- pct_male: 63.3 — Methods, Participants; Table 1: «30 people with PWS (11 female/19 male)»
- pct_gh_treated: NR — Table 2: «Growth Hormone / 8 (22%) / 6 (32%) / 2 (18%)»
- iq_mean: 64.14 — Table 1: «Full IQ / 64.14a (15.50)»
- diagnostic_system: NR — Methods: «NR»
- psychosis_types: NR (reported only as 'history of psychosis') — Methods, Participants: «Six participants with PWS had a history of psychosis, three with mUPD, two with deletion and one with an imprinting centre defect.»
- onset_age: NR — Methods: «NR»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **no** — Volunteers who answered flyers from PWS associations and a university website (plus some clinics per R1466); not population-based.
- jbi_2, способ отбора: **no** — Self-selected volunteers.
- jbi_3, размер выборки: **no** — n=30, below 62.
- jbi_4, описание выборки: **unclear** — Age, sex, subtype, setting and country are reported; dates of data collection are missing.
- jbi_5, охват (пропуски): **yes** — The main report gives psychosis history against all 30. R1466 lists 5 yes + 24 no = 29, so one person may be missing (<10%).
- jbi_6, как определяли случай: **no** — Carers reported a psychiatrist's diagnosis (R1466). There was no independent confirmation and no ICD/DSM criteria.
- jbi_7, одинаково у всех: **yes** — Per R1466, the same carer question was put to all participants.
- jbi_8, числитель и знаменатель: **no** — Case counts conflict (6 vs 5), and the subtype denominators are contradictory between text and Table 1.
- jbi_9, отклик: **no** — Open flyer recruitment, so there is no denominator of people invited.

Правки:
- 

Проверено: 

---

### ST010-1 · Salvatore 2023 · R2013

**The Italian registry for patients with Prader-Willi syndrome.**

[текст](../../fulltext/text/R2013.txt) · [онлайн](https://doi.org/10.1186/s13023-023-02633-5)

> **Проверено отдельно:** Табл. 6 считает пациентов: три строки с психозом — это три разных человека, 3 из 165.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | clinical | NR | **3 / 165** (расчёт: Table 6 rows: 'Other psychotic disorder and intermittent explosive disorder' 1 + 'Schizoa…) | Table 6; Clinical data | Other psychotic disorder and intermittent explosive disorder / 1 ... Schizoaffective disorder / 1 ... Other psychotic disorder / 1 |

Прочие оценки: E2 вся выборка, all, L2: 1/165; E3 вся выборка, all, L2: 2/165.

**Ключевые поля:** sampling_frame = **registry_survey** (Participating centres); sampling = **convenience** (Conclusion); pws_confirmation = **genetic** (Patients inclusion criteria); n_total = **165** (Clinical data; Table 6); n_del = **94** (Table 3); n_mupd = **56** (Table 3); n_icd = **2** (Table 3); n_nondel = **NA**; n_other = **2** (Table 3); n_unknown = **11** (Table 3); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **clinical** (Participating centres; Table 6)

Расхождения в самой статье: Genetic subtypes: the text and abstract give 3 imprinting-centre defects. Table 3 gives 2 imprinting-centre defects plus 1 point mutation. I followed the table (n_icd=2; the point mutation went into n_other with the translocation, so n_other=2). The abstract's 61% deletion and 36.4% mUPD do not match 94/165=57.0% and 56/165=33.9% (Table 3). Table 5 (GH): the adult percentages were computed over 165, not 90 (22/165=13.3%; 22/90=24.4%). The abstract and text still describe 13.3% as 'of adult patients'. The text says 'Table 6 shows... altered glucose metabolism (32.3%)', but that is Table 4, which gives 33.3%. Text 9.7% psychiatric disorders = 16/165, which matches the Table 6 total of 16. Tha…

Правки:
- 

Проверено: 

---

### ST011-1 · O'Hora 2022 · R2475

**Neurobehavioral Dimensions of Prader Willi Syndrome: Relationships Between Sleep and Psychosis-Risk Symptoms.**

[текст](../../fulltext/text/R2475.txt) · [онлайн](https://doi.org/10.3389/fpsyt.2022.868536)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | current | **11 / 84** | Summary of Psychosis-Risk Symptoms on PQ-B | 13.1% (n = 11) scored higher than the standardized clinical cut-off score [i.e., >9 points (45)] |
| E2 | вся выборка | all | L1 | questionnaire | current | **11 / 84** | Table 3 | See n, (%) / 11 (13.1) / 9 (23.1) / 0 (0.0) |
| E3 | mUPD | all | L1 | questionnaire | current | **0 / 32** | Table 3 | See n, (%) / 11 (13.1) / 9 (23.1) / 0 (0.0) |
| E4 | другое | all | L1 | questionnaire | current | **9 / 39** | Table 3 | See n, (%) / 11 (13.1) / 9 (23.1) / 0 (0.0) |
| E5 | подтип неизвестен | all | L1 | questionnaire | current | **2 / 13** (расчёт: cases 11 overall - 9 non-mUPD - 0 mUPD = 2; n 84 - 39 - 32 = 13) | Table 3 and note | See n, (%) / 11 (13.1) / 9 (23.1) / 0 (0.0); +13 participants with an unknown mutation type were excluded. |

**Ключевые поля:** sampling_frame = **registry_survey** (Study Procedures and Participants); sampling = **volunteers** (Study Procedures and Participants); pws_confirmation = **genetic** (Study Procedures and Participants); n_total = **84** (Results; Table 3); n_del = **NR**; n_mupd = **32** (Table 3); n_icd = **NR**; n_nondel = **NA**; n_other = **39** (Table 3); n_unknown = **13** (Table 3 note); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **questionnaire** (Prodromal Questionnaire-Brief Version)

Расхождения в самой статье: Text gives Control as 'n = 24, 38.6%'; Table 3 gives 24 (28.6) (24/84 = 28.6%). Table 3 Beliefs for mUPD reads '98 (25.0)', which is presumably 8 (the text says n = 8). Table 3 Confused for mUPD reads 8 (21.9); 8/32 = 25.0%, 7/32 = 21.9%. Sounds 14 (16.8): 14/84 = 16.7%. Imprinting 3 is printed as 2.2% in Table 2 and 2.4% in the abstract; 3/128 = 2.3%. Unknown subtype is 17 in the full sample of 128 and 13 among PQ-B completers. Neurocognitive subset is n = 39 in the abstract and n = 40 in Results. Inclusion criterion is ages 12-50, but the age range is 10-49.

Правки:
- 

Проверено: 

---

### ST012-1 · Rosenberg 2022 · R2526

**Health Problems in Adults with Prader-Willi Syndrome of Different Genetic Subtypes: Cohort Study, Meta-Analysis and Review of the Literature.**

[текст](../../fulltext/text/R2526.txt) · [онлайн](https://doi.org/10.3390/jcm11144033)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | clinical | lifetime | **18 / 92** (расчёт: Sum of subtypes: DEL 6/65 + mUPD 12/27 = 18/92) | Table 2 | Psychosis / 6 (9%) / 0 / 12 (44%) / 1 / <0.001 |
| E2 | делеция | adults | L2 | clinical | lifetime | **6 / 65** | 3.1; Table 2 | Twelve (44%) out of 27 adults with an mUPD had a psychotic episode compared to 6 (9%) out of 65 adults with a DEL (p < 0.001). |
| E3 | mUPD | adults | L2 | clinical | lifetime | **12 / 27** | 3.1; Table 2 | Twelve (44%) out of 27 adults with an mUPD had a psychotic episode |

Прочие оценки: E4 делеция, adults, L2: 1/12; E5 делеция, adults, L2: 3/27; E6 делеция, adults, L2: 2/26.

**Ключевые поля:** sampling_frame = **clinic** (2. Materials and Methods); sampling = **census** (2. Materials and Methods); pws_confirmation = **genetic** (2.1. Genetic Diagnosis); n_total = **92** (Table 2 (Psychosis row)); n_del = **65** (Table 2; 3.1); n_mupd = **27** (Table 2; 3.1); n_icd = **0** (3. Results; 4. Discussion); n_nondel = **NA**; n_other = **NA**; n_unknown = **0** (3. Results); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **clinical** (2. Materials and Methods)

Расхождения в самой статье: Abstract gives mUPD as N = 65; Table 1 and results say 28 (27 with psychosis data), so the table was used. Psychosis counts agree across text, Table 2 (6 DEL, 12 mUPD), Table 3 (DEL 2+4=6; mUPD 8+4=12, 1 missing among GH-treated), Tables 4-5 (DEL-1 0+1=1; DEL-2 1+2=3). Deletion sizing: 12+27+6=45 sized, 20 unsized, as in Discussion (45 = 69%). The text says 93 adults were analysed, but the psychosis denominator is 92 because 1 mUPD has missing data.

Правки:
- 

Проверено: 

---

### ST013-1 · Cobo 2021 · R2749 · Проверить всё

**Multidimensional Evaluation of Awareness in Prader-Willi Syndrome.**

[текст](../../fulltext/text/R2749.txt) · [онлайн](https://doi.org/10.3390/jcm10092007)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | clinical | current | **4 / 36** | Table 1; 3.1 | Only four cases (11.1%) fulfilled current diagnosis of non-specified psychosis |

**Ключевые поля:** sampling_frame = **clinic** (2.1. Design and Sample); sampling = **NR**; pws_confirmation = **genetic** (2.2. Procedure); n_total = **36** (Table 1); n_del = **25** (Table 1); n_mupd = **NR**; n_icd = **NR**; n_nondel = **9** (Table 1); n_other = **NR**; n_unknown = **2** (Table 1); age_mean = **NR**; age_sd = **NR**; age_min = **18.6** (Table 1); age_max = **51.2** (Table 1); method = **clinical** (2.2; 2.3)

Расхождения в самой статье: The text and Table 1 agree: 4/36 (11.1%) had non-specified psychosis. Small errors elsewhere in Table 1: antipsychotics are printed as 10 (27.6%) where 10/36 = 27.8%, and adapted secondary school as 9 (25.2%) where 9/36 = 25.0%. The Discussion says 18.3% had normal BMI, but Table 1 shows 3 (8.3%). Table 2 item 8 lists 33 patients evaluated although only 4 had the symptom. None of these affect the psychosis estimate.

**Все остальные поля**

- pub_status: journal — Header: «Journal of clinical medicine; DOI: 10.3390/jcm10092007»
- language: English — Full text: «Multidimensional Evaluation of Awareness in Prader-Willi Syndrome»
- country: ESP — 2.1. Design and Sample: «Reference Unit for rare diseases at Corporació Sanitària Parc Taulí de Sabadell (Barcelona)»
- region: Europe — 2.1. Design and Sample: «Corporació Sanitària Parc Taulí de Sabadell (Barcelona)»
- data_years: NR — 2.1. Design and Sample: «The sample was obtained from the study “END-GH-2017 ...” (Ethical Committee approval on 27 June 2017—Code 2017/010).»
- cohort_name: Parc Taulí Reference Unit, Sabadell (END-GH-2017 adult GH study) — 2.1. Design and Sample: «The sample was obtained from the study “END-GH-2017 Growth hormone treatment in adults with Prader-Willi syndrome...»
- design: cross-sectional — 2.1. Design and Sample: «A cross-sectional pilot study including a sample of 36 Caucasian adult patients with PWS genetically diagnosed»
- response_rate: 100 — 2.2. Procedure: «None of the patients and families refused to participate.»
- adult_sample: yes — 2.1. Design and Sample: «36 Caucasian adult patients with PWS»
- pct_male: 41.7 — Table 1: «- Male, n (%) / 15 (41.7)»
- pct_gh_treated: NR — 4. Discussion: «most of them were treated with growth hormone in their childhood»
- iq_mean: NR — Table 1: «IQ KBIT-2 (PWS sample) ...: median (range) / 65.0 (40–99)»
- diagnostic_system: DSM-5 — 2.3. Assessment: «psychiatric diagnosis were obtained according to the fifth edition of the Diagnostic and Statistical Manual of Mental Disorders DSM-5»
- psychosis_types: Non-specified psychosis 4 (current DSM-5 diagnosis); no other psychotic diagnoses listed — Table 1; 3.1: «Only four cases (11.1%) fulfilled current diagnosis of non-specified psychosis»
- onset_age: NR — Table 1: «Onset of the illness (Psychosis samples) ... / - /»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **unclear** — Adults drawn from a GH trial at the reference unit; not stated to be all patients of the service
- jbi_2, способ отбора: **unclear** — How participants were selected from the trial or service is not described
- jbi_3, размер выборки: **no** — n=36, below 62
- jbi_4, описание выборки: **unclear** — Age, sex, subtype, setting and country reported; dates of data collection not reported
- jbi_5, охват (пропуски): **yes** — The DSM-5 diagnostic categories add up to all 36 participants
- jbi_6, как определяли случай: **yes** — Psychiatrist interview with DSM-5 diagnosis
- jbi_7, одинаково у всех: **yes** — Same clinicians and method for all participants
- jbi_8, числитель и знаменатель: **yes** — Numerator and denominator clear (4/36); no subtype psychosis estimates reported
- jbi_9, отклик: **yes** — No refusals reported

Правки:
- 

Проверено: 

