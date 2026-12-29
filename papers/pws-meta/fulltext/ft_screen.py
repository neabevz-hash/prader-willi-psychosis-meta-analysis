"""AI full-text proposals (protocol, section 11b): Claude Opus 5.5 drafts a decision for every retrieved full text.

Reads the fixed prompt and schema from ft_prompt.md, the retrieved reports from retrieval_log.csv and their texts from
fulltext/text/<rec_id>.txt; appends one JSON line per report to fulltext/llm/<name>.jsonl (resumable). Texts longer than
MAX_CHARS (theses, abstract books) are cut to excerpts: the beginning, and every passage around the report's title and
around psychosis-related words. Template: papers/kratom-use-disorder-prevalence/fulltext/ft_screen.py.

Run (pilot):  .venv/Scripts/python.exe papers/pws-meta/fulltext/ft_screen.py --run 2026-12-22 --name pilot_<date> --only R.... R.... R....
Run (all):    .venv/Scripts/python.exe papers/pws-meta/fulltext/ft_screen.py --run 2026-12-22 --name ft_<date>
Dry run:      add --dry (sizes only, no model calls)
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
sys.path.insert(0, str(ROOT / "harness"))

SEED = 20261223
MAX_CHARS = 200_000   # about 50k tokens
HEAD, SIDE = 40_000, 2_500
TERMS = re.compile(r"psychos[ie]s|psychoti|psicos|psicót|psicot|psicosi|psychose|psykos|schizo|esquizo|skizo|hallucin|halluzin|alucin|allucin"
                   r"|delusion|delirant|paranoi|bipolar|\bmania|\bmanic|cycloid|catatoni|PAS-ADD|精神病|統合失調|幻覚|妄想|психоз|психотич|шизофрен|галлюцин", re.I)


def load_prompt() -> tuple[str, dict, str]:
    md = (HERE / "ft_prompt.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```(\w*)\n(.*?)```", md, re.S)
    system = next(body for lang, body in blocks if lang == "" and body.startswith("You are assessing"))
    schema = json.loads(next(body for lang, body in blocks if lang == "json"))
    user = next(body for lang, body in blocks if lang == "" and body.startswith("Report {k}"))
    return system.strip(), schema, user


def excerpt(text: str, title: str) -> str:
    """Beginning + merged windows around the title and psychosis-related words, in document order. If they do not fit into
    MAX_CHARS, the reference list is left out and the windows get narrower, so that the end of a long thesis is still covered."""
    for side, refs in ((SIDE, True), (SIDE, False), (1_500, False), (900, False), (500, False), (250, False), (120, False)):
        body = text
        if not refs:
            m = [x.start() for x in re.finditer(r"^\W*(?:references|bibliography|literature cited|referências|reference list)\W*$", text, re.I | re.M)]
            if m and m[-1] > len(text) * 0.5:
                end = re.search(r"^\W*(?:appendi(?:x|ces)|anexos?|supplement)", text[m[-1]:], re.I | re.M)
                body = text[:m[-1]] + (text[m[-1] + end.start():] if end else "")
        out = windows(body, title, side)
        if len(out) < MAX_CHARS:
            return out
    return out[:MAX_CHARS]


def windows(text: str, title: str, side: int) -> str:
    words = re.findall(r"\w+", title)[:8]
    spots = [m.start() for m in re.finditer(r"\W+".join(map(re.escape, words)), text, re.I)] if len(words) >= 4 else []
    spans = [[0, HEAD]] + [[max(0, s - 500), s + 6_000] for s in spots] + [[max(0, m.start() - side), m.end() + side] for m in TERMS.finditer(text)]
    merged: list[list[int]] = []
    for a, b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out = []
    for a, b in merged:
        page = re.findall(r"=== Page \d+ ===", text[:a])
        out.append((f"[... excerpt, inside {page[-1].strip('= ')} ...]\n" if a and page else "[... excerpt ...]\n" if a else "") + text[a:b])
    return "\n".join(out)


def items_for(run: str, only: list[str] | None) -> list[dict]:
    recs = {}
    for line in (PAPER / "search" / "runs" / run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    log = [r for r in csv.DictReader((HERE / "retrieval_log.csv").open(encoding="utf-8-sig")) if r["status"] == "retrieved"]
    dup = HERE / "duplicates.csv"   # copies of a report are read once
    skip = {r["rec_id"] for r in csv.DictReader(dup.open(encoding="utf-8-sig")) if r["kind"] == "same report"} if dup.exists() else set()
    items = []
    for k, r in enumerate(sorted(log, key=lambda x: x["rec_id"]), 1):
        if r["rec_id"] in skip or (only and r["rec_id"] not in only):
            continue
        raw = (HERE / "text" / f"{r['rec_id']}.txt").read_text(encoding="utf-8")
        text = raw.split("\n\n", 1)[1] if raw.startswith("REC_ID:") else raw
        u = recs[r["rec_id"]]
        long = len(text) > MAX_CHARS
        items.append({"conv_id": r["rec_id"], "k": k, "title": u["title"], "year": u["year"], "venue": u["venue"], "source": r["source"],
                      "chars": f"{len(text):,}", "truncated": "; given as excerpts" if long else "", "text": excerpt(text, u["title"]) if long else text})
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--only", nargs="*", help="rec_ids to process (e.g., the pilot set)")
    ap.add_argument("--concurrency", type=int, default=3)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    system, schema, user_tpl = load_prompt()
    items = items_for(a.run, a.only)
    if a.dry:
        size = [len(i["text"]) for i in items]
        print(f"{len(items)} reports, {sum(size):,} characters (about {sum(size) // 4:,} tokens), {sum(bool(i['truncated']) for i in items)} as excerpts")
        return
    from llmaudit.judge import Judge, judge_all

    def render(it: dict) -> str:
        return user_tpl.format(**{k: it[k] for k in ("k", "title", "year", "venue", "source", "chars", "truncated", "text")})

    judge = Judge(system_prompt=system, schema=schema, model="claude-opus-5-5", effort="high", timeout=900)
    (HERE / "llm").mkdir(exist_ok=True)
    asyncio.run(judge_all(items, render, judge, HERE / "llm" / f"{a.name}.jsonl", concurrency=a.concurrency, seed=SEED, limit=a.limit))


if __name__ == "__main__":
    main()
