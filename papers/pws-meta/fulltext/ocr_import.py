"""Rebuild the text of PDFs without a character map from the OCR words of ocr_pages.ps1 (two-column pages, reading order).

A word belongs to the left or right column by its centre; lines that cross the middle of the page (titles, wide tables) are
kept whole. Rewrites text/<rec_id>.txt and marks the row in retrieval_log.csv ("text by OCR").
Run: .venv/Scripts/python.exe papers/pws-meta/fulltext/ocr_import.py R10812 R11061
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def page_text(f: Path) -> str:
    W = []
    for line in f.read_text(encoding="utf-8").splitlines():
        x, y, w, h, t = line.split("|", 4)
        W.append((int(x), int(y), int(w), int(h), t))
    if not W:
        return ""
    lo, hi = min(w[0] for w in W), max(w[0] + w[2] for w in W)
    mid = (lo + hi) / 2
    rows: list[list] = []   # words on one height
    for w in sorted(W, key=lambda w: w[1] + w[3] / 2):
        c = w[1] + w[3] / 2
        if rows and abs(c - rows[-1][0]) < 9:
            rows[-1][1].append(w)
        else:
            rows.append([c, [w]])
    out, left, right = [], [], []

    def flush():
        out.extend(left + right)
        left.clear()
        right.clear()
    for _, ws in rows:
        ws.sort()
        crosses = any(w[0] < mid - 5 and w[0] + w[2] > mid + 5 for w in ws)
        txt = lambda part: "  ".join(" ".join(g) for g in groups(part))  # noqa: E731
        if crosses:
            flush()
            out.append(txt(ws))
        else:
            a, b = [w for w in ws if w[0] + w[2] / 2 < mid], [w for w in ws if w[0] + w[2] / 2 >= mid]
            if a:
                left.append(txt(a))
            if b:
                right.append(txt(b))
    flush()
    return "\n".join(out)


def groups(ws):
    """Words of a line; a gap wider than 40 px starts a new cell."""
    g, end = [[]], None
    for x, _, w, _, t in ws:
        if end is not None and x - end > 40:
            g.append([])
        g[-1].append(t)
        end = x + w
    return g


def main():
    log = list(csv.DictReader((HERE / "retrieval_log.csv").open(encoding="utf-8-sig")))
    for i in sys.argv[1:]:
        pages = sorted((HERE / "pdf/ocr").glob(f"{i}_*.words"))
        body = "\n".join(f"=== Page {n} ===\n{page_text(p)}" for n, p in enumerate(pages, 1))
        f = HERE / f"text/{i}.txt"
        head = f.read_text(encoding="utf-8").split("\n\n", 1)[0]
        f.write_text(head + "\n\n[Text recognised by OCR: check digits against the PDF.]\n" + body, encoding="utf-8")
        for r in log:
            if r["rec_id"] == i:
                r.update(chars=len(body), title_match="yes" if re.search("prader", body, re.I) else "check")
                r["tried"] = r["tried"].split(" | text by OCR")[0] + " | text by OCR"
        print(i, len(pages), "pages", len(body), "characters")
    with (HERE / "retrieval_log.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(log)


if __name__ == "__main__":
    main()
