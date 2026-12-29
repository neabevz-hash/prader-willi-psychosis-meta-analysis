"""One decision per report after full-text screening (protocol, section 11b).

R1's decisions (decisions/ft_R1.csv, ft_R1_part2.csv, ft_R1_blind.csv, ft_R1_part3.csv, ft_R1_part4.csv; a later file replaces an earlier decision), AI decisions
for the reports R1 did not see, copies, and reports not retrieved. "?" of R1 for want of a complete text = not retrieved.
Writes decisions/ft_final.csv and prisma_counts.json.

Run: .venv/Scripts/python.exe papers/pws-meta/fulltext/ft_combine.py --name ft_2026-12-23
"""
import argparse
import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig"))) if p.exists() else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    a = ap.parse_args()
    ft = {r["rec_id"]: r for r in read(HERE / "ft_list.csv")}
    log = {r["rec_id"]: r for r in read(HERE / "retrieval_log.csv")}
    copies = {r["rec_id"]: r["same_as"] for r in read(HERE / "duplicates.csv") if r["kind"] == "same report"}
    r1 = {}
    for f in ("ft_R1.csv", "ft_R1_part2.csv", "ft_R1_blind.csv", "ft_R1_part3.csv", "ft_R1_part4.csv"):
        for d in read(HERE / "decisions" / f):
            r1[d["rec_id"]] = d
    ai = {}
    for line in (HERE / "llm" / f"{a.name}.jsonl").open(encoding="utf-8"):
        x = json.loads(line)
        ai[x["conv_id"]] = x["codes"]
    rows = []
    for i, r in ft.items():
        if i in copies:
            d, reason, by, note = "copy", "", "script", f"same report as {copies[i]}"
        elif i in r1 and r1[i]["decision"] in ("eligible", "not_eligible"):
            d, reason, by, note = r1[i]["decision"], r1[i]["reason"], "R1", r1[i]["note"]
        elif i in r1:
            d, reason, by, note = "not_retrieved", "incomplete_text", "R1", r1[i]["note"]
        elif log[i]["status"] != "retrieved":
            d, reason, by, note = "not_retrieved", "no_open_copy", "script", ""
        else:
            assert ai[i]["decision"] == "not_eligible", f"{i}: the AI proposal {ai[i]['decision']} was not decided by R1"
            d, reason, by, note = "not_eligible", ai[i]["reason"], "AI", ai[i]["note"]
        rows.append({"rec_id": i, "decision": d, "reason": reason, "decided_by": by, "title": r["title"], "year": r["year"], "doi": r["doi"], "note": note})
    with (HERE / "decisions" / "ft_final.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    c = collections.Counter(r["decision"] for r in rows)
    out = {"reports_sought": len(rows) - c["copy"], "copies_found_at_full_text": c["copy"], "not_retrieved": c["not_retrieved"],
           "assessed": c["eligible"] + c["not_eligible"], "eligible_reports": c["eligible"], "not_eligible": c["not_eligible"],
           "not_eligible_by_reason": dict(collections.Counter(r["reason"] for r in rows if r["decision"] == "not_eligible").most_common()),
           "decided_by": dict(collections.Counter(r["decided_by"] for r in rows if r["decision"] in ("eligible", "not_eligible"))),
           "eligible": [r["rec_id"] for r in rows if r["decision"] == "eligible"]}
    (HERE / "prisma_counts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
