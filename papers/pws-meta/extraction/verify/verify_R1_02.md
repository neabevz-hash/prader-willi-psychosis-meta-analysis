# Проверка выписанных цифр, часть 2 из 2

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

### ST014-1 · Krefft 2021 · R2928

**A pro-inflammatory phenotype is associated with behavioural traits in children with Prader-Willi syndrome.**

[текст](../../fulltext/text/R2928.txt) · [онлайн](https://doi.org/10.1007/s00787-020-01568-7)

Та же выборка в R3446: [текст](../../fulltext/text/R3446.txt) · [онлайн](https://doi.org/10.2147/ndt.s236034)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | children and adolescents | L2 | interview | NR | **1 / 20** | R2928 Table 1 | Psychotic disorder, n (%) / 1 (5.0) |
| E2 | вся выборка | children and adolescents | L1 | clinical | lifetime | **0 / 20** | R3446 Participants | None of the patients was diagnosed with previous or current psychotic symptoms and none of them has taken psychotropic drugs accept for one PWS patient |

**Ключевые поля:** sampling_frame = **other** (Methods, Subjects); sampling = **volunteers** (Methods, Subjects); pws_confirmation = **genetic** (R3446 Participants); n_total = **20** (Table 1); n_del = **19** (Discussion (limitations); R3446 Partici…); n_mupd = **1** (R3446 Participants); n_icd = **0** (R3446 Participants); n_nondel = **NA**; n_other = **0** (R3446 Participants); n_unknown = **0** (R3446 Participants); age_mean = **11.5** (Table 1); age_sd = **4.1** (Table 1); age_min = **NR**; age_max = **NR**; method = **interview** (Methods, The MINI Kid)

Расхождения в самой статье: 1) Psychosis: R2928 Table 1 lists 1/20 (5.0%) with an ICD-10 psychotic disorder based on MINI Kid. R3446 says 'None of the patients was diagnosed with previous or current psychotic symptoms'. This may mean no prior clinical diagnosis at recruitment, as opposed to a diagnosis made at the study interview, but the reports do not explain this. Both are extracted; the R2928 interview figure is primary. 2) R2928 Table 1 gives 'Mood disorders, n (%) / 5 (20.0)', but 5/20 = 25%; the count is copied as printed. 3) Subtypes: R2928 Discussion gives 19/20 deletion; R3446 gives 19 microdeletion + 1 mUPD. These are consistent. 4) Age: mean 11.5 ± 4.1 in both reports. The 7–18 range in R3446 covers the PW…

Правки:
- 

Проверено: 

---

### ST015-1 · Peleggi 2021 · R3040

**Suicidality in individuals with Prader-Willi syndrome: a review of registry survey data.**

