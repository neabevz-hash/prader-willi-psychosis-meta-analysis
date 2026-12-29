"""Supplementary files S1-S7, built from the logs and result files so that the numbers match the record of the work.

S1 search (PRISMA-S) - S2 deviations, rules, first analysis - S3 included reports and the estimates used - S4 risk of bias -
S5 additional analyses - S6 reports excluded at full text - S7 use of AI models and reporting checklists.
S2 is written for readers from deviations.md: study names instead of sample codes; sensitivity analyses are SA1-SA18.
Run: .venv/Scripts/python.exe papers/pws-meta/manuscript/make_supplement.py -> supplement/S1.md ... S7.md
"""
import csv
import hashlib
import json
import re
from pathlib import Path

from make_tables import METHOD, NAME, YEAR, label

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
OUT = HERE / "supplement"
RUN = PAPER / "search/runs/2026-12-22"
RES = PAPER / "analysis/results"
FIRST = PAPER / "analysis/first_analysis_2026-12-25"
REASON = {"E5_no_psychosis_outcome": "Psychosis not assessed or not reported", "E1_selected_sample": "Selected for psychiatric or behavior problems", "E2_small_or_case": "Fewer than 10 people with PWS",
          "no_extractable_counts": "No extractable counts", "E3_no_primary_data": "No primary data", "E6_duplicate": "Same sample and data as another report", "other": "Unit of analysis not persons", "E4_not_pws": "Not PWS"}


def rows(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig")))


def js(p):
    return json.loads(p.read_text(encoding="utf-8"))


def n(x):
    return f"{int(x):,}"


def cell(x, k=None):
    s = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(x or ""))).replace("|", "/").strip()
    return s if k is None or len(s) <= k else s[:k - 1].rstrip() + "…"


def table(head, body):
    return ["| " + " | ".join(head) + " |", "| " + " | ".join(["---"] * len(head)) + " |", *("| " + " | ".join(str(c) for c in r) + " |" for r in body), ""]


S = {s["sample_id"]: s for s in rows(PAPER / "forms/samples.csv")}
NAMES = {i: f"{NAME.get(i, s['first_author'])} {YEAR.get(i, s['year'])}" for i, s in S.items()}


def s1():
    log, dd, ps = js(RUN / "search_log.json"), js(PAPER / "search/flow_counts.json"), js(RUN / "search_log.json")["_phrase_sets"]
    log["wos"] = {"searched_at_utc": "2026-12-29T05:56", "records": dd["records_per_source"]["wos"]}
    cit = js(PAPER / "search/runs/2026-12-28-citations/log.json")
    src = [("pubmed", "PubMed", "NCBI E-utilities"), ("europepmc", "Europe PMC", "REST API"), ("openalex", "OpenAlex", "API, title and abstract"), ("openalex_non_en", "OpenAlex, other languages", "API, one phrase per query"),
           ("s2", "Semantic Scholar", "Graph API, bulk search"), ("scopus", "Scopus", "Scopus Search API, three slices by publication year"), ("crossref", "Crossref", "REST API, six queries; kept only with a name of the syndrome in the title or abstract"),
           ("datacite", "DataCite", "REST API, titles, descriptions and subjects"), ("openaire", "OpenAIRE", "Graph API, publications"), ("core", "CORE", "API v3; kept only with the phrase in the title or abstract"), ("citations", "Reference lists of seven reviews", "OpenAlex"), ("wos", "Web of Science Core Collection", "web interface, topic search, all editions; records exported by the author")]
    md = (PAPER / "protocol.md").read_text(encoding="utf-8")
    b = re.search(r"\*\*Concept B \(psychiatric, behavioural or health outcomes\)\*\*(.*)", md)[1]
    L = ["# Supplement S1. Search strategies and results by source", "", "The final search started on 22 December 2026 at 09:13 UTC, after registration at 09:01 UTC, with the code frozen under the git tag `pws-prereg-v1.2`. Web of Science was added on 29 December 2026 (Supplement S2.1). No limits on date or language were set.", ""]
    L += table(["Source", "Interface", "Searched (UTC)", "Records"], [[a, how, log[k]["searched_at_utc"][:16].replace("T", " "), n(log[k]["records"])] for k, a, how in src] + [["Total", "", "", n(dd["records_total"])]])
    L += ["**Names of the syndrome searched in every source.** " + "; ".join(ps["pws_terms"]) + ".", "", "**Names in other languages (OpenAlex).** " + "; ".join(ps["non_en"]) + ".", "",
          f"**PubMed query.** {ps['pubmed_query']}".replace("*", "\\*").replace("\\*\\*", "**"), "", f"**Scopus query.** {ps['scopus_query']}", "", "**Web of Science query (Topic).** \"Prader-Willi\" OR \"Prader Willi\" OR \"Prader-Labhart-Willi\" OR \"Labhart-Willi\"", "", "**Crossref queries.** " + "; ".join(ps["crossref_queries"]) + ".", "",
          "**Reviews whose reference lists were added (DOI).** " + "; ".join(ps["syntheses_cited"]) + ".", "",
          "**Outcome terms applied after retrieval.** This rule" + b.replace("*", "\\*").rstrip().replace("`", "").replace("\\*\\*", "**").removeprefix(" is").join([" is", ""]), "",
          "**Records.**", "", f"- identified: {n(dd['records_total'])}; duplicates removed (DOI, PMID, normalized title): {n(dd['duplicates_removed'])}; unique: {n(dd['unique_records'])};",
          f"- removed because every source typed them as a non-study record (patents, data sets, errata, book reviews and similar): {n(dd['auto_removed_non_study_records'])};",
          f"- removed because no outcome term was found: {n(dd['removed_outside_concept_b'])};", f"- screened: {n(dd['records_to_screen'])}.", "",
          "**Check of the search.** Two sets of known studies were assembled before the search: 16 studies cited in earlier reviews and 15 studies whose titles do not mention psychosis. All 31 were in the list for screening.", "",
          f"**Citation searching (28 December 2026, OpenAlex).** For the {cit['included_reports']} included reports ({cit['seeds_in_openalex']} found in OpenAlex), {n(cit['unique_records_found'])} cited or citing records were found; {n(cit['new'])} had not been found before; {cit['to_screen']} named the syndrome or, without an abstract, had a relevant title and were screened by both models. Two were kept; neither could be obtained.", ""]
    return L


