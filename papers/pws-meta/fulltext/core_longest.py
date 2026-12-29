"""CORE holds several files of one thesis (cover page, propositions, the book). fetch_oa.py took the first long enough text;
this pass asks for every CORE id of the short ones and keeps the longest text whose title matches.

Run: .venv/Scripts/python.exe -I papers/pws-meta/fulltext/core_longest.py --run 2026-12-22 [--below 12000]
"""
import argparse
import csv
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_oa as F  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--below", type=int, default=12_000)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    recs = {}
    for line in (F.PAPER / "search/runs" / a.run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    done = {r["rec_id"]: r for r in csv.DictReader(F.LOG.open(encoding="utf-8-sig"))}
    head = {"Authorization": f"Bearer {F.ENV['CORE_API_KEY']}"}
    for i, r in done.items():
        ids = [s[5:] for s in recs[i]["source_ids"].split(";") if s.startswith("CORE:")]
        if r["status"] != "retrieved" or r["source"] != "core_fulltext" or int(r["chars"]) >= a.below or len(ids) < 2:
            continue
        best = (int(r["chars"]), "", "")
        for cid in ids[:20]:
            x = F.get(f"https://api.core.ac.uk/v3/works/{cid}", headers=head, tries=1)
            if x is not None and x.status_code == 429:
                time.sleep(F.core_wait(x))
                x = F.get(f"https://api.core.ac.uk/v3/works/{cid}", headers=head, tries=1)
            t = (x.json().get("fullText") or "") if x is not None and x.status_code == 200 else ""
            if len(t) > best[0]:
                best = (len(t), t, cid)
        print(i, len(ids), "ids", r["chars"], "->", best[0], F.title_match(recs[i]["title"], best[1]) if best[1] else "no longer text", recs[i]["title"][:60], flush=True)
        if best[1] and F.title_match(recs[i]["title"], best[1]) == "yes":
            F.store(recs[i], r, {"text": best[1], "source": "core_fulltext", "url": f"https://core.ac.uk/works/{best[2]}", "pages": "", "data": None}, F.utcnow())
            r["tried"] += " | core:longest copy"
            F.save(done)


if __name__ == "__main__":
    main()
