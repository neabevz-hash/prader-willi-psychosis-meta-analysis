"""Reference list of the manuscript from Crossref: every DOI is checked. Writes references.md (included reports marked with *).
Requests carry no personal data. Run: .venv/Scripts/python.exe papers/pws-meta/manuscript/make_refs.py"""
import csv
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
sys.path.insert(0, str(PAPER / "registration"))
from make_refs import fmt  # noqa: E402

BACKGROUND = """10.1016/j.jpsychires.2026.09.002 10.1186/s13023-024-03026-y 10.1016/s2215-0366(18)30009-9 10.1038/gim.0b013e31822bead0
10.1371/journal.pone.0072640 10.1108/amhid-08-2015-0037 10.1016/j.jaac.2020.01.006 10.1542/peds.91.2.398
10.1017/s0033291707002504 10.1016/j.eurpsy.2017.03.007 10.1002/ajmg.a.38525 10.1002/ajmg.a.30004 10.1001/archpsyc.64.1.19 10.1176/appi.ajp.2013.13070864"""
METHODS = """10.1136/bmj.n71 10.1186/s13643-020-01542-z 10.15171/ijhpm.2014.71 10.1097/xeb.0000000000000054 10.1002/sim.4040 10.1002/jrsm.1348
10.1097/ede.0000000000001232 10.1002/sim.7588 10.1136/bmjopen-2015-010247 10.1002/jrsm.1547 10.1136/bmj.h870 10.1016/j.jclinepi.2019.12.023 10.1016/j.jclinepi.2014.03.003
10.1007/s11121-021-01246-3 10.3758/s13428-012-0261-6 10.18637/jss.v036.i03 10.18637/jss.v067.i01 10.1001/jamanetworkopen.2024.20496 10.1186/s12874-019-0782-0"""
# journal articles of data read in a thesis (deviations.md, C7)
ARTICLES = {"R7822": "10.1016/j.ridd.2011.02.027", "R5933": "10.1002/ajmg.a.36998", "R1228": "10.1111/jir.12707", "R10186": "10.1016/s0140-6736(02)07340-3"}


# no DOI, or wrong authors in Crossref (Beardsmore, Clarke: the editor stands first), or an abstract in a collection (Whitman): details from the title pages and from the reference list of R1652
MANUAL = {
    "R4031": "- * Montes, A. S. (2019). *A genotype-phenotype analysis of the effects of growth hormone treatment on psychiatric behavior in Prader-Willi syndrome* [Master's thesis, University of California, Irvine]. https://escholarship.org/uc/item/0w14g4dm",
    "R4055": "- * Novell-Alsina, R., Esteba-Castillo, S., Caixàs, A., Gabau, E., Giménez-Palop, O., Pujol, J., Deus, J., & Torrents-Rodas, D. (2019). Compulsions in Prader-Willi syndrome: Occurrence and severity as a function of genetic subtype. *Actas Españolas de Psiquiatría*, *47*(3), 79-87.",
    "R12091": "- * Whitman, B. Y. (1996). The prevalence and type of behavior problems and the contribution of extended family health histories and current family stress to such problems in persons with Prader-Willi syndrome: A cross-cultural study [Abstract]. In V. A. Holm, L. Hudgins, & S. B. Cassidy, Tenth annual scientific conference of the Prader-Willi Syndrome Association (USA). *American Journal of Medical Genetics*, *64*(4), 573-579. https://doi.org/10.1002/(sici)1096-8628(19960906)64:4<573::aid-ajmg9>3.0.co;2-q",
    "R11675": "- * Clarke, D. (1998). Prader-Willi syndrome and psychotic symptoms: 2. A preliminary study of prevalence using the Psychopathology Assessment Schedule for Adults with Developmental Disability checklist. *Journal of Intellectual Disability Research*, *42*(6), 451-454. https://doi.org/10.1046/j.1365-2788.1998.4260451.x",
    "R10109": "- * Thomson, A. K. (2005). *A comparative investigation of longevity and morbidity in Angelman syndrome and Prader-Willi syndrome* [Doctoral or master's thesis, Edith Cowan University]. https://ro.ecu.edu.au/theses/623",
    "R11652": "- * Beardsmore, A., Dorman, T., Cooper, S.-A., & Webb, T. (1998). Affective psychosis and Prader-Willi syndrome. *Journal of Intellectual Disability Research*, *42*(6), 463-471. https://doi.org/10.1046/j.1365-2788.1998.4260463.x",
}


EXTRA = ["- Einfeld, S., Kavanagh, S., Smith, A., & Tonge, B. (2004). Rates of psychosis and affective disorders in Prader-Willi syndrome (PWS) [Abstract]. *Journal of Intellectual Disability Research*, *48*(4-5), 317. https://doi.org/10.1111/j.1365-2788.2004.t01-1-00604.x"]   # cited, not included: a collection of abstracts, author names from the PDF


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    known = {m[1].lower().rstrip(".") for m in re.finditer(r"https://doi\.org/(\S+)", (PAPER / "registration/references.md").read_text(encoding="utf-8"))}
    inc, manual = {}, []
    for r in csv.DictReader((PAPER / "extraction/study_map.csv").open(encoding="utf-8-sig")):
        if r["rec_id"] == "R3446" or r["rec_id"] == "R10790":
            continue
        d = "" if r["rec_id"] in MANUAL else ARTICLES.get(r["rec_id"], r["doi"])
        if d:
            inc[d.lower()] = r["rec_id"]
        else:
            manual.append(MANUAL[r["rec_id"]])
    back = [d for d in (BACKGROUND + " " + METHODS).split()]
    todo = list(dict.fromkeys([*inc, *(d.lower() for d in back)]))
    c = httpx.Client(timeout=40, headers={"User-Agent": "reference-check/1.0"}, follow_redirects=True)

    def one(d):
        for k in range(6):
            r = c.get(f"https://api.crossref.org/works/{d}")
            time.sleep(0.25 if r.status_code == 200 else 1.5 * (k + 1))
            if r.status_code == 200:
                return d, r.json()["message"]
            if r.status_code == 404:
                break
        return d, None
    out = []
    with ThreadPoolExecutor(3) as ex:
        for d, m in ex.map(one, todo):
            if m is None:
                print("FAILED", d, inc.get(d, ""))
                continue
            a = (m.get("author") or [{}])[0]
            print(d, "|", a.get("family") or a.get("name"), (m.get("issued", {}).get("date-parts") or [[None]])[0][0], "|", re.sub(r"\s+", " ", re.sub("<[^>]+>", "", (m.get("title") or [""])[0]))[:70], "| included" if d in inc else "" if d in known else "| new")
            line = fmt(m)
            out.append(line if d not in inc else "- * " + line.removeprefix("- "))
    out += manual + EXTRA
    out.sort(key=lambda s: s.lstrip("-* ").lower())
    (HERE / "references.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(len(out), "references;", len(manual), "without DOI:", manual)


if __name__ == "__main__":
    main()
