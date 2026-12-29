"""List of missing reports for R1: open-access copies that only a browser can open, and closed reports worth getting.

Reads retrieval_log.csv and ft_list.csv, asks nothing from the network. Priority: A = at least one model or R1 labelled the
record include, B = unsure with psychosis or psychiatric words in the title or abstract. The other missing reports are
only counted. Writes MANUAL_PDFS.md. Save the PDFs as fulltext/manual/<rec_id>.pdf, then: fetch_oa.py --import-manual.

Run: .venv/Scripts/python.exe papers/pws-meta/fulltext/manual_list.py --run 2026-12-22
"""
import argparse
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS = re.compile(r"psychos[ie]s|psychotic|psychiatr|schizo|bipolar|affective dis|mental (health|illness|disorder)|mortality|natural history|comorbid", re.I)


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    run = ap.parse_args().run
    lab = {r["rec_id"]: r for r in read(HERE / "ft_list.csv")}
    recs = {}
    for line in (HERE.parent / f"search/runs/{run}/records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        if u["rec_id"] in lab:
            recs[u["rec_id"]] = u
    copies = {r["rec_id"] for r in read(HERE / "duplicates.csv")}   # the same title is already there
    miss = [r for r in read(HERE / "retrieval_log.csv") if r["status"] != "retrieved" and r["rec_id"] not in copies]
    groups = {"A": [], "B": []}
    for r in miss:
        i, u = r["rec_id"], recs[r["rec_id"]]
        inc = "include" in (lab[i]["sonnet"], lab[i]["deepseek"], lab[i]["R1_validation"])
        if inc or WORDS.search(u["title"] + " " + (u.get("abstract") or "")):
            groups["A" if inc else "B"].append((not int(r["oa_links"] or 0), -int(re.sub(r"\D", "", str(u["year"] or "")) or 0), i, u))
    out = ["# Статьи, которые не скачались сами", "",
           f"Всего не получено {len(miss)} из {len(lab)}. Ниже только важные: A — {len(groups['A'])}, B — {len(groups['B'])}; остальные {len(miss) - len(groups['A']) - len(groups['B'])} "
           "в списке `retrieval_log.csv`.", "",
           "Сохраните PDF в `papers/pws-meta/fulltext/manual/` под именем из первой колонки, например `R0003.pdf`. **OA** — статья открыта, но сайт пускает только браузер; "
           "**закрыта** — нужна подписка или копия от автора. Можно принести только часть: остальное попадёт в «не получено», это нормально.", ""]
    for g, name in (("A", "A. Модели отметили «подходит»"), ("B", "B. Под вопросом, но в аннотации есть психиатрия")):
        out += [f"## {name} ({len(groups[g])})", "", "| Файл | Год | Название | Доступ | Ссылка |", "| --- | --- | --- | --- | --- |"]
        for closed, _, i, u in sorted(groups[g], key=lambda x: x[:3]):
            title = re.sub(r"<[^>]+>|\s+", " ", u["title"]).replace("|", "/").strip()
            link = f"https://doi.org/{u['doi']}" if u.get("doi") else (u.get("link") or u.get("url") or "нет ссылки")
            out.append(f"| {i}.pdf | {u['year']} | {title[:140]} | {'закрыта' if closed else 'OA'} | {link} |")
        out.append("")
    (HERE / "MANUAL_PDFS.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"missing {len(miss)}; A {len(groups['A'])} (OA {sum(not x[0] for x in groups['A'])}), B {len(groups['B'])} (OA {sum(not x[0] for x in groups['B'])})")


if __name__ == "__main__":
    main()