def s2():
    old, new = {r["analysis"]: r for r in rows(FIRST / "pooled.csv")}, {r["analysis"]: r for r in rows(RES / "pooled.csv")}
    oo, no = {r["analysis"]: r for r in rows(FIRST / "sensitivity_or.csv")}, {r["analysis"]: r for r in rows(RES / "sensitivity_or.csv")}
    p = lambda r: f"{float(r['est']):.1f}% ({float(r['lo']):.1f}–{float(r['hi']):.1f}), {r['k']}"  # noqa: E731
    o = lambda r: f"{float(r['OR']):.1f} ({float(r['lo']):.1f}–{float(r['hi']):.1f}), {r['k']}"  # noqa: E731
    L = ["# Supplement S2. Changes after registration, rules for choosing estimates, and the first analysis", "", "The registered protocol is at https://osf.io/f3cu6. L1 stands for psychotic symptoms and L2 for psychotic illness. SA1 to SA18 are the sensitivity analyses of Table 2. All dates are in 2026.", "", "## S2.1. Changes after registration", ""]
    L += table(["Date", "Change", "Reason and effect"], [
        ["23 Dec", "The converter of PubMed Central files lost tables stored outside the article body. It was corrected and 111 texts were converted again.", "Program error found in the pilot, before full-text screening; 32 texts gained tables."],
        ["24 Dec", "After the scripted retrieval, open copies of missing reports were searched by hand in repositories, laboratory pages and the Internet Archive.", "45 more texts."],
        ["24 Dec", "Five reports of which only an abstract, a summary or a part without the needed table was available were counted as not retrieved.", "The protocol does not name this case."],
        ["23–25 Dec", "The pilot of the full-text prompt had five reports instead of three; decision files showed notes on facts checked in the PDF.", "Fewer errors; the blind sample showed no proposals."],
        ["28 Dec", "Access to Wiley journals became available after the first analysis. PDFs of missing Wiley reports were saved by hand in order of relevance; 44 were new. They went through the same steps. Twelve reports were eligible. Thirty-one others were excluded on the model's proposal and were not part of the blind check of 30 exclusions; one was excluded by the author.", "Known cohorts had been missing. Rules for selection and analysis did not change. Results before and after are in S2.4."],
        ["28 Dec", "In six Wiley PDFs of 2002–2007 digits were stored under private character codes and looked missing. The codes were mapped back to digits before extraction.", "Three of the six reports were eligible by decision from the PDF; in the other three psychosis is mentioned only in citations or as an adverse event."],
        ["28 Dec", "Citation searching was repeated with all 40 included reports.", "Three further records to screen, none kept."],
        ["29 Dec", "Risk-of-bias ratings drafted by the model were not all checked by the author: all nine items in a random 20% of the samples (8 of 37), and items 2, 6 and 9 also in the other 12 samples of the main analysis (after the estimates were seen); the protocol had foreseen a decision by the author on every rating.", "The ratings were treated like the other secondary fields; items 2, 6 and 9 are the ones used in the sensitivity analysis and the certainty ratings. The checked ratings needed no correction."],
        ["29 Dec", "Publication year was used as a moderator instead of the year of data collection.", "Most reports do not give the year of data collection."],
        ["29 Dec", "The model with subtype, age and method uses one estimate per subtype and sample, not all extracted estimates.", "Age bands and repeated definitions of one sample would have been counted several times."],
        ["29 Dec", "An independent audit of the manuscript and data led to rules 18 to 22 below.", "The main results did not change."],
        ["29 Dec", "Web of Science Core Collection was added to the search when the author had gained access: 7,562 records, 4,973 of them already found, 14 repeated within the export, 2,575 new. After the same rules, 634 new records were screened, and also 39 records that had been removed for want of an outcome term in the title and 52 that both models had excluded without seeing an abstract, now with the abstract of Web of Science. Of 154 reports sought, five repeated known reports and 47 could be read, mostly conference abstracts from collections.", "The protocol had left the database out for lack of access. No further report was eligible, so the results did not change."]])
    L += ["## S2.2. Rules for choosing one estimate per sample", "", "Rules 1 to 8 were recorded on 25 December before the first pooling, rules 10 to 15 on 28 December before the second pooling. Rules 16 to 22 were written after the results had been seen.", ""]
    L += table(["No.", "Rule", "Applies to"], [
        ["1", "\"History of psychosis\" or \"psychosis\" from case records without a diagnosis or criteria is L1, because the protocol requires explicit criteria for case records. Counted as L2 in SA12.", "Saavedra 2026, Cintra 2024, Krishnadas 2018"],
        ["2", "If text and table of a report contradict each other on the subtypes, the table is used; the reverse is tested in SA13.", "Rice 2023"],
        ["3", "Diagnoses recorded in a registry without a time frame count as lifetime; a screening interview without a stated time frame does not.", "Salvatore 2023, Baker 2027, González-Domenech 2024; Krefft 2021 (SA8 only)"],
        ["4", "Samples from one study or registry count once. Samples that only might share people all stay in; the smaller one of each pair is left out in SA7a.", "Possible pairs: Rosenberg 2022 and Sinnema 2011; González-Domenech 2024 and Novell-Alsina 2019; Baker 2027 and Rice 2023; Beardsmore 1998 and Soni 2007; Rice 2023 and Shelkowitz 2022; Lo 2015 and Rosenberg 2022 (rule 19)"],
        ["5", "Where several items of one questionnaire report symptoms and the authors name no main one, the lower of the two middle values is used.", "Mahmoud 2027, Dykens 2024, O'Hora 2022 (mUPD; rule 20)"],
        ["6", "Age for the age model: mean of the subtype group, else of the sample, else the median, else an approximation from the age distribution. For Vogels 2003 the group older than 13 years is used, because only its age is given.", "Median: Rosenberg 2022 (by subtype, rule 18), Lo 2015, Shelkowitz 2022. Approximation: Feighan 2020, Soni 2007"],
        ["7", "Studies read as a thesis chapter but published as a journal article count as published.", "Feighan 2020, Lo 2015, Sinnema 2011, Boer 2002"],
        ["8", "Five people could not be interviewed because of an acute psychiatric state. The main estimate is that of the 97 examined, as in the original paper; the one with these five is SA14.", "Sinnema 2011"],
        ["10", "Pairs of reports from one program or registry: the larger sample with data by subtype enters, the other is used in SA7b. A further report on people of the cohort of Boer 2002 (Whittington 2011) is shown in Table 1 only.", "Soni 2007 for Boer 2002; Shelkowitz 2022 for Peleggi 2021; Sinnema 2011 for Schrander-Stumpel 2007; Vogels 2003 for Descheemaeker 2002; Mahmoud 2027 for Montes 2019"],
        ["11", "The \"psychotic profile\" is a category of the authors' own model, agreed by two psychiatrists without diagnostic criteria: L1. Added as L2 in SA8.", "Thuilleaux 2018"],
        ["12", "The registry separates \"psychosis report\" (L1) from \"psychosis diagnosis\" (L2, caregiver report). Caregivers were not asked who had made the diagnosis; SA17 leaves the sample out.", "Shelkowitz 2022"],
        ["13", "Diagnosis codes of hospital stays within one year are not lifetime estimates (SA8 only). For Beardsmore 1998 lifetime counts were taken from its Table 1, which lists current and past diagnoses and the genetic result of each of the 23 people. One person with a past depressive disorder, for whom psychotic features are not mentioned, is not counted as a case.", "Pemmasani 2021, Beardsmore 1998"],
        ["14", "The estimate at entry is used, because only 111 of 119 people were followed up; the count with the follow-up is SA18. One person with an imprinting defect is in the mUPD group, so the group counts as mixed in SA4.", "Soni 2007"],
        ["15", "A sample counts as adult if at least 95% were 18 years or older.", "Soni 2007, Beardsmore 1998"],
        ["16", "All mixed models are fitted with the optimizer bobyqa. With the default optimizer two secondary models returned impossible standard errors (OR 3.66, 95% CI 3.63 to 3.69; with bobyqa 3.65, 1.68 to 7.93). The main odds ratio changed from 4.04 (1.77 to 9.21) to 4.03 (1.77 to 9.17).", "All models"],
        ["17", "Correction of rule 10 for L1: the registry is represented by the sample with data by subtype, as the protocol requires (Shelkowitz 2022 instead of Dykens 2024). The odds ratio for L1 changed from 1.60 (0.60 to 4.30) to 1.77 (0.81 to 3.84). The main outcome is not affected.", "Shelkowitz 2022, Dykens 2024, Peleggi 2021"],
        ["18", "Correction of ages against rule 6: means or medians by subtype are given in the reports and are used instead of the figure for the whole sample (Manzardo 2018: 38 and 35 instead of 36; Rosenberg 2022: 28.1 and 24.8 instead of 28.5, which included 15 people outside the analysis). In the planned model the odds ratio for age changed from 3.3 (2.0 to 5.7) to 3.1 (1.8 to 5.2) and for the subtype from 4.1 (2.3 to 7.3) to 4.4 (2.4 to 8.1).", "Manzardo 2018, Rosenberg 2022"],
        ["19", "Two further possible overlaps: Rice 2023 recruited partly through the registry of Shelkowitz 2022, and children of Lo 2015 may have been seen later in the adult clinic of Rosenberg 2022. In SA7a Rice 2023 is now left out instead of Baker 2027, which resolves both of its pairs. The odds ratio of SA7a changed from 4.3 (1.8 to 10.5) to 3.9 (1.3 to 11.3).", "Rice 2023, Shelkowitz 2022, Lo 2015, Rosenberg 2022"],
        ["20", "The report gives a cut-off for all participants but only single items for mUPD. The median of the 21 items (4 of 32) replaces an item with no endorsement. Symptoms with mUPD changed from 10.9% (3.7 to 27.8) to 14.6% (6.9 to 28.2).", "O'Hora 2022"],
        ["21", "Post hoc: interaction of subtype and method of diagnosis in the model with age (S5.5), analyses of caregivers' reports only (SA2b) and of samples with all participants aged 18 or older (SA5b).", "All samples of the main analysis"],
        ["22", "SA1 adds the diagnoses of affective disorder (ICD-10 F3), for which psychotic features are not mentioned, to those of psychosis (F2): 15 instead of 6 of 177.", "González-Domenech 2024"]])
    L += ["SA1 to SA11 were planned in the protocol; SA2b, SA5b and SA12 to SA18 were added. Samples added in SA8 and SA12 may share people with samples of the main analysis (Cobo 2021 with Novell-Alsina 2019; Krishnadas 2018 and Saavedra 2026 with Soni 2007). SA16 adds a cohort that could not be obtained, with the counts quoted by Aman et al. (2024); SA11 is the leave-one-out analysis (Supplement S5).", "",
          "## S2.3. GRADE thresholds (rule 9)", "", "Set on 25 December after the first pooling and before any rating. Ratings start at high. One level down for each of the following:", "",
          "- risk of bias: more than half of the participants come from samples rated \"no\" on JBI item 2, 6 or 9;", "- inconsistency: the 95% prediction interval of a prevalence is wider than 20 percentage points (two levels if wider than 50), or that of the odds ratio includes 1;",
          "- imprecision: the half-width of the confidence interval is above 10 percentage points, or the interval of the odds ratio includes 1 or both values below 2 and above 5;", "- indirectness: more than half of the participants come from registry or family-association surveys or from residential care;", "- publication bias: the association of prevalence with sample size, or of the odds ratio with its standard error, has p < 0.10; not assessed with fewer than 10 samples.", "",
          "An estimate from fewer than 10 samples is rated moderate at most. This cap was added after the first pass had rated two estimates from five adult samples as high.", "",
          "## S2.4. Results before and after the reports added on 28 December", "", "Values are estimates with 95% confidence intervals and the number of samples.", ""]
    show = [("Deletion", "L2 lifetime, deletion", p), ("mUPD", "L2 lifetime, mUPD", p), ("All people with PWS", "L2 lifetime, all people with PWS", p), ("Adults, all subtypes", "L2 lifetime, adults", p)]
    body = [[t, f(old[k]), f(new[k])] for t, k, f in show]
    body += [[t, o(oo[k]), o(no[k])] for t, k in [("Odds ratio, mUPD versus deletion", "Main analysis"), ("Odds ratio, adult samples", "S5 adult samples only"), ("Odds ratio, interview or clinical diagnosis", "S2 interview or clinical diagnosis only")]]
    return L + table(["Outcome (lifetime psychotic illness)", "First analysis (25 December; 28 reports)", "Final analysis (40 reports)"], body)


