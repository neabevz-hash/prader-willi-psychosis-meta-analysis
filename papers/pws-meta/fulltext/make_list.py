"""List of reports for full text (protocol, section 11b, steps 2 and 4).

A record goes to full text if at least one model labelled it include or unsure, or if R1 did so in the blind validation.
Writes fulltext/ft_list.csv (kept records) and screening/decisions/ai_exclusions.csv (double exclusions with reasons).

Run: .venv/Scripts/python.exe papers/pws-meta/fulltext/make_list.py --run 2026-12-22
"""
import argparse
import collections
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "screening"))
from validation_sample import keep, load_passes  # noqa: E402


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig")))


def write(p, rows):
    with p.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    run = ap.parse_args().run
    lab = load_passes(run)
    r1 = {d["rec_id"]: d["decision"] for d in read(HERE.parent / "screening/decisions/validation_R1.csv")}
    kept, out = [], []
    for r in read(HERE.parent / f"search/runs/{run}/screening.csv"):
        i = r["rec_id"]
        codes = {p: lab[p][i].get("codes", lab[p][i]) for p in lab}
        ai = any(keep(c["decision"]) for c in codes.values())
        row = {"rec_id": i, "title": r["title"], "year": r["year"], "doi": r["doi"],
               **{p: codes[p]["decision"] for p in codes}, "R1_validation": r1.get(i, "")}
        if ai or keep(r1.get(i, "exclude")):
            kept.append({**row, "source": "models" if ai else "R1 validation"})
        else:
            out.append({**row, **{f"{p}_{k}": codes[p].get(k) or "" for p in codes for k in ("reason", "note")}})
    write(HERE / "ft_list.csv", kept)
    write(HERE.parent / "screening/decisions/ai_exclusions.csv", out)
    print(len(kept), "to full text:", dict(collections.Counter(x["source"] for x in kept)), "| with DOI", sum(bool(x["doi"]) for x in kept),
          "| include by either model", sum("include" in (x["sonnet"], x["deepseek"]) for x in kept), "| excluded", len(out))


if __name__ == "__main__":
    main()
