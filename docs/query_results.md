# Query results

Made by `python -m nightwatch.queries --markdown docs/query_results.md` on a local database rebuilt from `data/snapshot/` with `python -m nightwatch.snapshot restore` (3 Dec 2026).

## q1_completeness_per_point_per_day

Is each point's hourly record complete? Live, not back-filled, hourly values out of 24. Every point-day from the first to the last stored day is listed, so a day with no data shows 0.

370 rows.

| point | day | live_hours | pct_of_24 |
|---|---|---|---|
| Tashkent | 2026-10-28 | 3 | 12.5 |
| Samarkand | 2026-10-28 | 3 | 12.5 |
| Bukhara | 2026-10-28 | 3 | 12.5 |
| Fergana | 2026-10-28 | 3 | 12.5 |
| Namangan | 2026-10-28 | 3 | 12.5 |
| Andijan | 2026-10-28 | 3 | 12.5 |
| Urgench | 2026-10-28 | 3 | 12.5 |
| Termez | 2026-10-28 | 3 | 12.5 |
| Qarshi | 2026-10-28 | 3 | 12.5 |
| Nukus | 2026-10-28 | 3 | 12.5 |
| Tashkent | 2026-10-29 | 6 | 25.0 |
| Samarkand | 2026-10-29 | 6 | 25.0 |
| Bukhara | 2026-10-29 | 6 | 25.0 |
| Fergana | 2026-10-29 | 6 | 25.0 |
| Namangan | 2026-10-29 | 6 | 25.0 |
| Andijan | 2026-10-29 | 6 | 25.0 |
| Urgench | 2026-10-29 | 6 | 25.0 |
| Termez | 2026-10-29 | 6 | 25.0 |
| Qarshi | 2026-10-29 | 6 | 25.0 |
| Nukus | 2026-10-29 | 6 | 25.0 |
| Tashkent | 2026-10-30 | 5 | 20.8 |
| Samarkand | 2026-10-30 | 5 | 20.8 |
| Bukhara | 2026-10-30 | 5 | 20.8 |
| Fergana | 2026-10-30 | 5 | 20.8 |
| Namangan | 2026-10-30 | 5 | 20.8 |
| Andijan | 2026-10-30 | 5 | 20.8 |
| Urgench | 2026-10-30 | 5 | 20.8 |
| Termez | 2026-10-30 | 5 | 20.8 |
| Qarshi | 2026-10-30 | 5 | 20.8 |
| Nukus | 2026-10-30 | 5 | 20.8 |
| Tashkent | 2026-10-31 | 8 | 33.3 |
| Samarkand | 2026-10-31 | 8 | 33.3 |
| Bukhara | 2026-10-31 | 8 | 33.3 |
| Fergana | 2026-10-31 | 8 | 33.3 |
| Namangan | 2026-10-31 | 8 | 33.3 |
| Andijan | 2026-10-31 | 8 | 33.3 |
| Urgench | 2026-10-31 | 8 | 33.3 |
| Termez | 2026-10-31 | 8 | 33.3 |
| Qarshi | 2026-10-31 | 8 | 33.3 |
| Nukus | 2026-10-31 | 8 | 33.3 |
| Tashkent | 2026-11-01 | 7 | 29.2 |
| Samarkand | 2026-11-01 | 7 | 29.2 |
| Bukhara | 2026-11-01 | 7 | 29.2 |
| Fergana | 2026-11-01 | 7 | 29.2 |
| Namangan | 2026-11-01 | 7 | 29.2 |
| Andijan | 2026-11-01 | 7 | 29.2 |
| Urgench | 2026-11-01 | 7 | 29.2 |
| Termez | 2026-11-01 | 7 | 29.2 |
| Qarshi | 2026-11-01 | 7 | 29.2 |
| Nukus | 2026-11-01 | 7 | 29.2 |
| Tashkent | 2026-11-02 | 3 | 12.5 |
| Samarkand | 2026-11-02 | 3 | 12.5 |
| Bukhara | 2026-11-02 | 3 | 12.5 |
| Fergana | 2026-11-02 | 3 | 12.5 |
| Namangan | 2026-11-02 | 3 | 12.5 |
| Andijan | 2026-11-02 | 3 | 12.5 |
| Urgench | 2026-11-02 | 3 | 12.5 |
| Termez | 2026-11-02 | 3 | 12.5 |
| Qarshi | 2026-11-02 | 3 | 12.5 |
| Nukus | 2026-11-02 | 3 | 12.5 |
| Tashkent | 2026-11-03 | 7 | 29.2 |
| Samarkand | 2026-11-03 | 7 | 29.2 |
| Bukhara | 2026-11-03 | 7 | 29.2 |
| Fergana | 2026-11-03 | 7 | 29.2 |
| Namangan | 2026-11-03 | 7 | 29.2 |
| Andijan | 2026-11-03 | 7 | 29.2 |
| Urgench | 2026-11-03 | 7 | 29.2 |
| Termez | 2026-11-03 | 7 | 29.2 |
| Qarshi | 2026-11-03 | 7 | 29.2 |
| Nukus | 2026-11-03 | 7 | 29.2 |
| Tashkent | 2026-11-04 | 6 | 25.0 |
| Samarkand | 2026-11-04 | 6 | 25.0 |
| Bukhara | 2026-11-04 | 6 | 25.0 |
| Fergana | 2026-11-04 | 6 | 25.0 |
| Namangan | 2026-11-04 | 6 | 25.0 |
| Andijan | 2026-11-04 | 6 | 25.0 |
| Urgench | 2026-11-04 | 6 | 25.0 |
| Termez | 2026-11-04 | 6 | 25.0 |
| Qarshi | 2026-11-04 | 6 | 25.0 |
| Nukus | 2026-11-04 | 6 | 25.0 |
| Tashkent | 2026-11-05 | 4 | 16.7 |
| Samarkand | 2026-11-05 | 4 | 16.7 |
| Bukhara | 2026-11-05 | 4 | 16.7 |
| Fergana | 2026-11-05 | 4 | 16.7 |
| Namangan | 2026-11-05 | 4 | 16.7 |
| Andijan | 2026-11-05 | 4 | 16.7 |
| Urgench | 2026-11-05 | 4 | 16.7 |
| Termez | 2026-11-05 | 4 | 16.7 |
| Qarshi | 2026-11-05 | 4 | 16.7 |
| Nukus | 2026-11-05 | 4 | 16.7 |
| Tashkent | 2026-11-06 | 5 | 20.8 |
| Samarkand | 2026-11-06 | 5 | 20.8 |
| Bukhara | 2026-11-06 | 5 | 20.8 |
| Fergana | 2026-11-06 | 5 | 20.8 |
| Namangan | 2026-11-06 | 5 | 20.8 |
| Andijan | 2026-11-06 | 5 | 20.8 |
| Urgench | 2026-11-06 | 5 | 20.8 |
| Termez | 2026-11-06 | 5 | 20.8 |
| Qarshi | 2026-11-06 | 5 | 20.8 |
| Nukus | 2026-11-06 | 5 | 20.8 |
| Tashkent | 2026-11-07 | 7 | 29.2 |
| Samarkand | 2026-11-07 | 7 | 29.2 |
| Bukhara | 2026-11-07 | 7 | 29.2 |
| Fergana | 2026-11-07 | 7 | 29.2 |
| Namangan | 2026-11-07 | 7 | 29.2 |
| Andijan | 2026-11-07 | 7 | 29.2 |
| Urgench | 2026-11-07 | 7 | 29.2 |
| Termez | 2026-11-07 | 7 | 29.2 |
| Qarshi | 2026-11-07 | 7 | 29.2 |
| Nukus | 2026-11-07 | 7 | 29.2 |
| Tashkent | 2026-11-08 | 7 | 29.2 |
| Samarkand | 2026-11-08 | 7 | 29.2 |
| Bukhara | 2026-11-08 | 7 | 29.2 |
| Fergana | 2026-11-08 | 7 | 29.2 |
| Namangan | 2026-11-08 | 7 | 29.2 |
| Andijan | 2026-11-08 | 7 | 29.2 |
| Urgench | 2026-11-08 | 7 | 29.2 |
| Termez | 2026-11-08 | 7 | 29.2 |
| Qarshi | 2026-11-08 | 7 | 29.2 |
| Nukus | 2026-11-08 | 7 | 29.2 |
| Tashkent | 2026-11-09 | 3 | 12.5 |
| Samarkand | 2026-11-09 | 3 | 12.5 |
| Bukhara | 2026-11-09 | 3 | 12.5 |
| Fergana | 2026-11-09 | 3 | 12.5 |
| Namangan | 2026-11-09 | 3 | 12.5 |
| Andijan | 2026-11-09 | 3 | 12.5 |
| Urgench | 2026-11-09 | 3 | 12.5 |
| Termez | 2026-11-09 | 3 | 12.5 |
| Qarshi | 2026-11-09 | 3 | 12.5 |
| Nukus | 2026-11-09 | 3 | 12.5 |
| Tashkent | 2026-11-10 | 5 | 20.8 |
| Samarkand | 2026-11-10 | 5 | 20.8 |
| Bukhara | 2026-11-10 | 5 | 20.8 |
| Fergana | 2026-11-10 | 5 | 20.8 |
| Namangan | 2026-11-10 | 5 | 20.8 |
| Andijan | 2026-11-10 | 5 | 20.8 |
| Urgench | 2026-11-10 | 5 | 20.8 |
| Termez | 2026-11-10 | 5 | 20.8 |
| Qarshi | 2026-11-10 | 5 | 20.8 |
| Nukus | 2026-11-10 | 5 | 20.8 |
| Tashkent | 2026-11-11 | 18 | 75.0 |
| Samarkand | 2026-11-11 | 18 | 75.0 |
| Bukhara | 2026-11-11 | 18 | 75.0 |
| Fergana | 2026-11-11 | 18 | 75.0 |
| Namangan | 2026-11-11 | 18 | 75.0 |
| Andijan | 2026-11-11 | 18 | 75.0 |
| Urgench | 2026-11-11 | 18 | 75.0 |
| Termez | 2026-11-11 | 18 | 75.0 |
| Qarshi | 2026-11-11 | 18 | 75.0 |
| Nukus | 2026-11-11 | 18 | 75.0 |
| Tashkent | 2026-11-12 | 24 | 100.0 |
| Samarkand | 2026-11-12 | 24 | 100.0 |
| Bukhara | 2026-11-12 | 24 | 100.0 |
| Fergana | 2026-11-12 | 24 | 100.0 |
| Namangan | 2026-11-12 | 24 | 100.0 |
| Andijan | 2026-11-12 | 24 | 100.0 |
| Urgench | 2026-11-12 | 24 | 100.0 |
| Termez | 2026-11-12 | 24 | 100.0 |
| Qarshi | 2026-11-12 | 24 | 100.0 |
| Nukus | 2026-11-12 | 24 | 100.0 |
| Tashkent | 2026-11-13 | 23 | 95.8 |
| Samarkand | 2026-11-13 | 23 | 95.8 |
| Bukhara | 2026-11-13 | 23 | 95.8 |
| Fergana | 2026-11-13 | 23 | 95.8 |
| Namangan | 2026-11-13 | 23 | 95.8 |
| Andijan | 2026-11-13 | 23 | 95.8 |
| Urgench | 2026-11-13 | 23 | 95.8 |
| Termez | 2026-11-13 | 23 | 95.8 |
| Qarshi | 2026-11-13 | 23 | 95.8 |
| Nukus | 2026-11-13 | 23 | 95.8 |
| Tashkent | 2026-11-14 | 24 | 100.0 |
| Samarkand | 2026-11-14 | 24 | 100.0 |
| Bukhara | 2026-11-14 | 24 | 100.0 |
| Fergana | 2026-11-14 | 24 | 100.0 |
| Namangan | 2026-11-14 | 24 | 100.0 |
| Andijan | 2026-11-14 | 24 | 100.0 |
| Urgench | 2026-11-14 | 24 | 100.0 |
| Termez | 2026-11-14 | 24 | 100.0 |
| Qarshi | 2026-11-14 | 24 | 100.0 |
| Nukus | 2026-11-14 | 24 | 100.0 |
| Tashkent | 2026-11-15 | 24 | 100.0 |
| Samarkand | 2026-11-15 | 24 | 100.0 |
| Bukhara | 2026-11-15 | 24 | 100.0 |
| Fergana | 2026-11-15 | 24 | 100.0 |
| Namangan | 2026-11-15 | 24 | 100.0 |
| Andijan | 2026-11-15 | 24 | 100.0 |
| Urgench | 2026-11-15 | 24 | 100.0 |
| Termez | 2026-11-15 | 24 | 100.0 |
| Qarshi | 2026-11-15 | 24 | 100.0 |
| Nukus | 2026-11-15 | 24 | 100.0 |
| Tashkent | 2026-11-16 | 24 | 100.0 |
| Samarkand | 2026-11-16 | 24 | 100.0 |
| Bukhara | 2026-11-16 | 24 | 100.0 |
| Fergana | 2026-11-16 | 24 | 100.0 |
| Namangan | 2026-11-16 | 24 | 100.0 |
| Andijan | 2026-11-16 | 24 | 100.0 |
| Urgench | 2026-11-16 | 24 | 100.0 |
| Termez | 2026-11-16 | 24 | 100.0 |
| Qarshi | 2026-11-16 | 24 | 100.0 |
| Nukus | 2026-11-16 | 24 | 100.0 |
| Tashkent | 2026-11-17 | 24 | 100.0 |
| Samarkand | 2026-11-17 | 24 | 100.0 |
| Bukhara | 2026-11-17 | 24 | 100.0 |
| Fergana | 2026-11-17 | 24 | 100.0 |
| Namangan | 2026-11-17 | 24 | 100.0 |
| Andijan | 2026-11-17 | 24 | 100.0 |
| Urgench | 2026-11-17 | 24 | 100.0 |
| Termez | 2026-11-17 | 24 | 100.0 |
| Qarshi | 2026-11-17 | 24 | 100.0 |
| Nukus | 2026-11-17 | 24 | 100.0 |
| Tashkent | 2026-11-18 | 24 | 100.0 |
| Samarkand | 2026-11-18 | 24 | 100.0 |
| Bukhara | 2026-11-18 | 24 | 100.0 |
| Fergana | 2026-11-18 | 24 | 100.0 |
| Namangan | 2026-11-18 | 24 | 100.0 |
| Andijan | 2026-11-18 | 24 | 100.0 |
| Urgench | 2026-11-18 | 24 | 100.0 |
| Termez | 2026-11-18 | 24 | 100.0 |
| Qarshi | 2026-11-18 | 24 | 100.0 |
| Nukus | 2026-11-18 | 24 | 100.0 |
| Tashkent | 2026-11-19 | 24 | 100.0 |
| Samarkand | 2026-11-19 | 24 | 100.0 |
| Bukhara | 2026-11-19 | 24 | 100.0 |
| Fergana | 2026-11-19 | 24 | 100.0 |
| Namangan | 2026-11-19 | 24 | 100.0 |
| Andijan | 2026-11-19 | 24 | 100.0 |
| Urgench | 2026-11-19 | 24 | 100.0 |
| Termez | 2026-11-19 | 24 | 100.0 |
| Qarshi | 2026-11-19 | 24 | 100.0 |
| Nukus | 2026-11-19 | 24 | 100.0 |
| Tashkent | 2026-11-20 | 24 | 100.0 |
| Samarkand | 2026-11-20 | 24 | 100.0 |
| Bukhara | 2026-11-20 | 24 | 100.0 |
| Fergana | 2026-11-20 | 24 | 100.0 |
| Namangan | 2026-11-20 | 24 | 100.0 |
| Andijan | 2026-11-20 | 24 | 100.0 |
| Urgench | 2026-11-20 | 24 | 100.0 |
| Termez | 2026-11-20 | 24 | 100.0 |
| Qarshi | 2026-11-20 | 24 | 100.0 |
| Nukus | 2026-11-20 | 24 | 100.0 |
| Tashkent | 2026-11-21 | 2 | 8.3 |
| Samarkand | 2026-11-21 | 2 | 8.3 |
| Bukhara | 2026-11-21 | 2 | 8.3 |
| Fergana | 2026-11-21 | 2 | 8.3 |
| Namangan | 2026-11-21 | 2 | 8.3 |
| Andijan | 2026-11-21 | 2 | 8.3 |
| Urgench | 2026-11-21 | 2 | 8.3 |
| Termez | 2026-11-21 | 2 | 8.3 |
| Qarshi | 2026-11-21 | 2 | 8.3 |
| Nukus | 2026-11-21 | 2 | 8.3 |
| Tashkent | 2026-11-22 | 24 | 100.0 |
| Samarkand | 2026-11-22 | 24 | 100.0 |
| Bukhara | 2026-11-22 | 24 | 100.0 |
| Fergana | 2026-11-22 | 24 | 100.0 |
| Namangan | 2026-11-22 | 24 | 100.0 |
| Andijan | 2026-11-22 | 24 | 100.0 |
| Urgench | 2026-11-22 | 24 | 100.0 |
| Termez | 2026-11-22 | 24 | 100.0 |
| Qarshi | 2026-11-22 | 24 | 100.0 |
| Nukus | 2026-11-22 | 24 | 100.0 |
| Tashkent | 2026-11-23 | 24 | 100.0 |
| Samarkand | 2026-11-23 | 24 | 100.0 |
| Bukhara | 2026-11-23 | 24 | 100.0 |
| Fergana | 2026-11-23 | 24 | 100.0 |
| Namangan | 2026-11-23 | 24 | 100.0 |
| Andijan | 2026-11-23 | 24 | 100.0 |
| Urgench | 2026-11-23 | 24 | 100.0 |
| Termez | 2026-11-23 | 24 | 100.0 |
| Qarshi | 2026-11-23 | 24 | 100.0 |
| Nukus | 2026-11-23 | 24 | 100.0 |
| Tashkent | 2026-11-24 | 24 | 100.0 |
| Samarkand | 2026-11-24 | 24 | 100.0 |
| Bukhara | 2026-11-24 | 24 | 100.0 |
| Fergana | 2026-11-24 | 24 | 100.0 |
| Namangan | 2026-11-24 | 24 | 100.0 |
| Andijan | 2026-11-24 | 24 | 100.0 |
| Urgench | 2026-11-24 | 24 | 100.0 |
| Termez | 2026-11-24 | 24 | 100.0 |
| Qarshi | 2026-11-24 | 24 | 100.0 |
| Nukus | 2026-11-24 | 24 | 100.0 |
| Tashkent | 2026-11-25 | 24 | 100.0 |
| Samarkand | 2026-11-25 | 24 | 100.0 |
| Bukhara | 2026-11-25 | 24 | 100.0 |
| Fergana | 2026-11-25 | 24 | 100.0 |
| Namangan | 2026-11-25 | 24 | 100.0 |
| Andijan | 2026-11-25 | 24 | 100.0 |
| Urgench | 2026-11-25 | 24 | 100.0 |
| Termez | 2026-11-25 | 24 | 100.0 |
| Qarshi | 2026-11-25 | 24 | 100.0 |
| Nukus | 2026-11-25 | 24 | 100.0 |
| Tashkent | 2026-11-26 | 24 | 100.0 |
| Samarkand | 2026-11-26 | 24 | 100.0 |
| Bukhara | 2026-11-26 | 24 | 100.0 |
| Fergana | 2026-11-26 | 24 | 100.0 |
| Namangan | 2026-11-26 | 24 | 100.0 |
| Andijan | 2026-11-26 | 24 | 100.0 |
| Urgench | 2026-11-26 | 24 | 100.0 |
| Termez | 2026-11-26 | 24 | 100.0 |
| Qarshi | 2026-11-26 | 24 | 100.0 |
| Nukus | 2026-11-26 | 24 | 100.0 |
| Tashkent | 2026-11-27 | 24 | 100.0 |
| Samarkand | 2026-11-27 | 24 | 100.0 |
| Bukhara | 2026-11-27 | 24 | 100.0 |
| Fergana | 2026-11-27 | 24 | 100.0 |
| Namangan | 2026-11-27 | 24 | 100.0 |
| Andijan | 2026-11-27 | 24 | 100.0 |
| Urgench | 2026-11-27 | 24 | 100.0 |
| Termez | 2026-11-27 | 24 | 100.0 |
| Qarshi | 2026-11-27 | 24 | 100.0 |
| Nukus | 2026-11-27 | 24 | 100.0 |
| Tashkent | 2026-11-28 | 24 | 100.0 |
| Samarkand | 2026-11-28 | 24 | 100.0 |
| Bukhara | 2026-11-28 | 24 | 100.0 |
| Fergana | 2026-11-28 | 24 | 100.0 |
| Namangan | 2026-11-28 | 24 | 100.0 |
| Andijan | 2026-11-28 | 24 | 100.0 |
| Urgench | 2026-11-28 | 24 | 100.0 |
| Termez | 2026-11-28 | 24 | 100.0 |
| Qarshi | 2026-11-28 | 24 | 100.0 |
| Nukus | 2026-11-28 | 24 | 100.0 |
| Tashkent | 2026-11-29 | 24 | 100.0 |
| Samarkand | 2026-11-29 | 24 | 100.0 |
| Bukhara | 2026-11-29 | 24 | 100.0 |
| Fergana | 2026-11-29 | 24 | 100.0 |
| Namangan | 2026-11-29 | 24 | 100.0 |
| Andijan | 2026-11-29 | 24 | 100.0 |
| Urgench | 2026-11-29 | 24 | 100.0 |
| Termez | 2026-11-29 | 24 | 100.0 |
| Qarshi | 2026-11-29 | 24 | 100.0 |
| Nukus | 2026-11-29 | 24 | 100.0 |
| Tashkent | 2026-11-30 | 24 | 100.0 |
| Samarkand | 2026-11-30 | 24 | 100.0 |
| Bukhara | 2026-11-30 | 24 | 100.0 |
| Fergana | 2026-11-30 | 24 | 100.0 |
| Namangan | 2026-11-30 | 24 | 100.0 |
| Andijan | 2026-11-30 | 24 | 100.0 |
| Urgench | 2026-11-30 | 24 | 100.0 |
| Termez | 2026-11-30 | 24 | 100.0 |
| Qarshi | 2026-11-30 | 24 | 100.0 |
| Nukus | 2026-11-30 | 24 | 100.0 |
| Tashkent | 2026-12-01 | 24 | 100.0 |
| Samarkand | 2026-12-01 | 24 | 100.0 |
| Bukhara | 2026-12-01 | 24 | 100.0 |
| Fergana | 2026-12-01 | 24 | 100.0 |
| Namangan | 2026-12-01 | 24 | 100.0 |
| Andijan | 2026-12-01 | 24 | 100.0 |
| Urgench | 2026-12-01 | 24 | 100.0 |
| Termez | 2026-12-01 | 24 | 100.0 |
| Qarshi | 2026-12-01 | 24 | 100.0 |
| Nukus | 2026-12-01 | 24 | 100.0 |
| Tashkent | 2026-12-02 | 24 | 100.0 |
| Samarkand | 2026-12-02 | 24 | 100.0 |
| Bukhara | 2026-12-02 | 24 | 100.0 |
| Fergana | 2026-12-02 | 24 | 100.0 |
| Namangan | 2026-12-02 | 24 | 100.0 |
| Andijan | 2026-12-02 | 24 | 100.0 |
| Urgench | 2026-12-02 | 24 | 100.0 |
| Termez | 2026-12-02 | 24 | 100.0 |
| Qarshi | 2026-12-02 | 24 | 100.0 |
| Nukus | 2026-12-02 | 24 | 100.0 |
| Tashkent | 2026-12-03 | 9 | 37.5 |
| Samarkand | 2026-12-03 | 9 | 37.5 |
| Bukhara | 2026-12-03 | 9 | 37.5 |
| Fergana | 2026-12-03 | 9 | 37.5 |
| Namangan | 2026-12-03 | 9 | 37.5 |
| Andijan | 2026-12-03 | 9 | 37.5 |
| Urgench | 2026-12-03 | 9 | 37.5 |
| Termez | 2026-12-03 | 9 | 37.5 |
| Qarshi | 2026-12-03 | 9 | 37.5 |
| Nukus | 2026-12-03 | 9 | 37.5 |

