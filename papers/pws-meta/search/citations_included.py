"""Backward and forward citation searching of the included reports through OpenAlex (protocol, section 9).

For every report eligible at full text (fulltext/prisma_counts.json): its reference list and the works citing it. Records of the
final search (all unique records, also those outside concept B) are dropped by OpenAlex id, DOI, PMID or title. A record is
kept if its title or abstract has a PWS term, or if it has no abstract and its title has a psychiatric term together with a
syndrome or genetics term. Kept records (C001 ...) are screened like the others: two models, then full text.

Template: papers/kratom-use-disorder-prevalence/search/citations_included.py.
Run: .venv/Scripts/python.exe papers/pws-meta/search/citations_included.py --run 2026-12-22 --out 2026-12-25-citations
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import search as S
from dedup import norm_title

HERE = Path(__file__).resolve().parent
PSY = re.compile(r"psychos|psychoti|psychiatr|schizo|bipolar|affective|mental (?:health|illness|disorder)", re.I)
SYN = re.compile(r"syndrome|15q11|imprint|disomy|intellectual disab|mental retard|learning disab|neurogenetic|phenotype", re.I)
S.client.headers["User-Agent"] = "systematic-review-search/1.0"   # no personal data in the requests


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--after", help="an earlier citation run: its records are not written again, numbering goes on")
    a = ap.parse_args()
    recs = {}
    for line in (HERE / "runs" / a.run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    ids = {s for u in recs.values() for s in u["source_ids"].split(";") if re.fullmatch(r"W\d+", s)}
    dois = {d for u in recs.values() for d in (u.get("all_dois") or u.get("doi") or "").lower().split(";") if d}
    pmids = {str(u["pmid"]) for u in recs.values() if u.get("pmid")}
    titles = {norm_title(u["title"]) for u in recs.values()}
    eligible = json.loads((HERE.parent / "fulltext/prisma_counts.json").read_text(encoding="utf-8"))["eligible"]
    key = {"api_key": S.ENV["OPENALEX_API_KEY"], "select": "id,referenced_works"}

    def seed(i: str) -> tuple[str, dict | None]:
        u = recs[i]
        tries = ([f"doi:{u['doi']}"] if u.get("doi") else []) + [s for s in u["source_ids"].split(";") if re.fullmatch(r"W\d+", s)]
        for t in tries:
            r = S.client.get(f"https://api.openalex.org/works/{t}", params=key)
            if r.status_code == 200:
                return i, r.json()
        return i, None

    def neighbours(item) -> tuple[str, dict, list]:
        i, w = item
        if w is None:
            return i, {"openalex": "not found"}, []
        wid, refs = w["id"].split("/")[-1], [x.split("/")[-1] for x in w.get("referenced_works") or []]
        got = [(x, f"reference of {i}") for ch in S.chunks(refs, 50) for x in S._openalex_page("openalex:" + "|".join(ch))]
        citing = [(x, f"cites {i}") for x in S._openalex_page(f"cites:{wid}")]
        return i, {"openalex": wid, "references": len(refs), "citing": len(citing)}, got + citing

    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(neighbours, ex.map(seed, eligible)))
    found, per = {}, {}
    for i, info, got in res:
        per[i] = info
        for x, how in got:
            r = S._openalex_rec(x, "citations_included", {"cites": how})
            if r["source_id"] in found:
                found[r["source_id"]]["cites"] += "; " + how
            else:
                found[r["source_id"]] = r
    new = [r for r in found.values() if not (r["source_id"] in ids or (r["doi"] and r["doi"].lower() in dois) or (r["pmid"] and r["pmid"] in pmids)
                                            or norm_title(r["title"]) in titles)]
    pws = [r for r in new if S.CR_KEEP.search(f"{r['title']} {r['abstract']}")]
    bare = [r for r in new if r not in pws and not r["abstract"].strip() and PSY.search(r["title"]) and SYN.search(r["title"])]
    kept = sorted(pws + bare, key=lambda r: (-(int(r["year"]) if str(r["year"]).isdigit() else 0), r["title"].lower()))
    before = [json.loads(x) for x in (HERE / "runs" / a.after / "records_unique.jsonl").open(encoding="utf-8")] if a.after else []
    seen = {x["source_ids"] for x in before}
    total, kept = len(kept), [r for r in kept if r["source_id"] not in seen]
    out = HERE / "runs" / a.out
    out.mkdir(parents=True, exist_ok=True)
    base = {k: "" for k in next(iter(recs.values()))}
    with (out / "records_unique.jsonl").open("w", encoding="utf-8", newline="\n") as f, (out / "screening.csv").open("w", encoding="utf-8-sig", newline="") as g:
        cols = list(csv.DictReader((HERE / "runs" / a.run / "screening.csv").open(encoding="utf-8-sig")).fieldnames)
        w = csv.DictWriter(g, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for k, r in enumerate(kept, len(before) + 1):
            link = f"https://doi.org/{r['doi']}" if r["doi"] else f"https://openalex.org/{r['source_id']}"
            row = base | {**{c: r[c] for c in ("title", "abstract", "year", "venue", "first_author", "doi", "pmid", "language")}, "rec_id": f"C{k:03d}", "all_dois": r["doi"],
                          "types": f"openalex:{r['type']}", "sources": "citations_included", "n_sources": 1, "only_via_citations": "True", "source_ids": r["source_id"], "url": link, "link": link}
            f.write(json.dumps(row | {"cites": r["cites"]}, ensure_ascii=False) + "\n")
            w.writerow(row)
    log = {"run_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "included_reports": len(eligible), "seeds_in_openalex": sum("citing" in v for v in per.values()),
           "per_report": per, "unique_records_found": len(found), "already_in_search": len(found) - len(new), "new": len(new), "new_with_pws_term": len(pws),
           "new_without_abstract_psychiatric_title": len(bare), "to_screen": total, "written_in_this_run": len(kept)}
    (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in log.items() if k != "per_report"}, indent=1), [i for i, v in per.items() if "citing" not in v])
    for r in kept:
        print(" ", r["year"], r["title"][:105], "|", r["cites"][:50])


if __name__ == "__main__":
    main()