def s3():
    by = {}
    for r in rows(PAPER / "extraction/study_map.csv"):
        by.setdefault(r["study_id"], []).append(r)
    L = ["# Supplement S3. Included reports and the estimates used", "", "## S3.1. Reports of the included samples", "", "The characteristics of the samples are in Table 1.", ""]
    L += table(["Sample", "Reports: first author, year, title", "DOI"], [[NAMES[i], "; ".join(f"{NAME.get(i, r['first_author'])} {r['year']}, {cell(r['title'], 150)}" for r in by[s["study_id"]]), "; ".join(r["doi"] or "none" for r in by[s["study_id"]])] for i, s in sorted(S.items(), key=lambda x: NAMES[x[0]])])
    P = rows(PAPER / "analysis/data/prevalence.csv")
    O = [("L2", "Main analysis: lifetime psychotic illness (L2)"), ("L1", "Psychotic symptoms (L1)"), ("S7_alt", "SA7b, other report of the same study"), ("S8_current", "SA8, estimates that are not lifetime"), ("S12_records", "SA12, history of psychosis without criteria"),
         ("S14_unseen", "SA14, with five people not examined"), ("S15_over13", "SA15, people older than 13 years"), ("S18_followup", "SA18, with cases during follow-up")]
    L += ["## S3.2. Estimates used in each analysis", "", "Cases / people. An asterisk marks mUPD groups that include a few people with an imprinting defect. L1 estimates of Dykens 2024 and Peleggi 2021 are listed but not pooled (same registry as Shelkowitz 2022).", ""]
    body = []
    for k, t in O:
        ids = sorted({r["sample_id"] for r in P if r["outcome"] == k}, key=NAMES.get)
        for i in ids:
            R = {r["group"]: r for r in P if r["outcome"] == k and r["sample_id"] == i}
            a = next(iter(R.values()))
            c = lambda g: f"{R[g]['cases']}/{R[g]['n']}" + ("*" if g == "mupd" and R[g]["nondel"] == "1" else "") if g in R else "–"  # noqa: E731
            body.append([t if set(R) != {"icd"} else "Imprinting defect only (tabulated, not pooled by subtype)", NAMES[i], c("all"), c("del"), c("mupd").replace("*", "\\*"), c("adults"), c("icd"), METHOD[a["method"]], a["time_frame"].replace("NR", "not stated"), (R.get("del") or a)["age"] + (" / " + R["mupd"]["age"] if "mupd" in R and R["mupd"]["age"] != (R.get("del") or a)["age"] else "") or "–"])
    return L + table(["Analysis", "Sample", "All", "Deletion", "mUPD", "Adults", "Imprinting defect", "Method", "Time frame", "Age in the model (deletion / mUPD)"], body)


