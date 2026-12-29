"""Build the OSF registration package for protocol v1.2 -> registration/osf_package/ (git-ignored).

    .venv/Scripts/python.exe papers/pws-meta/registration/make_osf_package.py

Output:
  Rekhert_pws_psychosis_protocol_v1.2.pdf   the protocol (pandoc -> docx -> LibreOffice -> PDF)
  pws-prereg-v1.2.zip                       protocol, forms, search and screening code, AI screener prompt, logs,
                                            README and SHA-256 manifest, in the repository's folder layout
  llm_screener_prompt.md, extraction_codebook.md   loose copies for the two file fields of the OSF form
Files are taken from the commit tagged pws-prereg-v1.2 (git show), so the package matches the tag byte for byte.
Copied from papers/kratom-use-disorder-prevalence/registration/make_osf_package.py.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
sys.path.insert(0, str(ROOT / "harness"))
from llmaudit.msbuild import make_reference_docx, to_docx  # noqa: E402

OUT = HERE / "osf_package"
TAG = "pws-prereg-v1.2"
P = "papers/pws-meta/"
RUN = P + "search/runs/2026-12-21-check/"
FILES = [
    P + "protocol.md",
    P + "deviations.md",
    P + "forms/extraction_codebook.md",
    P + "forms/rob_jbi.md",
    P + "analysis/model_check.R",
    P + "novelty/novelty.md",
    P + "registration/references.md",
    P + "search/search.py",
    P + "search/dedup.py",
    P + "search/recall.py",
    P + "search/seed_set.py",
    P + "search/seed_set.csv",
    P + "search/seed_hard.py",
    RUN + "README.md",
    RUN + "search_log.json",
    RUN + "dedup_report.json",
    RUN + "recall_seed_set.json",
    RUN + "recall_seed_hard.json",
    P + "screening/llm_screener_prompt.md",
    P + "screening/llm_screen.py",
    P + "screening/validation_sample.py",
    P + "screening/validation_stats.py",
    P + "screening/pilot_deepseek/report.md",
    P + "screening/pilot_deepseek/results.json",
    P + "screening/screen_md.py",
    P + "screening/stand_test_ids.py",
    P + "screening/llm/stand_test_2026-12-21-check_opus.jsonl",
    P + "screening/llm/stand_test_2026-12-21-check_sonnet.jsonl",
    P + "screening/llm/stand_test_2026-12-21-check_deepseek.jsonl",
    "harness/llmaudit/__init__.py",
    "harness/llmaudit/env.py",
    "harness/llmaudit/judge.py",
    "harness/llmaudit/judge_api.py",
    "harness/llmaudit/openrouter.py",
]

README = """# Psychotic illness in Prader-Willi syndrome: registration package (protocol v1.2)

Martin Rekhert, Turan University, Almaty, Kazakhstan. ORCID 0009-0001-2402-2031. mrexert@gmail.com

Protocol v1.2 frozen before the final search and before any screening.
Git tag `{tag}`, commit `{commit}`.

## Contents

- `Rekhert_pws_psychosis_protocol_v1.2.pdf` (outside the zip) and `papers/pws-meta/protocol.md`: the protocol (PRISMA-P 2015); `registration/references.md`: its reference list, built from Crossref.
- `papers/pws-meta/forms/`: extraction codebook (two linked tables), risk-of-bias rules (JBI checklist for prevalence studies).
- `papers/pws-meta/analysis/model_check.R`: check that the planned models run, on invented numbers.
- `papers/pws-meta/novelty/novelty.md`: the novelty check (competing reviews and registrations, the JPR special issue, 2026-12-21).
- `papers/pws-meta/search/`:
  - `search.py`: automated searches (PubMed, Europe PMC, OpenAlex incl. non-English terms, Semantic Scholar, Scopus, Crossref, DataCite, OpenAIRE, CORE, citation search of seven syntheses);
  - `dedup.py`: de-duplication, removal of non-study records, concept B, and the screening list;
  - `recall.py`, `seed_set.py`, `seed_set.csv`, `seed_hard.py`: recall on two sets (16 and 15 studies);
  - `runs/2026-12-21-check/`: check run of the search code: log, de-duplication report, recall.
- `papers/pws-meta/screening/`:
  - `llm_screener_prompt.md`: the AI screener's prompt and JSON schema, frozen with the protocol;
  - `llm_screen.py`: its runner (Claude Sonnet 5.5 and DeepSeek V4.1 Flash; Claude Opus 5.5 for the escalation);
  - `validation_sample.py`, `validation_stats.py`, `screen_md.py`: the blind validation sample (200 records, seed 20261221), its statistics and the Markdown decision files;
  - `pilot_deepseek/`: report and numbers of the DeepSeek pilot;
  - `stand_test_ids.py`, `llm/stand_test_2026-12-21-check_*.jsonl`: stand test of the prompt on chosen records with all three models.
