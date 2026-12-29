"""AI labels for title/abstract screening (protocol, section 11b): two independent passes by models of two companies.

Reads the fixed prompt and schema from llm_screener_prompt.md and the records from search/runs/<run>/screening.csv,
and appends one JSON line per record to screening/llm/<run>_<pass>.jsonl (resumable). Same prompt, same seeded order.
  sonnet    Claude Sonnet 5.5 through headless Claude Code;
  deepseek  DeepSeek V4.1 Flash, snapshot 1214, through OpenRouter, provider pinned to DeepSeek, default parameters;
  opus      Claude Opus 5.5, only for the escalation (--scope double-excluded): records that both passes excluded are
            labelled again if R1 finds a clear include among the excluded records of the validation sample.
When every record has a label, <file>.sha256 is written; both hashes are committed before the validation sample is drawn.
Template: papers/kratom-use-disorder-prevalence/screening/llm_screen.py (v1.0). --ids runs a stand test on chosen records
(written to screening/llm/stand_test_<run>_<pass>.jsonl, no hash).

Run:
  .venv/Scripts/python.exe papers/pws-meta/screening/llm_screen.py --run YYYY-MM-DD --pass sonnet
  .venv/Scripts/python.exe papers/pws-meta/screening/llm_screen.py --run YYYY-MM-DD --pass deepseek --concurrency 8
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "harness"))

from llmaudit.judge import Judge, judge_all, sha, utcnow  # noqa: E402
from llmaudit.judge_api import judge_all_api  # noqa: E402

SEED = 20261221
PASSES = {"sonnet": "claude-sonnet-5-5", "deepseek": "deepseek/deepseek-v4.1-flash-1214", "opus": "claude-opus-5-5"}
DEEPSEEK = {"provider": {"only": ["deepseek"], "allow_fallbacks": False}, "temperature": None, "max_tokens": 8192}


def double_excluded(run: str) -> set[str]:
    kept, seen = set(), {}
    for p in ("sonnet", "deepseek"):
        rows = [json.loads(line) for line in (HERE / "llm" / f"{run}_{p}.jsonl").open(encoding="utf-8") if line.strip()]
        seen[p] = {r["conv_id"] for r in rows}
        kept |= {r["conv_id"] for r in rows if r["codes"]["decision"] != "exclude"}
    if seen["sonnet"] != seen["deepseek"]:
        raise SystemExit("the two passes do not cover the same records yet")
    return seen["sonnet"] - kept


def load_prompt() -> tuple[str, dict]:
    md = (HERE / "llm_screener_prompt.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```(\w*)\n(.*?)```", md, re.S)
    system = next(body for lang, body in blocks if lang == "" and body.startswith("You are screening"))
    schema = json.loads(next(body for lang, body in blocks if lang == "json"))
    return system.strip(), schema


def render(item: dict) -> str:
    abstract = item["abstract"].strip() or "[no abstract available]"
    return (f"Record {item['k']} of the screening set.\n"
            f"Title: {item['title']}\n"
            f"Year: {item['year']}\n"
            f"Source/venue: {item['venue']}\n"
            f"Record type(s): {item['types_plain']}\n"
            f"Abstract: {abstract}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--pass", dest="pass_", choices=list(PASSES), required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--concurrency", type=int, default=3)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--ids", help="comma-separated rec_ids for a stand test")
    ap.add_argument("--scope", choices=["double-excluded"], help="escalation: only records that both passes excluded")
    a = ap.parse_args()
    system, schema = load_prompt()
    rows = list(csv.DictReader((ROOT / "papers/pws-meta/search/runs" / a.run / "screening.csv").open(encoding="utf-8-sig")))
    items = []
    for k, r in enumerate(rows, 1):
        types_plain = "; ".join(sorted({t.split(":", 1)[1] for t in r["types"].split(" | ") if ":" in t and t.split(":", 1)[1]}))
        items.append({"conv_id": r["rec_id"], "k": k, "title": r["title"], "year": r["year"], "venue": r["venue"],
                      "types_plain": types_plain, "abstract": r["abstract"]})
    if a.ids:
        wanted = set(a.ids.split(","))
        items = [it for it in items if it["conv_id"] in wanted]
    if (a.pass_ == "opus") != bool(a.scope) and not a.ids:
        raise SystemExit("opus is only used for the escalation: --pass opus --scope double-excluded")
    if a.scope:
        wanted = double_excluded(a.run)
        items = [it for it in items if it["conv_id"] in wanted]
    name = f"stand_test_{a.run}_{a.pass_}" if a.ids else f"{a.run}_{a.pass_}" + ("_escalation" if a.scope else "")
    out = HERE / "llm" / f"{name}.jsonl"
    out.parent.mkdir(exist_ok=True)
    if a.pass_ == "deepseek":
        asyncio.run(judge_all_api(items, render, system_prompt=system, schema=schema, model=PASSES[a.pass_], out=out,
                                  concurrency=a.concurrency, seed=SEED, limit=a.limit, label="deepseek", **DEEPSEEK))
    else:
        judge = Judge(system_prompt=system, schema=schema, model=PASSES[a.pass_], effort=a.effort, timeout=600)
        asyncio.run(judge_all(items, render, judge, out, concurrency=a.concurrency, seed=SEED, limit=a.limit))
    done = {json.loads(line)["conv_id"] for line in out.open(encoding="utf-8") if line.strip()} if out.exists() else set()
    if a.limit is None and not a.ids and done == {it["conv_id"] for it in items}:
        digest = hashlib.sha256(out.read_bytes()).hexdigest()
        (out.parent / (out.name + ".sha256")).write_text(
            json.dumps({"file": out.name, "sha256": digest, "records": len(done), "written_at_utc": utcnow(),
                        "model": PASSES[a.pass_], "system_prompt_sha": sha(system)}, indent=2) + "\n",
            encoding="utf-8")
        print(f"all {len(done)} records labelled; sha256 {digest}")


if __name__ == "__main__":
    main()
