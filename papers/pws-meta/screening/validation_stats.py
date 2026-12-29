"""Results of the blind validation sample (protocol, section 11b): R1's labels against the AI rule.

AI rule: full text if at least one pass labelled include or unsure. Reports
- agreement of the two passes on all records (kappa, share of disagreements);
- records R1 would have sent to full text among the double exclusions, with a Clopper-Pearson 95% CI;
- sensitivity, specificity and kappa of the rule against R1, weighted by stratum size, bootstrap 95% CIs;
- whether the escalation applies: at least one double-excluded record that R1 labelled "include".

Run: .venv/Scripts/python.exe papers/pws-meta/screening/validation_stats.py --run YYYY-MM-DD
     .venv/Scripts/python.exe papers/pws-meta/screening/validation_stats.py --self-test
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
from pathlib import Path

from validation_sample import draw, keep, load_passes, strata

HERE = Path(__file__).resolve().parent


def clopper_pearson(x: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Exact binomial CI by bisection."""
    def cdf(k, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))

    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if f(mid) else (mid, hi)
        return (lo + hi) / 2
    return (0.0 if x == 0 else solve(lambda p: 1 - cdf(x - 1, p) >= alpha / 2),
            1.0 if x == n else solve(lambda p: cdf(x, p) <= alpha / 2))


def kappa(tp: float, fp: float, fn: float, tn: float) -> float:
    n = tp + fp + fn + tn
    po = (tp + tn) / n
    pe = ((tp + fp) * (tp + fn) + (fn + tn) * (fp + tn)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def weighted(ex: list[bool], kp: list[bool], n_ex: int, n_kp: int) -> dict[str, float]:
    """ex, kp: R1 'full text' (True/False) in the double-excluded and the kept part of the sample."""
    fn, tn = n_ex * sum(ex) / len(ex), n_ex * (1 - sum(ex) / len(ex))
    tp, fp = n_kp * sum(kp) / len(kp), n_kp * (1 - sum(kp) / len(kp))
    return {"sensitivity": tp / (tp + fn) if tp + fn else float("nan"), "specificity": tn / (tn + fp),
            "kappa": kappa(tp, fp, fn, tn)}


def summary(labels: dict, r1: dict[str, str]) -> dict:
    excluded, kept = strata(labels)
    ids = sorted(labels["sonnet"])
    s, d = ([keep(labels[p][i]["decision"]) for i in ids] for p in ("sonnet", "deepseek"))
    both = sum(x and y for x, y in zip(s, d))
    ex_ids, kp_ids = [i for i in r1 if i in set(excluded)], [i for i in r1 if i in set(kept)]
    ex, kp = [keep(r1[i]) for i in ex_ids], [keep(r1[i]) for i in kp_ids]
    rng = random.Random(1)
    boot = [weighted(rng.choices(ex, k=len(ex)), rng.choices(kp, k=len(kp)), len(excluded), len(kept)) for _ in range(2000)]
    point = weighted(ex, kp, len(excluded), len(kept))

    def pct(key):
        v = sorted(b[key] for b in boot if b[key] == b[key])
        return [round(point[key], 3), round(v[int(0.025 * len(v))], 3), round(v[int(0.975 * len(v)) - 1], 3)]
    lo, hi = clopper_pearson(sum(ex), len(ex))
    clear = [i for i in ex_ids if r1[i] == "include"]
    return {
        "records": len(ids), "double_excluded": len(excluded), "kept": len(kept),
        "passes": {"sonnet_kept": sum(s), "deepseek_kept": sum(d), "disagreements": sum(x != y for x, y in zip(s, d)),
                   "kappa": round(kappa(both, sum(d) - both, sum(s) - both, len(ids) - sum(s) - sum(d) + both), 3)},
        "missed_in_sample": {"n": len(ex), "full_text_for_R1": sum(ex), "clear_include": len(clear), "rec_ids": [i for i, x in zip(ex_ids, ex) if x],
                             "share": round(sum(ex) / len(ex), 4), "ci95": [round(lo, 4), round(hi, 4)],
                             "projected_records": [round(len(excluded) * x) for x in (sum(ex) / len(ex), lo, hi)]},
        "rule_vs_R1_weighted": {k: pct(k) for k in point},
        "escalation_to_third_model": bool(clear)}


def self_test() -> None:
    """2,000 made-up records: 400 kept, 1,600 excluded; R1 disagrees where we say so."""
    ids = [f"R{i:04d}" for i in range(2000)]
    lab = {"sonnet": {i: {"decision": "unsure" if k < 380 else "exclude"} for k, i in enumerate(ids)},
           "deepseek": {i: {"decision": "include" if 20 <= k < 400 else "exclude"} for k, i in enumerate(ids)}}
    ex, kp = strata(lab)
    assert (len(ex), len(kp)) == (1600, 400)
    sample = draw(ex, kp)
    assert len(sample) == len(set(sample)) == 200 and sample == draw(ex, kp) and sum(i in set(ex) for i in sample) == 150
    r1 = {i: "unsure" if i in set(kp) else "exclude" for i in sample}
    a = summary(lab, r1)
    assert a["rule_vs_R1_weighted"]["sensitivity"][0] == 1.0 and not a["escalation_to_third_model"]
    assert a["missed_in_sample"]["ci95"][1] == 0.0243 and a["passes"]["disagreements"] == 40
    miss = [i for i in sample if i in set(ex)][:3]
    b = summary(lab, r1 | {miss[0]: "include", miss[1]: "unsure", miss[2]: "unsure"})
    assert b["escalation_to_third_model"] and b["missed_in_sample"]["full_text_for_R1"] == 3
    assert abs(b["rule_vs_R1_weighted"]["sensitivity"][0] - 400 / (400 + 32)) < 0.001
    print("self-test ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    rows = list(csv.DictReader((HERE / "decisions" / "validation_R1.csv").open(encoding="utf-8-sig")))
    r1 = {r["rec_id"]: r["decision"] for r in rows}
    want = json.loads((HERE / "validation" / a.run / "sample_meta.json").read_text(encoding="utf-8"))["rec_ids_in_display_order"]
    if set(r1) != set(want) or not all(r1.values()):
        raise SystemExit("R1's decisions do not cover the whole sample yet")
    res = summary(load_passes(a.run), r1)
    (HERE / "decisions" / "validation_stats.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