## q2_missing_schedule_slots_per_day

How many timer slots had no run at all? From the missing-run check (rule missing_run, D011).

17 rows.

| day | missing_slots |
|---|---|
| 2026-10-29 | 45 |
| 2026-10-30 | 46 |
| 2026-10-31 | 45 |
| 2026-11-01 | 45 |
| 2026-11-02 | 48 |
| 2026-11-03 | 46 |
| 2026-11-04 | 46 |
| 2026-11-05 | 47 |
| 2026-11-06 | 46 |
| 2026-11-07 | 45 |
| 2026-11-08 | 45 |
| 2026-11-09 | 48 |
| 2026-11-10 | 46 |
| 2026-11-11 | 14 |
| 2026-11-12 | 1 |
| 2026-11-16 | 1 |
| 2026-11-21 | 49 |

## q3_latest_reading_and_alert_per_point

Per point, the latest reading and the selected model's latest final-evaluation prediction with its alert level (Low > 8 C, Medium 5-8 C, High <= 5 C = alert).

10 rows.

| point | latest_reading_local | temperature_c | night_date | predicted_min_c | alert_level |
|---|---|---|---|---|---|
| Tashkent | 2026-12-03 08:00 | 5.40 | 2026-12-02 | 4.31 | High (alert) |
| Samarkand | 2026-12-03 08:00 | 7.80 | 2026-12-02 | 5.20 | Medium |
| Bukhara | 2026-12-03 08:00 | 1.80 | 2026-12-02 | 3.16 | High (alert) |
| Fergana | 2026-12-03 08:00 | 7.50 | 2026-12-02 | 5.54 | Medium |
| Namangan | 2026-12-03 08:00 | 6.80 | 2026-12-02 | 6.45 | Medium |
| Andijan | 2026-12-03 08:00 | 7.00 | 2026-12-02 | 5.49 | Medium |
| Urgench | 2026-12-03 08:00 | -4.60 | 2026-12-02 | -3.50 | High (alert) |
| Termez | 2026-12-03 08:00 | 9.30 | 2026-12-02 | 9.25 | Low |
| Qarshi | 2026-12-03 08:00 | 6.90 | 2026-12-02 | 7.59 | Medium |
| Nukus | 2026-12-03 08:00 | -5.60 | 2026-12-02 | -5.01 | High (alert) |

