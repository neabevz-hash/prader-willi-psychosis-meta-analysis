# Final search (2026-12-22)

Run after the OSF registration (https://osf.io/f3cu6, 09:01 UTC) with the code of tag `pws-prereg-v1.2`: 09:13–09:42 UTC, one process per source (`search/merge_parts.py` joins them). Semantic Scholar first answered HTTP 429 and was run again; CORE, down during the check run, answered this time.

- `search_log.json` — query strings, record counts and times per source.
- `dedup_report.json` — 54,744 records → 13,933 unique → 4,511 to screen (170 non-study records, 9,252 outside concept B).
- `recall_seed_set.json` — 16 of 16; `recall_seed_hard.json` — 15 of 15.
- `records_unique.jsonl`, `screening.csv`, `screening.ris` — all unique records and the screening list. Raw exports (`raw/`) stay local until the data release.
