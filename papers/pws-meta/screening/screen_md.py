"""Markdown decision files for the blind validation sample (protocol, section 11b).

validation_sample.py calls make_validation() to write the files; R1 writes one code per record; parse reads them back:
  +        include
  ?        unsure
  -1 … -7  exclude, the digit is the reason (REASONS below); a bare "-" is enough

Template: papers/kratom-use-disorder-prevalence/screening/screen_md.py.
Run: .venv/Scripts/python.exe papers/pws-meta/screening/screen_md.py FILES… \
         --out papers/pws-meta/screening/decisions/validation_R1.csv --expect 200
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent / "search" / "runs"
FILE_SIZE = 100
REASONS = {
    "1": ("review", "обзор, метаанализ, комментарий, руководство без новых данных"),
    "2": ("nonempirical", "доклиника (животные, клетки, молекулы) или PWS-подобный синдром без PWS (Шааф — Ян, дупликация 15q)"),
    "3": ("measure", "нет психиатрических исходов: только гормоны, рост, ожирение, сон, хирургия, генетическая диагностика"),
    "4": ("case", "клинический случай или серия меньше 10 человек; серия, отобранная по психозу"),
    "5": ("selected", "выборка набрана по психиатрическим проблемам: стационар, направления к психиатру, отбор по психозу или поведению"),
    "6": ("offtopic", "не про синдром Прадера — Вилли"),
    "7": ("other", "другое — напишите почему"),
}
HEADER_RE = re.compile(r"^###\s+(\d+)\s*·\s*(R\d{4,5})\b")
DECISION_RE = re.compile(r"^\**\s*Решение\s*:?\s*\**\s*:?\s*(.*)$", re.I)

GUIDE = """**Как размечать.** Под каждой записью есть строка **Решение:** — допишите в неё код, после кода можно оставить заметку.

| Код | Что значит |
| --- | --- |
| `+` | включить: количественное исследование не менее 10 человек с синдромом Прадера — Вилли, где есть или может быть число людей с психозом (психиатрические диагнозы, психическое здоровье, сопутствующие болезни, взрослые, сравнение делеции и mUPD) |
| `?` | не уверен: может подойти, но по аннотации не понять |
| `-` | исключить; причину можно не писать. Если хочется: {reasons} |

Символы `+ ? -` и цифры одинаковы на русской и английской раскладке.

