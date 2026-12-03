# NightWatch UZ

UDE5014CM Data Science for Developers, Assessment 2 (individual project).

NightWatch UZ collects hourly weather-model values for ten fixed monitored points in
Uzbekistan, predicts the lowest temperature of the coming night from data available at
18:00 (Asia/Tashkent), and shows a general cold-night alert. It does not measure real farm
conditions and it is not a frost warning.

## Status

**Collection finished.** Approved on 28 Oct 2026 by the Module Leader as a small exploratory study
(`docs/approval/2026-10-28-module-leader-approval.md`). Collection ran from 28 Oct 2026 to the data
cut-off: last included night **2 Dec 2026**, final collection **3 Dec 2026 08:15** Asia/Tashkent. The
cut-off was fixed before collection as 30 Nov / 1 Dec (`DECISIONS.md`, D006) and moved once, with the
Module Leader's written approval of 19 Nov 2026, after a scheduler fault lost the first 14 nights
(D013, `docs/approval/2026-11-19-module-leader-cutoff-extension.md`). Result: **19 complete calendar
nights** (minimum 18). The protocol was frozen on 3 Dec (tag `protocol-frozen`) and the final
evaluation run once (D020, `results/final/report.md`). All collected data are in `data/snapshot/`
(D021). The four checkpoint records are in `docs/CHECKPOINTS.md`. See `DECISIONS.md` for every change.

## Evaluation controls (from the approval)

The full rules are in `docs/evaluation_protocol.md`. In short:

- The final result is a **retrospective chronological hold-out evaluation**: the model is chosen after
  collection and its test predictions are made from stored 18:00 snapshots. They were not issued on
  the original evenings.
- While collecting, development analysis uses only the first 13 complete nights. At the cut-off the
  split is computed once, the model is chosen and fitted on training nights only, and the protocol is
  frozen (git tag `protocol-frozen`) before any test result is opened.
- Q1 (model against persistence) is the main comparison; Q2 and Q3 are exploratory. 5–7 test nights
  support exploratory conclusions only. Real calendar dates are kept: missing nights are never closed
  up, and the variance and bootstrap blocks never cross a gap.
- The data cut-off (last included night and final collection time) is fixed before collection starts
  and never moved because of results.
- Coverage of the first three nights is measured and reported. Failed and missing runs are kept.
  Back-filled, manual and synthetic records are kept apart.

## What is built so far

| Part | Where |
|---|---|
| PostgreSQL schema with constraints (proposal v2 section 7 + v3 amendments) | `db/schema.sql` |
| Collector: one request for all ten points, validation, live-window rule, run log, raw payload with SHA-256 | `src/nightwatch/collector.py` |
| Database writes (parameterised SQL, duplicates skipped) | `src/nightwatch/db.py` |
| Command line with an off switch | `src/nightwatch/collect.py` |
| Nights builder: one row per point per night, complete-night rules, coverage report (D010) | `src/nightwatch/nights.py`, `.github/workflows/nights.yml` |
| Missing-run check: the timer's slots compared with `collection_runs` (D011) | `src/nightwatch/slots.py` |
| Modelling: feature table, P0/P1 baselines, ridge (M1) and gradient boosting (M2), time-ordered CV, Diebold–Mariano and block bootstrap (D015) | `src/nightwatch/features.py`, `models.py`, `cv.py`, `stats.py` |
| Development run: CV on the first 13 complete nights only, prints CV MAEs, writes nothing (D015) | `src/nightwatch/develop.py`, `.github/workflows/develop.yml` |
| Hourly schedule (on since 28 Oct, D007) with an external backup timer (D008) | `.github/workflows/collect.yml`, `docs/backup_timer.md` |
| Dashboard (Streamlit) and small API (FastAPI) with the field-report form, provisional model from the first 13 nights only (D018) | `app/dashboard.py`, `src/nightwatch/board.py`, `src/nightwatch/api.py` |
| Final-evaluation script: split, selection on training nights, freeze checks, test predictions once, all results and charts (D019) | `src/nightwatch/final.py` |
| Data snapshot of every stored row, with export and checked restore (D021) | `data/snapshot/`, `src/nightwatch/snapshot.py` |
| Seven stakeholder and monitoring queries with a runner; results on the snapshot (D021) | `db/queries.sql`, `src/nightwatch/queries.py`, `docs/query_results.md` |
| Q2 with the approved within-point method (D022) | `src/nightwatch/q2.py`, `docs/q2_within_point.md` |
| Local PostgreSQL in Docker (optional) | `docker-compose.yml` |
| Tests on every push | `.github/workflows/tests.yml`, `tests/` |

