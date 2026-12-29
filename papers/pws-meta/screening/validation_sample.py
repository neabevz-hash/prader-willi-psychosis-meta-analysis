"""Blind validation sample for title/abstract screening (protocol, section 11b).

Runs after both AI passes are finished and their SHA-256 files are committed. Draws, with a fixed seed, 150 records that
both passes excluded and 50 records that at least one pass kept, mixes them, and writes
  screening/validation/<run>/sample.csv        record fields only: no AI labels, no stratum;
  screening/validation/<run>/sample_meta.json  seed, stratum sizes, display order (no strata per record);
  screening/validation/<run>/validation_R1_01.md …  the decision files for R1 (screen_md.py).
The strata can be recomputed from the committed label files, so anyone can check that the sample was not hand-picked.

Run: .venv/Scripts/python.exe papers/pws-meta/screening/validation_sample.py --run YYYY-MM-DD
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
from pathlib import Path

import screen_md

HERE = Path(__file__).resolve().parent
SEED = 20261221          # fixed in the protocol
N_EXCLUDED, N_KEPT = 150, 50
FIELDS = ["k", "rec_id", "title", "abstract", "year", "venue", "types_plain", "language", "doi", "link"]


def keep(decision: str) -> bool:
    return decision != "exclude"


def load_passes(run: str) -> dict[str, dict[str, dict]]:
    """Labels of both passes, checked against the committed hashes."""
    out = {}
    for p in ("sonnet", "deepseek"):
        f = HERE / "llm" / f"{run}_{p}.jsonl"
        want = json.loads((f.parent / (f.name + ".sha256")).read_text(encoding="utf-8"))["sha256"]
        if hashlib.sha256(f.read_bytes()).hexdigest() != want:
            raise SystemExit(f"{f.name} does not match its SHA-256 file")
        out[p] = {d["conv_id"]: d["codes"] for d in (json.loads(x) for x in f.open(encoding="utf-8") if x.strip())}
    if set(out["sonnet"]) != set(out["deepseek"]):
        raise SystemExit("the two passes do not cover the same records")
    return out


def strata(labels: dict[str, dict[str, dict]]) -> tuple[list[str], list[str]]:
    ids = sorted(labels["sonnet"])
    kept = [i for i in ids if any(keep(labels[p][i]["decision"]) for p in labels)]
    return sorted(set(ids) - set(kept)), kept


def draw(excluded: list[str], kept: list[str]) -> list[str]:
    rng = random.Random(SEED)
    sample = rng.sample(excluded, min(N_EXCLUDED, len(excluded))) + rng.sample(kept, min(N_KEPT, len(kept)))
    rng.shuffle(sample)
    return sample


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    a = ap.parse_args()
    excluded, kept = strata(load_passes(a.run))
    sample = draw(excluded, kept)
    recs = screen_md.screening_rows(a.run)
    out = HERE / "validation" / a.run
    out.mkdir(parents=True, exist_ok=True)
    with (out / "sample.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows({**recs[i], "k": k} for k, i in enumerate(sample, 1))
    (out / "sample_meta.json").write_text(json.dumps({
        "run": a.run, "seed": SEED, "records": len(excluded) + len(kept), "double_excluded": len(excluded), "kept": len(kept),
        "sampled_from_double_excluded": min(N_EXCLUDED, len(excluded)), "sampled_from_kept": min(N_KEPT, len(kept)),
        "rec_ids_in_display_order": sample}, indent=2) + "\n", encoding="utf-8")
    screen_md.make_validation(a.run, sample, out)


if __name__ == "__main__":
    main()