## q4_night_minimum_per_location_night

The target of the study: the collected night minimum (20:00-07:00) of every complete location-night, with the provider's forecast minimum and the split.

190 rows.

| night_date | point | target_min_c | provider_forecast_min_c | split |
|---|---|---|---|---|
| 2026-11-12 | Tashkent | 3.10 | 3.10 | train |
| 2026-11-12 | Samarkand | 4.30 | 4.30 | train |
| 2026-11-12 | Bukhara | 0.20 | 0.10 | train |
| 2026-11-12 | Fergana | 5.90 | 5.90 | train |
| 2026-11-12 | Namangan | 3.10 | 3.00 | train |
| 2026-11-12 | Andijan | 5.60 | 5.50 | train |
| 2026-11-12 | Urgench | -3.10 | -1.60 | train |
| 2026-11-12 | Termez | 8.10 | 8.30 | train |
| 2026-11-12 | Qarshi | 6.10 | 6.60 | train |
| 2026-11-12 | Nukus | -3.10 | -1.40 | train |
| 2026-11-13 | Tashkent | 1.70 | 1.80 | train |
| 2026-11-13 | Samarkand | 2.10 | 1.80 | train |
| 2026-11-13 | Bukhara | 3.20 | 2.70 | train |
| 2026-11-13 | Fergana | 2.80 | 3.00 | train |
| 2026-11-13 | Namangan | 3.10 | 2.40 | train |
| 2026-11-13 | Andijan | 2.70 | 1.50 | train |
| 2026-11-13 | Urgench | -1.60 | -0.60 | train |
| 2026-11-13 | Termez | 6.50 | 6.50 | train |
| 2026-11-13 | Qarshi | 3.60 | 3.00 | train |
| 2026-11-13 | Nukus | -1.90 | -0.50 | train |
| 2026-11-14 | Tashkent | 3.20 | 2.50 | train |
| 2026-11-14 | Samarkand | 2.80 | 3.40 | train |
| 2026-11-14 | Bukhara | 4.80 | 4.10 | train |
| 2026-11-14 | Fergana | 3.00 | 3.10 | train |
| 2026-11-14 | Namangan | 1.40 | 1.30 | train |
| 2026-11-14 | Andijan | 1.90 | 1.90 | train |
| 2026-11-14 | Urgench | 3.10 | 3.10 | train |
| 2026-11-14 | Termez | 6.30 | 6.40 | train |
| 2026-11-14 | Qarshi | 3.80 | 4.40 | train |
| 2026-11-14 | Nukus | 1.30 | 2.10 | train |
| 2026-11-15 | Tashkent | 2.50 | 1.80 | train |
| 2026-11-15 | Samarkand | 4.20 | 3.90 | train |
| 2026-11-15 | Bukhara | 5.10 | 5.20 | train |
| 2026-11-15 | Fergana | 2.30 | 3.50 | train |
| 2026-11-15 | Namangan | 1.10 | 2.70 | train |
| 2026-11-15 | Andijan | 0.40 | 0.40 | train |
| 2026-11-15 | Urgench | 1.80 | 2.50 | train |
| 2026-11-15 | Termez | 7.30 | 6.50 | train |
| 2026-11-15 | Qarshi | 4.40 | 4.10 | train |
| 2026-11-15 | Nukus | 1.30 | 1.80 | train |
| 2026-11-16 | Tashkent | 4.50 | 3.90 | train |
| 2026-11-16 | Samarkand | 5.10 | 5.50 | train |
| 2026-11-16 | Bukhara | 9.20 | 8.70 | train |
| 2026-11-16 | Fergana | 2.90 | 3.70 | train |
| 2026-11-16 | Namangan | -0.10 | -0.20 | train |
| 2026-11-16 | Andijan | 0.30 | 0.30 | train |
| 2026-11-16 | Urgench | 8.10 | 7.70 | train |
| 2026-11-16 | Termez | 7.20 | 6.70 | train |
| 2026-11-16 | Qarshi | 7.20 | 6.60 | train |
| 2026-11-16 | Nukus | 5.30 | 5.60 | train |
| 2026-11-17 | Tashkent | 6.60 | 6.20 | train |
| 2026-11-17 | Samarkand | 6.30 | 6.10 | train |
| 2026-11-17 | Bukhara | 6.40 | 6.60 | train |
| 2026-11-17 | Fergana | 4.60 | 4.70 | train |
| 2026-11-17 | Namangan | 3.90 | 2.70 | train |
| 2026-11-17 | Andijan | 2.70 | 2.10 | train |
| 2026-11-17 | Urgench | 3.20 | 3.30 | train |
| 2026-11-17 | Termez | 8.30 | 7.90 | train |
| 2026-11-17 | Qarshi | 5.70 | 6.20 | train |
| 2026-11-17 | Nukus | 0.50 | 1.60 | train |
| 2026-11-18 | Tashkent | 9.90 | 9.90 | train |
| 2026-11-18 | Samarkand | 8.60 | 8.30 | train |
| 2026-11-18 | Bukhara | 8.50 | 8.00 | train |
| 2026-11-18 | Fergana | 4.20 | 5.40 | train |
| 2026-11-18 | Namangan | 5.20 | 5.00 | train |
| 2026-11-18 | Andijan | 1.30 | 1.40 | train |
| 2026-11-18 | Urgench | 5.30 | 6.20 | train |
| 2026-11-18 | Termez | 8.60 | 8.40 | train |
| 2026-11-18 | Qarshi | 8.80 | 9.70 | train |
| 2026-11-18 | Nukus | 4.20 | 5.20 | train |
| 2026-11-19 | Tashkent | 9.40 | 8.30 | train |
| 2026-11-19 | Samarkand | 8.80 | 8.30 | train |
| 2026-11-19 | Bukhara | 8.60 | 7.90 | train |
| 2026-11-19 | Fergana | 6.60 | 5.00 | train |
| 2026-11-19 | Namangan | 5.60 | 5.30 | train |
| 2026-11-19 | Andijan | 5.40 | 4.70 | train |
| 2026-11-19 | Urgench | 7.50 | 8.30 | train |
| 2026-11-19 | Termez | 8.90 | 8.50 | train |
| 2026-11-19 | Qarshi | 9.20 | 8.60 | train |
| 2026-11-19 | Nukus | 7.90 | 8.10 | train |
| 2026-11-22 | Tashkent | 9.10 | 8.60 | train |
| 2026-11-22 | Samarkand | 10.80 | 10.80 | train |
| 2026-11-22 | Bukhara | 16.20 | 15.90 | train |
| 2026-11-22 | Fergana | 6.80 | 7.00 | train |
| 2026-11-22 | Namangan | 3.90 | 3.70 | train |
| 2026-11-22 | Andijan | 3.30 | 3.00 | train |
| 2026-11-22 | Urgench | 12.40 | 10.90 | train |
| 2026-11-22 | Termez | 11.80 | 12.10 | train |
| 2026-11-22 | Qarshi | 17.40 | 17.50 | train |
| 2026-11-22 | Nukus | 9.80 | 8.30 | train |
| 2026-11-23 | Tashkent | 10.50 | 9.50 | train |
| 2026-11-23 | Samarkand | 10.60 | 9.70 | train |
| 2026-11-23 | Bukhara | 8.10 | 9.60 | train |
| 2026-11-23 | Fergana | 7.20 | 8.60 | train |
| 2026-11-23 | Namangan | 7.90 | 7.70 | train |
| 2026-11-23 | Andijan | 6.00 | 5.40 | train |
| 2026-11-23 | Urgench | 6.10 | 5.00 | train |
| 2026-11-23 | Termez | 11.60 | 11.10 | train |
| 2026-11-23 | Qarshi | 11.50 | 10.60 | train |
| 2026-11-23 | Nukus | 3.70 | 3.70 | train |
| 2026-11-24 | Tashkent | 7.00 | 6.70 | train |
| 2026-11-24 | Samarkand | 7.60 | 7.90 | train |
| 2026-11-24 | Bukhara | 8.10 | 8.40 | train |
| 2026-11-24 | Fergana | 7.50 | 6.60 | train |
| 2026-11-24 | Namangan | 8.40 | 7.70 | train |
| 2026-11-24 | Andijan | 5.10 | 4.20 | train |
| 2026-11-24 | Urgench | 7.10 | 7.40 | train |
| 2026-11-24 | Termez | 9.70 | 9.60 | train |
| 2026-11-24 | Qarshi | 8.70 | 8.60 | train |
| 2026-11-24 | Nukus | 7.30 | 7.50 | train |
| 2026-11-25 | Tashkent | 8.10 | 8.20 | train |
| 2026-11-25 | Samarkand | 9.10 | 9.70 | train |
| 2026-11-25 | Bukhara | 14.90 | 14.70 | train |
| 2026-11-25 | Fergana | 8.10 | 8.10 | train |
| 2026-11-25 | Namangan | 5.90 | 6.00 | train |
| 2026-11-25 | Andijan | 5.60 | 6.10 | train |
| 2026-11-25 | Urgench | 10.60 | 10.50 | train |
| 2026-11-25 | Termez | 9.30 | 9.30 | train |
| 2026-11-25 | Qarshi | 17.30 | 17.00 | train |
| 2026-11-25 | Nukus | 5.70 | 5.70 | train |
| 2026-11-26 | Tashkent | 6.50 | 6.60 | train |
| 2026-11-26 | Samarkand | 7.10 | 7.50 | train |
| 2026-11-26 | Bukhara | 6.90 | 7.20 | train |
| 2026-11-26 | Fergana | 7.10 | 6.90 | train |
| 2026-11-26 | Namangan | 7.10 | 7.30 | train |
| 2026-11-26 | Andijan | 7.70 | 7.30 | train |
| 2026-11-26 | Urgench | 0.40 | 1.60 | train |
| 2026-11-26 | Termez | 8.80 | 8.60 | train |
| 2026-11-26 | Qarshi | 7.10 | 6.90 | train |
| 2026-11-26 | Nukus | 0.70 | 1.70 | train |
| 2026-11-27 | Tashkent | 3.00 | 3.10 | train |
| 2026-11-27 | Samarkand | 4.00 | 3.70 | train |
| 2026-11-27 | Bukhara | 3.40 | 3.50 | train |
| 2026-11-27 | Fergana | 5.40 | 5.30 | train |
| 2026-11-27 | Namangan | 5.90 | 5.60 | train |
| 2026-11-27 | Andijan | 5.20 | 4.50 | train |
| 2026-11-27 | Urgench | 1.20 | 1.70 | train |
| 2026-11-27 | Termez | 8.50 | 8.50 | train |
| 2026-11-27 | Qarshi | 4.30 | 4.40 | train |
| 2026-11-27 | Nukus | 3.70 | 4.30 | train |
| 2026-11-28 | Tashkent | 3.80 | 4.20 | test |
| 2026-11-28 | Samarkand | 4.90 | 5.40 | test |
| 2026-11-28 | Bukhara | 4.90 | 5.30 | test |
| 2026-11-28 | Fergana | 5.60 | 5.40 | test |
| 2026-11-28 | Namangan | 4.90 | 5.40 | test |
| 2026-11-28 | Andijan | 5.10 | 5.10 | test |
| 2026-11-28 | Urgench | 3.30 | 3.70 | test |
| 2026-11-28 | Termez | 9.40 | 9.00 | test |
| 2026-11-28 | Qarshi | 7.40 | 7.10 | test |
| 2026-11-28 | Nukus | 3.70 | 3.50 | test |
| 2026-11-29 | Tashkent | 5.80 | 5.60 | test |
| 2026-11-29 | Samarkand | 6.50 | 6.60 | test |
| 2026-11-29 | Bukhara | 4.30 | 4.40 | test |
| 2026-11-29 | Fergana | 5.40 | 6.00 | test |
| 2026-11-29 | Namangan | 3.40 | 4.50 | test |
| 2026-11-29 | Andijan | 4.50 | 4.50 | test |
| 2026-11-29 | Urgench | 2.00 | 2.00 | test |
| 2026-11-29 | Termez | 7.90 | 8.00 | test |
| 2026-11-29 | Qarshi | 7.40 | 6.80 | test |
| 2026-11-29 | Nukus | 2.40 | 2.90 | test |
| 2026-11-30 | Tashkent | 6.50 | 6.80 | test |
| 2026-11-30 | Samarkand | 7.10 | 7.40 | test |
| 2026-11-30 | Bukhara | 7.70 | 7.40 | test |
| 2026-11-30 | Fergana | 6.40 | 6.60 | test |
| 2026-11-30 | Namangan | 6.70 | 6.00 | test |
| 2026-11-30 | Andijan | 5.60 | 5.70 | test |
| 2026-11-30 | Urgench | 4.00 | 3.60 | test |
| 2026-11-30 | Termez | 8.10 | 8.00 | test |
| 2026-11-30 | Qarshi | 9.70 | 9.40 | test |
| 2026-11-30 | Nukus | 2.70 | 2.70 | test |
| 2026-12-01 | Tashkent | 6.90 | 6.10 | test |
| 2026-12-01 | Samarkand | 6.10 | 6.00 | test |
| 2026-12-01 | Bukhara | 3.60 | 3.50 | test |
| 2026-12-01 | Fergana | 8.40 | 7.50 | test |
| 2026-12-01 | Namangan | 8.10 | 8.00 | test |
| 2026-12-01 | Andijan | 7.10 | 7.30 | test |
| 2026-12-01 | Urgench | 1.80 | 1.80 | test |
| 2026-12-01 | Termez | 10.60 | 10.10 | test |
| 2026-12-01 | Qarshi | 5.80 | 6.20 | test |
| 2026-12-01 | Nukus | 0.10 | 0.50 | test |
| 2026-12-02 | Tashkent | 5.00 | 5.90 | test |
| 2026-12-02 | Samarkand | 6.20 | 6.20 | test |
| 2026-12-02 | Bukhara | 2.40 | 2.30 | test |
| 2026-12-02 | Fergana | 7.30 | 8.00 | test |
| 2026-12-02 | Namangan | 6.50 | 6.80 | test |
| 2026-12-02 | Andijan | 6.60 | 6.70 | test |
| 2026-12-02 | Urgench | -4.60 | -3.50 | test |
| 2026-12-02 | Termez | 9.80 | 9.90 | test |
| 2026-12-02 | Qarshi | 7.30 | 7.20 | test |
| 2026-12-02 | Nukus | -5.50 | -4.70 | test |

