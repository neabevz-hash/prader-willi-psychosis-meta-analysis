# Проверка выписанных цифр, часть 3 из 3

Черновик заполнил Opus 5.5, у каждого значения есть место и цитата. Вы проверяете **главные числа** каждой выборки: откройте статью и сверьте таблицу «Главные оценки» и строку «Ключевые поля».

- Всё верно: напишите `да` после «Проверено:».
- Есть ошибка: строка в «Правки», по одной на строку, потом тоже `да`.
  - `E2.cases = 7` или `E2.level = L2` — исправить оценку E2;
  - `n_del = 14` или `age_mean = 21.5` — исправить поле;
  - `E3 удалить`;
  - `+ оценка: subtype=del; age_group=all; sex=all; level=L2; method=clinical; time_frame=lifetime; cases=3; n=20; location=Table 2`;
  - `jbi_6 = no`; `выборка удалить: причина`; после `#` — комментарий.
- **«Проверено отдельно»** — что я уже сверил или предлагаю решить. Согласны — ничего писать не нужно.
- **«Проверить всё»** стоит у 3 случайных выборок из 12: там смотрим все поля и риск смещения. У остальных прочие оценки даны одной строкой, их сверять не обязательно.

**Уровни:** L1 — психотические симптомы без диагноза; L2 — психотическое заболевание (диагноз, интервью, истории болезни с критериями, рассказ близких о диагнозе врача); L2-broad — вместе с биполярным или аффективным расстройством. **NR** — не указано, **NA** — неприменимо.

---

### ST026-1 · Shelkowitz 2022 · R2550

**Neuropsychiatric features of Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R2550.pdf) · [текст](../../fulltext/text/R2550.txt) · [онлайн](https://doi.org/10.1002/ajmg.a.62662)

> **Проверено отдельно:** Табл. 2 и 4: «Psychosis diagnosis» 59/784, 18/371, 20/254; «report» (симптомы) 97, 27, 36. В расчёт пойдёт диагноз. Тот же регистр, что Peleggi (R3040): считаем один раз, берём эту статью, в ней есть подтипы.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | informant | lifetime | **59 / 784** | Page 3, Table 2 | Psychosis diagnosis 59/784 (7.5%) |
| E2 | вся выборка | all | L1 | questionnaire | lifetime | **97 / 784** | Page 3, Table 2 | Psychosis report 97/784 (12.4%) |
| E3 | делеция | all | L2 | informant | lifetime | **18 / 371** | Page 5, Table 4 | Psychosis diagnosis 18/371 (4.9%) 20/254 (7.9%) 3% (7%, 0.9%) 0.12 |
| E4 | делеция | all | L1 | questionnaire | lifetime | **27 / 371** | Page 5, Table 4 | Psychosis report 27/371 (7.3%) 36/254 (14.2%) 6.9% (11.9%, 1.9%) 0.005 |
| E5 | mUPD | all | L2 | informant | lifetime | **20 / 254** | Page 5, Table 4 | Psychosis diagnosis 18/371 (4.9%) 20/254 (7.9%) |
| E6 | mUPD | all | L1 | questionnaire | lifetime | **36 / 254** | Page 5, Table 4 | Psychosis report 27/371 (7.3%) 36/254 (14.2%) |

**Ключевые поля:** sampling_frame = **registry_survey** (Page 2, Materials and methods); sampling = **volunteers** (Page 2, Materials and methods); pws_confirmation = **NR**; n_total = **784** (Page 3, Table 2); n_del = **371** (Page 5, Table 4); n_mupd = **254** (Page 5, Table 4); n_icd = **NR**; n_nondel = **NA**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **informant** (Page 2, Materials and methods)

Расхождения в самой статье: The text says psychiatric questionnaires were completed for 699 participants (p.3), but Table 2 and Table 4 use the denominator 784 for all psychiatric items (anxiety, depression, mania, bipolar, psychosis). The tables are used. Table 4 subtype denominators for psychiatric items (371 + 254) differ from the header Ns (415/284). Table 4 is titled 'Neurological conditions' but includes psychiatric items. Minus signs appear to be lost in the printed risk differences/CIs (e.g. '6.9% (11.9%, 1.9%)'). Table 3 psychosis severity denominators (92/93) are slightly below the 97 reports. The Methods describe 'caregiver report of a formal diagnosis', but the Discussion says caregivers were not asked whe…

Правки:
- 

Проверено: да

---

### ST027-1 · Pemmasani 2020 · R3539 · Проверить всё

**Age‐stratified prevalence of relevant comorbidities and etiologies for hospitalizations in Prader–Willi syndrome patients**

[PDF](../../fulltext/pdf/R3539.pdf) · [текст](../../fulltext/text/R3539.txt) · [онлайн](https://doi.org/10.1002/ajmg.a.61968)

> **Проверено отдельно:** Сверено: 480 — люди. Диагнозы за один год, поэтому только в проверку устойчивости, не в главный расчёт. Для 13–25 лет напечатано «<10», число 6 получено вычитанием.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | records | current | **33 / 480** | Table 1 | Total sample (N = 480) ... Psychoses 33 (7) |

**Остальные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | вся выборка | 0-12 years | L2 | records | current | **0 / 132** | Table 1 | Ages 0–12 (N = 132) ... Psychoses 33 (7) 0 |
| E3 | вся выборка | 13-25 years | L2 | records | current | **6 / 108** (расчёт: 33 total - 0 (0-12) - 10 (26-39) - 17 (40+) = 6; table reports '<10') | Table 1 | Psychoses 33 (7) 0 <10a 10 (9) 17 (13) |
| E4 | вся выборка | 26-39 years | L2 | records | current | **10 / 112** | Table 1 | Ages 26–39 (N = 112) ... Psychoses ... 10 (9) |
| E5 | вся выборка | 40 years and above | L2 | records | current | **17 / 128** | Table 1 | Ages 40 and above (N = 128) ... Psychoses ... 17 (13) |

**Ключевые поля:** sampling_frame = **other** (Page 1; Page 2 Data availability); sampling = **census** (Page 1); pws_confirmation = **NR**; n_total = **480** (Page 1; Table 1); n_del = **NR**; n_mupd = **NR**; n_icd = **NR**; n_nondel = **NR**; n_other = **NR**; n_unknown = **480** (Page 2); age_mean = **27** (Page 1); age_sd = **19** (Page 1); age_min = **NR**; age_max = **NR**; method = **records** (Page 1; Table 1 note)

Расхождения в самой статье: 1) The text says the third age group is '25–39 years' ('112 (23%) were in the 25–39-year group'). Table 1 and the methods say 26–39. The table was followed. 2) Small rounding differences between text and table, not related to psychosis: VTE 22 (4.6%) in the text vs 22 (5) in the table; CKD 31 (6.5%) vs 31 (7). 3) Age-band counts add up to 480 (132+108+112+128). 4) The psychoses cell for ages 13–25 is suppressed (<10). The 6 is back-calculated from the total (33−0−10−17).

