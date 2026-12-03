# Checkpoint records

The four historical checkpoint records asked for in the Module Leader's approval of 28 Oct 2026
(`docs/approval/2026-10-28-module-leader-approval.md`: "include all four historical checkpoint
records in the final submission by the published LMS deadline").

Repository: https://github.com/hashenami-bit/nightwatch-uz

Each record names one exact past commit. That commit was chosen because it already contained the
component, before any later work. The commit itself is not changed by this file: this file was
written on 3 Dec 2026, after the fact, and only points back to it.

| # | Brief (week) | Commit (full hash) | Date (Asia/Tashkent) | Tests at that commit |
|---|---|---|---|---|
| 1 | Data-collection MVP that saves and retrieves a new record (Week 7) | `95fe282a4ffc63b06db059ac7ac40f36acfa547a` | 28 Oct 2026 11:48 | 13 passed |
| 2 | Reliable collection, data quality checks, useful queries, growing real data (Week 8) | `56476245899af072015fb9b505aeb5ac90f998e1` | 19 Nov 2026 09:41 | 34 passed |
| 3 | Reproducible analysis or modelling on data from the system (Week 9) | `7f179481be96da71966d23da3e0db3e69b125102` | 25 Nov 2026 17:22 | 109 passed |
| 4 | Working end-to-end application, dashboard or API (Week 10) | `9f043105f98b7d1b123437462accda2491fdb90c` | 27 Nov 2026 15:49 | 141 passed, 1 warning |

**How the tests were checked (3 Dec 2026).** For each commit: a clean checkout into an empty folder
(`git worktree add --detach <folder> <hash>`), then `uv sync --frozen` and `uv run pytest -q`, with
no `DATABASE_URL` set and a local PostgreSQL 17 for the test database `nightwatch_test` (made up data
only; the tests drop and recreate it). Nothing from later commits was used.

To repeat one:

```bash
git clone https://github.com/hashenami-bit/nightwatch-uz.git cp && cd cp && git checkout <hash>
```

```bash
uv sync --frozen && uv run pytest -q
```

---

## Checkpoint 1 · collection MVP · `95fe282`

- **What runs.** `uv run python -m nightwatch.collect` makes one Open-Meteo call for all 10 fixed
  points, stores the run log, the raw response with its SHA-256, the validated observations and the
  quality log in PostgreSQL (`db/schema.sql`), and reads them back. `--dry-run` checks the format
  and stores nothing.
- **Evidence.** Real collection switched on 28 Oct 2026 06:46 UTC (D007, commit `941b219`); first run
  10/10 points stored. The Module Leader's approval of 28 Oct is in `docs/approval/`.
- **Tests.** Collector logic and database round trip (save a record, read it back) on synthetic data.
- **Stakeholder value.** The farm manager or agronomist (proposal v3) gets a stored, timestamped
  evening snapshot for every point, the input of the next-night minimum prediction.

## Checkpoint 2 · reliable collection and data quality · `5647624`

- **What runs.**
  - `uv run python -m nightwatch.nights` builds one row per point per night and prints the coverage
    report (counts only): which nights are complete under the 12-of-12 rule, and why the others are not.
  - `uv run python -m nightwatch.slots` counts every scheduled slot as data / run-but-no-data / no run,
    and logs each slot with no run once (rule `missing_run`).
  - The collector workflow runs both after every night (03:37 and 04:07 UTC runs), as the Module
    Leader asked on 19 Nov.
- **Useful queries.** The SQL sits inside the Python modules, not in a separate file:
  `nightwatch/nights.py` (live observations in a night window without back-filled rows, the 16:00–18:00
  snapshot from `current_conditions`, provider forecasts) and `nightwatch/slots.py` (runs per
  scheduled slot from `collection_runs`, with and without stored data).
- **Reliability work in this commit's history.** Backup trigger by an external timer (D008), retry
  jobs when the provider times out (D009), the nights builder (D010), the missing-run check (D011),
  the approved cut-off move and the automatic nightly coverage check (D013).
- **Evidence.** First real nights build 18 Nov: 6 complete calendar nights (12–17 Nov), 1,045 slots
  counted (D010, D011). On 19 Nov: 7 complete nights.
- **Stakeholder value.** Shows, every morning, whether last night's data can be trusted, so lost
  nights are reported honestly instead of being silently filled in.

## Checkpoint 3 · analysis and modelling · `7f17948`

- **What runs.** `uv run python -m nightwatch.develop` reads only the first 13 complete nights
  (protocol C1) and runs the baselines P0 and P1, ridge (M1) and gradient boosting (M2) with
  expanding-window cross-validation, the HLN-modified Diebold–Mariano test with gap-aware
  Newey–West, the block bootstrap, cold-night alert scores, robustness checks, residual checks and
  the report charts. It prints counts and cross-validation scores only and writes nothing.
- **Evidence.** First development run on the real data recorded in D015; alerts and robustness D016;
  charts, R² and residual checks D017.
- **Stakeholder value.** Tells the farm manager whether a simple model predicts the night minimum
  and the ≤ 5 °C cold-night alert better than "tonight = last night".

## Checkpoint 4 · end-to-end app · `9f04310`

- **What runs.**
  - Dashboard: `uv run streamlit run app/dashboard.py`. For each point it shows the predicted night
    minimum with a range and its Low / Medium / High category, the provider forecast, a data-health
    panel, and a field-report form whose new record appears on the page.
  - API: `uv run uvicorn nightwatch.api:app --port 8000`.
  - Both read `DATABASE_URL` or the git-ignored `.streamlit/secrets.toml`. `NIGHTWATCH_SHOW_TIME`
    gives a demo mode that writes nothing.
- **Evidence.** D018. This commit is the dashboard commit `b43930f` plus a fix that makes the
  workflow jobs install only their own packages (`uv run --no-sync`), so the collector kept working.
- **Stakeholder value.** From 18:10 the farm manager opens one page and sees which points may go
  below 5 °C tonight, as an extra input for the evening decision. The page says these are
  weather-model values for fixed points, not farm measurements and not a frost warning.

---

## Known limits of these records (stated openly)

- The four commits were not uploaded to the LMS at Weeks 7–10. They are named here, in the final
  submission, as the approval email of 28 Oct asks.
- Checkpoint 2's "useful queries" are SQL statements inside `nights.py` and `slots.py`; there is no
  separate `.sql` query file at that commit.
- The database tests need a local PostgreSQL. Without one they are skipped, not failed (they printed
  "PostgreSQL not available"). The counts above are with PostgreSQL running.
