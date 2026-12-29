"""Counts of the whole search for the flow diagram and Supplement S1: main run plus Web of Science (deviations.md, D9).
Writes search/flow_counts.json. Run: .venv/Scripts/python.exe papers/pws-meta/search/flow_counts.py"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent


def js(p):
    return json.loads(p.read_text(encoding="utf-8"))


def labels(m):
    d = {}
    for run in ("2026-12-22", "2026-12-29-wos"):   # the later label replaces the earlier one
        for x in (PAPER / f"screening/llm/{run}_{m}.jsonl").open(encoding="utf-8"):
            x = json.loads(x)
            d[x["conv_id"]] = x["codes"]["decision"] != "exclude"
    return d


def main():
    d, w = js(HERE / "runs/2026-12-22/dedup_report.json"), js(HERE / "runs/2026-12-29-wos/log.json")
    m, ts = w["matched"], w["to_screen"]
    src = d["records_per_source"] | {"wos": w["records"]}
    out = {"records_per_source": src, "records_total": sum(src.values()), "duplicates_removed": d["duplicates_removed"] + m["doi"] + m["title"] + m["duplicate within Web of Science"],
           "auto_removed_non_study_records": d["auto_removed_non_study_records"], "removed_outside_concept_b": d["removed_outside_concept_b"] - ts["rescued"] + w["new_outside_concept_b"]}
    out["unique_records"] = out["records_total"] - out["duplicates_removed"]
    out["records_to_screen"] = d["records_to_screen"] + ts["new"] + ts["rescued"]
    assert out["unique_records"] == d["unique_records"] + w["new_records"]
    assert out["records_to_screen"] == out["unique_records"] - out["auto_removed_non_study_records"] - out["removed_outside_concept_b"]
    a, b = labels("sonnet"), labels("deepseek")
    n = len(a)
    assert a.keys() == b.keys() and n == out["records_to_screen"]
    po, pa, pb = sum(a[i] == b[i] for i in a) / n, sum(a.values()) / n, sum(b.values()) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    ft = js(PAPER / "fulltext/prisma_counts.json")
    out |= {"disagreements": sum(a[i] != b[i] for i in a), "kappa": round((po - pe) / (1 - pe), 3), "kept_by_a_model": sum(a[i] or b[i] for i in a), "to_full_text": ft["reports_sought"] + ft["copies_found_at_full_text"],
            "screened_again_with_abstract": ts["abstract"], "wos_double_exclusions": sum(ts.values()) - sum(r["source"] == "web of science" for r in csv.DictReader((PAPER / "fulltext/ft_list.csv").open(encoding="utf-8-sig")))}
    assert out["to_full_text"] == out["kept_by_a_model"] + 1   # one record was added by the blind validation
    (HERE / "flow_counts.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
