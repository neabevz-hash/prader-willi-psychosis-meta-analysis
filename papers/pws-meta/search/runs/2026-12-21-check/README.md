# Check run of the search code (2026-12-21, processed again on 2026-12-22)

Run before freezing the protocol, to test the code, the recall and concept B. Not the final search: the final search runs with the frozen code after the OSF registration.

- `search_log.json` — query strings, record counts and timings per source (`search/search.py`). The run was made in parts: OpenAIRE moved from API v1 to v2, and Scopus was split into publication-year slices because start-based paging stops at 5,000 records. CORE answered every request with HTTP 500 and is absent.
- `dedup_report.json` — de-duplication and removals before screening (`search/dedup.py` of v1.1): 48,536 records → 13,492 unique → 4,304 to screen (192 non-study records, 8,996 outside concept B).
- `recall_seed_set.json` — 16 of 16 (`search/recall.py`); `recall_seed_hard.json` — 15 of 15 (`search/seed_hard.py`).
- Raw exports (`raw/`), `records_unique.jsonl`, `screening.csv` and `screening.ris` stay local (git-ignored); they are reproduced by the scripts.
- The same raw export was processed twice; what changed in de-duplication and concept B is in `deviations.md`.
- Stand test of the screener prompt on 14 records of this run: `screening/stand_test_ids.py`, `screening/llm/stand_test_2026-12-21-check_*.jsonl`.
