"""Full-text decision files in Markdown (protocol, section 11b).

  make  --run 2026-12-22 --name ft_2026-12-23 --part 1     reports proposed as eligible or unclear, with the AI proposal
  blind --run 2026-12-22 --name ft_2026-12-23              a random 30 of the reports proposed as not eligible (seed 20261222),
                                                           without the proposal; made once, after the last full text is in
  parse FILE... --out CSV                                  decisions -> CSV, with a check of every code

In the blind file a script (not a model) shows where psychosis-related words occur in the text; R1 reads the report itself.
Template: papers/kratom-use-disorder-prevalence/fulltext/ft_md.py.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
sys.path.insert(0, str(HERE))
from ft_screen import TERMS  # noqa: E402

SEED, N_BLIND = 20261222, 30   # fixed in the protocol
REASONS = {
    "1": ("E3_no_primary_data", "обзор, комментарий, руководство, протокол без результатов"),
    "2": ("E4_not_pws", "доклиника; синдром, похожий на PWS, без PWS; людей с PWS нет или нет отдельных цифр по ним"),
    "3": ("E2_small_or_case", "случай или серия, меньше 10 человек с PWS, серия по психозу"),
    "4": ("E1_selected_sample", "выборка набрана по психиатрическим или поведенческим проблемам"),
    "5": ("E5_no_psychosis_outcome", "психоз не оценивали: только гормоны, сон, поведение, баллы шкал, другие диагнозы, лекарства без диагноза"),
    "6": ("no_extractable_counts", "психоз оценивали, но нет числа или доли со знаменателем"),
    "7": ("E6_duplicate", "та же выборка с теми же цифрами, что в другом отчёте (напишите в каком)"),
    "9": ("other", "другое — напишите почему"),
}
AI_TO_CODE = {name: f"-{d}" for d, (name, _) in REASONS.items()}
HEADER_RE = re.compile(r"^###\s+(\d+)\s*·\s*(R\d{4,5})\b")
DECISION_RE = re.compile(r"^\**\s*Решение\s*:?\s*\**\s*:?\s*(.*)$", re.I)
AI_RE = re.compile(r"^\**\s*ИИ предлагает\s*:?\s*\**\s*:?\s*(\S+)")
CODES = """| Код | Что значит |
| --- | --- |
{same}| `+` | подходит |
{reasons}
| `?` | не решил: чего не хватает, напишите рядом |
"""
RULE = """**Подходит (`+`), если есть всё:** 1) не меньше 10 человек с PWS; 2) выборка набрана не по психиатрическим проблемам; 3) психоз или психотические симптомы оценивали: диагноз, интервью, истории болезни, анкета с таким разделом или рассказ близких о диагнозе; 4) есть число или доля людей с психозом и знаменатель. Ноль («ни у кого не было») тоже цифра, молчание — нет."""


def one_line(t: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t or "")).replace("|", "/").strip()


def links(rid: str, rec: dict, ret: dict) -> str:
    out = [f"[PDF](../pdf/{rid}.pdf)"] if (HERE / "pdf" / f"{rid}.pdf").exists() else []
    out.append(f"[текст](../text/{rid}.txt)")
    m = re.search(r"PMC\d+", ret.get("url", ""))
    url = f"https://pmc.ncbi.nlm.nih.gov/articles/{m[0]}/" if m else f"https://doi.org/{rec['doi']}" if rec.get("doi") else ret.get("url", "")
    if url.startswith("http"):
        out.append(f"[онлайн]({url})")
    return " · ".join(out)


def head_block(n: int, rid: str, rec: dict, ret: dict) -> list[str]:
    meta = " · ".join(x for x in [str(rec.get("year") or ""), one_line(rec.get("venue"))] if x)
    return ["---", "", f"### {n} · {rid}", "", f"**{one_line(rec['title'])}**", "", f"{meta} · {links(rid, rec, ret)}" if meta else links(rid, rec, ret), ""]


def notes() -> dict[str, str]:
    """Notes of the assistant session for R1: facts checked in the PDF, answers to R1's question marks."""
    f = HERE / "notes_for_R1.csv"
    return {r["rec_id"]: r["note"] for r in csv.DictReader(f.open(encoding="utf-8-sig"))} if f.exists() else {}


