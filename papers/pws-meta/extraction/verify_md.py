"""Verification files for R1 (protocol, sections 11c and 14): the AI drafts as Markdown, and the parser of R1's corrections.

make  - extraction/verify/verify_R1_NN.md: for every sample the key estimates and key fields with location and quote; for a random
        20% of the samples (seed 20261225) also all other estimates, all other fields and the nine JBI items.
parse - applies R1's corrections and writes extraction/decisions/samples_R1.csv, estimates_R1.csv and corrections_R1.csv.

Key estimates: for every subtype and level the estimate of the whole sample or of all adults (the authors' primary one, else the
largest denominator). The other estimates stay in the data as AI drafts and are listed in one line each.
Template: papers/kratom-use-disorder-prevalence/extraction/verify_md.py.

Run: .venv/Scripts/python.exe papers/pws-meta/extraction/verify_md.py make  --run 2026-12-22 --draft extract_2026-12-25
     .venv/Scripts/python.exe papers/pws-meta/extraction/verify_md.py parse --run 2026-12-22 --draft extract_2026-12-25
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
VERIFY = HERE / "verify"
SEED, SHARE, PER_FILE = 20261225, 0.20, 13
FIRST = 25   # jobs of the first round (2026-12-25); jobs added later (deviations.md, D6) get their own 20% and their own file
KEY = ["sampling_frame", "sampling", "pws_confirmation", "n_total", "n_del", "n_mupd", "n_icd", "n_nondel", "n_other", "n_unknown",
       "age_mean", "age_sd", "age_min", "age_max", "method"]
OTHER = ["pub_status", "language", "country", "region", "data_years", "cohort_name", "design", "response_rate", "adult_sample", "pct_male",
         "pct_gh_treated", "iq_mean", "diagnostic_system", "psychosis_types", "onset_age"]
EST = ["subtype", "age_group", "sex", "level", "method", "time_frame", "author_label", "cases", "n", "derived", "derivation",
       "primary_for_authors", "location", "quote", "note"]
KEY_EST = ["subtype", "level", "method", "time_frame", "cases", "n"]
JBI_Q = {1: "рамка выборки", 2: "способ отбора", 3: "размер выборки", 4: "описание выборки", 5: "охват (пропуски)",
         6: "как определяли случай", 7: "одинаково у всех", 8: "числитель и знаменатель", 9: "отклик"}
SUB = {"all": "вся выборка", "del": "делеция", "mupd": "mUPD", "icd": "дефект импринтинга", "nondel": "не делеция", "other": "другое", "unknown": "подтип неизвестен"}
VERIFIED = {"да", "+", "x", "х", "yes", "ok", "ок"}

HEADER = """# Проверка выписанных цифр, часть {i} из {n}

Черновик заполнил Opus 5.5, у каждого значения есть место и цитата. Вы проверяете **главные числа** каждой выборки: откройте статью и сверьте таблицу «Главные оценки» и строку «Ключевые поля».

- Всё верно: напишите `да` после «Проверено:».
- Есть ошибка: строка в «Правки», по одной на строку, потом тоже `да`.
  - `E2.cases = 7` или `E2.level = L2` — исправить оценку E2;
  - `n_del = 14` или `age_mean = 21.5` — исправить поле;
  - `E3 удалить`;
  - `+ оценка: subtype=del; age_group=all; sex=all; level=L2; method=clinical; time_frame=lifetime; cases=3; n=20; location=Table 2`;
  - `jbi_6 = no`; `выборка удалить: причина`; после `#` — комментарий.
- **«Проверено отдельно»** — что я уже сверил или предлагаю решить. Согласны — ничего писать не нужно.
- **«Проверить всё»** стоит у {full} случайных выборок из {total}: там смотрим все поля и риск смещения. У остальных прочие оценки даны одной строкой, их сверять не обязательно.