**Что ищем:** долю людей с психотическим заболеванием (или психотическими симптомами) среди людей с PWS, по подтипам. Она часто лежит в таблице диагнозов или сопутствующих болезней, а аннотация о ней молчит. Работа о поведении, психическом здоровье или здоровье взрослых с PWS, где психоз не упомянут, — `?`. Подробно — протокол, §8.
"""


def tidy_types(types: str) -> str:
    """Record types without source prefixes and repeats: "pubmed:Journal Article | openalex:article" -> short list."""
    seen = []
    for part in (types or "").split(" | "):
        for t in part.split(":", 1)[-1].replace("|", ";").split(";"):
            t = t.strip().lower()
            if t and not t.startswith("src=") and t not in seen:
                seen.append(t)
    return ", ".join(seen[:3])


def one_line(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def screening_rows(run: str) -> dict[str, dict]:
    rows = list(csv.DictReader((RUNS / run / "screening.csv").open(encoding="utf-8-sig")))
    return {r["rec_id"]: {**r, "types_plain": tidy_types(r["types"])} for r in rows}


def block(n: int, r: dict) -> str:
    meta = " · ".join(x for x in [str(r.get("year") or ""), one_line(r.get("venue")), r.get("types_plain") or "",
                                  r.get("language") or "", r.get("link") or ""] if x)
    abstract = one_line(r.get("abstract")) or "_Аннотации нет — решайте по названию или ставьте `?`._"
    return "\n".join(["---", "", f"### {n} · {r['rec_id']}", "", f"**{one_line(r.get('title')) or '[без названия]'}**", "",
                      meta, "", abstract, "", "**Решение:** ", ""])


def make_validation(run: str, sample: list[str], out: Path, screener: str = "R1") -> None:
    """Decision files for the blind validation sample (called by validation_sample.py). No AI label is shown."""
    recs = screening_rows(run)
    parts = -(-len(sample) // FILE_SIZE)
    for part, start in enumerate(range(0, len(sample), FILE_SIZE), 1):
        chunk = sample[start:start + FILE_SIZE]
        path = out / f"validation_{screener}_{part:02d}.md"
        if path.exists():
            sys.exit(f"{path} already exists; refusing to overwrite R1's work")
        intro = (f"Записи {start + 1}–{start + len(chunk)} из {len(sample)}. Обе модели уже разметили все записи, их метки "
                 "закоммичены хешами; **здесь меток нет**. В выборке есть и оставленные, и исключённые моделями записи, порядок "
                 "случайный. Достаточно одного символа: `+`, `?` или `-`.")
        reasons = "; ".join(f"`-{d}` {text}" for d, (_, text) in REASONS.items())
        path.write_text(f"# Слепая проверка отбора, часть {part} из {parts}\n\n{intro}\n\n{GUIDE.format(reasons=reasons)}\n"
                        + "\n".join(block(start + i, recs[rid]) for i, rid in enumerate(chunk, 1)), encoding="utf-8", newline="\n")
        print(f"{path}  ({len(chunk)} records)")


def parse_code(raw: str) -> tuple[str, str, str, str]:
    """-> (code, decision, reason, note); decision '' when the code is missing or invalid."""
    text = raw.strip().replace("−", "-").replace("–", "-").replace("—", "-")
    text = re.sub(r"^-\s+(\d)", r"-\1", text)
    head, _, note = text.partition(" ")
    note = note.strip()
    if head in ("+", "?", "-"):
        return head, {"+": "include", "?": "unsure", "-": "exclude"}[head], "", note
    m = re.fullmatch(r"-([1-7])", head)
    if m:
        return head, "exclude", REASONS[m.group(1)][0], note
    return head, "", "", text


def parse_file(path: Path) -> list[dict]:
    rows, cur = [], None
    lines = [x.strip() for x in path.read_text(encoding="utf-8").splitlines()]
    for i, line in enumerate(lines):
        h = HEADER_RE.match(line)
        if h:
            cur = {"file": path.name, "k": int(h.group(1)), "rec_id": h.group(2)}
            continue
        d = DECISION_RE.match(line) if cur else None
        if d:
            raw = d.group(1)
            if not raw.strip():   # the code written on the next line instead
                nxt = next((x for x in lines[i + 1:] if x), "")
                if nxt and not nxt.startswith("---") and not HEADER_RE.match(nxt):
                    raw = nxt
            code, decision, reason, note = parse_code(raw)
            rows.append({**cur, "code": code, "decision": decision, "reason": reason, "note": note})
            cur = None
    return rows


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Read R1's decisions (validation_sample.py writes the files)")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--expect", type=int)
    a = ap.parse_args()
    rows = [r for f in a.files for r in parse_file(Path(f))]
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        with Path(a.out).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["rec_id", "k", "file", "code", "decision", "reason", "note"])
            w.writeheader()
            w.writerows(rows)
    print(f"{len(rows)} records: " + ", ".join(f"{k or 'not decided'} {sum(r['decision'] == k for r in rows)}"
                                               for k in ("include", "unsure", "exclude", "")))
    for r in rows:
        if r["code"] and not r["decision"]:
            print(f"  {r['rec_id']}: cannot read the code {r['code']!r}")
    dup = {r["rec_id"] for r in rows if sum(x["rec_id"] == r["rec_id"] for x in rows) > 1}
    if dup:
        print("  appear twice:", ", ".join(sorted(dup)))
    if a.expect and len(rows) != a.expect:
        print(f"  expected {a.expect} records, found {len(rows)}")


if __name__ == "__main__":
    main()