## Run the tests

Needs [uv](https://docs.astral.sh/uv/) and a local PostgreSQL (the database tests create and
drop a database called `nightwatch_test`).

```bash
uv sync
uv run pytest -v
```

Check the live API format without storing anything:

```bash
uv run python -m nightwatch.collect --dry-run
```

Build the nights table and print the coverage report (needs `DATABASE_URL`; `--report-only`
stores nothing):

```bash
uv run python -m nightwatch.nights
```

Compare the timer's slots with the stored runs and log every missing run once:

```bash
uv run python -m nightwatch.slots
```

Cross-validate the models on the development nights only (needs `DATABASE_URL`; reads only the
first 13 complete calendar nights and writes nothing):

```bash
uv run python -m nightwatch.develop
```

## Rebuild the database from the data snapshot

No access to the hosted database is needed. Use any **empty** PostgreSQL database (version 15 or
later; tested on 17, collected on 18). `DATABASE_URL` must be set in the environment: `restore` never
uses `.streamlit/secrets.toml`, which points at the hosted database. `restore` creates the tables from `db/schema.sql`, checks every file against
`data/snapshot/manifest.json`, loads all rows and checks the counts. It refuses a database that
already holds collected data.

With a local PostgreSQL (tested on PostgreSQL 17, macOS):

```bash
createdb nightwatch_local
```

```bash
DATABASE_URL=postgresql:///nightwatch_local uv run python -m nightwatch.snapshot restore
```

Or with Docker instead of a local PostgreSQL (`docker-compose.yml`; not run on the author's
computer, which has no Docker engine; `docker compose down` deletes the data):

```bash
docker compose up -d
```

```bash
DATABASE_URL=postgresql://postgres@localhost:5433/nightwatch uv run python -m nightwatch.snapshot restore
```

Then, with the same `DATABASE_URL`, everything else runs on the restored data: the queries
(`uv run python -m nightwatch.queries`), the coverage report (`uv run python -m nightwatch.nights
--report-only`), the results again from the stored predictions (`uv run python -m nightwatch.final
report`) and the dashboard. The snapshot itself was made with `uv run python -m nightwatch.snapshot
export` (reads only).

## Run the dashboard and the API

Both need `DATABASE_URL`. For the dashboard you can instead put it in `.streamlit/secrets.toml`
as `DATABASE_URL = "..."` (this file is git-ignored; never commit it).

```bash
uv run streamlit run app/dashboard.py
```

```bash
uv run uvicorn nightwatch.api:app --port 8000
```

The API's own documentation is then at http://localhost:8000/docs. To show the page as it was at
another time (for a daytime demo), set for example `NIGHTWATCH_SHOW_TIME=2026-11-27T21:00+05:00`.

## The final evaluation (3 Dec 2026, once only)

Needs `DATABASE_URL` (or `.streamlit/secrets.toml`). Rehearse first; this reads only the first 13
complete nights and writes nothing:

```bash
uv run --frozen python -m nightwatch.final practice
```

On 3 Dec **after 08:30** Tashkent time, in this order (protocol C1, D019). `select` and `evaluate`
show the database and ask you to type `yes`:

```bash
uv run --frozen python -m nightwatch.final select
```

```bash
git add docs/frozen_config.json docs/evaluation_protocol.md && git commit -m "Freeze the protocol (D019)" && git tag protocol-frozen && git push && git push origin protocol-frozen
```

```bash
uv run --frozen python -m nightwatch.final evaluate
```

The results are then in `results/final/` (`report.md`, `results.json`, `tables/`, `figures/`). If
anything stops after the predictions were stored, do not delete them; remake the results with:

```bash
uv run --frozen python -m nightwatch.final report
```

## Timing rules (proposal v3, section 3)

- Cut-off: 18:00 local (13:00 UTC). Only responses **received** by then count for that night.
- Live value for hour H: taken from the earliest valid response received between H and H + 75 minutes.
- Runs at minutes 07 and 37 every hour, plus 17:10, 17:25 and 17:40 local.
- Every run, including failed ones, is written to `collection_runs`.
- Snapshot: the latest response received from 16:00 to 18:00. Night: the 12 hours from 20:00 to 07:00.
  A point's night is complete only with the snapshot, all 12 live night hours, the three daytime
  features and the provider forecast for the 12 hours. A calendar night needs 8 of 10 points.

## Data source and licence

Weather data by [Open-Meteo.com](https://open-meteo.com/), licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Non-commercial use, about 51
requests per day, each covering all ten points.

## AI use

Claude Code is used as development support. See `docs/AI_USE_LOG.md`.
