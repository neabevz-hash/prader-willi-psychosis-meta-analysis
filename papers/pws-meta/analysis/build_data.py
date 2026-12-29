"""Analysis data: which extracted estimate represents each sample in each analysis (protocol, sections 13 and 15; deviations.md).

The choice is written out by estimate id and checked against the rules (level, subtype, time frame, not a part of another estimate).
Writes data/prevalence.csv (one row per sample, outcome and group) and data/secondary.csv (S16, quoted counts).
Run: .venv/Scripts/python.exe papers/pws-meta/analysis/build_data.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORMS = HERE.parent / "forms"

# outcome -> group -> estimates. "sens" outcomes replace or add rows in one sensitivity analysis only.
PICK = {
    "L2": {
        "del": "E004 E028 E044 E055 E084 E090 E098 E108 E144 E153 E182 E211",
        "mupd": "E006 E029 E043 E056 E085 E091 E097 E109 E145 E155 E186 E212",          # E006, E109 and E186: mUPD with imprinting defects ("nondel")
        "all": "E002 E027 E038 E042 E046 E054 E083 E089 E095 E107 E127 E143 E151 E178 E210",
        "adults": "E033 E054 E083 E089 E107 E178 E210",
        "icd": "E030 E045 E092 E099 E139 E146",
    },
    "L1": {
        "del": "E003 E010 E021 E023 E088 E125 E154 E163",
        "mupd": "E005 E012 E020 E024 D001 E087 E126 E156 E164",
        "all": "E001 E008 E019 E022 E026 E049 E062 E064 E086 E096 E124 E132 E152 E162 E173 E193 E209 E213 E215",
    },
    "S7_alt": {"del": "E136 E177", "mupd": "E137 E176", "all": "E063 E129 E175 E197"},          # C10: the other report of the same study
    "S8_current": {"del": "E163", "mupd": "E164", "all": "E039 E060 E061 E157 E162"},        # E162-E164: profile of S28 as illness (C11)
    "S12_records": {"del": "E021 E023 E088", "mupd": "E020 E024 E087", "all": "E019 E022 E086"},
    "S14_unseen": {"del": "E122", "mupd": "E123", "all": "E121"},
    "S15_over13": {"del": "E148", "mupd": "E149", "all": "E147"},
    "S18_followup": {"del": "E191", "mupd": "E192", "all": "E190"},
    "S1_broad": {"all": "D002"},
    "L2_broad": {"adults": "E130"},
    "linked": {"all": "E170"},          # S29: people of the cohort S24 seen again; shown in Table 1 only
}
# Counts built from several printed numbers of one report: id -> (extracted estimate they start from, cases, n, level, what)
DERIVED = {"D001": ("E051", "4", "32", "L1", "median of the 21 PQ-B items in people with mUPD (O'Hora 2022, Table 3); rule 5"),
           "D002": ("E038", "15", "177", "L2-broad", "ICD-10 F2 (6) and F3 (9) diagnoses together (González-Domenech 2024); SA1")}
REGISTRY_L1 = {"S05", "S15"}                # the same registry as S26, which represents it because it has data by subtype (section 11b; C17)
REPLACES = {"S24": "S32", "S15": "S26", "S31": "S21", "S34": "S25"}   # C10: S7 puts the first in place of the second
MIXED = {"S32"}                             # C14: one imprinting defect counted with mUPD
ADULT95 = {"S32", "S35"}                    # C15
FOLLOWUP = {"E190", "E191", "E192"}         # C14: cases that appeared during the follow-up, S18 only
NAME = {"S37": "Whitman"}                   # the abstract in the collection edited by Holm
PUBLISHED = {"S06", "S20", "S21", "S24"}    # C7
YEAR = {"S06": 2020, "S24": 2002, "S27": 2021}   # year of the journal article where the thesis is later; year of the issue
# S16: Aman et al. 2024 (Orphanet J Rare Dis 19:69), Table 1; checked in Aman 2023 (thesis R1652), Table 2.1
# Until 2026-12-28 also Soni 14/85 and 21/34, Beardsmore 2/10 and 1/1, Thuilleaux 9/99 and 19/44: now read directly (D6), the numbers agree.
SECONDARY = [("Shriki-Tal 2017", 2, 27, 4, 24, "")]


def main():
    S = {r["sample_id"]: r for r in csv.DictReader((FORMS / "samples.csv").open(encoding="utf-8"))}
    E = {r["estimate_id"]: r for r in csv.DictReader((FORMS / "estimates.csv").open(encoding="utf-8"))}
    for i, (start, cases, n, level, what) in DERIVED.items():
        E[i] = E[start] | {"estimate_id": i, "cases": cases, "n": n, "level": level, "author_label": what}
    age = {(r["sample_id"], r["group"]): float(r["age"]) for r in csv.DictReader((HERE / "ages.csv").open(encoding="utf-8"))}
    rows = []
    for outcome, groups in PICK.items():
        for group, ids in groups.items():
            seen = set()
            for i in ids.split():
                e = E[i]
                s = S[e["sample_id"]]
                level = {"L2": "L2", "L1": "L1", "S8_current": "L2", "S12_records": "L1", "S14_unseen": "L2", "S15_over13": "L2", "L2_broad": "L2-broad", "S7_alt": "L2", "S18_followup": "L2", "linked": "L2", "S1_broad": "L2-broad"}[outcome]
                assert (e["level"] == level or (outcome == "S8_current" and e["sample_id"] == "S28")) and e["sex"] == "all", i
                assert e["subtype"] in {"del": ["del"], "mupd": ["mupd", "nondel"], "all": ["all"], "adults": ["all"], "icd": ["icd"]}[group], i
                assert e["sample_id"] not in seen, f"{i}: second estimate of {e['sample_id']} in {outcome}/{group}"
                seen.add(e["sample_id"])
                if outcome == "L2":   # lifetime only (C3: registry diagnoses without a time frame)
                    assert e["time_frame"] == "lifetime" or e["sample_id"] == "S10", i
                    assert not any(x["sample_id"] == e["sample_id"] and x["subtype"] == e["subtype"] and x["sex"] == "all" and x["level"] == "L2" and x["n"] == e["n"]
                                   and x["time_frame"] == e["time_frame"] and x["cases"].isdigit() and int(x["cases"]) > int(e["cases"]) and x["estimate_id"] not in FOLLOWUP for x in E.values()), f"{i} is part of a larger estimate"
                sid = e["sample_id"]
                rows.append({"outcome": outcome, "group": group, "sample_id": sid, "estimate_id": i, "study": f"{NAME.get(sid, s['first_author'])} {YEAR.get(sid, s['year'])}", "cases": int(e["cases"]), "n": int(e["n"]),
                             "nondel": int(e["subtype"] == "nondel" or (sid in MIXED and group == "mupd")), "method": e["method"], "clinical": int(e["method"] in ("interview", "clinical")), "time_frame": e["time_frame"],
                             "age": age.get((sid, e["subtype"]), age.get((sid, "all"), "")), "adult": int(s["adult_sample"] == "yes" or sid in ADULT95 or group == "adults" or (sid == "S24" and group in ("del", "mupd"))),
                             "adult_strict": int((s["adult_sample"] == "yes" or group == "adults") and sid not in ADULT95), "genetic": int(s["pws_confirmation"] == "genetic"), "frame": s["sampling_frame"], "region": s["region"], "country": s["country"],
                             "pct_male": s["pct_male"] if s["pct_male"] not in ("NR", "NA") else "", "gh": s["pct_gh_treated"] if s["pct_gh_treated"] not in ("NR", "NA") else "",
                             "pub_year": YEAR.get(sid) or int(s["year"]), "published": int(sid in PUBLISHED or s["pub_status"] == "journal"),
                             **{f"jbi_{k}": s[f"jbi_{k}"] for k in range(1, 10)}})
    # L1: S05, S15 and S26 come from one registry; S26 stays, the others are kept in the file and dropped in the analysis
    for r in rows:
        r["same_registry"] = int(r["outcome"] == "L1" and r["sample_id"] in REGISTRY_L1)
        r["replaces"] = REPLACES[r["sample_id"]] if r["outcome"] == "S7_alt" else ""
    main = {(r["sample_id"], r["group"]) for r in rows if r["outcome"] == "L2"}
    assert not any((a, g) in main and (c, g) in main for a, c in REPLACES.items() for g in ("del", "mupd", "all", "adults")), "one study twice"
    for name, data in (("prevalence.csv", rows), ("secondary.csv", [dict(zip(("study", "x_del", "n_del", "x_mupd", "n_mupd", "note"), r)) for r in SECONDARY])):
        with (HERE / "data" / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(data)
    for o, g in PICK.items():
        print(o, {k: len(v.split()) for k, v in g.items()})


if __name__ == "__main__":
    main()
