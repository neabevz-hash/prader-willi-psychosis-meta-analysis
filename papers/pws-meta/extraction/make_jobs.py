"""Extraction jobs: which reports describe the same people, and which pages of a thesis are read (protocol, sections 11b, 11c).

Reports of one sample are one job: the most complete report with subtype data is the main one, the others are attached.
Samples that may share people but are not the same are separate jobs with a note; overlap is decided before the analysis
(section 11b: country, recruitment source and years, n, authors). Pages are PDF pages of the thesis file.
Writes jobs.json and study_map.csv; fails if an eligible report is missing or used twice.

Run: .venv/Scripts/python.exe papers/pws-meta/extraction/make_jobs.py --run 2026-12-22
"""
import argparse
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
UK = "UK samples that may share people: R10186 (population cohort, 1998-2000), R4458 (SPECT study), R0415 (Cambridge, 2018-2023)"
ES = "Spanish samples that may share people: R1253 (national), R2749 and R4055 (Parc Tauli, Sabadell)"
NL = "Dutch samples that may share people: R7822 (adults, 2006-2008), R2526 (adults, Rotterdam, 2015-2021), R5933 (children)"
RDCRN = "US samples that may share people: R4031 (NIH RDCRN natural history study, baseline), R0009 (the same study, larger analysis), R9959 (Vanderbilt)"
REG = "Samples from the Global PWS Registry (FPWR) that may share people: R3040, R1211"
AU = "Australian samples that may share people: R0003, R1991"
UK2 = "UK samples that may share people: R9363 (Cambridge and Birmingham, psychiatric follow-up), R7869 (Cambridge, emotion recognition), R10186 (population cohort, 1998-2000), R4458, R0415, R11675 (PWSA UK carers, 1998), R11652 (Northamptonshire, 1998)"
NL2 = "Dutch samples that may share people: R9356 (Maastricht, adults, pilot questionnaire), R7822 (Maastricht, adults, 2006-2008), R9141 (carer survey), R2526 (adults, Rotterdam), R5933 (children)"
REG2 = "Samples from the Global PWS Registry (FPWR) that may share people: R2550, R3040, R1211"
WHOLE = "the whole sample of people with PWS that was assessed for psychosis"

