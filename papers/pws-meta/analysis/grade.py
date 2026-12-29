"""GRADE ratings (protocol, section 17; thresholds in deviations.md, C9). Writes analysis/results/grade.csv.

Run after analysis.R: .venv/Scripts/python.exe papers/pws-meta/analysis/grade.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEVELS = ["very low", "low", "moderate", "high"]
SMALL = {"L2 lifetime, deletion": "deletion", "L2 lifetime, mUPD": "mUPD", "L2 lifetime, all people with PWS": "all people with PWS", "Odds ratio, mUPD vs deletion": "odds ratio, mUPD versus deletion (standard error)"}


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8")))


def share(d, f):
    return sum(int(r["n"]) for r in d if f(r)) / sum(int(r["n"]) for r in d)


def main():
    P, res = read(HERE / "data/prevalence.csv"), HERE / "results"
    pooled, sens = {r["analysis"]: r for r in read(res / "pooled.csv")}, read(res / "sensitivity_prevalence.csv")
    small = {r["set"]: float(r["p"]) for r in read(res / "small_study.csv")}
    L2 = lambda g: [r for r in P if r["outcome"] == "L2" and r["group"] == g]  # noqa: E731
    adult = {g: next(r for r in sens if r["group"] == n and r["analysis"].startswith("S5 ")) for g, n in (("del", "deletion"), ("mupd", "mUPD"))}
    todo = [("L2 lifetime, deletion", pooled["L2 lifetime, deletion"], L2("del")), ("L2 lifetime, mUPD", pooled["L2 lifetime, mUPD"], L2("mupd")),
            ("L2 lifetime, all people with PWS", pooled["L2 lifetime, all people with PWS"], L2("all")),
            ("L2 lifetime, deletion, adults", adult["del"], [r for r in L2("del") if r["adult"] == "1"]), ("L2 lifetime, mUPD, adults", adult["mupd"], [r for r in L2("mupd") if r["adult"] == "1"])]
    ors = read(res / "odds_ratio.csv") + read(res / "sensitivity_or.csv")
    both = L2("del") + L2("mupd")
    todo += [("Odds ratio, mUPD vs deletion", ors[0], both), ("Odds ratio, mUPD vs deletion, adults", next(r for r in ors if r["analysis"].startswith("S5 ")), [r for r in both if r["adult"] == "1"])]
    out = []
    for name, p, d in todo:
        assert sum(int(r["n"]) for r in d) == int(p.get("n") or sum(int(r["n"]) for r in d)), name
        rob = share(d, lambda r: "no" in (r["jbi_2"], r["jbi_6"], r["jbi_9"]))
        ind = share(d, lambda r: r["frame"] in ("registry_survey", "residential"))
        lo, hi, pl, ph = (float(p[k]) for k in ("lo", "hi", "pi_lo", "pi_hi"))
        if "OR" in p:
            inc, imp = int(pl < 1), int(lo < 1 or (lo < 2 and hi > 5))
            est, inc_t = f"{float(p['OR']):.1f} ({lo:.1f}-{hi:.1f})", f"PI {pl:.2f}-{ph:.1f}"
        else:
            w = ph - pl
            inc, imp = 2 if w > 50 else 1 if w > 20 else 0, int((hi - lo) / 2 > 10)
            est, inc_t = f"{float(p['est']):.1f}% ({lo:.1f}-{hi:.1f})", f"PI {pl:.1f}-{ph:.1f}%"
        pub = int(small.get(SMALL.get(name, ""), 1) < 0.10)
        down = int(rob > 0.5) + inc + imp + int(ind > 0.5) + pub
        out.append({"outcome": name, "k": p["k"], "n": sum(int(r["n"]) for r in d), "estimate": est, "risk_of_bias": ("serious" if rob > 0.5 else "not serious") + f" ({100 * rob:.0f}% of participants)",
                    "inconsistency": ["not serious", "serious", "very serious"][inc] + f" ({inc_t})", "imprecision": "serious" if imp else "not serious",
                    "indirectness": ("serious" if ind > 0.5 else "not serious") + f" ({100 * ind:.0f}%)", "publication_bias": "not assessed (k < 10)" if name not in SMALL else "suspected" if pub else "not detected", "certainty": LEVELS[min(3 if int(p["k"]) >= 10 else 2, max(0, 3 - down))]})   # C9: fewer than 10 samples, moderate at most
    with (res / "grade.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(" | ".join(str(v) for v in r.values()))


if __name__ == "__main__":
    main()