[текст](../../fulltext/text/R3040.txt) · [онлайн](https://doi.org/10.1186/s12888-021-03436-3)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | informant | lifetime | **62 / 750** | Table 3 | Psychosis, Confirmed Diagnosis / Yes / 25 (26.6) / 37 (5.6) / 62 (8.3) / ... No/Unknown / 69 (73.4) / 619 (94.4) / 688 (91.7) |
| E2 | вся выборка | all | L1 | questionnaire | lifetime | **153 / 750** | Table 3 | Psychosis, Reported / Yes / 64 (68.1) / 89 (13.6) / 153 (20.4) ... No / 22 (23.4) / 514 (78.4) / 536 (71.5) ... Unknown / 8 (8.5) / 53 (8.1) / 61 (8.1) |

**Ключевые поля:** sampling_frame = **registry_survey** (Methods, Data source and approval); sampling = **volunteers** (Methods, Study procedures); pws_confirmation = **NR**; n_total = **750** (Results; Table 3); n_del = **367** (Table 1); n_mupd = **245** (Table 1); n_icd = **NR**; n_nondel = **NA**; n_other = **NR**; n_unknown = **138** (Table 1); age_mean = **NR**; age_sd = **NR**; age_min = **3** (Results); age_max = **NR**; method = **informant** (Methods, Study procedures)

Расхождения в самой статье: The Results text says 55.7% youth and 45.3% adults, which adds up to 101%. Table 1 gives 3-17 yrs = 7+221+182 = 410 (54.7%) and ≥18 = 90+250 = 340 (45.3%), so the 55.7% in the text appears to be a typo. The table was used. In the Discussion, the SI rates for adults (22.8%) and youth (7.7%) use bands of ≥22 and 6-21, which differ from the 18+ split. Genetic subtype counts in Table 1 sum to 750 (367+245+138).

Правки:
- 

Проверено: 

---

### ST016-1 · Montes 2019 · R4031

**A Genotype-Phenotype Analysis of the Effects of Growth Hormone Treatment on Psychiatric Behavior in Prader-Willi Syndrome**

[текст](../../fulltext/text/R4031.txt)

Та же выборка в R3497: [текст](../../fulltext/text/R3497.txt) · [онлайн](https://doi.org/10.3390/genes11111250)

> **Проверено отдельно:** Та же выборка, что в R0009, но меньше. В общий расчёт не пойдёт, нужна для анализа чувствительности.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | current | **6 / 164** | Table 6, p. 42; Section 3.5 | Visual Hallucinations (N=6) 1/51 2.0 5/113 4.4 6/164 3.7 0.437 |
| E2 | вся выборка | all | L1 | questionnaire | current | **11 / 164** | Table 6, p. 42; Section 3.5 | Delusions (N=11) 1/51 2.0 10/113 8.8 11/164 6.7 0.103 |
| E3 | делеция | all | L1 | questionnaire | current | **2 / 103** | Table 7, p. 45; R3497 Table 2 | Visual Hallucinations (N=5/156, 3.2%) Yes (n=5) 2/103 1.9 3/53 5.7 0.212 |
| E5 | дефект импринтинга | all | L1 | questionnaire | current | **1 / 8** (расчёт: Whole sample 6/164 (Table 6) minus DEL+UPD 5/156 (Table 7): cases 6-5=1; n 164-156=8 (equ…) | Table 6 p. 42; Table 7 p. 45 | Visual Hallucinations (N=6) ... 6/164 3.7; Visual Hallucinations (N=5/156, 3.2%) |
| E7 | mUPD | all | L1 | questionnaire | current | **4 / 54** | Table 7, p. 45; R3497 Table 2 | Delusions (N=9/156, 5.8%) Yes (n=9) 5/102 4.9 4/54 7.4 0.523 |
| E8 | дефект импринтинга | all | L1 | questionnaire | current | **2 / 8** (расчёт: Whole sample 11/164 (Table 6) minus DEL+UPD 9/156 (Table 7): cases 11-9=2; n 164-156=8.) | Table 6 p. 42; Table 7 p. 45 | Delusions (N=11) ... 11/164 6.7; Delusions (N=9/156, 5.8%) |
| E18 | вся выборка | adults (19-62 years) | L1 | questionnaire | current | **6 / 80** (расчёт: cases 1+5=6; n (1+41)+(5+33)=80) | Table 10, p. 50 | Yes (n=11) 3 27.3 2 18.2 1 9.1 5 45.5 0.276 No (n=153) 49 32.0 30 19.6 41 26.8 33 21.6 |

Прочие оценки: E4 mUPD, all, L1: 3/53; E6 делеция, all, L1: 5/102; E9 вся выборка, 8-13 years, L1: 4/53; E10 вся выборка, 14-18 years, L1: 1/32; E11 вся выборка, 19-26 years, L1: 0/42; E12 вся выборка, 27-62 years, L1: 1/37; E13 вся выборка, adults (19-62 years), L1: 1/79; E14 вся выборка, 8-13 years, L1: 3/52; E15 вся выборка, 14-18 years, L1: 2/32; E16 вся выборка, 19-26 years, L1: 1/42; E17 вся выборка, 27-62 years, L1: 5/38.

**Ключевые поля:** sampling_frame = **other** (Section 2.2, p. 25); sampling = **volunteers** (Section 2.2, p. 25); pws_confirmation = **genetic** (Section 2.2, p. 25); n_total = **164** (Table 6, p. 42); n_del = **102** (Table 7, p. 45); n_mupd = **54** (Table 7, p. 45); n_icd = **8** (Table 1, p. 35; derived from Table 6 an…); n_nondel = **NA**; n_other = **0** (Section 3.1, p. 29); n_unknown = **0** (Section 3.1, p. 29); age_mean = **21.8** (Section 3.1, p. 29; Table 1); age_sd = **11.4** (Section 3.1, p. 29); age_min = **8** (Section 3.1, p. 29); age_max = **62** (Section 3.1, p. 29); method = **questionnaire** (Section 3.5, p. 31; R3497 Section 2)

Расхождения в самой статье: 1) Section 3.5 text says '11 (6.4%, n=164) reported delusions', but Table 6/Table 10 give 11/164 = 6.7%; the table was used. 2) The Conclusions (p. 74) say the delusion result is 'based on only 9 cases with delusions', while Section 4.1 and Table 6 say 11. The 9 refers to DEL+UPD only (9/156, Table 7). 3) Section 2.4 says participants under age 14 were excluded, 'leaving 176 participants', but Results report 172 participants aged 8-62. R3497 says those under 8 and those who began GHT after their first visit were excluded. 4) Section 2.1 lists five centres, Section 2.4 lists four sites, and Table 1 lists five institutions (incl. Children's Mercy n=3). 5) Table 10 age-band Ns (55/34/42/39 = 1…

Правки:
- 

Проверено: 

---

### ST017-1 · Novell-Alsina 2019 · R4055

**Compulsions in Prader-Willi syndrome: occurrence and severity as a function of genetic subtype.**

[PDF](../../fulltext/pdf/R4055.pdf) · [текст](../../fulltext/text/R4055.txt)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | clinical | lifetime | **1 / 27** | Page 4, Results | One participant with type II deletion had been diagnosed with affective disorder, while another participant with disomy had been diagnosed with psychotic disorder. |
| E2 | делеция | adults | L2 | clinical | lifetime | **0 / 20** (расчёт: Only psychotic disorder case reported is in the disomy group; deletion (type I 7 + type I…) | Page 4, Results; Table 1 | another participant with disomy had been diagnosed with psychotic disorder. |
| E3 | mUPD | adults | L2 | clinical | lifetime | **1 / 7** | Page 4, Results; Table 1 | another participant with disomy had been diagnosed with psychotic disorder. |

**Ключевые поля:** sampling_frame = **clinic** (Page 2, Method - Participants); sampling = **convenience** (Page 2, Method - Participants); pws_confirmation = **genetic** (Page 3, Procedure); n_total = **27** (Page 3, Participants); n_del = **20** (Page 3, Participants; Table 1); n_mupd = **7** (Table 1); n_icd = **0** (Page 3, Participants); n_nondel = **NA**; n_other = **0** (Page 3, Participants); n_unknown = **0** (Page 3, Participants); age_mean = **27.30** (Page 3, Participants); age_sd = **8.25** (Page 3, Participants); age_min = **18** (Page 7, Conclusions); age_max = **36** (Page 7, Conclusions); method = **clinical** (Page 3, Procedure; Page 4, Results)

Расхождения в самой статье: Text and Table 1 agree: 7 type I deletion, 13 type II deletion, 7 maternal disomy; 13 men and 14 women. Table 3 footnote a says 'In the RBQ data, type I deletion n=12 and maternal disomy n=6', but the CBC percentages fit type II n=12 and mUPD n=6 (11/12=91.7%, 2/6=33.3%), and the footnote seems to refer to the CBC. This does not affect the psychosis data. The age range of 18-36 comes from the Conclusions. Table 1 subgroup IQRs reach 36.

Правки:
- 

Проверено: 

---

### ST018-1 · Krishnadas 2018 · R4458

**Brain-stem serotonin transporter availability in maternal uniparental disomy and deletion Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R4458.pdf) · [текст](../../fulltext/text/R4458.txt) · [онлайн](https://doi.org/10.1192/bjp.2017.7)

> **Проверено отдельно:** Уровень: «past history of psychosis» без источника и критериев. Правило то же, что для R0415: L1.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L1 | records | lifetime | **8 / 17** (расчёт: 5 (mUPD) + 3 (del) = 8; 8 + 9 = 17) | Table 1 | Past history of psychosis, n (%) 5 (62.5) 3 (33.3) |
| E2 | mUPD | adults | L1 | records | lifetime | **5 / 8** | Table 1 | Past history of psychosis, n (%) 5 (62.5) 3 (33.3) |
| E3 | делеция | adults | L1 | records | lifetime | **3 / 9** | Table 1 | Past history of psychosis, n (%) 5 (62.5) 3 (33.3) |

**Ключевые поля:** sampling_frame = **other** (Page 2, Discussion); sampling = **NR**; pws_confirmation = **genetic** (Page 1, Method); n_total = **17** (Page 1, Results; Table 1); n_del = **9** (Page 1, Abstract; Table 1); n_mupd = **8** (Page 1, Abstract; Table 1); n_icd = **NA**; n_nondel = **NA**; n_other = **NA**; n_unknown = **NA**; age_mean = **30.5** (Table 1 (derived)); age_sd = **7.9** (Table 1 (derived)); age_min = **NR**; age_max = **NR**; method = **NR**

Расхождения в самой статье: The Method section says 8 mUPD and 10 del adults. The Abstract and Table 1 use 9 del, after one scan was discarded. Table 1 percentages agree with 9 (3/9 = 33.3%, 6/9 = 66.7%). The table was used.

Правки:
- 

Проверено: 

---

### ST019-1 · Manzardo 2018 · R4487

**Prader-Willi syndrome genetic subtypes and clinical neuropsychiatric diagnoses in residential care adults.**

[текст](../../fulltext/text/R4487.txt) · [онлайн](https://doi.org/10.1111/cge.13142)

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | clinical | lifetime | **16 / 70** | Table II; Results, Neuropsychiatric Diagnostic Outcomes | Any Psychotic Features / 16 (23%) / 7 (21%) / 9 (24%) |
| E2 | делеция | adults | L2 | clinical | lifetime | **7 / 36** | Table III (duplicated as Table IV) | Any Psychotic Features / 9(31%) / 7(19%) / 1.9 / 0.60,5.8 / 0.28 |
| E3 | mUPD | adults | L2 | clinical | lifetime | **9 / 29** | Table III (duplicated as Table IV) | Any Psychotic Features / 9(31%) / 7(19%) / 1.9 / 0.60,5.8 / 0.28 |
| E4 | дефект импринтинга | adults | L2 | clinical | lifetime | **0 / 5** (расчёт: 16 total - 7 deletion - 9 UPD15 = 0 of 5 with imprinting defect) | Table II; Table III; Table IB | Any Psychotic Features / 16 (23%) ... / 9(31%) / 7(19%); Imprinting Defect/Microdeletion* / 5 (7%) |

Прочие оценки: E5 вся выборка, male, L2: 7/33; E6 вся выборка, female, L2: 9/37.

**Ключевые поля:** sampling_frame = **residential** (Methods, Description of Adults with PWS); sampling = **census** (Methods, Description of Adults with PWS); pws_confirmation = **genetic** (Table IA note); n_total = **70** (Table II); n_del = **36** (Table IB; Results); n_mupd = **29** (Table IB; Table III); n_icd = **5** (Table IB; Results); n_nondel = **NA**; n_other = **NA**; n_unknown = **0** (Table IB); age_mean = **36** (Table IA); age_sd = **10** (Table IA); age_min = **18** (Table IA); age_max = **60** (Table IA); method = **clinical** (Methods, Neuropsychiatric Criteria and …)

Расхождения в самой статье: The text gives age 37±10 (18-61) for the 84 residents, while Table IA gives 36±10 (18-60) for the 70 analysed; the table values are used. The abstract gives 72 residents (34M; 38F) before excluding the 2 non-PWS females; the tables give 70 (33M; 37F). Psychosis counts in the text (16; 9F, 7M) match Table II. Table IV duplicates Table III exactly. The text calls one category 'Bipolar or Mood Disorder, without a history of psychotic symptoms' and another 'any depressive disorder or an Adjustment Disorder', while Table II labels them 'Bipolar Disorder (Nonpsychotic)' and 'Major Depressive Disorder'. For the IED odds ratio the abstract gives p<0.008 and Table II gives 0.008. Psychosis counts fo…

Правки:
- 

Проверено: 

---

### ST020-1 · Lo 2015 · R5933

**Psychiatric disorders and behavioral problems in children with Prader-Willi syndrome and the effects of growth hormone treatment**

[PDF](../../fulltext/pdf/R5933.pdf) · [текст](../../fulltext/text/R5933.txt) · страницы PDF: 33–52

> **Проверено отдельно:** За жизнь: 2/61 (психоз до исследования, оба mUPD). На самом обследовании (DISC) 0/61. Для анализа нужна оценка за жизнь.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | clinical | lifetime | **2 / 61** | Pages 38-39, Results, Psychosis; Page 44, Discussion | Fifty-nine of 61 children (97%) were never diagnosed with a psychotic disorder. |
| E2 | вся выборка | all | L1 | clinical | lifetime | **2 / 61** | Page 44, Discussion; Table 1 | two of 61 children (3%) had psychotic symptoms prior to the study |
| E3 | mUPD | all | L2 | clinical | lifetime | **2 / 33** | Page 38, Results, Psychosis | two boys with mUPD had psychotic symptoms at the age of 8 and 9 years and had started with antipsychotics |
| E4 | делеция | all | L2 | clinical | lifetime | **0 / 25** (расчёт: Both of the 2 cases had mUPD and the other 59/61 were never diagnosed, so 0 of 25 DEL.) | Pages 38-39, 45 | It is remarkable that the 2 boys with psychosis prior to this study were known with an mUPD. |
| E5 | дефект импринтинга | all | L2 | clinical | lifetime | **0 / 1** (расчёт: Both cases had mUPD, so 0 of 1 ICD.) | Pages 38-39 | two boys with mUPD had psychotic symptoms ... Fifty-nine of 61 children (97%) were never diagnosed with a psychotic disorder. |
| E6 | подтип неизвестен | all | L2 | clinical | lifetime | **0 / 2** (расчёт: Both cases had mUPD, so 0 of 2 with unknown subtype.) | Pages 38-39 | two boys with mUPD had psychotic symptoms ... Fifty-nine of 61 children (97%) were never diagnosed with a psychotic disorder. |
| E10 | вся выборка | all | L1 | interview | period | **0 / 61** | Page 39, Results, Psychosis | Based on the DISC, none had schizophrenia or other psychotic symptoms, including adolescents older than 13 years. |

Прочие оценки: E7 вся выборка, male, L2: 2/36; E8 вся выборка, female, L2: 0/25; E9 вся выборка, all, L2: 0/61; E11 mUPD, all, L2: 0/33; E12 делеция, all, L2: 0/25.

**Ключевые поля:** sampling_frame = **other** (Page 36, Methods); sampling = **census** (Page 36, Methods); pws_confirmation = **genetic** (Page 36, Methods); n_total = **61** (Page 38, Results; Table 1); n_del = **25** (Table 1; Page 38); n_mupd = **33** (Table 1; Page 38); n_icd = **1** (Table 1; Page 38); n_nondel = **NA**; n_other = **0** (Table 1; Page 38); n_unknown = **2** (Table 1; Page 38); age_mean = **NR**; age_sd = **NR**; age_min = **7** (Page 34, Abstract); age_max = **17** (Page 34, Abstract); method = **clinical** (Page 38, Results, Psychosis)

Расхождения в самой статье: The text says ADHD 'Two of 16 children (3%...)' and conduct disorder '2 (3%)', but Table 2 gives 3 (5%) each; the Discussion agrees with the table. Separation anxiety: Table 2 gives 2 (3%), the Discussion says 5%. Disruptive behaviour: 14 (22%) + 2 (3%) = 16; ODD 10+1+1 = 12, which matches the table (20%). The Abstract says 'none scored positive for psychotic disorder' on the DISC, while the Discussion says '2 of 61 (3%) had psychotic symptoms prior to the study'; these are different methods and time frames (DISC past year versus clinical history). Imprinting-centre defect: the text says 'one an imprinting defect', Table 1 says 'ICD/Translocation 1'. CBC percentages in the text (63%, 13%) d…

Правки:
- 

Проверено: 

---

### ST021-1 · Sinnema 2011 · R7822

**Prader-Willi syndrome : genotype and phenotype at adult age**

[PDF](../../fulltext/pdf/R7822.pdf) · [текст](../../fulltext/text/R7822.txt) · [онлайн](https://doi.org/10.26481/dis.20111209ms) · страницы PDF: 20–32, 107–120

> **Проверено отдельно:** 31/97 — обследованные очно. Ещё 5 человек не осмотрели из-за острого состояния; вместе с ними 34/102. Главной предлагаю 31/97, как у авторов, вторую — в анализ чувствительности.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | clinical | lifetime | **31 / 97** | Table 5.1, p.114 | Psychosis # Present 7 24 31 Absent 46 20 66 ... Total 53 44 97 |
| E2 | делеция | adults | L2 | clinical | lifetime | **7 / 53** | Table 5.1, p.114; p.113 | Specific histories of psychotic symptoms were present in 24 out of 44 (55%) persons with mUPD and 7 out of 53 (13%) with deletion |
| E3 | не делеция | adults | L2 | clinical | lifetime | **24 / 44** | Table 5.1, p.114; p.113 | Specific histories of psychotic symptoms were present in 24 out of 44 (55%) persons with mUPD |

Прочие оценки: E4 вся выборка, adults, L2: 10/97; E5 делеция, adults, L2: 1/53; E6 не делеция, adults, L2: 9/44; E7 вся выборка, adults, L2: 13/97; E8 делеция, adults, L2: 5/53; E9 не делеция, adults, L2: 8/44; E10 вся выборка, adults, L2: 8/97; E11 делеция, adults, L2: 1/53; E12 не делеция, adults, L2: 7/44; E13 не делеция, 35+ years, L2: 15/28; E14 не делеция, 18-34 years, L2: 9/16; E15 вся выборка, adults, L2: 34/102; E16 делеция, adults, L2: 8/55; E17 не делеция, adults, L2: 26/47.

**Ключевые поля:** sampling_frame = **population** (p.111, Procedure); sampling = **population ascertainment** (p.111, Procedure); pws_confirmation = **genetic** (p.111, Genetic diagnosis); n_total = **97** (p.113, Participants; Table 5.1); n_del = **53** (Table 5.1/5.2, p.114); n_mupd = **NR**; n_icd = **NR**; n_nondel = **44** (Table 5.2, p.114); n_other = **0** (p.113); n_unknown = **0** (p.113); age_mean = **36.2** (p.113, Participants); age_sd = **12.4** (p.113); age_min = **18** (p.113); age_max = **66** (p.113); method = **clinical** (p.112, Screening for psychiatric illness)

Расхождения в самой статье: The psychotic categories in Table 5.2 add up to the Table 5.1 psychosis counts (del 1+5+1=7; mUPD 9+8+7=24; total 31). For Table 5.1 the text gives p<0.001 but the table footnote gives p<0.01. The text and abstract give 85% for 24/28 mUPD; the exact figure is 85.7%. Analysed n_del is 53 against 55 confirmed, and mUPD is 44 against 44 mUPD + 3 ICD: the 5 exclusions came from both groups (2 del, 3 mUPD). Chapter 1 names the MLPA kit as P245; chapter 5 names it as ME028-A1. Age at onset: Table 5.3 total n=33, with onset unknown in 4 of 37 people. Depressive psychosis has onset n=11 of 13 and bipolar without psychotic symptoms has onset n=1. The abstract lists four diagnostic categories; the me…

Правки:
- 

Проверено: 

---

### ST022-1 · Hartley 2005 · R9959

**Maladaptive behaviors and risk factors among the genetic subtypes of Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R9959.pdf) · [текст](../../fulltext/text/R9959.txt) · [онлайн](https://doi.org/10.1002/ajmg.a.30771)

> **Проверено отдельно:** Порог взят по заливке в PDF: 5 баллов и выше. Делеция 2/40, UPD 1/23.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all (12-45) | L1 | questionnaire | NR | **3 / 63** (расчёт: Sum of subtypes: 2 deletion + 1 UPD = 3; 40 + 23 = 63) | Page 11, Table I (shading per reviewer) | Percentage of Typical Deletion (N = 40) and UPD (N = 23) Participants Receiving Each Raw Score on the Reiss Screen Scale Scores ... Shaded areas represent raw scores at or above the clinically signif… |
| E2 | делеция | all (12-45) | L1 | questionnaire | NR | **2 / 40** (расчёт: 5.0% x 40 = 2 (shaded scores of 5 or more, per reviewer)) | Page 11, Table I | Percentage of Typical Deletion (N = 40) ... Shaded areas represent raw scores at or above the clinically significant cut-off score. |
| E3 | mUPD | all (12-45) | L1 | questionnaire | NR | **1 / 23** (расчёт: 4.3% x 23 = 1 (shaded scores of 5 or more, per reviewer)) | Page 11, Table I | UPD (N = 23) Participants Receiving Each Raw Score on the Reiss Screen Scale Scores ... Shaded areas represent raw scores at or above the clinically significant cut-off score. |

**Ключевые поля:** sampling_frame = **other** (Page 3, Population Assessed); sampling = **NR**; pws_confirmation = **genetic** (Page 4, Genetic Classification); n_total = **63** (Page 11, Table I); n_del = **40** (Page 11, Table I); n_mupd = **23** (Page 11, Table I); n_icd = **0** (Page 3, Population Assessed; Table I); n_nondel = **NA**; n_other = **0** (Page 3); n_unknown = **0** (Page 3); age_mean = **23.81** (Page 3, Population Assessed); age_sd = **8.87** (Page 3, Population Assessed); age_min = **12** (Page 3, Population Assessed); age_max = **45** (Page 3, Population Assessed); method = **questionnaire** (Page 4, Behavioral Measures)

Расхождения в самой статье: Table I in the text lost its shading and its column layout, so Psychosis-scale counts cannot be read from the text alone. Cases come from the reviewer's reading of the PDF (score of 5 or more: deletion 5.0%, UPD 4.3%). The age SD and the full-scale IQ SD are both 8.87; one may be a copy error. The text's 'chi-square (1, 93)' and '(1, 66)' degrees of freedom/N do not match the n of 63. The genetic percentages (62/35/3%) match 40/23/2 of 65. The paper does not state a time frame for the Reiss ratings.

Правки:
- 

Проверено: 

---

### ST023-1 · Thomson 2005 · R10109

**A comparative investigation of longevity and morbidity in Angelman syndrome and Prader-Willi syndrome**

[текст](../../fulltext/text/R10109.txt)

> **Проверено отдельно:** Один человек лежал с неорганическим психозом, ещё у одного названа шизофрения, и он тоже лежал в больнице. Среди причин госпитализации шизофрении нет, поэтому это, вероятно, один человек: 1 из 46. Если считаете, что двое, исправьте на 2.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | records | lifetime | **1 / 46** (расчёт: Minimum count: 1 inpatient admitted for non-organic psychosis and 1 inpatient/outpatient …) | Section 4.3.7 (p.64) | Six patients had been admitted to psychiatric units ... on the grounds of ID, developmental delay or, in one case, non-organic psychosis. ... Two individuals with PWS attended both as inpatients and … |

**Ключевые поля:** sampling_frame = **other** (Section 3.5 (p.46-47); Section 5.1.1 (p…); sampling = **census** (Section 3.5 (p.47)); pws_confirmation = **mixed** (Section 4.3.6, Table 4.6 (p.62)); n_total = **46** (Table 4.1 (p.50); Section 3.5); n_del = **17** (Table 4.6 (p.62)); n_mupd = **4** (Table 4.6 (p.62)); n_icd = **NR**; n_nondel = **NA**; n_other = **NR**; n_unknown = **25** (Table 4.6 (p.62)); age_mean = **21.0** (Table 4.1 (p.50)); age_sd = **NR**; age_min = **0.9** (Table 4.1 (p.50)); age_max = **48.3** (Table 4.1 (p.50)); method = **records** (Section 3.2.2.3 (p.43))

Расхождения в самой статье: Psychiatric contacts add up across sections: 6 inpatients, plus 1 outpatient (1162 visits), plus 3 further outpatients, minus 2 who attended both = 8. This matches Section 5.5.2 ('eight individuals (17.4%)'). The psychotic-case overlap is unresolved: Section 4.3.7 names one inpatient with non-organic psychosis and one inpatient/outpatient with schizophrenia but does not say whether they are the same person. Section 5.5.2 says most contacts were for ID/developmental delay 'rather than for psychotic episodes'. Genetic subtype counts: Table 4.6 gives 39 tested (84.8%) and 7 untested (15.2%). Sample flow: Methods say 59 Heber PWS minus 3 misdiagnosed = 56 (as in the abstract), minus 10 PWS-like…

Правки:
- 

Проверено: 

---

### ST024-1 · Boer 2004 · R10186 · Проверить всё

**Behavioural studies in Prader-Willi Syndrome**

[PDF](../../fulltext/pdf/R10186.pdf) · [текст](../../fulltext/text/R10186.txt) · [онлайн](https://doi.org/10.26481/dis.20041124hb) · страницы PDF: 37–52, 145–150

Та же выборка в R10790: [PDF](../../fulltext/pdf/R10790.pdf) · [текст](../../fulltext/text/R10790.txt) · [онлайн](https://doi.org/10.1016/s0140-6736(02)07340-3)

> **Проверено отдельно:** Главное для анализа: взрослые, делеция 1/13 и mUPD 5/8. 29 детей обследованы только анкетой, случаев нет. Текст распознан, но числа совпали со статьёй в Lancet (R10790).

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2-broad | clinical | lifetime | **7 / 54** (расчёт: 7 adult cases + 0 among people under 18; n = 54 people with genotype established, all tes…) | R10186 p147 | In 54 patients the exact genetic type of P WS was established, all of whom were tested for psychiatric illness. Since none ofthose aged younger than 18 years tested positively for serious psychiatric… |
| E2 | вся выборка | all | L2 | clinical | lifetime | **6 / 54** (расчёт: 6 adults with psychotic ICD-10 diagnoses (Table 2 cases 1, 4, 6, 7, 9, 11) + 0 children; …) | R10790 Table 2; R10186 p147 | In 54 patients the exact genetic type of P WS was established, all of whom were tested for psychiatric illness. |
| E3 | вся выборка | adults | L2-broad | clinical | lifetime | **7 / 25** | R10186 p147 | The rate of serious psychiatric illness in adults with PWS was therefore 28% (seven of 25). |
| E4 | вся выборка | adults | L2 | clinical | lifetime | **6 / 25** (расчёт: Table 2: depressive psychosis 2 + psychotic disorder 2 + bipolar affective disorder with …) | R10790 Table 2 | 6 F Bipolar affective disorder 46 a 29 59 34 Maternal heterodisomy Paranoid delusions and hallucinations |
| E5 | вся выборка | adults | L1 | clinical | lifetime | **6 / 25** (расчёт: Table 1: paranoid delusions alone 1 + paranoid delusions and hallucinations 5 = 6; denomi…) | R10790 Table 1 | Paranoid delusions alone 1 (7%) Paranoid delusions and hallucinations 5 (33%) None 9 (60%) |
| E9 | делеция | adults | L2 | clinical | lifetime | **1 / 13** | R10186 p147 | One of 13 (8%) adults with deletions had psychotic illness |
| E10 | mUPD | adults | L2 | clinical | lifetime | **5 / 8** | R10186 p147 | compared with five of eight (62%) with disomy |
| E11 | дефект импринтинга | adults | L2-broad | clinical | lifetime | **1 / 1** | R10186 p147; R10790 Table 2 case 2 | he undoubtedly had a severe mood disorder that included suicidal ideation. He was therefore included as one of the seven patients with major psychiatric illness. |
| E12 | дефект импринтинга | adults | L2 | clinical | lifetime | **0 / 1** (расчёт: Table 2 case 2: imprinting mutation, psychotic symptoms 'None') | R10790 Table 2 | 2 M Bipolar affective disorder 29 a,b,c 19 65 37 Imprinting mutation None |

**Остальные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E6 | вся выборка | adults | L2 | clinical | lifetime | **2 / 25** | R10790 Table 1; Table 2 cases 1, 7 | Depressive psychosis 2 (13%) |
| E7 | вся выборка | adults | L2 | clinical | lifetime | **2 / 25** | R10790 Table 1; Table 2 cases 4, 9 | Psychotic disorder 2 (13%) |
| E8 | вся выборка | adults | L2 | clinical | lifetime | **2 / 25** (расчёт: Table 2 cases 6 and 11; case 2 (no psychotic symptoms) excluded) | R10790 Table 2 | 11 F Bipolar affective disorder 34 c 29 48 26 Maternal heterodisomy Paranoid delusions and hallucinations |
| E13 | mUPD | 28 years or older | L2 | clinical | lifetime | **5 / 5** | R10186 p147 | For those aged 28 years or older, five of five (100%) patients with disomy, and one of nine (11%) with a deletion had psychotic illness |
| E14 | делеция | 28 years or older | L2 | clinical | lifetime | **1 / 9** | R10186 p147 | five of five (100%) patients with disomy, and one of nine (11%) with a deletion had psychotic illness |
| E15 | вся выборка | children and adolescents | L2 | questionnaire | NR | **0 / 29** (расчёт: n = 54 genotyped and tested - 25 adults = 29 under 18) | R10186 p147 | Since none ofthose aged younger than 18 years tested positively for serious psychiatric illness, we restricted our analysis to the 25 adults |

**Ключевые поля:** sampling_frame = **population** (R10186 p41; p51 appendix); sampling = **population ascertainment** (R10186 p40); pws_confirmation = **genetic** (R10186 p146-147); n_total = **54** (R10186 p147); n_del = **13** (R10186 p147); n_mupd = **8** (R10186 p147); n_icd = **1** (R10186 p147; R10790 Table 2 case 2); n_nondel = **NA**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **clinical** (R10186 p146)

Расхождения в самой статье: 1) The thesis abstract says the 7 cases 'included all five with disomies'. The results say 5 of 8 adults with disomy, and 5 of 5 among those aged 28 or over, so the abstract's 'five' refers to the older group. 2) Adult subtypes are given as 13 deletion, 8 disomy and 1 imprinting-centre case (22), but there are 25 adults; 3 are not accounted for. 3) Chapter 2 reports 60 genetically confirmed plus 5 clinical cases; chapter 6B and R10790 report 61 plus 4. 4) The OCR of the thesis Table 2 lost the sex and drug columns for several cases; R10790 Table 2 was used for case details. 5) Table 1 prints age at onset as '26 (5·9%)', a typo for SD 5.9. 6) The risk ratio CI is garbled in the thesis OCR; R…

**Все остальные поля**

- pub_status: thesis — R10186 title page: «Behavioural studies in Prader-Willi Syndrome»
- language: English — R10186 whole text: «In population-based study of Prader-Willi syndrome (PW S), we investigated the relation between genetic subtypes»
- country: GBR — R10186 p146: «living in the old Anglia and Oxford health region of the UK (population 5 nullion)»
- region: Europe — R10186 p146: «health region of the UK»
- data_years: 1998-2000 — R10186 p42 (chapter 2): «During the active period of the study, between September 1998 and June 2000, 167 people with a diagnosis of P WS or with P WS symptoms were notified to us»
- cohort_name: UK population-based cohort (Anglia and Oxford Health Region; Whittington/Holland Cambridge PWS study) — R10186 p40; p146: «The aim was to locate all definite or possible cases of P WS in the previous Anglia & Oxford Health Region»
- design: cross-sectional — R10186 p146: «In this epidemiological study, we aimed to investigate the extent of phenotypic variation in I) NV S, to establish the prevalence of physical and psychiatric m…»
- response_rate: 75% (92 of 123 people with possible PWS took part in the phenotypic study); 54 of 96 people with PWS identified were analysed for psychosis (56%) — R10186 p41-43 (chapter 2); p147: «123 people with possible PW S were included. Of these 123, 31 with a previous diagnosis of P WS did not wish to participate in the phenotypic study»
- adult_sample: mixed — R10186 p147: «Since none ofthose aged younger than 18 years tested positively for serious psychiatric illness, we restricted our analysis to the 25 adults who had a P WS gen…»
- pct_male: NR — R10186 p148 Table 1: «Sex Men 8 Women 7»
- pct_gh_treated: NR — NR: «NR»
- iq_mean: NR — R10186 p149 Table 2: «IQ — Intelligence quotient»
- diagnostic_system: ICD-10 — R10790 Table 2 title: «Table 2: ICD10 diagnoses for 15 people with Prader-Willi syndrome who had a detailed psychiatric assessment»
- psychosis_types: Adults (n=25): depressive psychosis 2 (del 1, mUPD 1); psychotic disorder 2 (mUPD); bipolar affective disorder with paranoid delusions and hallucinations 2 (mUPD); bipolar affective disorder without psychotic symptoms 1 (ICD), which the authors coun… — R10790 Tables 1-2: «Depressive psychosis 2 (13%) Bipolar affective disorder 3 (20%) Depressive episode 1 (7%) Psychotic disorder 2 (13%)»
- onset_age: Mean 26 years (SD 5.9) in the 7 affected adults. From Table 2: mUPD n=5 mean 28.8 (28, 29, 22, 36, 29; calculated by the extractor); deletion case 21; imprinting-centre case 19 — R10790 abstract, Table 1, Table 2: «seven (28%) had severe affective disorder with psychotic features, with a mean age of onset of 26 years (SD 5·9)»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **yes** — Region-wide ascertainment through genetics labs, paediatric and psychiatric services, schools, social services, the PWSA and the media.
- jbi_2, способ отбора: **yes** — Population ascertainment of all known cases in the region.
- jbi_3, размер выборки: **no** — 54 people with PWS were analysed (25 adults), below 62.
- jbi_4, описание выборки: **no** — The age distribution and sex of the analysed sample are not reported, and children's subtypes are missing.
- jbi_5, охват (пропуски): **no** — 11 of the 65 people meeting PWS criteria (17%) were excluded: no genetic confirmation or subtype not established. This was not handled.
- jbi_6, как определяли случай: **yes** — Psychiatrist examination and independent ICD-10 diagnoses by three psychiatrists.
- jbi_7, одинаково у всех: **no** — Only screen positives and adults aged 28 or over had a detailed assessment; younger adults and children were screened only. The check covered only people aged 28 or over.
- jbi_8, числитель и знаменатель: **yes** — Adult whole-sample and subtype numerators and denominators are stated. The children's denominator has to be derived, and 3 adults' subtypes are not accounted for.
- jbi_9, отклик: **yes** — 92 of 123 people with possible PWS took part (75%); 65 of 96 with PWS were seen (68%).

Правки:
- 

Проверено: 

---

### ST025-1 · Vogels 2003 · R10724 · Проверить всё

**Chromosome 15 maternal uniparental disomy and psychosis in Prader-Willi syndrome**

[PDF](../../fulltext/pdf/R10724.pdf) · [текст](../../fulltext/text/R10724.txt) · [онлайн](https://doi.org/10.1136/jmg.40.1.72)

> **Проверено отдельно:** mUPD всего 9 человек (8 гетеродисомий и 1 изодисомия), отсюда 5/9 по всей выборке. Старше 13 лет: 5/7 и 0/28.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | clinical | lifetime | **6 / 59** | Page 1, Results and discussion | Six out of these 59 patients have experienced a psychotic episode with “acute onset and shifting and polymorphous symptomatology” as defined by Perris in 1988 |
| E2 | делеция | all | L2 | clinical | lifetime | **0 / 37** (расчёт: n = 37 deletion patients in whole sample; cases 0 from 'None of the psychotic patients ha…) | Page 1-2, Results and discussion | 37 patients had a deletion ... None of the psychotic patients had a deletion. |
| E3 | mUPD | all | L2 | clinical | lifetime | **5 / 9** (расчёт: n = 8 heterodisomy + 1 isodisomy = 9; cases 5 from 'Five out of six patients with psychot…) | Page 1, Results and discussion; Table 1 | eight patients had uniparental heterodisomy, and one patient had uniparental isodisomy ... Five out of six patients with psychotic illness had uniparental disomy. |
| E4 | дефект импринтинга | all | L2 | clinical | lifetime | **1 / 3** (расчёт: n = 3 presumed sporadic IC defects; case 1 from Table 1 (patient 1, IC defect).) | Page 1, Results and discussion; Table 1 | These three patients presumably have a sporadic imprinting centre defect. ... the sixth patient had an imprinting centre defect. |

**Остальные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E5 | вся выборка | older than 13 years (mean age… | L2 | clinical | lifetime | **6 / 38** | Page 1, Results and discussion; Key points | In the patient group older than 13 years (mean age 27.7 years), six out of 38 (15.7%) had psychotic episodes. |
| E6 | делеция | older than 13 years | L2 | clinical | lifetime | **0 / 28** | Page 2, Results and discussion | In the total group of patients older than 13 years, none of the 28 patients with a deletion had psychotic episodes in the past |
| E7 | mUPD | older than 13 years | L2 | clinical | lifetime | **5 / 7** | Page 2, Results and discussion | compared with five of seven patients with uniparental maternal disomy |
| E8 | дефект импринтинга | older than 13 years | L2 | clinical | lifetime | **1 / 2** | Page 2, Results and discussion | and one of two with a sporadic imprinting centre defect |

**Ключевые поля:** sampling_frame = **clinic** (Page 1, Materials and methods); sampling = **census** (Page 1, Results and discussion); pws_confirmation = **genetic** (Page 1, Materials and methods); n_total = **59** (Page 1, Results and discussion); n_del = **37** (Page 1, Results and discussion); n_mupd = **9** (Page 1, Results and discussion); n_icd = **3** (Page 1, Results and discussion); n_nondel = **NA**; n_other = **1** (Page 1, Results and discussion); n_unknown = **9** (Page 1, Results and discussion); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **clinical** (Page 1, Materials and methods)

Расхождения в самой статье: 1) The Results say the exact genetic type was found in 51 of 59, but the categories listed add up to 37+9+3+1 = 50 typed plus 1 without parental blood (51). That leaves 8 unaccounted for. The Key points say instead that the subtype was established "in all patients". 2) The text says parental blood was unavailable for only one patient, yet Table 1 marks 3 heterodisomy cases as unproven because paternal blood was not available (the father had died). 3) 6/38 = 15.8%, but the authors print 15.7%. The Key points put 15.7% beside "Six patients" from the 59 described, though the figure is really the rate in the >13 group. 4) The subtypes in the >13 group add up to 28+7+2 = 37, against 38 in that g…

**Все остальные поля**

- pub_status: journal — Page 1, header: «LETTER TO JMG ... J Med Genet 2003;40:72–73»
- language: English — Full text: «Chromosome 15 maternal uniparental disomy and psychosis in Prader-Willi syndrome»
- country: BEL — Page 2, Authors' affiliations: «Centre for Human Genetics, University of Leuven, Herestraat 49, B-3000 Leuven, Belgium»
- region: Europe — Page 2, Authors' affiliations: «B-3000 Leuven, Belgium»
- data_years: NR — Page 1, Materials and methods: «For more then 10 years, these patients have been seen at least once a year ... For the past two years all patients were offered a DNA methylation test»
- cohort_name: Leuven Centre for Human Genetics PWS cohort — Page 1, Introduction: «we report the findings of a 10 year follow up study at the Centre for Human Genetics in Leuven»
- design: cohort — Page 1, Introduction: «we report the findings of a 10 year follow up study at the Centre for Human Genetics in Leuven»
- response_rate: NR — Page 1, Materials and methods: «Fifty-nine PWS patients ... had regular and long term follow up at the Centre for Human Genetics in Leuven.»
- adult_sample: no — Page 1, Results and discussion: «In the patient group older than 13 years (mean age 27.7 years), six out of 38»
- pct_male: NR — Full text: «NR»
- pct_gh_treated: NR — Full text: «NR»
- iq_mean: NR — Full text: «NR»
- diagnostic_system: other — Page 1, Results and discussion: «a psychotic episode with “acute onset and shifting and polymorphous symptomatology” as defined by Perris in 1988»
- psychosis_types: Cycloid-type psychotic episode (Perris criteria; acute onset, shifting polymorphous symptoms, distressed perplexity): 6 — Page 1, Results and discussion; Table 1: «Six out of these 59 patients have experienced a psychotic episode with “acute onset and shifting and polymorphous symptomatology” as defined by Perris in 1988»
- onset_age: Range 13-19 years; mean 15.8 overall (derived from Table 1: 14,15,19,15,13,19); mUPD mean 16.2 (n=5); IC defect 14 (n=1) — Page 1, Results and discussion; Table 1: «The age of onset of the psychotic episodes in the six patients in the present study varied from 13 years to 19 years.»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **yes** — All patients followed at a named specialist genetics centre; but limited to those with regular long-term follow-up, and the total clinic population is not described.
- jbi_2, способ отбора: **yes** — Appears to be a census of followed patients (authors state all patients were included).
- jbi_3, размер выборки: **no** — 59 people with PWS, below 62.
- jbi_4, описание выборки: **no** — Subtype, setting and country reported; whole-sample age, sex and dates of data collection missing.
- jbi_5, охват (пропуски): **yes** — Psychiatric history recorded for all patients; all 59 counted.
- jbi_6, как определяли случай: **yes** — Yearly psychiatrist assessment with explicit Perris criteria for cycloid psychosis.
- jbi_7, одинаково у всех: **yes** — Same yearly psychiatric follow-up and lifetime history for all patients.
- jbi_8, числитель и знаменатель: **yes** — Numerators and denominators given for whole sample, >13 group and subtypes; but subtype totals don't add up (37 of 38; 51 vs 59 typed).
- jbi_9, отклик: **unclear** — Participation against all eligible clinic patients not reported.

Правки:
- 

Проверено: 