# main, attached, samples to extract, notes, pages by report
JOBS = [
    ("R0003", [], WHOLE, [AU], {}),
    ("R0009", [], "people with PWS of the RDCRN natural history study with deletion or mUPD", [RDCRN], {}),
    ("R0415", [], "the hospital dataset (n = 30); the online subsample is part of it and is not a separate sample", [UK], {}),
    ("R1178", [], WHOLE, [], {}),
    ("R1211", [], "all people with PWS rated with the PWS Profile (pilot and registry together)", [REG], {}),
    ("R1228", [], "the Irish national carer survey of chapter 3", ["The survey was published as Feighan et al. 2020 (R3351, article not available; reprinted in the thesis)."], {"R1228": [[52, 80]]}),
    ("R1253", [], WHOLE, [ES], {}),
    ("R1569", [], "the people with PWS described by carers in the online survey", [], {}),
    ("R1991", ["R1466"], "the 30 people with PWS of the Australian oxytocin and vasopressin study",
     [AU, "Both reports describe the same 30 people, but the numbers by genetic subtype differ between them (deletion 15 and mUPD 11, or the reverse): give the values of the main report and describe the contradiction in consistency_notes."], {}),
    ("R2013", [], WHOLE, [], {}),
    ("R2475", [], "people with PWS who completed the PQ-B", ["R3180 is the preprint of this article."], {}),
    ("R2526", [], "adults with PWS of the Rotterdam centre (the literature review in the same article is not a sample)", [NL], {}),
    ("R2749", [], WHOLE, [ES], {}),
    ("R2928", ["R3446"], "the 20 children with PWS from Wroclaw", ["Both reports describe the same children; R3446 gives the genetic subtypes and a statement on psychotic symptoms at recruitment."], {}),
    ("R3040", [], "people with PWS of the registry survey who answered the psychosis questions", [REG], {}),
    ("R4031", ["R3497"], "the baseline sample of the RDCRN natural history study (n = 172)", [RDCRN, "The article R3497 leaves out people with imprinting defects; the thesis gives the whole sample."], {}),
    ("R4055", [], WHOLE, [ES], {}),
    ("R4458", [], "adults with PWS who were scanned", [UK], {}),
    ("R4487", [], "the people with PWS in residential care whose diagnoses are reported", [], {}),
    ("R5933", [], "the 61 children of chapter 2 (psychiatric disorders)", [NL, "Chapter 2 is the accepted version of Lo et al. 2015 (R5934)."], {"R5933": [[33, 52]]}),
    ("R7822", [], "the adults of chapter 5 (psychiatric illness)", [NL, "Chapter 5 is Sinnema et al. 2011 (R7823); pages 20-32 describe the study population."], {"R7822": [[20, 32], [107, 120]]}),
    ("R9959", [], "adolescents and adults with typical deletion or UPD rated with the Reiss Screen",
     [RDCRN, "The shading of Table I is lost in the text. A reviewer read the PDF: scores of 5 or more on the Psychosis scale are at or above the clinical cut-off, that is 5.0% of 40 with deletion (2) and 4.3% of 23 with UPD (1). Use these for one L1 estimate per subtype and their sum (derived = yes)."], {}),
    ("R10109", [], "the people with PWS (not Angelman syndrome, not PWS-like) in the Western Australian register", [], {}),
    ("R10186", ["R10790"], "the UK population-based cohort of chapter 6B: adults, and the children as a separate age group",
     [UK, "Chapter 6B is the Lancet letter R10790; chapter 2 (pages 37-52) describes how the cohort was found. The thesis text was read by OCR."], {"R10186": [[37, 52], [145, 150]]}),
    ("R10724", [], WHOLE, ["R9530 and R10823 describe the same Leuven centre; not available."], {}),
    # Added on 2026-12-28 (R1's access to Wiley), always at the end: the numbers of the first 25 samples stay the same.
    ("R2550", [], "people with PWS of the Global PWS Registry with answers on psychosis", [REG2], {}),
    ("R3539", [], "the hospitalised people with PWS (n = 480; people, not admissions)", [], {}),
    ("R4634", [], "the 150 adults with PWS of the Hendaye centre", [], {}),
    ("R7869", [], "the people with PWS whose psychiatric status is given (Table 4)", [UK2], {}),
    ("R9141", [], WHOLE, [NL2], {}),
    ("R9356", [], "the 74 adults with PWS of the questionnaire study", [NL2], {}),
    ("R9363", [], "all 119 people with PWS who entered the study, by genetic subtype", [UK2, "Table 1 gives diagnoses only for the people with psychiatric illness (24 with deletion, 22 with mUPD). The denominators for prevalence are all people screened: derive them from the text."], {}),
    ("R10401", [], WHOLE, [], {}),
    ("R10823", [], "the 53 people with PWS followed in Leuven", ["Belgian samples of the same Leuven centre: R10823, R10724 (Vogels et al. 2003)."], {}),
    ("R11652", [], "the 23 adults with PWS in Northamptonshire", [UK2, "The text was read by OCR."], {}),
    ("R11675", [], WHOLE, [UK2, "The text was read by OCR."], {}),
    ("R12091", [], "the US sample (n = 40) of the abstract by B. Y. Whitman ('Behavior problems and the contribution of extended family health histories ...: a cross-cultural study')",
     ["The file is a collection of conference abstracts; only the abstract by B. Y. Whitman is the report. The Australasian sample has no statement on psychosis."], {"R12091": [[5, 6]]}),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    run = ap.parse_args().run
    eligible = json.loads((PAPER / "fulltext/prisma_counts.json").read_text(encoding="utf-8"))["eligible"]
    linked = {"R3446"}   # not eligible as a copy of the sample (E6), attached for the subtypes
    used = [i for m, att, *_ in JOBS for i in [m, *att] if i not in linked]
    assert sorted(used) == sorted(eligible), (set(eligible) - set(used), set(used) - set(eligible))
    recs = {}
    for line in (PAPER / f"search/runs/{run}/records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    jobs, rows = [], []
    for k, (m, att, samples, links, pages) in enumerate(JOBS, 1):
        jobs.append({"job_id": m, "study_id": f"ST{k:03d}", "main": m, "attached": att, "samples": samples, "links": links, "pages": pages})
        for i in [m, *att]:
            u = recs[i]
            rows.append({"study_id": f"ST{k:03d}", "rec_id": i, "role": "main" if i == m else "attached", "first_author": u["first_author"], "year": u["year"],
                         "title": u["title"], "doi": u["doi"], "notes": " ".join(links)})
    (HERE / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    with (HERE / "study_map.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(jobs), "jobs,", len(used), "eligible reports")


if __name__ == "__main__":
    main()
