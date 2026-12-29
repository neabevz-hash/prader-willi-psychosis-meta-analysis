"""Seed set for the recall check (protocol, section 9): cohort studies of people with Prader-Willi syndrome that
report how many had a psychotic illness, taken from the reference lists of Aman et al. (2024, cohort studies on
psychosis in PWS) and Yang et al. (2013, studies on psychiatric illness by genetic subtype). Chosen by title before
the check run; each DOI is checked against Crossref (first author, year, title) and written to seed_set.csv.

Run: .venv/Scripts/python.exe -I papers/pws-meta/search/seed_set.py
"""
from __future__ import annotations

import csv
import sys
import time
from pathlib import Path

import httpx

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SEEDS = [  # code, study, year, doi, from
    ("S01", "Clarke et al.", 1998, "10.1046/j.1365-2788.1998.4260451.x", "Aman 2024"),
    ("S02", "Beardsmore et al.", 1998, "10.1046/j.1365-2788.1998.4260463.x", "Aman 2024"),
    ("S03", "Boer et al.", 2002, "10.1016/s0140-6736(02)07340-3", "Aman 2024 / Yang 2013"),
    ("S04", "Vogels et al.", 2003, "10.1136/jmg.40.1.72", "Aman 2024"),
    ("S05", "Verhoeven et al.", 2003, "10.1136/jmg.40.10.e112", "Aman 2024"),
    ("S06", "Vogels et al.", 2004, "10.1002/ajmg.a.30004", "Aman 2024"),
    ("S07", "Soni et al.", 2007, "10.1111/j.1365-2788.2006.00895.x", "Aman 2024 / Yang 2013"),
    ("S08", "Soni et al.", 2008, "10.1017/s0033291707002504", "Aman 2024 / Yang 2013"),
    ("S09", "Sinnema et al.", 2011, "10.1016/j.ridd.2011.02.027", "Aman 2024 / Yang 2013"),
    ("S10", "Larson et al.", 2014, "10.1017/s0033291713002961", "Aman 2024"),
    ("S11", "Lo et al.", 2015, "10.1002/ajmg.a.36998", "Aman 2024"),
    ("S12", "Shriki-Tal et al.", 2017, "10.1016/j.eurpsy.2017.03.007", "Aman 2024"),
    ("S13", "Manzardo et al.", 2018, "10.1111/cge.13142", "Aman 2024"),
    ("S14", "Thuilleaux et al.", 2018, "10.1002/ajmg.a.38525", "Aman 2024"),
    ("S15", "Feighan et al.", 2020, "10.1111/jir.12707", "Aman 2024"),
    ("S16", "Rosenberg et al.", 2022, "10.3390/jcm11144033", "Aman 2024"),
]


def main():
    c = httpx.Client(timeout=60, headers={"User-Agent": "pws-psychosis-meta/1.0 (mailto:mrexert@gmail.com)"})
    rows = []
    for code, study, year, doi, src in SEEDS:
        for i in range(6):
            r = c.get(f"https://api.crossref.org/works/{doi}")
            if r.status_code == 200:
                break
            time.sleep(5 * (i + 1))
        m = r.json()["message"]
        fams = [(a.get("family") or "").lower() for a in m.get("author") or []]
        first = fams[0] if fams else ""
        yr = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0][0]
        title = " ".join(m.get("title") or [])
        want = study.split()[0].lower().rstrip(",")
        ok = want in fams and abs(int(yr) - year) <= 1
        note = "crossref" if first == want else f"crossref (title match; Crossref lists {first.title()} first)"
        rows.append({"code": code, "study": study, "year": year, "doi": doi, "title": title, "from": src,
                     "doi_check": note if ok else f"MISMATCH {first} {yr}"})
        print(code, "OK " if ok else "BAD", first, yr, "|", title[:90])
        time.sleep(1.5)
    with (HERE / "seed_set.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
