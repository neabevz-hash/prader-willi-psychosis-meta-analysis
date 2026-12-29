"""Join a search that was run with one process per source (same search.py, faster) into one run folder.

search.py --date <run>/parts/<source> writes one raw file and one log per source; this script waits until every source
has finished, moves the raw files to runs/<run>/raw/ and joins the logs into runs/<run>/search_log.json.

Run: .venv/Scripts/python.exe papers/pws-meta/search/merge_parts.py --run 2026-12-22 --wait 90
"""
import argparse
import json
import shutil
import time
from pathlib import Path

from search import SOURCES

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--wait", type=int, default=0, help="minutes to wait for the sources")
    a = ap.parse_args()
    run, end = HERE / "runs" / a.run, time.time() + a.wait * 60
    logs = {}
    while True:
        for s in SOURCES:
            p = run / "parts" / s / "search_log.json"
            if s not in logs and p.exists():
                try:
                    d = json.loads(p.read_text(encoding="utf-8"))
                except ValueError:   # being written right now
                    continue
                if s in d:
                    logs[s] = d
        if len(logs) == len(SOURCES) or time.time() > end:
            break
        time.sleep(10)
    out = {"_phrase_sets": next(iter(logs.values()))["_phrase_sets"]}
    (run / "raw").mkdir(exist_ok=True)
    for s in SOURCES:
        out[s] = logs[s][s] if s in logs else {"error": "not finished when the parts were joined"}
        raw = run / "parts" / s / "raw" / f"{s}.jsonl"
        if raw.exists() and "error" not in out[s]:
            shutil.copy2(raw, run / "raw" / raw.name)
        print(s, out[s].get("records", out[s].get("error", ""))if "error" not in out[s] else "ERROR " + out[s]["error"][:150])
    (run / "search_log.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