def s4():
    q = ["sampling frame appropriate", "sampling adequate", "sample size adequate", "sample and setting described", "coverage of the sample adequate", "valid method to identify psychosis", "same method for all participants", "numerator and denominator reported", "response rate adequate"]
    main = {r["sample_id"] for r in rows(PAPER / "analysis/data/prevalence.csv") if r["outcome"] == "L2"}
    L = ["# Supplement S4. Risk of bias", "", "Joanna Briggs Institute checklist for prevalence studies (Munn et al., 2014, 2015). The ratings were drafted by Claude Opus 5.5 with quotations; the author checked all items in eight randomly chosen samples (marked †) and items 2, 6 and 9 in the other samples of the main analysis (marked ‡). Decision rules are in the data repository (forms/rob_jbi.md). Samples of the main analysis are listed first.", "",
         "Items: " + "; ".join(f"{k}, {x}" for k, x in enumerate(q, 1)) + ".", ""]
    order = sorted(S.items(), key=lambda x: (x[0] not in main, NAMES[x[0]]))
    return L + table(["Sample", "Main analysis", *map(str, range(1, 10))], [[NAMES[i] + (" †" if s["all_fields_checked"] == "yes" else " ‡" if i in main else ""), "yes" if i in main else "no", *(s[f"jbi_{k}"].replace("NA", "not applicable") for k in range(1, 10))] for i, s in order])