**Все остальные поля**

- pub_status: journal — Page 1, header: «R E S E A R C H L E T T E R ... Am J Med Genet. 2021;185A:600–601.»
- language: English — Page 1: «Age-stratified prevalence of relevant comorbidities and etiologies for hospitalizations in Prader–Willi syndrome patients»
- country: USA — Page 2, Data availability statement: «The U.S. NRD is a publicly available deidentified database of all-payer hospital inpatient stays drawn from 22 partner states for the year 2014»
- region: North America — Page 2, Data availability statement: «The U.S. NRD is a publicly available deidentified database»
- data_years: 2014 — Page 1: «Healthcare Cost and Utilization Project (HCUP) Nationwide Readmissions Database (NRD) year 2014»
- cohort_name: HCUP Nationwide Readmissions Database (NRD) 2014 — Page 1: «using the Healthcare Cost and Utilization Project (HCUP) Nationwide Readmissions Database (NRD) year 2014»
- design: record review — Page 1: «Individual patients with diagnosed PWS (ICD-9 Code 759.81) were identified in this sample.»
- response_rate: NA — Page 1: «Individual patients with diagnosed PWS (ICD-9 Code 759.81) were identified in this sample.»
- adult_sample: mixed — Page 1; Table 1: «132 (28%) patients were 0–12 years old, 108 (23%) were 13–25 years, 112 (23%) were in the 25–39-year group, and 128 (27%) were 40 years and over»
- pct_male: 50.4 — Page 1; Table 1: «50% of subjects were female (238)»
- pct_gh_treated: NR
- iq_mean: NR
- diagnostic_system: other — Page 1; Table 1 note: «exclusively utilized Internation Classification of Diseases Ninth Revision (ICD-9) codes ... psychosis: CCS 659»
- psychosis_types: Psychoses (CCS 659) 33; no breakdown by type — Table 1: «Psychoses 33 (7) 0 <10a 10 (9) 17 (13)»
- onset_age: NR

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **no** — The frame holds only hospitalised people in 22 US states, but the authors generalise to people with PWS.
- jbi_2, способ отбора: **yes** — All patients coded with PWS in the database were included (census).
- jbi_3, размер выборки: **yes** — n=480, which is at least 62.
- jbi_4, описание выборки: **unclear** — Age, sex, setting, country and year are reported; genetic subtype is missing.
- jbi_5, охват (пропуски): **unclear** — Missing or uncoded data are not reported; authors acknowledge underreporting.
- jbi_6, как определяли случай: **unclear** — Administrative ICD-9/CCS discharge codes with no diagnostic confirmation or criteria check.
- jbi_7, одинаково у всех: **yes** — Same coding source and index hospitalisation for all patients.
- jbi_8, числитель и знаменатель: **yes** — The whole-sample numerator and denominator are clear (33/480). No subtypes reported. One age cell is suppressed.
- jbi_9, отклик: **NA** — Administrative database census; no one was invited, so there is no response rate.

Правки:
- 

Проверено: да

---

### ST028-1 · Thuilleaux 2018 · R4634

