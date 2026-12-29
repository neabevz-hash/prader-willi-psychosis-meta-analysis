"""Second, harder recall check (protocol, section 9): cohort studies from the reference lists of Aman et al. (2024) and
Yang et al. (2013) whose titles do not name psychosis or psychiatric illness. The first seed set (seed_set.csv) was
chosen by such words in the title, so concept B finds it easily; this one tests the records concept B could lose.
Matched on PMID, DOI or title; writes runs/<date>/recall_seed_hard.json. Whether each study counts psychotic illness is
decided at full text.

Run: .venv/Scripts/python.exe papers/pws-meta/search/seed_hard.py --date 2026-12-21-check
"""
import argparse
import json
import sys
from pathlib import Path

from dedup import norm_title

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SEEDS = [  # study, PMID or DOI or start of the title, cited by
    ("Dykens et al. 1999", "9972835", "Yang 2013"), ("Holland et al. 2003", "12537045", "Yang 2013"),
    ("Butler et al. 2004", "14993551", "Yang 2013"), ("Veltman et al. 2004", "Prader-Willi syndrome: a study comparing deletion and uniparental disomy", "Yang 2013"),
    ("Hartley et al. 2005", "Maladaptive behaviors and risk factors among the genetic subtypes", "Yang 2013"),
    ("Milner et al. 2005", "16178933", "Yang 2013"), ("Descheemaeker et al. 2006", "16646032", "Yang 2013"),
    ("Dykens & Roof 2008", "18665884", "Yang 2013"),
    ("Maas et al. 2010", "Sleep disturbances and behavioural problems in adults with Prader-Willi", "Yang 2013"),
    ("Krishnadas et al. 2018", "29433608", "Aman 2024"),
    ("Pemmasani et al. 2021", "33179418", "Aman 2024"),
    ("Krefft et al. 2021", "32495042", "Aman 2024"), ("Heseding et al. 2022", "35688807", "Aman 2024"),
    ("Rice et al. 2023", "10.3389/fendo.2023.1183525", "Aman 2024"),
    ("Louveau et al. 2023", "Prader-Willi syndrome: Symptoms and topiramate response in light of genetics", "Aman 2024"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    run = HERE / "runs" / ap.parse_args().date
    recs = [json.loads(line) for line in (run / "records_unique.jsonl").open(encoding="utf-8")]
    rows = []
    for study, key, src in SEEDS:
        if key.isdigit():
            hit = next((r for r in recs if str(r["pmid"]) == key), None)
        elif key.startswith("10."):
            hit = next((r for r in recs if key in r["all_dois"].lower().split(";")), None)
        else:
            hit = next((r for r in recs if norm_title(r["title"]).startswith(norm_title(key))), None)
        rows.append({"study": study, "key": key, "cited_by": src, "found": bool(hit), "rec_id": hit["rec_id"] if hit else "",
                     "title": hit["title"] if hit else "", "concept_b": hit.get("concept_b", "") if hit else "",
                     "to_screen": bool(hit) and not hit["auto_removed"]})
        print("OK  " if rows[-1]["to_screen"] else "MISS", study, "|", rows[-1]["concept_b"], "|", rows[-1]["title"][:90])
    n = sum(r["to_screen"] for r in rows)
    (run / "recall_seed_hard.json").write_text(json.dumps({"seed_studies": len(rows), "found_by_search": sum(r["found"] for r in rows),
                                                            "in_screening_list": n, "studies": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"recall: {n} of {len(rows)}")


if __name__ == "__main__":
    main()
