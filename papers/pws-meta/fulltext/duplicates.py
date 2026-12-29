"""Records that turned out to be the same report once the full texts were there (mostly Japanese repository copies).

Same report = the same file, or the same text apart from spaces and layout. One record per group is read (a PDF before a
plain text, then the lowest number); the others go to duplicates.csv and are counted as duplicates in the PRISMA flow.
Missing records with the title of a retrieved one are listed as "possible copy" and stay in the list of missing reports.

Run: .venv/Scripts/python.exe papers/pws-meta/fulltext/duplicates.py
"""
import collections
import csv
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def squeeze(t: str) -> str:
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", re.sub(r"=== Page \d+ ===|<[^>]+>", "", t)).lower())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    title = {r["rec_id"]: r["title"] for r in csv.DictReader((HERE / "ft_list.csv").open(encoding="utf-8-sig"))}
    log = {r["rec_id"]: r for r in csv.DictReader((HERE / "retrieval_log.csv").open(encoding="utf-8-sig"))}
    got = {i: r for i, r in log.items() if r["status"] == "retrieved"}
    text = {i: squeeze((HERE / f"text/{i}.txt").read_text(encoding="utf-8").split("\n\n", 1)[1]) for i in got}
    key = {}
    for i in got:
        key[i] = {("sha", got[i]["sha256"]), ("text", text[i][:600]) if len(text[i]) > 600 else ("text", text[i])}
    parent = {i: i for i in got}

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    first = {}
    for i in sorted(got):
        for k in key[i]:
            if k in first:
                parent[root(i)] = root(first[k])
            else:
                first[k] = i
    groups = collections.defaultdict(list)
    for i in got:
        groups[root(i)].append(i)
    rows = []
    for g in groups.values():
        g.sort(key=lambda i: (got[i]["source"] not in ("pdf", "manual_pdf", "europepmc_xml", "pmc_efetch"), int(i[1:])))
        for i in g[1:]:
            rows.append({"rec_id": i, "same_as": g[0], "kind": "same report", "title": title[i]})
    by_title = {squeeze(title[i]): i for i in got if len(squeeze(title[i])) >= 25}
    for i, r in log.items():
        if r["status"] != "retrieved" and squeeze(title[i]) in by_title:
            rows.append({"rec_id": i, "same_as": by_title[squeeze(title[i])], "kind": "possible copy", "title": title[i]})
    extra = HERE / "duplicates_extra.csv"   # copies under another title, matched by hand
    have = {r["rec_id"] for r in rows if r["kind"] == "same report"}
    for r in csv.DictReader(extra.open(encoding="utf-8-sig")) if extra.exists() else []:
        if r["rec_id"] not in have and (r["same_as"] in got or r["rec_id"] not in got):   # never drop the only text
            rows = [x for x in rows if x["rec_id"] != r["rec_id"]] + [{"rec_id": r["rec_id"], "same_as": r["same_as"], "kind": "same report", "title": title[r["rec_id"]]}]
    rows.sort(key=lambda r: (r["kind"], r["same_as"], r["rec_id"]))
    with (HERE / "duplicates.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rec_id", "same_as", "kind", "title"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    c = collections.Counter(r["kind"] for r in rows)
    print(f"{len(got)} retrieved; same report {c['same report']} -> {len(got) - sum(r['kind'] == 'same report' and r['rec_id'] in got for r in rows)} to read; possible copies among the missing {c['possible copy']}")
    for r in rows:
        print(f"  {r['kind']}: {r['rec_id']} = {r['same_as']}  {r['title'][:70]}")


if __name__ == "__main__":
    main()