**A model to characterize psychopathological features in adults with Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R4634.pdf) · [текст](../../fulltext/text/R4634.txt) · [онлайн](https://doi.org/10.1002/ajmg.a.38525)

> **Проверено отдельно:** L1: профиль из модели авторов, без критериев диагноза. В проверке устойчивости посчитаем его и как болезнь.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L1 | clinical | current | **28 / 150** | Page 5, Table 2 | Total group 55 (83) 19 (28) 7 (11) 19 (28) |
| E2 | делеция | adults | L1 | clinical | current | **9 / 99** | Page 5, Table 2; Page 3, Table 1 | Deletion 70 (69) 14 (14) 7 (7) 9 (9) |
| E3 | не делеция | adults | L1 | clinical | current | **19 / 44** | Page 5, Table 2; Page 3, Table 1 | Non deletion 23 (10) 25 (11) 9 (4) 43 (19) |
| E4 | другое | adults | L1 | clinical | current | **0 / 7** (расчёт: 28 total - 9 deletion - 19 non-deletion = 0, of the 7 'Others'. The other profiles check …) | Page 5, Table 2; Page 3, Table 1 | Psychotic percentage (n) Total group 19 (28) ... Deletion 9 (9) Non deletion 43 (19); Others** 7 |

Прочие оценки: E5 вся выборка, 18-29, L1: 19/76; E6 вся выборка, 30-53, L1: 9/74; E7 вся выборка, female, L1: 13/81; E8 вся выборка, male, L1: 15/69.

**Ключевые поля:** sampling_frame = **clinic** (Page 2, 2.1); sampling = **consecutive** (Page 3, 2.2); pws_confirmation = **genetic** (Page 3, 2.2); n_total = **150** (Page 3, Table 1); n_del = **99** (Page 3, Table 1); n_mupd = **NR**; n_icd = **NR**; n_nondel = **44** (Page 3, Table 1); n_other = **7** (Page 3, Table 1); n_unknown = **NR**; age_mean = **28.2** (Page 3, Table 1); age_sd = **NR**; age_min = **18** (Page 3, Table 1); age_max = **53** (Page 3, Table 1); method = **clinical** (Page 3, 2.2)

Расхождения в самой статье: Text and tables agree. The abstract percentages match Table 2. Profile counts add to 150 (83+28+11+28). Deletion rows add to 99 and non-deletion rows to 44. Age rows add to 76 + 74 = 150. Male hormone rows add to 40 + 29 = 69. The 'Others' group (n=7) does not appear in Table 2; subtraction gives Basic 4, Impulsive 3, Compulsive 0, Psychotic 0. The printed percentages for males without hormone treatment sum to 101 (rounding). Overall concordance of 73% is consistent with the 27% of difficult cases mentioned in the Discussion.

Правки:
- 

Проверено: да

---

### ST029-1 · Whittington 2011 · R7869

**Recognition of emotion in facial expression by people with Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R7869.pdf) · [текст](../../fulltext/text/R7869.txt) · [онлайн](https://doi.org/10.1111/j.1365-2788.2010.01348.x)

> **Проверено отдельно:** 52 человека отсюда — та же популяционная когорта, что у Boer (R10186), просто осмотрены позже. В расчёт не идёт, пойдёт Soni.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | clinical | lifetime | **10 / 44** | Page 6, Table 4 | Any psychosis (n = 10) ... Young (n = 17) ... Total (n = 44) |
| E2 | вся выборка | adults | L2 | clinical | lifetime | **10 / 27** (расчёт: n = adult groups in Table 4: depression only 3 + any psychosis 10 + none 14 = 27 (total 4…) | Page 6, Table 4; Page 5 | Depression only (n = 3) ... Any psychosis (n = 10) ... None (n = 14) |
| E3 | вся выборка | children and adolescents (und… | L1 | informant | lifetime | **0 / 17** | Page 4, Other assessments; Page 6, Table 4 | Parents of the children in the study did not report any episodes of depressive illness or psychosis in their offspring. |

**Ключевые поля:** sampling_frame = **population** (Page 3, Method, Participants); sampling = **volunteers** (Page 3, Method, Participants); pws_confirmation = **genetic** (Page 3, Method, Participants; Table 1); n_total = **44** (Page 6, Table 4); n_del = **NR**; n_mupd = **NR**; n_icd = **NR**; n_nondel = **NR**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **clinical** (Page 4, Other assessments)

Расхождения в самой статье: The participant numbers disagree: the abstract says 58 people with PWS; the Methods and Table 1 say 52 (37 deletion + 15 mUPD); Table 4 (psychiatric status) totals 44 (3+10+14+17). Following the table rule, 44 is used as the denominator. Age, sex and subtype are given only for the 52. Psychosis is not broken down by genetic subtype.

Правки:
- 

Проверено: да

---

### ST030-1 · Didden 2007 · R9141 · Проверить всё

**Skin‐Picking in Individuals with Prader‐Willi Syndrome: Prevalence, Functional Assessment, and its Comorbidity with Compulsive and Self‐Injurious Behaviours**

[PDF](../../fulltext/pdf/R9141.pdf) · [текст](../../fulltext/text/R9141.txt) · [онлайн](https://doi.org/10.1111/j.1468-3148.2007.00388.x)

> **Проверено отдельно:** Число 23 получено из 19% от 119: в статье напечатан только процент. Это L1.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | lifetime | **23 / 119** (расчёт: 19% x 119 / 100 = 22.6, rounded to 23; denominator taken as the whole sample (119)) | Page 4, Demographic information | In 19% of the sample, participants had had at least one psychotic episode during their life |
| E2 | вся выборка | all | L1 | questionnaire | lifetime | **10 / 119** (расчёт: 8% x 119 / 100 = 9.5, rounded to 10) | Page 4, Demographic information | 8% had experienced more than one psychotic episode |

**Ключевые поля:** sampling_frame = **registry_survey** (Page 3, Participants and procedure); sampling = **census** (Page 3, Participants and procedure); pws_confirmation = **mixed** (Page 4, Demographic information); n_total = **119** (Page 4, Demographic information); n_del = **36** (Page 4, Demographic information); n_mupd = **13** (Page 4, Demographic information); n_icd = **5** (Page 4, Demographic information); n_nondel = **NA**; n_other = **NR**; n_unknown = **65** (Page 4, Demographic information); age_mean = **22** (Page 4, Demographic information); age_sd = **11.8** (Page 4, Demographic information); age_min = **4** (Page 4, Demographic information); age_max = **49** (Page 4, Demographic information); method = **questionnaire** (Page 1, Materials and Methods; Page 4)

Расхождения в самой статье: The psychosis prevalence is given only as a percentage (19%, and 8% for recurrent episodes), so the case counts are derived and the denominator is assumed to be 119. The genetic subtype breakdown (36/13/5/31) uses 85 people as its base: the 95 DNA-confirmed minus the 10 whose subtype item was missing. The 24 people diagnosed clinically have no subtype. Numbers in the inferential analyses vary (87 to 95), which suggests some item-level missing data that is not reported for psychosis. There are no conflicts between text and tables that affect psychosis.

**Все остальные поля**

- pub_status: journal — Page 1: «Journal of Applied Research in Intellectual Disabilities 2007, 20, 409–419»
- language: English — Page 1: «Skin-Picking in Individuals with Prader-Willi Syndrome: Prevalence, Functional Assessment»
- country: NLD — Page 3, Participants and procedure: «A questionnaire (see Instruments) was sent to parents who were member of the Dutch Prader-Willi Parent Association»
- region: Europe — Page 3, Participants and procedure: «Dutch Prader-Willi Parent Association»
- data_years: NR — Page 1: «Accepted for publication 3 November 2005»
- cohort_name: Dutch Prader-Willi Parent Association member survey — Page 3, Participants and procedure: «sent to parents who were member of the Dutch Prader-Willi Parent Association and who had a child with PWS (n = 140)»
- design: registry or survey — Page 9, Discussion: «because the present authors conducted a survey, the present authors have not assessed reliability and validity of the data»
- response_rate: 85% — Page 3, Participants and procedure: «The questionnaire was completed for 119 individuals, constituting a response rate of 85%.»
- adult_sample: no — Page 4, Demographic information: «ranging in age from 4 to 49 years (M = 22; SD = 11.8)»
- pct_male: 53 — Page 4, Demographic information: «Fifty-three per cent of them were male.»
- pct_gh_treated: NR — NA: «NR»
- iq_mean: NR — Page 4, Demographic information: «moderate (IQ = 40–55) and mild (IQ = 55–70) in 35% and 50% of the participants respectively. A borderline or normal IQ (IQ > 70) was found in 10%»
- diagnostic_system: NR — Page 4, Demographic information: «In 19% of the sample, participants had had at least one psychotic episode during their life»
- psychosis_types: Psychotic episode(s) only, no diagnostic types: 19% at least one lifetime psychotic episode (~23/119); 8% more than one episode (~10/119) — Page 4, Demographic information: «In 19% of the sample, participants had had at least one psychotic episode during their life; 8% had experienced more than one psychotic episode.»
- onset_age: Mean 20 years (SD 7.5, range 6-39) at first psychosis; no difference deletion vs disomy (z=-0.89, P=0.37), subtype means not given — Page 4, Demographic information; Page 7: «Mean age in years at which the first psychosis occurred was 20 (range: 6–39; SD = 7.5).»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **no** — Only members of one family association; the target is people with PWS in the Netherlands.
- jbi_2, способ отбора: **no** — Family-association survey; membership is self-selected, although all members were invited.
- jbi_3, размер выборки: **yes** — 119 people with PWS, which is 62 or more.
- jbi_4, описание выборки: **unclear** — Age, sex, subtype, setting and country are reported; dates of data collection are missing.
- jbi_5, охват (пропуски): **unclear** — Missing data on the psychosis item not reported; the denominator of the 19% is not stated.
- jbi_6, как определяли случай: **no** — Parent/carer questionnaire report of a psychotic episode, with no diagnostic step or criteria.
- jbi_7, одинаково у всех: **yes** — The same carer questionnaire and lifetime frame for all participants.
- jbi_8, числитель и знаменатель: **no** — Only percentages are given, with no numerator, and the denominator is assumed.
- jbi_9, отклик: **yes** — 85% of invited families responded.

Правки:
- 

Проверено: да

---

### ST031-1 · Schrander-Stumpel 2007 · R9356

**Healthcare transition in persons with intellectual disabilities: general issues, the Maastricht model, and Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R9356.pdf) · [текст](../../fulltext/text/R9356.txt) · [онлайн](https://doi.org/10.1002/ajmg.c.30136)

> **Проверено отдельно:** Пилот маастрихтской команды перед Sinnema (R7822). По подтипам напечатаны только проценты: 55% от 11 — это 6, а 13% от 25 ни на что целое не делится. В расчёт пойдёт Sinnema.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | adults | L2 | informant | lifetime | **10 / 74** | Page 5 | Ten persons in our series have had psychotic episodes, diagnosed between the age of 15 and 35. |
| E2 | mUPD | adults | L2 | informant | lifetime | **6 / 11** (расчёт: n = 15% x 74 = 11.1 -> 11; cases = 55% x 11 = 6.05 -> 6 (6/11 = 54.5%, consistent)) | Page 5-6 | a UPD in 15% ... the prevalence of psychoses was higher in people with UPD compared to those with deletion: 55% versus 13%. |
| E3 | делеция | adults | L2 | informant | lifetime | **3 / 25** (расчёт: n = 34% x 74 = 25.2 -> 25; cases = 13% x 25 = 3.25 -> 3) | Page 5-6 | A deletion was documented in 34% ... the prevalence of psychoses was higher in people with UPD compared to those with deletion: 55% versus 13%. |

**Ключевые поля:** sampling_frame = **registry_survey** (Page 5); sampling = **volunteers** (Page 5); pws_confirmation = **mixed** (Page 1 abstract; Page 5); n_total = **74** (Page 5); n_del = **25** (Page 5); n_mupd = **11** (Page 5); n_icd = **1** (Page 5); n_nondel = **NA**; n_other = **NR**; n_unknown = **37** (Page 5); age_mean = **31.7** (Page 5); age_sd = **NR**; age_min = **18** (Page 5); age_max = **63** (Page 5); method = **informant** (Page 5)

Расхождения в самой статье: Subtype numbers are only given as percentages of 74: deletion 34% (25), UPD 15% (11), ICD 1% (1), type unknown 28% (21), not tested 22% (16). These add up to 74. The abstract says that genetic results were available in only 50%, which matches 37 people with unknown subtype. Psychosis by subtype is given as 55% (UPD) versus 13% (deletion). 55% fits 6/11. 13% does not fit any whole count out of 25 (3/25 = 12%, 4/25 = 16%), so the deletion denominator analysed may have been different (for example 3/23). Derived subtype cases (6 + 3 = 9) leave 1 of the 10 cases in the ICD or unknown-subtype groups; this is not reported.

Правки:
- 

Проверено: да

---

### ST032-1 · Soni 2007 · R9363 · Проверить всё

**The course and outcome of psychiatric illness in people with Prader-Willi syndrome: implications for management and treatment.**

[PDF](../../fulltext/pdf/R9363.pdf) · [текст](../../fulltext/text/R9363.txt) · [онлайн](https://doi.org/10.1111/j.1365-2788.2006.00895.x)

> **Проверено отдельно:** Самая важная из новых. Табл. 1 сверена по PDF: 9 + 0 + 5 = 14 из 85 и 6 + 11 + 4 = 21 из 34. За время наблюдения добавились ещё трое (16/85 и 22/34), но наблюдали только 111 из 119. Поэтому главной беру оценку на входе, вторую — в проверку устойчивости.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | interview | lifetime | **35 / 119** (расчёт: Table 1: del 9+0+5=14; mUPD 6+11+4=21; total 35. n = 85+34 = 119) | Page 4, Table 1; Page 4 text; Page 3 | When the sample was narrowed to include only those with a history of psychotic illness (n = 35) |
| E5 | делеция | all | L2 | interview | lifetime | **14 / 85** (расчёт: Table 1 deletion: 9+0+5=14; n=85 from text (24/85)) | Page 4, Table 1; Page 3 Results | Initially, 24/85 (28.2%) individuals with a deletion... Depressive psychosis 9 (37.5)... Psychotic illness 5 (20.8) |
| E9 | mUPD | all | L2 | interview | lifetime | **21 / 34** (расчёт: Table 1 mUPD: 6+11+4=21; n=34 from text (22/34)) | Page 4, Table 1; Page 3 Results | 22/34 (64.7%) with mUPD had a history of psychopathology... 6 (27.3)... 11 (50.0)... 4 (18.2) |

**Остальные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | вся выборка | all | L2 | interview | lifetime | **15 / 119** (расчёт: 9 (del) + 6 (mUPD)) | Page 4, Table 1 | Depressive psychosis 9 (37.5) 6 (27.3) |
| E3 | вся выборка | all | L2 | interview | lifetime | **11 / 119** (расчёт: 0 (del) + 11 (mUPD)) | Page 4, Table 1 | Bipolar illness with psychotic symptoms 0 11 (50.0) |
| E4 | вся выборка | all | L2 | interview | lifetime | **9 / 119** (расчёт: 5 (del) + 4 (mUPD)) | Page 4, Table 1 | Psychotic illness 5 (20.8) 4 (18.2) |
| E6 | делеция | all | L2 | interview | lifetime | **9 / 85** | Page 4, Table 1 | Depressive psychosis 9 (37.5) 6 (27.3) |
| E7 | делеция | all | L2 | interview | lifetime | **0 / 85** | Page 4, Table 1 | Bipolar illness with psychotic symptoms 0 11 (50.0) |
| E8 | делеция | all | L2 | interview | lifetime | **5 / 85** | Page 4, Table 1 | Psychotic illness 5 (20.8) 4 (18.2) |
| E10 | mUPD | all | L2 | interview | lifetime | **6 / 34** | Page 4, Table 1 | Depressive psychosis 9 (37.5) 6 (27.3) |
| E11 | mUPD | all | L2 | interview | lifetime | **11 / 34** | Page 4, Table 1 | Bipolar illness with psychotic symptoms 0 11 (50.0) |
| E12 | mUPD | all | L2 | interview | lifetime | **4 / 34** | Page 4, Table 1 | Psychotic illness 5 (20.8) 4 (18.2) |
| E13 | вся выборка | all | L2 | interview | lifetime | **38 / 119** (расчёт: 35 baseline + 2 deletion cases re-diagnosed with psychosis + 1 new mUPD depressive psycho…) | Page 4, Prevalence rates; Incidence rates | Two of the 13 individuals with a recurrence, both with a deletion, who had a previous diagnosis of non-psychotic depressive illness, developed psychotic symptoms... the individual with mUPD was given… |
| E14 | делеция | all | L2 | interview | lifetime | **16 / 85** (расчёт: 14 baseline + 2 re-diagnosed (1 depressive psychosis, 1 bipolar illness)) | Page 4, Prevalence rates | developed psychotic symptoms in the follow-up period and were re-diagnosed, one with depressive psychosis and the other with bipolar illness. |
| E15 | mUPD | all | L2 | interview | lifetime | **22 / 34** (расчёт: 21 baseline + 1 new-onset depressive psychosis) | Page 4, Incidence rates | whereas the individual with mUPD was given a diagnosis of depressive psychosis. |

**Ключевые поля:** sampling_frame = **other** (Page 2, Method: Participants); sampling = **volunteers** (Page 2, Method: Participants); pws_confirmation = **genetic** (Page 1 Abstract; Page 2-3, Genetic test…); n_total = **119** (Page 3, Genetic testing); n_del = **85** (Page 3, Genetic testing; Results: Diagn…); n_mupd = **34** (Page 3, Results: Diagnosis); n_icd = **NA**; n_nondel = **NA**; n_other = **NA**; n_unknown = **0** (Page 3, Genetic testing); age_mean = **NR**; age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **interview** (Page 3, Assessment of psychopathology)

Расхождения в самой статье: The text and Table 1 give a total of 35 people with psychotic illness (14 deletion, 21 mUPD). Table 4 gives n=34 (13+1=14 deletion, 15+5=20 UPD), one fewer in mUPD; it is not explained. Subtype counts in the Genetic testing section (82 deletion, 33 mUPD, 3 translocation, 1 IC) differ from the analysis groups (85 and 34) because translocations and the IC defect were merged into those groups. The text says 3 of the 46 screen-positives were lost to follow-up, but Table 2 analyses all 46. Two medication percentages do not match each other: extrapyramidal side-effects are 8% (deletion) and 14% (mUPD) in the Results but 8.3% and 9.1% in the Discussion.

**Все остальные поля**

- pub_status: journal — Page 1: «Journal of Intellectual Disability Research doi: 10.1111/j.1365-2788.2006.00895.x VOLUME 51PART 1pp 32–42JANUARY 2007»
- language: English — Full text: «The course and outcome of psychiatric illness in people with Prader–Willi syndrome: implications for management and treatment»
- country: GBR — Page 2, Method: Participants: «Adults with PWS were contacted via the UK PWS Association and ID services.»
- region: Europe — Page 2, Method: Participants: «The study was approved by the UK multi-regional ethics committee.»
- data_years: NR — Page 3, Follow-up: «All 119 individuals were contacted by telephone at the end of the study, between 12 weeks and 2.5 years after the initial contact was made.»
- cohort_name: UK-wide study of psychiatric illness in PWS (Soni et al.; Cambridge/Birmingham; recruited via PWSA UK and ID services) — Page 2, Introduction: «This paper reports on one aspect of a larger UK-wide study which investigated the relationship between psychiatric illness and Prader–Willi syndrome (PWS).»
- design: cohort — Page 1, Abstract; Page 3, Follow-up: «describes the longitudinal aspect of psychiatric illness, in particular psychotic illness... informant-based telephone interviews were again carried out, up to…»
- response_rate: NR — Page 2, Participants; Page 3, Follow-up: «Of these 119, three had died, three could not be contacted and two refused to participate. For all others (n = 111)»
- adult_sample: no — Page 2, Participants: «A total of 156 adults and three people aged less than 18 years with possible PWS agreed to participate.»
- pct_male: NR — NR: «NR»
- pct_gh_treated: 16.0 — Page 7, Table 5: «Growth hormone* 8/85 (9.4) 11/34 (32.3)»
- iq_mean: NR — NR: «NR»
- diagnostic_system: ICD-10 — Page 3, Assessment of psychopathology: «Case vignettes were written on all participants seen, and rated according to ICD-10 by the first author and two of the other authors (D.C. and H.B.) both of wh…»
- psychosis_types: At baseline (Table 1): depressive psychosis 15 (del 9, mUPD 6); bipolar illness with psychotic symptoms 11 (del 0, mUPD 11); psychotic illness without prominent affective symptoms 9 (del 5, mUPD 4); total 35. No schizophrenia-like disorder during fo… — Page 4, Table 1; Page 4 Prevalence/Incidence rates; Page 6 …: «Depressive psychosis 9 (37.5) 6 (27.3)... Bipolar illness with psychotic symptoms 0 11 (50.0)... Psychotic illness 5 (20.8) 4 (18.2)»
- onset_age: Psychotic illness (Table 4, n=34): mean 21.6 y (SD 8.0, 9-40) in those never on mood stabilisers (n=28) and 22.7 y (SD 11.5, 10-40) in those ever on them (n=6); no overall or subtype-specific mean reported — Page 7, Table 4: «Mean age at onset in years (SD, range) 21.6 (8.0, 9–40) 22.7 (11.5, 10–40)»

**Риск смещения (JBI)**

- jbi_1, рамка выборки: **no** — Recruited through PWSA UK and ID services only, not national ascertainment; the authors say it is about a quarter of UK adults with PWS.
- jbi_2, способ отбора: **no** — Self-selected volunteers who agreed to take part.
- jbi_3, размер выборки: **yes** — 119 people with PWS (62 or more).
- jbi_4, описание выборки: **no** — Genetic subtype, setting and country are reported; age, sex and dates of data collection for the 119 are not.
- jbi_5, охват (пропуски): **yes** — All 119 genetically confirmed participants were screened, so baseline psychiatric data are complete (26 people with possible PWS were left out because they had no blood sample).
- jbi_6, как определяли случай: **yes** — Screen-positives assessed with PAS-ADD 10 and OPCRIT; consensus ICD-10 diagnoses by psychiatrists. The screening questionnaire was not validated.
- jbi_7, одинаково у всех: **yes** — Everyone had the same informant screening, and every screen-positive had the same assessment. Screen-negatives were not interviewed.
- jbi_8, числитель и знаменатель: **yes** — Subtype denominators (85, 34) and Table 1 numerators are traceable; the total of 35 matches the text, though Table 4 gives 34.
- jbi_9, отклик: **unclear** — Number of people contacted or invited is not reported, so baseline participation cannot be calculated. Follow-up was 111/119.

Правки:
- 

Проверено: да

---

### ST033-1 · Steinhausen 2004 · R10401

**Behavioural and emotional disturbances in people with Prader-Willi Syndrome.**

[PDF](../../fulltext/pdf/R10401.pdf) · [текст](../../fulltext/text/R10401.txt) · [онлайн](https://doi.org/10.1111/j.1365-2788.2004.00582.x)

> **Проверено отдельно:** L1: один пункт анкеты DBC, «Delusions», 8 из 58.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | NR | **8 / 58** | Page 3, Table 1 | 13 Delusions – – – – 8 34.8 8 13.8 12.33 0.001 |

Прочие оценки: E2 вся выборка, adolescents and young…, L1: 8/23; E3 вся выборка, children <7 years, L1: 0/19; E4 вся выборка, children 7-13 years, L1: 0/16.

**Ключевые поля:** sampling_frame = **other** (Page 5, Discussion); sampling = **convenience** (Page 2, Method: Sample); pws_confirmation = **mixed** (Page 2, Method: Sample); n_total = **58** (Page 3, Table 1); n_del = **28** (Page 2, Method: Sample); n_mupd = **10** (Page 2, Method: Sample); n_icd = **1** (Page 2, Method: Sample); n_nondel = **NA**; n_other = **NR**; n_unknown = **19** (Page 2, Method: Sample); age_mean = **12.05** (Page 2, Method: Sample); age_sd = **7.5** (Page 2, Method: Sample); age_min = **2** (Page 2, Method: Sample); age_max = **29** (Page 2, Method: Sample); method = **questionnaire** (Page 2, Procedure)

Расхождения в самой статье: Table 1 has internal errors. The age-group headers say n=19 (≤6 y) and n=16 (7-13 y), but the percentages in those columns imply denominators of 17 and 18 (e.g. 4 = 23.5%, 4 = 22.2%). The first group is labelled '≤6 years' in Table 1 and '<7 years' in the text. Some total percentages do not match their counts: 'Thoughts are unconnected' 18 = 37.9% (should be 31.0%); 'Irritable' is 37.9% in one place and 32.9% in another; 'Gorges food' is 21 = 36.2% for >13 y (should be 91.3%) and 39 = 62.1% in total (should be 67.2%). The Delusions figures are consistent: 8/58 = 13.8% and 8/23 = 34.8%. The age minimum is 3 years in the Abstract and 2 years in the Methods; Methods value used. Genetic counts:…

Правки:
- 

Проверено: да

---

### ST034-1 · Descheemaeker 2002 · R10823

**Prader-Willi syndrome: new insights in the behavioural and psychiatric spectrum.**

[PDF](../../fulltext/pdf/R10823.pdf) · [текст](../../fulltext/text/R10823.txt) · [онлайн](https://doi.org/10.1046/j.1365-2788.2002.00354.x)

> **Проверено отдельно:** Та же лёвенская клиника, что у Vogels (R10724). Vogels больше и даёт подтипы, в расчёт пойдёт он.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L2 | clinical | lifetime | **4 / 53** | Page 4; Page 5; Table 1 | Patients 1–4(group A) were diagnosed as having a psychotic disorder, whilst patients 5–8(group B) had an unspeciﬁed bipolar disorder. |
| E4 | mUPD | all | L2 | clinical | lifetime | **2 / NR** | Table 1; Page 7, Cytogenetic and molecular analysis | the two patients diagnosed with acute cycloid psy-chosis were already included in the study done by Clarke et al. (1998). They both had an UPD. |
| E5 | делеция | all | L2 | clinical | lifetime | **2 / NR** | Table 1; Page 7, Cytogenetic and molecular analysis | The other two patients with transient psychotic disorder had a deletion. |
| E6 | вся выборка | adults (18+) | L2 | clinical | lifetime | **2 / 22** (расчёт: Table 1 ages of patients 1-4: 31, 28, 14, 12; patients aged 18 or over = 2 (patients 1, 2…) | Table 1; Page 2, Subjects | 1 31 F Heterodisomy ... Cycloid psychosis 2 28 M Disomy ... Cycloid psychosis; 22were over 18years of age. |

Прочие оценки: E2 вся выборка, all, L2: 2/53; E3 вся выборка, all, L2: 2/53; E7 вся выборка, children and adolesce…, L2: 2/31; E8 вся выборка, male, L2: 3/30; E9 вся выборка, female, L2: 1/23.

**Ключевые поля:** sampling_frame = **clinic** (Page 2, Subjects); sampling = **census** (Page 2, Subjects); pws_confirmation = **genetic** (Page 2, Chromosomal and molecular exami…); n_total = **53** (Page 2, Subjects); n_del = **NR**; n_mupd = **NR**; n_icd = **NR**; n_nondel = **NR**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **1** (Page 2, Subjects); age_max = **47** (Page 2, Subjects); method = **clinical** (Page 3, Medical and psychopathological …)

Расхождения в самой статье: 1) The abstract says 'four patients diagnosed with acute cycloid psychosis', but the Results and Table 1 give 2 with cycloid (acute polymorphic) psychosis and 2 with transient psychotic disorder. Table 1 and Results were used. 2) Results say 'Twenty-one children and 24 adolescents >13 years had no psychiatric problems' (45 + 8 = 53). But 21 children are aged 1-12.11 and patient 4 (aged 12) has a psychotic disorder, so this would leave 20 children and 25 aged 13+ without problems. The split by age does not match. 3) Onset: 'At 12 and 14 years of age, respectively, patients 3 and 4' does not fit the current ages in Table 1 (patient 3 is 14, patient 4 is 12), which suggests the order is revers…

Правки:
- 

Проверено: да

---

### ST035-1 · Beardsmore 1998 · R11652

**Affective psychosis and Prader-Willi syndrome.**

[PDF](../../fulltext/pdf/R11652.pdf) · [текст](../../fulltext/text/R11652.txt) · [онлайн](https://doi.org/10.1046/j.1365-2788.1998.4260463.x)

> **Проверено отдельно:** **Решите здесь.** Табл. 1 при распознавании пропала, поэтому ИИ увидел только «психоз на момент обследования». В PDF (с. 467 журнала) у каждого из 23 человек стоят текущий и прошлый диагнозы. Психоз у случаев 1, 5, 10, 13 и 14, в прошлом у других его нет. У случая 9 — рекуррентная депрессия в прошлом, о психозе не сказано, не считаю. С делецией (одна звёздочка) 10 человек, из них случаи 5 и 13. С mUPD (две звёздочки) один человек, случай 1. Предлагаю добавить оценки за жизнь, тогда статья войдёт в главный расчёт. Строки уже вписаны в «Правки»: согласны — оставьте, нет — сотрите.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all (16-51 years) | L2 | interview | current | **5 / 23** | Page 4, Psychiatric disorders | One additional person was found to have schizophrenia. Hence, in total, five individuals had psychotic symptoms at the of the present study (21.7%). |
| E4 | вся выборка | all (16-51 years) | L1 | interview | current | **5 / 23** | Page 4, Psychiatric disorders | in total, five individuals had psychotic symptoms at the of the present study (21.7%) |

Прочие оценки: E2 вся выборка, all (16-51 years), L2: 4/23; E3 вся выборка, all (16-51 years), L2: 1/23.

**Ключевые поля:** sampling_frame = **other** (Page 3, Participants and consent); sampling = **census** (Page 3, Participants and consent); pws_confirmation = **mixed** (Pages 3-4, Participants); n_total = **23** (Page 3, Results, Participants); n_del = **10** (Page 3, Results, Participants); n_mupd = **1** (Pages 3-4, Results, Participants); n_icd = **NR**; n_nondel = **NA**; n_other = **NR**; n_unknown = **12** (Pages 3-4, Results, Participants); age_mean = **29.3** (Page 3, Results, Participants); age_sd = **8.2** (Page 3, Results, Participants); age_min = **16** (Page 3, Results, Participants); age_max = **51** (Page 3, Results, Participants); method = **interview** (Page 3, Assessments)

Расхождения в самой статье: Response rate: the Results say 23/25 (92.0%) and the Discussion says 91.7%; 92.0% is used. The PWS column of Table 2 is garbled in the OCR (only None 21.7%, Behaviour disorder 65., GAD/phobias 0.0%, OCD 4.3% can be read). Affective disorder (17.4%) and schizophrenia/delusional disorder (4.3%) come from the abstract and text; with n=23 these equal 4 and 1. Table 1 and the tick marks in Tables 3-4 are lost in the OCR. The 'None 21.7%' in Table 2 may be a misplaced OCR value, so check against the PDF. The criteria abbreviation appears as both 'KLC' and 'KCL'. 13 people showed the PWS methylation pattern; this overlaps with the 10 deletion and 1 mUPD cases.

Правки:
- + оценка: subtype=all; age_group=all (16-51 years); sex=all; level=L2; method=interview; time_frame=lifetime; author_label=current or past psychotic illness; cases=5; n=23; derived=yes; derivation=cases 1, 5, 10, 13, 14; primary_for_authors=no; location=Table 1 (PDF)
- + оценка: subtype=del; age_group=all (16-51 years); sex=all; level=L2; method=interview; time_frame=lifetime; author_label=current or past psychotic illness; cases=2; n=10; derived=yes; derivation=cases 5 and 13 of the ten with a deletion; primary_for_authors=no; location=Table 1 (PDF)
- + оценка: subtype=mupd; age_group=all (16-51 years); sex=all; level=L2; method=interview; time_frame=lifetime; author_label=current or past psychotic illness; cases=1; n=1; derived=yes; derivation=case 1; primary_for_authors=no; location=Table 1 (PDF)

Проверено: да

---

### ST036-1 · Clarke 1998 · R11675

**Prader-Willi syndrome and psychotic symptoms: 2. A preliminary study of prevalence using the Psychopathology Assessment Schedule for Adults with Developmental Disability…**

[PDF](../../fulltext/pdf/R11675.pdf) · [текст](../../fulltext/text/R11675.txt) · [онлайн](https://doi.org/10.1046/j.1365-2788.1998.4260451.x)

> **Проверено отдельно:** Скан сверен по PDF: 14 и 6 из 95, подтипы 34, 4, 2 и 55. Главной беру 6: в ней не учтён вопрос о странной речи, которая у людей с PWS обычна и без психоза. Возраст 16–51 год.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | 16 years and over | L1 | questionnaire | period | **6 / 95** | Page 2, Results; Abstract | When the scoring was modified to take account of repetitive speech ... six people (6.3%) exceeded the threshold for a possible diagnosis of psychotic disorder. |
| E2 | вся выборка | 16 years and over | L1 | questionnaire | period | **14 / 95** | Page 2, Results | Fourteen people with PWS (14-7%) had PAS-ADD checklist scores indicative of a psychotic disorder in åe past month. |

**Ключевые поля:** sampling_frame = **registry_survey** (Page 2, Method); sampling = **volunteers** (Page 2, Results); pws_confirmation = **NR**; n_total = **95** (Page 2, Results); n_del = **34** (Table 1 (page 3)); n_mupd = **4** (Table 1 (page 3)); n_icd = **NR**; n_nondel = **NA**; n_other = **2** (Table 1 (page 3)); n_unknown = **55** (Table 1 (page 3)); age_mean = **27.2** (Table 1 (page 3)); age_sd = **NR**; age_min = **NR**; age_max = **NR**; method = **questionnaire** (Page 2, Method)

Расхождения в самой статье: Table 1 OCR: the Score column has 18 values for 19 rows, and the age-range value is missing. Genetic subtype was assigned as deletion 34, mUPD 4, other 2, unknown 55 because these sum to 95. Severity of ID shows only 26, 52 and 6 for four rows (mild, moderate, severe, not known), so one value is missing. Check this against the PDF. 14/95 = 14.7% and 6/95 = 6.3% match the text.

Правки:
- age_min = 16
- age_max = 51

Проверено: да

---

### ST037-1 · Holm 1996 · R12091

**Tenth annual scientific conference of the Prader-Willi Syndrome Association (USA), July 19, 1995, Seattle, Washington**

[PDF](../../fulltext/pdf/R12091.pdf) · [текст](../../fulltext/text/R12091.txt) · [онлайн](https://doi.org/10.1002/(sici)1096-8628(19960906)64:4<573::aid-ajmg9>3.0.co;2-q) · страницы PDF: 5–6

> **Проверено отдельно:** L1: диагностический опросник для родителей, 1 из 40, только американская часть.

**Главные оценки**

| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | вся выборка | all | L1 | questionnaire | NR | **1 / 40** | Page 6, Results | Among the U.S. sample ... One female met criteria for a psychotic disorder. |

**Ключевые поля:** sampling_frame = **registry_survey** (Page 6, Methodology); sampling = **convenience** (Page 6, Methodology); pws_confirmation = **NR**; n_total = **40** (Page 6, Results); n_del = **NR**; n_mupd = **NR**; n_icd = **NR**; n_nondel = **NR**; n_other = **NR**; n_unknown = **NR**; age_mean = **NR**; age_sd = **NR**; age_min = **4** (Page 6, Results); age_max = **35** (Page 6, Results); method = **questionnaire** (Page 5, Methodology)

Расхождения в самой статье: The job header labels the file 'Thesis', but it is a set of conference abstracts published in AJMG 1996 (conference date 1995, data from 1994). Text and tables do not disagree. The abstract says 'families', and one person with PWS per family is assumed for n=40. The SDI category list (neurosis, somatization, conduct disorder, attention/hyperactivity) does not include psychosis, yet a psychotic disorder is reported.

Правки:
- 

Проверено: да