- `harness/llmaudit/`: the runners used by `llm_screen.py` (headless Claude Code and OpenRouter).
- `papers/pws-meta/deviations.md`: what changed from the unregistered v1.0 and v1.1, and the log of changes after registration (empty at registration).
- `MANIFEST.sha256`: SHA-256 of every file in this package.

## Reproducing

Python 3.12 with httpx and lxml; Claude Code CLI for the AI screener. Keys go into `.env` at the repository root: `OPENALEX_API_KEY`, `CORE_API_KEY`, `ELSEVIER_API_KEY` (Scopus), `CLAUDE_CODE_OAUTH_TOKEN`, `OPENROUTER_API_KEY`.

    python papers/pws-meta/search/search.py --date YYYY-MM-DD
    python papers/pws-meta/search/dedup.py --date YYYY-MM-DD
    python papers/pws-meta/search/recall.py --date YYYY-MM-DD
    python papers/pws-meta/search/seed_hard.py --date YYYY-MM-DD
    python papers/pws-meta/screening/llm_screen.py --run YYYY-MM-DD --pass sonnet
    python papers/pws-meta/screening/llm_screen.py --run YYYY-MM-DD --pass deepseek
    python papers/pws-meta/screening/validation_sample.py --run YYYY-MM-DD
    python papers/pws-meta/screening/validation_stats.py --run YYYY-MM-DD

Raw search exports are not included: the databases change, so a re-run reproduces the procedure, not the exact records. The raw exports of the final search will be archived with the data release.
"""


def blob(path: str, rev: str | None) -> bytes:
    """File content as committed at rev (byte-identical to the tag), or from the working tree without a tag."""
    if rev:
        return subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, check=True).stdout
    return (ROOT / path).read_bytes()


def blank_before_lists(md: str) -> str:
    """pandoc reads a list only after a blank line; the protocol often starts one right under a paragraph."""
    item = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")
    out: list[str] = []
    for line in md.splitlines():
        if item.match(line) and out and out[-1].strip() and not item.match(out[-1]):
            out.append("")
        out.append(line)
    return "\n".join(out) + "\n"


def protocol_pdf(rev: str | None) -> Path:
    ref = make_reference_docx(OUT / "_reference.docx", double=False)
    md = blank_before_lists(blob(P + "protocol.md", rev).decode("utf-8"))
    docx = to_docx(md, OUT / "protocol_v1.2.docx", ref, PAPER)
    soffice = Path(r"C:\Program Files\LibreOffice\program\soffice.exe")
    subprocess.run([str(soffice), "--headless", "--convert-to", "pdf", "--outdir", str(OUT), str(docx)],
                   check=True, capture_output=True)
    pdf = OUT / "Rekhert_pws_psychosis_protocol_v1.2.pdf"
    (OUT / "protocol_v1.2.pdf").replace(pdf)
    for tmp in (docx, ref):
        tmp.unlink()
    return pdf


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    tagged = subprocess.run(["git", "rev-list", "-n", "1", TAG], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "--"] + FILES, cwd=ROOT, capture_output=True, text=True).stdout.strip()
    rev = tagged or None
    if not tagged:
        print(f"WARNING: no tag {TAG}; packing the working tree (draft only)", file=sys.stderr)
    elif tagged != commit or dirty:
        print(f"note: HEAD {commit[:10]} differs from the tag {tagged[:10]}; packing the tagged files", file=sys.stderr)
    pdf = protocol_pdf(rev)
    readme = README.format(tag=TAG, commit=tagged or commit + " (working tree, untagged)")
    files = {f: blob(f, rev) for f in FILES}
    manifest = [f"{hashlib.sha256(b).hexdigest()}  {f}" for f, b in files.items()]
    manifest.append(f"{hashlib.sha256(readme.encode('utf-8')).hexdigest()}  README.md")
    with zipfile.ZipFile(OUT / f"{TAG}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("README.md", readme)
        for f, b in files.items():
            z.writestr(f, b)
        z.writestr("MANIFEST.sha256", "\n".join(manifest) + "\n")
    for f in (P + "screening/llm_screener_prompt.md", P + "forms/extraction_codebook.md"):
        (OUT / Path(f).name).write_bytes(files[f])
    print(f"{OUT}:")
    for p in sorted(OUT.iterdir()):
        print(f"  {p.name}  {p.stat().st_size:,} bytes")
    print(f"zip sha256: {hashlib.sha256((OUT / f'{TAG}.zip').read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
