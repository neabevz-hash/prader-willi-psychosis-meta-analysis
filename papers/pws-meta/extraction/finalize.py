"""Final extraction tables (protocol, section 11c): drafts with R1's corrections -> forms/samples.csv and forms/estimates.csv.

Input: extraction/decisions/*_R1.csv (verify_md.py parse), study_map.csv, search records. Samples keep the order of jobs.json:
S01 ..., estimates E001 .... Run: .venv/Scripts/python.exe papers/pws-meta/extraction/finalize.py --run 2026-12-22
"""
import argparse
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig")))


def write(p, rows):
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    run = ap.parse_args().run
    recs = {}
    for line in (PAPER / f"search/runs/{run}/records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    S, E = read(HERE / "decisions/samples_R1.csv"), read(HERE / "decisions/estimates_R1.csv")
    assert all(s["verified"] == "yes" for s in S)
    ids, out_s, out_e = {}, [], []
    for s in S:
        if s["dropped"]:
            continue
        ids[s["sample"]] = f"S{len(ids) + 1:02d}"
        u = recs[s["job_id"]]
        head = {"sample_id": ids[s["sample"]], "study_id": s["study_id"], "main_report": s["job_id"], "report_ids": s["reports"], "first_author": u["first_author"],
                "year": u["year"], "doi": u["doi"]}
        out_s.append(head | {k: v for k, v in s.items() if k not in ("sample", "study_id", "job_id", "reports", "verified", "dropped", "r1_comments")})
    for e in E:
        if e["sample"] in ids:
            out_e.append({"estimate_id": f"E{len(out_e) + 1:03d}", "sample_id": ids[e["sample"]], **{k: v for k, v in e.items() if k != "sample"}})
    write(PAPER / "forms/samples.csv", out_s)
    write(PAPER / "forms/estimates.csv", out_e)
    print(len(out_s), "samples,", len(out_e), "estimates")


if __name__ == "__main__":
    main()