**Уровни:** L1 — психотические симптомы без диагноза; L2 — психотическое заболевание (диагноз, интервью, истории болезни с критериями, рассказ близких о диагнозе врача); L2-broad — вместе с биполярным или аффективным расстройством. **NR** — не указано, **NA** — неприменимо.
"""


def clip(t: str, n: int) -> str:
    t = re.sub(r"\s+", " ", t or "").strip().replace("|", "/")
    return t if len(t) <= n else t[: n - 1] + "…"


def num(v: str) -> int | None:
    return int(v) if re.fullmatch(r"\d+", (v or "").strip()) else None


def age_kind(e: dict) -> str:
    a = e["age_group"].strip().lower()
    return "adults" if a.startswith("adult") else "all" if a.startswith("all") else "band"


def key_estimates(ests: list[dict]) -> set[int]:
    groups: dict[tuple, list[int]] = {}
    for k, e in enumerate(ests, 1):
        if e["sex"] == "all":
            groups.setdefault((e["subtype"], e["level"]), []).append(k)
    keep = set()
    for ks in groups.values():
        whole = [k for k in ks if age_kind(ests[k - 1]) != "band"] or ks
        for kind in {age_kind(ests[k - 1]) for k in whole}:
            part = [k for k in whole if age_kind(ests[k - 1]) == kind]
            rank = lambda k: (ests[k - 1]["primary_for_authors"] == "yes", num(ests[k - 1]["n"]) or 0, num(ests[k - 1]["cases"]) or 0)  # noqa: E731
            best = max(part, key=rank)
            keep.add(best)
            if ests[best - 1]["level"] == "L1":   # hallucinations and delusions are separate items of one questionnaire
                keep |= {k for k in part if ests[k - 1]["n"] == ests[best - 1]["n"] and ests[k - 1]["author_label"] != ests[best - 1]["author_label"]}
    return keep


def load(run: str, draft: str):
    recs = {}
    for line in (PAPER / "search" / "runs" / run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        recs[u["rec_id"]] = u
    jobs = json.loads((HERE / "jobs.json").read_text(encoding="utf-8"))
    drafts = {}
    for line in (HERE / "draft" / f"{draft}.jsonl").open(encoding="utf-8"):
        d = json.loads(line)
        drafts[d["conv_id"]] = d["codes"]
    keyed = [(f"{j['study_id']}-{k}", j, s, drafts[j["job_id"]]) for j in jobs for k, s in enumerate(drafts[j["job_id"]]["samples"], 1)]
    full = set()
    for later in (False, True):
        ks = [k for k, j, *_ in keyed if (int(j["study_id"][2:]) > FIRST) == later]
        full |= set(random.Random(SEED).sample(ks, math.ceil(SHARE * len(ks))))
    return recs, keyed, full


def links(i: str, rec: dict) -> str:
    out = [f"[PDF](../../fulltext/pdf/{i}.pdf)"] if (PAPER / f"fulltext/pdf/{i}.pdf").exists() else []
    out.append(f"[текст](../../fulltext/text/{i}.txt)")
    if rec.get("doi"):
        out.append(f"[онлайн](https://doi.org/{rec['doi']})")
    return " · ".join(out)


def render(key: str, j: dict, s: dict, d: dict, recs: dict, full: bool, note: str, edits: str = "") -> list[str]:
    u = recs[j["main"]]
    L = ["---", "", f"### {key} · {u['first_author']} {u['year']} · {j['main']}" + (" · Проверить всё" if full else ""), "", f"**{clip(u['title'], 170)}**", "",
         links(j["main"], u) + (f" · страницы PDF: {', '.join(f'{a}–{b}' for a, b in j['pages'][j['main']])}" if j["pages"].get(j["main"]) else "")]
    for a in j["attached"]:
        L += ["", f"Та же выборка в {a}: {links(a, recs[a])}"]
    if note:
        L += ["", f"> **Проверено отдельно:** {note}"]
    ests, keep = s["estimates"], key_estimates(s["estimates"])
    L += ["", "**Главные оценки**", "", "| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    show = lambda ks: [f"| E{k} | {SUB[e['subtype']]}{'' if e['sex'] == 'all' else ', ' + e['sex']} | {clip(e['age_group'], 30)} | {e['level']} | {e['method']} | {e['time_frame']} | "  # noqa: E731
                       f"**{e['cases']} / {e['n']}**{' (расчёт: ' + clip(e['derivation'], 90) + ')' if e['derived'] == 'yes' else ''} | {clip(e['location'], 60)} | {clip(e['quote'], 200)} |"
                       for k, e in ((k, ests[k - 1]) for k in ks)]
    L += show(sorted(keep))
    rest = [k for k in range(1, len(ests) + 1) if k not in keep]
    if rest and full:
        L += ["", "**Остальные оценки**", "", "| | Группа | Возраст | Уровень | Как | Время | Случаи / n | Где | Цитата |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |", *show(rest)]
    elif rest:
        L += ["", "Прочие оценки: " + "; ".join(f"E{k} {SUB[e['subtype']]}, {e['sex'] if e['sex'] != 'all' else clip(e['age_group'], 22)}, {e['level']}: {e['cases']}/{e['n']}"
                                                 for k, e in ((k, ests[k - 1]) for k in rest)) + "."]
    val = lambda f: f"{f} = **{clip(s[f]['value'], 60)}**" + (f" ({clip(s[f]['loc'], 40)})" if s[f]["loc"] and s[f]["value"] not in ("NR", "NA") else "")  # noqa: E731
    L += ["", "**Ключевые поля:** " + "; ".join(val(f) for f in KEY)]
    if d["consistency_notes"] and not d["consistency_notes"].lower().startswith("none"):
        L += ["", f"Расхождения в самой статье: {clip(d['consistency_notes'], 700)}"]
    if full:
        L += ["", "**Все остальные поля**", ""] + [f"- {f}: {clip(s[f]['value'], 250)}" + (f" — {clip(s[f]['loc'], 60)}: «{clip(s[f]['quote'], 160)}»" if s[f]["quote"] else "") for f in OTHER]
        L += ["", "**Риск смещения (JBI)**", ""] + [f"- jbi_{k}, {JBI_Q[k]}: **{b['rating']}** — {clip(b['reason'], 220)}" for k, b in ((k, s["jbi"][f"jbi_{k}"]) for k in range(1, 10))]
    return L + ["", "Правки:", *(f"- {x}" for x in edits.split("||")), "", "Проверено: ", ""]   # edits: corrections proposed from the PDF, R1 keeps or deletes them


def make(a):
    recs, keyed, full = load(a.run, a.draft)
    notes = {r["job_id"]: (r["note"], r.get("edits") or "") for r in csv.DictReader((HERE / "notes_for_R1.csv").open(encoding="utf-8-sig"))}
    VERIFY.mkdir(exist_ok=True)
    if a.later:   # only the jobs added after the first round, in the next free file
        keyed = [x for x in keyed if int(x[1]["study_id"][2:]) > FIRST]
        full &= {k for k, *_ in keyed}
    elif list(VERIFY.glob("verify_R1_*.md")) and not a.force:
        raise SystemExit("verification files exist; refusing to overwrite R1's work")
    parts = [keyed[k:k + PER_FILE] for k in range(0, len(keyed), PER_FILE)]
    first = 3 if a.later else 1
    for i, part in enumerate(parts, first):
        if a.later and (VERIFY / f"verify_R1_{i:02d}.md").exists() and not a.force:
            raise SystemExit("verification files exist; refusing to overwrite R1's work")
        L = [HEADER.format(i=i, n=first + len(parts) - 1, full=len(full), total=len(keyed))]
        for key, j, s, d in part:
            L += render(key, j, s, d, recs, key in full, *notes.get(j["job_id"], ("", "")))
        (VERIFY / f"verify_R1_{i:02d}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(keyed)} samples in {len(parts)} files; key estimates {sum(len(key_estimates(s['estimates'])) for _, _, s, _ in keyed)} of "
          f"{sum(len(s['estimates']) for _, _, s, _ in keyed)}; all fields: {', '.join(sorted(full))}")


def parse(a):
    recs, keyed, full = load(a.run, a.draft)
    text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(Path(a.dir or VERIFY).glob("verify_R1_*.md")))
    blocks = {m[1]: m[0] for m in re.finditer(r"^### (ST\d{3}-\d+) .*?(?=^---\s*$|\Z)", text, re.S | re.M)}
    S, E, C, problems, open_ = [], [], [], [], []
    conf = HERE / "verify" / "confirmed_in_chat.csv"   # samples R1 confirmed in a message instead of the file
    confirmed = {r["sample"] for r in csv.DictReader(conf.open(encoding="utf-8-sig"))} if conf.exists() else set()
    checked = 0
    for key, j, s, _ in keyed:
        m = re.search(r"^Правки:\s*\n(.*?)^Проверено:(.*?)$", blocks.get(key, ""), re.S | re.M)
        if not m:
            problems.append(f"{key}: block or its last lines not found")
            continue
        done = m[2].strip().lower().rstrip(".!") in VERIFIED or key in confirmed
        if not done:
            open_.append(key)
        fields = {f: s[f]["value"] for f in KEY + OTHER}
        ests = {k: dict(e) for k, e in enumerate(s["estimates"], 1)}
        jbi = {k: s["jbi"][f"jbi_{k}"]["rating"] for k in range(1, 10)}
        kest = key_estimates(s["estimates"])
        checked += len(ests) * len(KEY_EST) + len(KEY) + len(OTHER) + 9 if key in full else len(kest) * len(KEY_EST) + len(KEY)
        dropped, comments, new = "", [], 0
        log = lambda target, f, old, val: C.append({"sample": key, "target": target, "field": f, "ai_value": old, "r1_value": val})  # noqa: E731
        for raw in m[1].splitlines():
            line, _, com = raw.strip().removeprefix("- ").strip().partition("#")
            line = line.strip().strip("`")
            if com.strip():
                comments.append(com.strip())
            if line in ("", "-"):
                continue
            if x := re.match(r"^E(\d+)\s+удалить", line, re.I):
                if int(x[1]) in ests:
                    ests.pop(int(x[1]))
                    log(f"E{x[1]}", "*", "estimate", "deleted")
                else:
                    problems.append(f"{key}: no estimate {line}")
            elif (x := re.match(r"^E(\d+)\.(\w+)\s*=\s*(.*)$", line)) and int(x[1]) in ests and x[2] in EST:
                log(f"E{x[1]}", x[2], ests[int(x[1])][x[2]], x[3].strip())
                ests[int(x[1])][x[2]] = x[3].strip()
            elif x := re.match(r"^\+\s*оценка\s*:\s*(.*)$", line, re.I):
                e = dict.fromkeys(EST, "") | {p.split("=", 1)[0].strip(): p.split("=", 1)[1].strip() for p in x[1].split(";") if "=" in p}
                new += 1
                ests[f"N{new}"] = {f: e[f] for f in EST}
                log("new", "*", "", x[1])
            elif x := re.match(r"^jbi_([1-9])\s*=\s*(yes|no|unclear|NA)\b", line, re.I):
                log(f"jbi_{x[1]}", "rating", jbi[int(x[1])], x[2])
                jbi[int(x[1])] = x[2]
            elif x := re.match(r"^выборка\s+удалить\b[:\s]*(.*)$", line, re.I):
                dropped = x[1].strip() or "R1"
            elif (x := re.match(r"^(\w+)\s*=\s*(.*)$", line)) and x[1] in fields:
                log("sample", x[1], fields[x[1]], x[2].strip())
                fields[x[1]] = x[2].strip()
            else:
                problems.append(f"{key}: cannot read: {raw.strip()}")
        S.append({"sample": key, "study_id": j["study_id"], "job_id": j["job_id"], "label": s["label"], "reports": ";".join([j["main"], *j["attached"]]), **fields,
                  **{f"jbi_{k}": v for k, v in jbi.items()}, "all_fields_checked": "yes" if key in full else "no", "verified": "yes" if done else "no",
                  "dropped": dropped, "r1_comments": " | ".join(comments), "ai_notes": s["notes"]})
        E += [{"sample": key, "est": k if isinstance(k, str) else f"E{k}", "key": "yes" if k in kest or isinstance(k, str) else "no", **{f: e[f] for f in EST}} for k, e in ests.items()]
        for k, e in ests.items():
            c, n = num(e["cases"]), num(e["n"])
            if c is None or n is None or c > n:
                problems.append(f"{key} {k}: cases {e['cases']} / n {e['n']}")
    out = Path(a.out or HERE / "decisions")
    out.mkdir(exist_ok=True, parents=True)
    for name, rows in (("samples_R1.csv", S), ("estimates_R1.csv", E), ("corrections_R1.csv", C)):
        with (out / name).open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["sample", "target", "field", "ai_value", "r1_value"], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(S)} samples, {len(E)} estimates; verified {len(S) - len(open_)}; corrections {len(C)} of {checked} checked values")
    for x in ([f"not verified: {', '.join(open_)}"] if open_ else []) + problems:
        print("  " + x)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("make", "parse"):
        p = sub.add_parser(name)
        p.add_argument("--run", required=True)
        p.add_argument("--draft", required=True)
        p.add_argument("--force", action="store_true")
        p.add_argument("--later", action="store_true", help="make: only the jobs added after the first round")
        p.add_argument("--dir")
        p.add_argument("--out")
    a = ap.parse_args()
    {"make": make, "parse": parse}[a.cmd](a)


if __name__ == "__main__":
    main()
