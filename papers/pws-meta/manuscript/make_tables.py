"""Tables of the manuscript from forms/ and analysis/: tables.md. Run: .venv/Scripts/python.exe papers/pws-meta/manuscript/make_tables.py"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
YEAR = {"S06": "2020", "S24": "2002", "S27": "2021"}
FRAME = {"population": "Population-based", "clinic": "Specialist clinic", "residential": "Residential care", "registry_survey": "Registry or association survey", "other": "Other"}
NAME = {"S37": "Whitman"}
TIME = {"S05": "6 months", "S27": "1 year", "S36": "4 weeks"}   # length of the period, else as extracted
LABEL = {   # analysis names in words for the reader
    "S1 categories that include affective disorder without mention of psychosis added": "SA1 categories with affective disorder, psychosis not mentioned, added",
    "S5 adult samples only": "S5 adult samples only (at least 95% aged 18 or older)",
    "S5b samples with all participants aged 18 or older": "S5b samples with all participants aged 18 or older",
    "S6 census, consecutive or population sampling (JBI 2 = yes)": "S6 census, consecutive or population-based samples only",
    "S7 smaller sample of possibly overlapping pairs left out": "S7a smaller sample of possibly overlapping pairs left out",
    "S7 other report of the same study (4 pairs)": "S7b other report of the same study used (4 pairs)",
    "S8 current-only estimates added": "S8 estimates that are not lifetime added",
    "S12 'history of psychosis' without criteria counted as L2": "S12 'history of psychosis' without criteria counted as illness",
    "S13 S09 with subtypes as in its text": "S13 Rice 2023 with subtypes as in its text, not its table",
    "S14 S21 with five people not examined": "S14 Sinnema 2011 with five people too ill to be examined",
    "S15 S25 restricted to people older than 13": "S15 Vogels 2003 restricted to people older than 13 years",
    "S16 with counts quoted in a systematic review (1 cohort)": "S16 Shriki-Tal 2017 added, as quoted by Aman 2024",
    "S17 registry with unverified diagnoses left out": "S17 Global PWS Registry left out",
    "S18 S32 with cases that appeared during follow-up": "S18 Soni 2007 with cases that appeared during follow-up"}
SHORT = {"S11": "USA (online)", "S05": "Several", "S15": "Several", "S26": "Several", "S33": "DEU, CHE"}
METHOD = {"interview": "Interview", "clinical": "Clinical diagnosis", "records": "Case records", "informant": "Caregiver's report of a diagnosis", "questionnaire": "Questionnaire", "NR": "NR"}


def label(n):
    """Analysis name for the reader: SA1-SA18, because S1-S7 are the supplementary files."""
    return re.sub(r"^S(\d+)", r"SA\1", LABEL.get(n, n))


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8")))


def main():
    S, P = read(PAPER / "forms/samples.csv"), read(PAPER / "analysis/data/prevalence.csv")
    res = PAPER / "analysis/results"
    ages = {}
    for a in read(PAPER / "analysis/ages.csv"):
        ages.setdefault(a["sample_id"], a)
    use = {(r["sample_id"], r["outcome"], r["group"]): r for r in P}
    L = ["# Tables", "", "## Table 1. Characteristics of the included samples", "",
         "| Study | Country | Setting | Diagnosis of psychosis | Age, years | n | Deletion / mUPD | Outcome, time frame | Cases / n: all | Cases / n: deletion | Cases / n: mUPD |", "| " + " | ".join(["---"] * 11) + " |"]

    def key(s):
        i = s["sample_id"]
        lv = "L2" if (i, "L2", "all") in use else "S7_alt" if (i, "S7_alt", "all") in use else "linked" if (i, "linked", "all") in use else "S8_current" if (i, "S8_current", "all") in use and i != "S28" else "L1"
        return (["L2", "S7_alt", "linked", "S8_current", "L1"].index(lv), NAME.get(i, s["first_author"]))
    for s in sorted(S, key=key):
        i = s["sample_id"]
        lv = ["L2", "S7_alt", "linked", "S8_current", "L1"][key(s)[0]]
        c = lambda g: (lambda r: f"{r['cases']}/{r['n']}" + ("ᵃ" if r["nondel"] == "1" else "") + ("ᵇ" if g == "all" and (lv in ("S7_alt", "linked") or r["same_registry"] == "1") else "") + ("ᶜ" if i == "S23" else "ᵈ" if i == "S11" and g == "mupd" else "") if r else "–")(use.get((i, lv, g)))  # noqa: E731
        a = next((x for x in (use.get((i, lv, "all")),) if x), None)
        if a is None:   # S16: the same study as S02, used only in the narrative synthesis
            a = {"method": s["method"], "time_frame": "current"}
        lo, hi = s["age_min"], s["age_max"]
        age = (f"mean {s['age_mean']}" if s["age_mean"] not in ("NR", "NA") else f"median {ages[i]['age']}" if i in ages and ages[i]["source"].startswith("median") else "NR") + (f" ({lo}–{hi})" if lo != "NR" and hi != "NR" else "")
        nd = s["n_mupd"] if s["n_mupd"] not in ("NR", "NA") else f"{s['n_nondel']}ᵃ" if s["n_nondel"] not in ("NR", "NA") else "NR"
        tf = TIME.get(i) or {"lifetime": "lifetime", "current": "current", "NR": "lifetime" if i == "S10" else "not stated"}[a["time_frame"]]
        L.append(f"| {NAME.get(i, s['first_author'])} {YEAR.get(i, s['year'])} | {SHORT.get(i, s['country'])} | {FRAME[s['sampling_frame']]} | {METHOD[a['method']]} | {age} | {s['n_total']} | {s['n_del']} / {nd} | {'Symptoms' if lv == 'L1' else 'Illness'}, {tf} | {c('all')} | {c('del')} | {c('mupd')} |")
    L += ["", "Illness, psychotic illness; symptoms, psychotic symptoms without a diagnosis; NR, not reported. ᵃ Non-deletion group: mUPD together with a few imprinting defects. ᵇ Same people or same registry as another sample of the table; not in the main analysis. ᶜ One or two cases; the lower count is used. ᵈ The total is the questionnaire cut-off, the count for mUPD the median of its 21 items.", "",
          "## Table 2. Pooled lifetime prevalence of psychotic illness and odds ratio, mUPD versus deletion", "", "| Analysis | k | Deletion, % (95% CI) | mUPD, % (95% CI) | Odds ratio (95% CI) | All people with PWS, k | % (95% CI) |", "| " + " | ".join(["---"] * 7) + " |"]
    se, so = read(res / "sensitivity_prevalence.csv"), {r["analysis"]: r for r in read(res / "sensitivity_or.csv")}
    names = list(dict.fromkeys(r["analysis"] for r in se))
    for n in names:
        g = {r["group"]: r for r in se if r["analysis"] == n}
        f = lambda r: f"{float(r['est']):.1f} ({float(r['lo']):.1f}–{float(r['hi']):.1f})" if r["est"] else "–"  # noqa: E731
        o = so.get(n)
        L.append(f"| {label(n)} | {g['deletion']['k']} | {f(g['deletion'])} | {f(g['mUPD'])} | {'%.1f (%.1f–%.1f)' % tuple(float(o[k]) for k in ('OR', 'lo', 'hi')) if o else '–'} | {g['all']['k']} | {f(g['all'])} |")
    r = so["S10 random study effects, all studies (UM.RS)"]
    L += [f"| SA10 random study effects (UM.RS) | {r['k']} | – | – | {float(r['OR']):.1f} ({float(r['lo']):.1f}–{float(r['hi']):.1f}) | – | – |", "",
          "## Table 3. Certainty of the evidence (GRADE)", "", "| Outcome | k | n | Estimate (95% CI) | Risk of bias | Inconsistency | Imprecision | Indirectness | Publication bias | Certainty |", "| " + " | ".join(["---"] * 10) + " |"]
    for r in read(res / "grade.csv"):
        L.append("| " + " | ".join([r["outcome"].replace("L2 lifetime", "Lifetime psychotic illness"), r["k"], r["n"], r["estimate"].replace("-", "–"), r["risk_of_bias"].split(" (")[0], r["inconsistency"].replace("-", "–"), r["imprecision"], r["indirectness"].split(" (")[0], r["publication_bias"], r["certainty"]]) + " |")
    L += ["", "k, number of samples; n, number of people; PI, 95% prediction interval, equal to the confidence interval where the between-sample variance was estimated at zero. Thresholds for the ratings are given in Supplement S2.3."]
    i = L.index("## Table 3. Certainty of the evidence (GRADE)")
    L[i:i] = ["CI, confidence interval; k, number of samples; SA, sensitivity analysis. SA11, leaving out one sample at a time, is in Supplement S5.4.", ""]
    (HERE / "tables.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("tables.md written:", len(S), "samples,", len(names), "analyses")


if __name__ == "__main__":
    main()
