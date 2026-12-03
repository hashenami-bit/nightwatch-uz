# Data snapshot

Every row the NightWatch UZ collector and pipeline stored in the hosted PostgreSQL database
(Neon), exported once after the data cut-off (D021). One gzip-compressed CSV per table, with a
header row, ordered by primary key. `manifest.json` gives the export time, the row count and the
SHA-256 of every file; `restore` checks both.

- **What:** 1,401 collector runs (28 Oct 06:46 UTC to 3 Dec 03:07 UTC, including failed runs),
  1,195 raw provider answers with their SHA-256, 5,840 live hourly values, 11,950 current-conditions
  blocks, 274,850 provider forecast hours, 350 location-nights (19 complete calendar nights),
  823 data-quality log entries, 4 model runs and 200 final-evaluation predictions.
- **Who collected it:** this project's own collector (`src/nightwatch/collector.py`), run by
  GitHub Actions. No outside dataset was added. Synthetic test data lives in `tests/fixtures` only.
- **Licence:** weather data by [Open-Meteo.com](https://open-meteo.com/), licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which allows sharing with credit.
- **Personal data:** none. `field_reports` is empty.
- **Secrets:** none. The request URLs hold no key (Open-Meteo needs none); the files were scanned
  for connection strings and tokens before they were committed.

Restore it into an empty database with `python -m nightwatch.snapshot restore` (see the main
README, "Rebuild the database from the data snapshot").