def s5():
    f = lambda x, d=1: "–" if x in ("", None) else f"{float(x):.{d}f}"  # noqa: E731
    pv = lambda x: "–" if x in ("", None) else "<0.001" if float(x) < 0.001 else f"{float(x):.3f}"  # noqa: E731
    L = ["# Supplement S5. Additional analyses", "", "CI, 95% confidence interval; PI, 95% prediction interval; k, number of samples; τ², between-sample variance on the logit or log odds scale.", "", "## S5.1. Pooled prevalence", ""]
    L += table(["Outcome", "k", "Cases / n", "Prevalence, % (CI)", "PI, %", "τ²", "I², %"], [[r["analysis"].replace("L2 lifetime", "Lifetime psychotic illness").replace("L1", "Psychotic symptoms").replace("imprinting-centre defect", "imprinting defect"), r["k"], f"{r['cases']}/{r['n']}", f"{f(r['est'])} ({f(r['lo'])}–{f(r['hi'])})", f"{f(r['pi_lo'])}–{f(r['pi_hi'])}", f(r["tau2"], 2), f(r["I2"], 0)] for r in rows(RES / "pooled.csv")])
    L += ["## S5.2. Sensitivity analyses: prevalence", ""]
    L += table(["Analysis", "Group", "k", "Prevalence, % (CI)", "PI, %", "τ²"], [[label(r["analysis"]), r["group"], r["k"], f"{f(r['est'])} ({f(r['lo'])}–{f(r['hi'])})", f"{f(r['pi_lo'])}–{f(r['pi_hi'])}", f(r["tau2"], 2)] for r in rows(RES / "sensitivity_prevalence.csv")])
    L += ["## S5.3. Sensitivity analyses: odds ratio, mUPD versus deletion", ""]
    L += table(["Analysis", "k", "OR (CI)", "PI", "τ²", "p"], [[label(r["analysis"]), r["k"], f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})", f"{f(r['pi_lo'], 2)}–{f(r['pi_hi'], 1)}", f(r["tau2"], 2), pv(r["p"])] for r in rows(RES / "sensitivity_or.csv")])
    L += ["## S5.4. SA11, leave-one-out", ""]
    L += table(["Sample left out", "Deletion, %", "mUPD, %", "All, %", "OR (CI)"], [[r["study"], f(r["deletion"]), f(r["mUPD"]), f(r["all"]), f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})" if r["OR"] else "–"] for r in rows(RES / "leave_one_out.csv")])
    term = {"submUPD": "mUPD versus deletion", "age10": "mean age, per 10 years", "clinical": "interview or clinical diagnosis versus records or caregiver report"}
    L += ["## S5.5. Models with genetic subtype, age and method", "", "In the models with age the between-sample variance was estimated at zero, and the simpler model with one random intercept per estimate is reported, as planned. In the post hoc model with the interaction the variance within samples was estimated at zero, and one random intercept per sample is kept.", ""]
    L += table(["Model", "Term", "OR (CI)", "p"], [[r["model"], term[r["term"]], f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})", pv(r["p"])] for r in rows(RES / "moderators_main.csv")] +
               [["check: linear model on logits, cluster-robust", term[r["term"]], f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})", pv(r["p"])] for r in rows(RES / "moderators_check_robust.csv") if r["term"] in term])
    it = rows(RES / "moderators_interaction.csv")
    L += [f"Post hoc model with an interaction of subtype and method (likelihood ratio test, p = {float(it[0]['p_interaction']):.3f}):", ""]
    L += table(["Term", "OR (CI)"], [[r["term"], f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})"] for r in it])
    L += ["Predicted lifetime prevalence of psychotic illness, %:", ""]
    L += table(["Model", "Subtype", "Mean age", "Prevalence (CI)"], [[r["model"], r["subtype"], r["age"], f"{f(r['est'])} ({f(r['lo'])}–{f(r['hi'])})"] for r in rows(RES / "predicted_by_age.csv")])
    mod = {"clinical": "interview or clinical diagnosis", "registry": "registry or association survey", "genetic": "genetically confirmed sample", "europe": "Europe versus other regions", "year10": "publication year, per 10 years", "male10": "share of males, per 10 points",
           "gh10": "share treated with growth hormone", "jbi2": "adequate sampling (JBI 2)", "jbi6": "valid method (JBI 6)", "jbi9": "adequate response rate (JBI 9)", "published": "journal article", "adult": "adult sample"}
    L += ["## S5.6. Exploratory moderators of prevalence in all people with PWS, one at a time", ""]
    L += table(["Moderator", "k", "OR (CI)", "p"], [[mod[r["moderator"]], r["k"], f"{f(r['OR'], 2)} ({f(r['lo'], 2)}–{f(r['hi'], 2)})" if r["OR"] else "not fitted: fewer than 10 samples", pv(r["p"])] for r in rows(RES / "moderators_exploratory.csv")])
    L += ["## S5.7. Small-study effects and influence", "", "Slope of logit prevalence on 1/√n; for the odds ratio, slope of the log odds ratio on its standard error (inverse-variance model).", ""]
    L += table(["Set", "k", "Slope (CI)", "p"], [[r["set"], r["k"], f"{f(r['slope_logit_per_unit'], 2)} ({f(r['lo'], 2)} to {f(r['hi'], 2)})", pv(r["p"])] for r in rows(RES / "small_study.csv")])
    L += ["Influence of single samples on the odds ratio (inverse-variance model). No sample met the criteria for an influential case.", ""]
    L += table(["Sample", "Studentized residual", "Cook's distance"], [[r["study"], r["rstudent"], r["cooks_distance"]] for r in rows(RES / "influence_or.csv")])
    return L + ["## S5.8. Forest plots of lifetime prevalence and funnel plot of the odds ratio", "", "⟦FIGURES⟧", ""]


def s6():
    F = rows(PAPER / "fulltext/decisions/ft_final.csv")
    ex = sorted((r for r in F if r["decision"] == "not_eligible"), key=lambda r: (REASON[r["reason"]], r["title"].lower()))
    nr = sum(r["decision"] == "not_retrieved" for r in F)
    L = ["# Supplement S6. Reports excluded at full text", "", f"{len(ex)} reports, {sum(r['decided_by'] == 'R1' for r in ex)} decided by the author and {sum(r['decided_by'] == 'AI' for r in ex)} on the model's proposal. The {nr} reports that could not be obtained are listed in the data repository (fulltext/decisions/ft_final.csv).", ""]
    return L + table(["Reason", "Title", "Year", "DOI", "Decided by"], [[REASON[r["reason"]], cell(r["title"], 140), r["year"], r["doi"] or "none", {"R1": "author", "AI": "model"}[r["decided_by"]]] for r in ex])


def sha(p):
    return hashlib.sha256((PAPER / p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


PRISMA = [("Title", "1", "Title", "Title"), ("Abstract", "2", "Abstract", "Abstract"), ("Introduction", "3", "Rationale", "1"), ("", "4", "Objectives", "1"), ("Methods", "5", "Eligibility criteria", "2.2"), ("", "6", "Information sources", "2.3; S1"),
          ("", "7", "Search strategy", "S1"), ("", "8", "Selection process", "2.4; S7"), ("", "9", "Data collection process", "2.5; S7"), ("", "10a", "Outcomes", "2.5"), ("", "10b", "Other variables", "2.5, 2.7; repository, forms/extraction_codebook.md"),
          ("", "11", "Risk of bias assessment", "2.6; S4"), ("", "12", "Effect measures", "2.7"), ("", "13a–f", "Synthesis methods", "2.5, 2.7; S2"), ("", "14", "Reporting bias assessment", "2.7"), ("", "15", "Certainty assessment", "2.6; S2.3"),
          ("Results", "16a", "Study selection", "3.1; Fig. 1"), ("", "16b", "Excluded studies", "S6"), ("", "17", "Study characteristics", "3.1; Table 1; S3"), ("", "18", "Risk of bias in studies", "3.1; S4"), ("", "19", "Results of individual studies", "Table 1; Figs. 2 and 3; S3"),
          ("", "20a–d", "Results of syntheses", "3.2–3.6; Table 2; S5"), ("", "21", "Reporting biases", "3.4; S5.7"), ("", "22", "Certainty of evidence", "3.7; Table 3"), ("Discussion", "23a", "Interpretation", "4.1–4.4"), ("", "23b–c", "Limitations of the evidence and of the review", "4.6"),
          ("", "23d", "Implications", "4.5, 4.7"), ("Other", "24a–b", "Registration and protocol", "2.1"), ("", "24c", "Amendments", "S2"), ("", "25", "Support", "Declarations"), ("", "26", "Competing interests", "Declarations"), ("", "27", "Availability of data and code", "Declarations")]
PRISMA_S = [("1", "Database name", "2.3; S1"), ("2", "Multi-database searching", "not used; each source was searched on its own (S1)"), ("3", "Study registries", "not searched"), ("4", "Online resources and browsing", "open copies of known reports only (S2.1)"), ("5", "Citation searching", "2.3; S1"),
            ("6", "Contacts", "none"), ("7", "Other methods", "none"), ("8", "Full search strategies", "S1"), ("9", "Limits and restrictions", "none (S1)"), ("10", "Search filters", "outcome terms applied after retrieval (S1)"), ("11", "Prior work", "code of the author's earlier reviews; protocol, section 10"),
            ("12", "Updates", "Web of Science added, citation searching repeated (S2.1)"), ("13", "Dates of searches", "2.3; S1"), ("14", "Peer review", "none; two test sets of known studies (S1)"), ("15", "Total records", "3.1; Fig. 1; S1"), ("16", "Deduplication", "S1")]


def s7():
    v = js(PAPER / "screening/decisions/validation_stats.json")
    fl = js(PAPER / "search/flow_counts.json")
    r = v["rule_vs_R1_weighted"]
    L = ["# Supplement S7. Use of AI models and reporting checklists", "", "## S7.1. Models and prompts", "", "Claude models ran through Claude Code 2.1.289 without tools, one record or report per call, at reasoning effort high. DeepSeek V4.1 Flash ran through OpenRouter with the provider fixed to DeepSeek and default parameters. Prompts and output schemas were frozen before use. Every output is stored with the model name and the hash of the prompt.", ""]
    L += table(["Task", "Model", "Items", "Dates", "Prompt file and SHA-256 (first 16 characters)"], [
        ["Screening of titles and abstracts", "Claude Sonnet 5.5 (claude-sonnet-5-5) and DeepSeek V4.1 Flash (deepseek-v4.1-flash-1214)", f"{n(fl['records_to_screen'])} records ({fl['screened_again_with_abstract']} of them twice) and 13 from citation searching, each by both models", "22–29 December 2026", f"screening/llm_screener_prompt.md, {sha('screening/llm_screener_prompt.md')}"],
        ["Full-text eligibility proposals", "Claude Opus 5.5 (claude-opus-5-5)", "369 reports", "23–29 December 2026", f"fulltext/ft_prompt.md, {sha('fulltext/ft_prompt.md')}"],
        ["Draft extraction and risk-of-bias ratings", "Claude Opus 5.5 (claude-opus-5-5)", "37 samples", "23–28 December 2026", f"extraction/extract_prompt.md, {sha('extraction/extract_prompt.md')}"]])
    L += ["Claude Opus 5.6 in Claude Code wrote the code for the search, the analysis and the tables, and drafted text that the author revised.", "", "## S7.2. Checks of the models", "",
          f"- Screening: the models disagreed on {fl['disagreements']} of {n(fl['records_to_screen'])} records (κ = {fl['kappa']:.2f}). Against the author's blind labels of 200 records from the main search, weighted to its 4,511 records, the rule \"keep if either model keeps\" had a sensitivity of {r['sensitivity'][0]:.2f} (95% CI {r['sensitivity'][1]:.2f}–{r['sensitivity'][2]:.2f}) and a specificity of {r['specificity'][0]:.2f} ({r['specificity'][1]:.2f}–{r['specificity'][2]:.2f}). Among 150 double exclusions the author marked none as eligible and one as uncertain. The " + str(fl["wos_double_exclusions"]) + " records from the export of Web of Science that both models excluded were not part of this check.",
          "- Full texts: of 30 reports drawn at random from those proposed for exclusion in the first round, the author found none eligible without seeing the proposal.",
          "- Extraction: 1,641 values were checked. Three estimates and two ages were added; no other value was changed. In the first 25 samples 670 of 728 quotations (92%) and in the 12 added samples 460 of 491 (94%) were found word for word in the source texts; the others came mostly from tables and from scans read by text recognition.", "",
          "## S7.3. PRISMA 2020 checklist", "", "Numbers are sections of the article; S1 to S7 are supplementary files.", ""]
    return L + table(["Section", "Item", "Topic", "Where reported"], PRISMA) + ["## S7.4. PRISMA-S checklist (literature search)", ""] + table(["Item", "Topic", "Where reported"], PRISMA_S)


def main():
    OUT.mkdir(exist_ok=True)
    for k, f in enumerate((s1, s2, s3, s4, s5, s6, s7), 1):
        t = "\n".join(f()) + "\n"
        (OUT / f"S{k}.md").write_text(t, encoding="utf-8", newline="\n")
        print(f"S{k}.md {len(t):,} characters")


if __name__ == "__main__":
    main()
