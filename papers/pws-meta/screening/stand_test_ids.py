"""Records for the stand test of the screener prompt (protocol §10): one per decision type, chosen by DOI or title
before any screening. Prints the rec_ids for llm_screen.py --ids and the expected label of each record.
Copied from papers/kratom-use-disorder-prevalence/screening/stand_test_ids.py.

Run: .venv/Scripts/python.exe -I papers/pws-meta/screening/stand_test_ids.py --run 2026-12-21-check
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
# (DOI or title regex, expected label, why)
PICKS = [
    ("10.1016/s0140-6736(02)07340-3", "include", "seed: psychotic illness in mUPD, UK cohort"),
    ("10.1016/j.ridd.2011.02.027", "include", "seed: psychiatric illness in Dutch adults with PWS"),
    ("10.1111/cge.13142", "include", "seed: neuropsychiatric diagnoses by subtype, residential care"),
    ("10.3390/jcm11144033", "include|unsure", "seed: health problems by genetic subtype in adults"),
    ("10.1016/j.jpsychires.2026.09.029", "include|unsure", "mental health outcomes, Australian cohort"),
    ("10.1016/j.jpsychires.2026.11.016", "unsure|exclude", "repetitive behaviour by subtype in children"),
    ("10.1186/s13023-024-03026-y", "exclude", "systematic review of psychosis in PWS"),
    (r"(?i)\bmice\b|\bmouse\b|\brats?\b", "exclude", "animal study (first by title)"),
    (r"(?i)case report", "exclude", "case report (first by title)"),
    (r"(?i)schaaf.?yang", "exclude", "Schaaf-Yang syndrome, not PWS"),
    (r"(?i)growth hormone.*(?:body composition|bone|height|scoliosis)", "exclude|unsure", "growth hormone, physical outcomes"),
    (r"(?i)^behavioral differences among subjects with prader", "unsure|include", "behaviour by subtype, only on the wide list"),
    (r"(?i)^compulsions in prader-willi syndrome: occurrence", "unsure|include", "compulsions by subtype, only on the wide list"),
    ("NOABSTRACT", "exclude|unsure", "record without abstract: a commentary in Evidence-Based Nursing"),
    ("NONLATIN", "any", "Japanese, Chinese, Korean or Russian record"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    a = ap.parse_args()
    rows = list(csv.DictReader((HERE.parent / "search" / "runs" / a.run / "screening.csv").open(encoding="utf-8-sig")))
    chosen = []
    for key, exp, why in PICKS:
        if key == "NOABSTRACT":
            hit = next((r for r in rows if len(r["abstract"]) < 50 and re.search(r"(?i)psychiatr|psychos|\bmental", r["title"])
                        and re.search(r"(?i)prader", r["title"])), None)
        elif key == "NONLATIN":
            hit = next((r for r in rows if re.search(r"[\u0400-\u04FF\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF]",
                                                     r["title"] + r["abstract"])), None)
        elif key.startswith("10."):
            hit = next((r for r in rows if key in r["doi"].lower()), None)
        else:
            hit = next((r for r in rows if re.search(key, r["title"])), None)
        print(f"{hit['rec_id'] if hit else 'MISSING':7} expected {exp:15} {why} | {hit['title'][:80] if hit else ''}")
        if hit:
            chosen.append(hit["rec_id"])
    print(",".join(chosen))


if __name__ == "__main__":
    main()