## q5_cold_nights_per_point

Where do cold nights (collected minimum <= 5 C) happen most? Complete location-nights only.

10 rows.

| point | complete_nights | cold_nights | pct_cold | coldest_c |
|---|---|---|---|---|
| Nukus | 19 | 14 | 73.7 | -5.50 |
| Urgench | 19 | 12 | 63.2 | -4.60 |
| Namangan | 19 | 9 | 47.4 | -0.10 |
| Tashkent | 19 | 8 | 42.1 | 1.70 |
| Bukhara | 19 | 8 | 42.1 | 0.20 |
| Andijan | 19 | 8 | 42.1 | 0.30 |
| Samarkand | 19 | 6 | 31.6 | 2.10 |
| Fergana | 19 | 6 | 31.6 | 2.30 |
| Qarshi | 19 | 4 | 21.1 | 3.60 |
| Termez | 19 | 0 | 0.0 | 6.30 |

## q6_collector_failure_rate_per_day

How reliable was collection? A run fails when it stored no point (points_ok = 0).

37 rows.

| day | runs | failed_runs | failure_pct |
|---|---|---|---|
| 2026-10-28 | 3 | 0 | 0.0 |
| 2026-10-29 | 6 | 0 | 0.0 |
| 2026-10-30 | 5 | 0 | 0.0 |
| 2026-10-31 | 6 | 0 | 0.0 |
| 2026-11-01 | 6 | 0 | 0.0 |
| 2026-11-02 | 3 | 0 | 0.0 |
| 2026-11-03 | 5 | 0 | 0.0 |
| 2026-11-04 | 5 | 0 | 0.0 |
| 2026-11-05 | 4 | 0 | 0.0 |
| 2026-11-06 | 5 | 0 | 0.0 |
| 2026-11-07 | 6 | 0 | 0.0 |
| 2026-11-08 | 6 | 0 | 0.0 |
| 2026-11-09 | 3 | 0 | 0.0 |
| 2026-11-10 | 5 | 0 | 0.0 |
| 2026-11-11 | 41 | 1 | 2.4 |
| 2026-11-12 | 54 | 0 | 0.0 |
| 2026-11-13 | 62 | 20 | 32.3 |
| 2026-11-14 | 71 | 14 | 19.7 |
| 2026-11-15 | 72 | 16 | 22.2 |
| 2026-11-16 | 57 | 2 | 3.5 |
| 2026-11-17 | 55 | 1 | 1.8 |
| 2026-11-18 | 73 | 21 | 28.8 |
| 2026-11-19 | 62 | 6 | 9.7 |
| 2026-11-20 | 70 | 17 | 24.3 |
| 2026-11-21 | 2 | 0 | 0.0 |
| 2026-11-22 | 65 | 11 | 16.9 |
| 2026-11-23 | 57 | 2 | 3.5 |
| 2026-11-24 | 54 | 0 | 0.0 |
| 2026-11-25 | 59 | 4 | 6.8 |
| 2026-11-26 | 65 | 12 | 18.5 |
| 2026-11-27 | 78 | 23 | 29.5 |
| 2026-11-28 | 73 | 20 | 27.4 |
| 2026-11-29 | 59 | 5 | 8.5 |
| 2026-11-30 | 56 | 1 | 1.8 |
| 2026-12-01 | 60 | 9 | 15.0 |
| 2026-12-02 | 69 | 19 | 27.5 |
| 2026-12-03 | 19 | 2 | 10.5 |

## q7_provider_forecast_vs_collected_minimum

How far was the provider's 18:00 forecast minimum from the minimum collected later? Positive bias = the forecast was too warm. Complete location-nights only.

10 rows.

| point | nights | mean_bias_c | mean_abs_diff_c | worst_abs_diff_c |
|---|---|---|---|---|
| Tashkent | 19 | -0.23 | 0.44 | 1.10 |
| Samarkand | 19 | 0.02 | 0.32 | 0.90 |
| Bukhara | 19 | -0.05 | 0.37 | 1.50 |
| Fergana | 19 | 0.15 | 0.56 | 1.60 |
| Namangan | 19 | -0.06 | 0.46 | 1.60 |
| Andijan | 19 | -0.24 | 0.34 | 1.20 |
| Urgench | 19 | 0.26 | 0.63 | 1.50 |
| Termez | 19 | -0.17 | 0.26 | 0.80 |
| Qarshi | 19 | -0.09 | 0.42 | 0.90 |
| Nukus | 19 | 0.46 | 0.64 | 1.70 |