def block(n: int, rid: str, rec: dict, ret: dict, c: dict, extra: str = "") -> str:
    code = "+" if c["decision"] == "eligible" else "?" if c["decision"] == "unclear" else AI_TO_CODE.get(c["reason"], "-9")
    L = head_block(n, rid, rec, ret) + [f"**ИИ предлагает:** {code}", "", f"- Выборка: {one_line(c['sample'])}",
                                        f"- n с PWS: {one_line(c['n_pws'])}; подтипы: {one_line(c['subtypes'])}", f"- Как оценивали психоз: {one_line(c['ascertainment'])}"]
    if c["estimates"]:
        L += ["", "| Группа | Что считали | Уровень | Время | Случаи / n | Где | Цитата |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for e in c["estimates"]:
            L.append("| " + " | ".join([one_line(e["group"]), one_line(e["definition"]), e["level"], e["time_frame"],
                                        f"{one_line(e['cases']) or '—'} / {one_line(e['n']) or '—'}" + (f" ({one_line(e['percent'])})" if one_line(e["percent"]) else ""),
                                        one_line(e["location"]), one_line(e["quote"])]) + " |")
        L.append("")
    if one_line(c["possible_duplicate"]):
        L.append(f"- Возможное пересечение: {one_line(c['possible_duplicate'])}")
    if one_line(c["note"]):
        L.append(f"- Заметка ИИ: {one_line(c['note'])}")
    if extra:
        L += ["", f"> **Проверено отдельно:** {extra}"]
    return "\n".join(L + ["", "**Решение:** ", ""])


def blind_block(n: int, rid: str, rec: dict, ret: dict) -> str:
    text = (HERE / "text" / f"{rid}.txt").read_text(encoding="utf-8").split("\n\n", 1)[1]
    hits, spots, last = list(TERMS.finditer(text)), [], -400
    for m in hits:
        if m.start() - last > 300 and len(spots) < 6:
            spots.append(f"- …{one_line(text[max(0, m.start() - 110):m.end() + 110])}…")
            last = m.start()
    L = head_block(n, rid, rec, ret) + [f"Слова о психозе в тексте (нашёл скрипт): {len(hits)}" + (", первые места:" if spots else ""), *([""] + spots if spots else [])]
    return "\n".join(L + ["", "**Решение:** ", ""])


def load(a):
    recs = {}
    for line in (PAPER / "search" / "runs" / a.run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    ret = {r["rec_id"]: r for r in csv.DictReader((HERE / "retrieval_log.csv").open(encoding="utf-8-sig"))}
    props = {}
    for line in (HERE / "llm" / f"{a.name}.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        props[r["conv_id"]] = r["codes"]
    return recs, ret, props


def write(path: Path, text: str, force: bool) -> None:
    path.parent.mkdir(exist_ok=True)
    if path.exists() and not force:
        sys.exit(f"{path} exists; refusing to overwrite R1's work")
    path.write_text(text, encoding="utf-8", newline="\n")


def reason_rows() -> str:
    return "\n".join(f"| `-{d}` | {t} |" for d, (_, t) in REASONS.items())


def make(a) -> None:
    recs, ret, props = load(a)
    seen = {m[2] for f in (HERE / "decisions").glob("ft_R1_[0-9]*.md") if f.name != f"ft_R1_{a.part:02d}.md"
            for m in map(HEADER_RE.match, f.read_text(encoding="utf-8").splitlines()) if m}
    ids = [i for i in props if props[i]["decision"] != "not_eligible" and i not in seen and i not in a.also]
    ids.sort(key=lambda i: (props[i]["decision"] != "eligible", int(i[1:])))
    n_el, n_new, nt = sum(props[i]["decision"] == "eligible" for i in ids), len(ids), notes()
    ids += a.also   # reports R1 has seen before and is asked to decide again; the later part counts
    codes = CODES.format(same="| `=` | согласен с ИИ |\n", reasons=reason_rows())
    text = (f"# Полные тексты, часть {a.part}\n\nОтчётов {len(ids)}: сначала {n_el}, где ИИ предлагает «подходит», потом {n_new - n_el} неясных"
            + (f", в конце {len(a.also)} из прошлой части, по которым появились новые данные" if a.also else "") + ". Предложение ИИ — черновик, решаете вы.\n\n"
            f"{RULE}\n\nДопишите код в строку **Решение:**, после кода можно оставить заметку. Цифры здесь только для проверки, что они есть: выписывать их будем на следующем шаге.\n\n{codes}\n"
            "Уровни: L1 — психотические симптомы (анкеты, без диагноза), L2 — психотическое заболевание (диагноз, интервью, истории болезни, рассказ близких о диагнозе), "
            "L2-broad — психоз вместе с биполярным или аффективным расстройством.\n\n"
            + "\n".join(block(n, i, recs[i], ret[i], props[i], nt.get(i, "")) for n, i in enumerate(ids, 1)))
    write(HERE / "decisions" / f"ft_R1_{a.part:02d}.md", text, a.force)
    print(f"part {a.part}: {len(ids)} reports ({n_el} eligible, {n_new - n_el} unclear, {len(a.also)} again)")


def blind(a) -> None:
    recs, ret, props = load(a)
    decided = {m[2] for f in (HERE / "decisions").glob("ft_R1_[0-9]*.md") for m in map(HEADER_RE.match, f.read_text(encoding="utf-8").splitlines()) if m}
    pool = sorted((i for i in props if props[i]["decision"] == "not_eligible" and i not in decided), key=lambda i: int(i[1:]))
    ids = random.Random(SEED).sample(pool, min(N_BLIND, len(pool)))
    codes = CODES.format(same="", reasons=reason_rows())
    text = (f"# Слепая проверка полных текстов\n\n{len(ids)} случайных отчётов из {len(pool)}, которые ИИ предложил исключить (seed {SEED}). Причина ИИ не показана. "
            f"Откройте статью и решите сами.\n\n{RULE}\n\n{codes}\n" + "\n".join(blind_block(n, i, recs[i], ret[i]) for n, i in enumerate(ids, 1)))
    write(HERE / "decisions" / "ft_R1_blind.md", text, a.force)
    print(f"blind: {len(ids)} of {len(pool)}")


def parse_code(raw: str) -> tuple[str, str, str, str]:
    text = raw.strip().replace("−", "-").replace("–", "-").replace("—", "-")
    text = re.sub(r"^-\s+(\d)", r"-\1", text)
    if not text:
        return "", "", "", ""
    head, _, note = text.partition(" ")
    head = re.sub(r"^([-+=?]?\d?)[.,;:)]+$", r"\1", head)   # "-5." is "-5"
    if head == "+":
        return head, "eligible", "", note.strip()
    if head == "?":
        return head, "undecided", "", note.strip()
    if head == "=":
        return head, "agree", "", note.strip()
    m = re.fullmatch(r"-([1-79])", head)
    if m:
        return head, "not_eligible", REASONS[m.group(1)][0], note.strip()
    return head, "", "", text


def parse(a) -> None:
    rows, problems = [], []
    for f in a.files:
        lines = [x.strip() for x in Path(f).read_text(encoding="utf-8").splitlines()]
        cur = None
        for i, line in enumerate(lines):
            h = HEADER_RE.match(line)
            if h:
                cur = {"file": Path(f).name, "k": int(h.group(1)), "rec_id": h.group(2), "ai_code": ""}
                continue
            if cur is None:
                continue
            m = AI_RE.match(line)
            if m:
                cur["ai_code"] = m.group(1)
                continue
            d = DECISION_RE.match(line)
            if d:
                raw = d.group(1)
                if not raw.strip():
                    nxt = next((x for x in lines[i + 1:] if x), "")
                    if nxt and not nxt.startswith("---") and not HEADER_RE.match(nxt):
                        raw = nxt
                code, decision, reason, note = parse_code(raw)
                if decision == "agree":
                    ai = cur["ai_code"]
                    _, decision, reason, _ = parse_code(ai) if ai else ("", "", "", "")
                    code = f"={ai}"
                    if decision == "undecided":
                        problems.append(f"{cur['rec_id']}: '=' but the AI proposal is unclear — choose a code")
                if not code:
                    problems.append(f"{cur['rec_id']}: no decision")
                elif not decision:
                    problems.append(f"{cur['rec_id']}: cannot read the code {code!r}")
                elif decision == "undecided":
                    problems.append(f"{cur['rec_id']}: still undecided ('?')")
                rows.append({**cur, "code": code, "decision": decision, "reason": reason, "note": note})
                cur = None
    if a.out:
        with Path(a.out).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["rec_id", "k", "file", "code", "decision", "reason", "note", "ai_code"])
            w.writeheader()
            w.writerows(rows)
    counts = {k: sum(1 for r in rows if r["decision"] == k) for k in ("eligible", "not_eligible", "undecided", "")}
    print(f"{len(rows)} reports: eligible {counts['eligible']}, not eligible {counts['not_eligible']}, "
          f"undecided {counts['undecided']}, no code {counts['']}")
    for p in problems[:40]:
        print("  " + p)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("make", "blind"):
        m = sub.add_parser(name)
        m.add_argument("--run", required=True)
        m.add_argument("--name", required=True)
        m.add_argument("--part", type=int, default=1)
        m.add_argument("--force", action="store_true")
        m.add_argument("--also", nargs="*", default=[], help="reports of an earlier part to decide again")
    p = sub.add_parser("parse")
    p.add_argument("files", nargs="+")
    p.add_argument("--out")
    a = ap.parse_args()
    {"make": make, "blind": blind, "parse": parse}[a.cmd](a)


if __name__ == "__main__":
    main()
