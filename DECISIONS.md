# Decision records

Each record: date, decision, reason, and the approval it depends on.

## D001 · 2026-10-22 · Scope follows proposal v2 plus v3 amended sections

- Proposal v2 sent 21 Oct 2026; Module Leader decision 21–22 Oct: Revisions required (3 points).
- Proposal v3 (amended sections) drafted 22 Oct 2026 but not sent then. Updated 28 Oct 2026 for the later
  start: minimum target 18 complete calendar nights (aim 24+), no separate validation
  split (test = last k = max(5, round(0.2N)) nights, selection by 4 × 2-night expanding-window CV inside
  training), three daytime features (07–16 max, 00–07 min, 12–16 mean cloud cover; live values received
  before 18:00 only). File: `../CW2 Proposals/4 - UDE5014CM CW2 - Proposal v3 (amended sections) - 28 Oct.docx`.
- The same file has a section B that aligns the untouched v2 text: O3 uses MAE (RMSE second), ~51 calls/day,
  forecast retrieval time, min 18 nights, no validation split, LO5 wording (Diebold–Mariano), and the 16:00/20:00
  cut-off robustness check replaced by an ablation without the daytime features.
- Sent on 28 Oct 2026 as one complete document that merges v2 and all v3 changes:
  `../CW2 Proposals/5 - UDE5014CM CW2 - Project Proposal v3 (complete) - 28 Oct.docx`.
  **Approved on 28 Oct 2026, see D005.**

## D002 · 2026-10-22 · Real collection stays off until written approval

- The collector refuses to run unless `COLLECTION_ENABLED=true`, and the GitHub schedule is commented out.
- Reason: the proposal and the Module Leader's email say assessed collection starts only after approval.
- Before approval: synthetic test data only, plus format checks with `--dry-run` that store nothing.
- Approval arrived 28 Oct 2026 (D005). Collection is switched on only after the data cut-off is recorded (D006).

## D003 · 2026-10-22 · Implementation details inside the accepted design

- Extra tables `raw_responses` (raw JSON + SHA-256, for provenance) and `current_conditions`
  (the current-conditions block used for the 18:00 feature snapshot). No change to scope.
- One request covers all ten points; times are requested in UTC as Unix time to avoid time-zone parsing errors.
- The collector uses psycopg directly; SQLAlchemy and pandas come in with the analysis pipeline.
- Python 3.12 managed with uv; the lock file `uv.lock` pins every version.

## D004 · 2026-10-28 · Collector asks for 4 past hours

- `PAST_HOURS` 2 → 4 so the snapshot response holds the hours needed for the 3-hour trend feature.
  Only live and forecast values are stored as rows; the extra hours stay in the raw JSON payload.
- pytest now also adds `src` to the path, because macOS can mark the editable `.pth` file hidden and Python skips it.

## D005 · 2026-10-28 · Module Leader approval: Approved

- Decision: **Approved**, by University email from Sanjar Bekov on 28 Oct 2026, for the complete proposal v3.
- Approved as a small exploratory study; minimum 18 complete calendar nights, aim 24 or more.
- Exact wording: `docs/approval/2026-10-28-module-leader-approval.md`. The original email stays in the
  University mailbox and is cited in the Checkpoint 1 evidence.
- His four implementation requirements are recorded as controls in `docs/evaluation_protocol.md`
  (sections C1–C4) and summarised in the README. No further proposal rewrite is required.
- Follow-up in the code, done the same day: the `nights` table allows only `train` or `test` splits and
  holds the three daytime features; a complete night must have all three.

## D006 · 2026-10-28 · Data cut-off fixed: last night 30 Nov, collection ends 1 Dec 08:15

- Required by approval point 3: record the last included night and the final collection time
  **before** assessed collection starts, and never move them because of results.
- **Last included night:** 30 November 2026 (20:00 on 30 Nov to 07:00 on 1 Dec, Asia/Tashkent).
- **Final collection time:** 1 December 2026, 08:15 Asia/Tashkent (03:15 UTC). The collector is
  switched off after this time; later responses are never used.
- Checked against the published LMS deadline for the final report: **14 December 2026**. This leaves
  13 days for the frozen protocol, final predictions, reproducibility checks, the report and viva
  preparation. 30 Nov is 4 days after the internal 26 Nov target ("a few days later", approval point 3).
  A later date (last night 4 Dec) was considered and rejected because it would leave only 9 days.
- **First counted night:** the first night D whose whole day D was collected (the daytime features need
  values from 00:00 on D). Expected 29 Oct 2026 if the collector is switched on during 28 Oct; recorded
  in this file when collection starts.
- **Expected split counts** (k = max(5, round(0.2 × N))): from 29 Oct there are 33 calendar nights.
  At 90% about N = 30 → 24 training / 6 test; at 70% about N = 23 → 18 training / 5 test. The minimum of
  18 complete nights is reached even at about 55% completeness.
- **Changed on 19 Nov 2026 with the Module Leader's written approval: see D013.** The dates above are
  the original ones and are kept here as the record.

## D007 · 2026-10-28 · Assessed collection switched on

- Hosted database: Neon PostgreSQL (free plan, AWS US East 2). Its connection string is only in the
  GitHub secret `DATABASE_URL`; the repository variable `COLLECTION_ENABLED` is `true`.
- Schedule switched on in commit 941b219 (`.github/workflows/collect.yml`). Manual runs are stored
  with trigger `manual`, scheduled runs with `schedule`.
- **First real run:** 28 Oct 2026 06:46 UTC (11:46 Tashkent), manual, GitHub run 40645825467:
  HTTP 200, 10 of 10 points stored, database run_id 1. The whole job took 22 seconds (1 billed minute).
- **First counted night: 29 Oct 2026**, the first night whose whole day is collected (D006).
- Actions minutes: about 51 runs × 1 minute per day ≈ 1,530 of the 2,000 free minutes per month.
  (This estimate left out the retry jobs and the backup runs; the minutes ran out on 20 Nov, see D014.)
  Checked again after the first full day.
- Next check: coverage of the first three nights (29, 30, 31 Oct), reported at Checkpoint 1.

## D008 · 2026-11-10 · GitHub's schedule dropped most runs; external backup timer added

- **What happened.** Checked on 10 Nov 2026: GitHub started only 65 scheduled runs between 28 Oct and
  10 Nov (4 to 6 per day) instead of about 51 per day. Every run that started succeeded (HTTP 200,
  10 of 10 points). The gaps between runs were 2 to 11 hours (median about 4.4 hours).
- **Effect on the data (estimated from the GitHub run times; exact figures come from
  `collection_runs`).** Nights 29 Oct to 9 Nov have 2 to 6 of the 12 live night hours, and only two
  days (31 Oct, 4 Nov) have a response in the 16:00–18:00 snapshot window. **None of these 12 nights
  is a complete night.** The night of 10 Nov cannot be complete either: its morning hours (00–07)
  were already missed. The stored rows are kept, not deleted, and are reported as incomplete nights.
- **Coverage of the first three nights (approval point 4):** 29 Oct 4/12, 30 Oct 6/12, 31 Oct 4/12
  night hours. The 90% planning assumption was wrong for GitHub's schedule.
- **The check was late.** D007 said coverage would be checked after the first full day. It was first
  checked on 10 Nov. This is reported as it is.
- **Change.** An external timer (cron-job.org) starts the same workflow through `workflow_dispatch`
  at the same slots (:07, :37 and 12:10, 12:25, 12:40 UTC). These runs are stored with trigger
  `backup`, a value the schema and the protocol (C4, "any backup trigger") already had. GitHub's own
  schedule stays on as a second chance. Settings: `docs/backup_timer.md`. The access token is not in
  the repository.
- **Not changed:** the collector code, the 12-of-12 rule, the live window of 75 minutes, the snapshot
  rule, the split rule and the data cut-off (D006). Nothing is back-filled from the provider's
  archive to repair the lost nights.
- **What is still possible (written 10 Nov).** First possible complete night: 11 Nov (needs the timer
  running before 00:00 on 11 Nov, Tashkent). Nights 11 to 30 Nov = 20 calendar nights; the approved
  minimum is 18. At most two more nights may be lost. To be reported to the Module Leader.
- **Update 11 Nov.** The external timer was not set up on 10 Nov. GitHub's schedule ran four times
  between 10 Nov 06:00 UTC and 11 Nov 03:00 UTC, so the morning hours of 11 Nov (00–07 Tashkent) were
  missed and **the night of 11 Nov cannot be complete either**. First possible complete night:
  **12 Nov**. Nights 12 to 30 Nov = 19 calendar nights; the approved minimum is 18, so at most one
  more night may be lost.
- Actions minutes: about 51 backup runs + about 5 GitHub runs per day ≈ 56 minutes per day.
- **External timer switched on: 11 Nov 2026.** First `backup` run from the timer: 03:15 UTC
  (08:15 Tashkent, a test signal, GitHub run 42951489273, database run_id 72). First automatic slot:
  03:37 UTC (08:37 Tashkent, GitHub run 42953936242, run_id 74). Two jobs: `nightwatch hourly` and
  `nightwatch snapshot` (`docs/backup_timer.md`).
- **First 25 hours of the timer** (checked 12 Nov 05:08 UTC, from the GitHub run list; exact figures
  come from `collection_runs`): 55 slots, 55 start signals, each within 11 seconds of its slot.
  54 runs stored 10 of 10 points. One run (11 Nov 20:37 UTC) was not started by GitHub
  ("startup failure"); the runs 30 minutes before and after it cover the same hours. In the same
  period GitHub's own schedule started 5 runs; one of them (11 Nov 07:09 UTC) got no answer from the
  provider after two attempts and is kept as a failed run.
- **Night of 11 Nov:** all 12 night hours and the 18:00 snapshot were collected, but it stays an
  incomplete night because its morning feature hours were missed before the timer started.

## D009 · 2026-11-13 · Provider did not answer about half of the runs; second and third try added

- **What happened.** From 12 Nov 23:37 UTC to 13 Nov 12:07 UTC, 15 of 27 timer runs got no HTTP
  answer from Open-Meteo after the two attempts inside the collector (`http_status` empty,
  10 points failed). The timer itself worked: every slot got its start signal. The same request sent
  from another network at 12:12 UTC was answered in about one second, so the fault seems to be between
  some GitHub machines and the provider, not the provider as a whole. The stored `error_message` of
  these runs has the exact error.
- **Effect so far (from the GitHub run list):** one live hour was lost, 13 Nov 13:00 Tashkent. The
  day still meets the daytime-feature rules (cloud cover 4 of 5 hours). The night of 12 Nov has all
  12 live hours, its snapshot and its daytime hours: it is the first night that can be complete.
- **Change (commit 91dc263).** When a run of the collector fails, the workflow runs the same collector
  again in a new job on a fresh GitHub machine, up to two more times (`retry1`, `retry2`). Every try
  is its own row in `collection_runs` with the same trigger and slot; failed tries are kept. The run
  log now also prints the stored error text.
- **Not changed:** the request, the validation, the live window of 75 minutes (a retry that arrives
  later than that is simply not a live value), the 12-of-12 rule, the snapshot rule, the timer slots.
- Cost: one extra billed minute per retry, only when a retry is needed.
- **Checked the same day.** The error is `ReadTimeout` after 30 seconds (the provider accepted the
  connection but sent no answer). In the runs of 14:37 and 15:07 UTC the first try timed out and
  the second try, on a fresh machine about 20 seconds later, stored 10 of 10 points (15:07 UTC:
  database run_id 215 failed, 216 succeeded).

## D010 · 2026-11-18 · Nights builder: details fixed inside the approved rules

- **What it is.** `src/nightwatch/nights.py` turns the stored hourly rows into one row per point per
  night in the table `nights`, exactly by proposal v3 section 3. It is written before any model work
  and it prints counts only, never temperatures, so the test nights stay unopened (protocol C1).
- **Details the proposal leaves open, fixed now and not changed later:**
  - Snapshot window: a response **received** from 16:00:00 to 18:00:00 Tashkent time, both ends
    included ("by 18:00"). The latest one for each point is the snapshot. There is no fall-back to an
    earlier response if the latest one lacks something.
  - Daytime features use live values received **before** 18:00.
  - 3-hour trend: H0 is the latest hourly valid time in the snapshot response that is not later than
    the response's current time. Trend = temperature at H0 minus temperature at H0 − 3 hours, both
    from that same response (read from `raw_responses`). If either value is missing or out of range
    the trend is missing and the location-night is **not complete**, because the trend is one of the
    approved snapshot features. Nothing is filled in.
  - Provider forecast: the forecast rows of the snapshot's own run for the 12 night hours. Fewer than
    12 means no provider minimum and the location-night is not complete (as in the proposal).
  - A night is built only after 08:30 on D+1 (the 08:15 end of the last live window plus 15 minutes
    for the last run to be saved). Building again from the same stored data gives the same row.
  - Incomplete location-nights are stored with `is_complete = false` and the reason is written once
    to `data_quality_log` (rule `night_incomplete`). `target_min_c` stays empty unless all 12 live
    hours exist. The `split` column is not set by the builder; it is set once at the cut-off.
- **Schema.** Three columns added to `nights`: `snapshot_trend_3h_c`, `n_forecast_hours`,
  `provider_forecast_min_c`, with a rule that a complete night must have all three. They are added
  with `ADD COLUMN IF NOT EXISTS`, because the table already existed (empty) in the live database.
  No collected row is changed.
- **How it runs on the real data.** By hand, with the workflow `.github/workflows/nights.yml`
  (`gh workflow run nights.yml`). The run log shows the coverage report.
- **Tests.** 14 new tests on synthetic data, including the cut-off rule: a response received at
  18:00:12 is never the snapshot, and a value received after 18:00 never reaches a daytime feature.
- **Frozen rows.** A row whose `split` is already set is never changed by a later build.
- **First run on the real data: 18 Nov 2026, 06:47 UTC** (commit b5f1300, Actions run 44253875618).
  20 finished nights, 29 Oct to 17 Nov. **Complete calendar nights: 6** (12, 13, 14, 15, 16 and
  17 Nov), each with 10 of 10 points complete. Nights 29 Oct to 10 Nov: 0 of 10 points (2 to 5 of the
  12 night hours, too few daytime hours, and a snapshot on only three evenings: 31 Oct, 4 Nov and
  10 Nov). Night 11 Nov: 0 of 10 points for one reason only, the morning minimum has 2 of 8 hours.
  This matches what was expected from the run list in D008 and D009.
- **What is still possible.** 13 nights are left up to the last included night, 30 Nov (D006):
  at most 19 complete nights. The approved minimum is 18, so at most one more night may be lost.
- **Collector checked after the change.** The next timer run (18 Nov 07:07 UTC, database run_id 513)
  stored 10 of 10 points with the new schema in place.

## D011 · 2026-11-18 · Missing-run check

- **What it is.** `src/nightwatch/slots.py` does what proposal v3 section 6 promises: it compares the
  schedule with `collection_runs` and logs every missing run in `data_quality_log`. It changes no
  collected row and no rule.
- **Definitions, fixed now:**
  - Slot: minutes 07 and 37 of every hour plus 12:10, 12:25 and 12:40 UTC, 51 a day, the same list the
    collector uses (`config.HOURLY_MINUTES`, `config.EXTRA_SLOTS_UTC`).
  - A run belongs to the latest slot at or before the time its request was sent (`scheduled_for`,
    as stored by the collector since the first run). Manual runs belong to no slot.
  - Three groups: **data** (a run for the slot stored at least one point), **no data** (a run started
    but no try stored anything; those failed runs are already in `collection_runs`), **no run**
    (nothing started). Only "no run" is a missing run and is logged, once, with rule `missing_run`.
  - Slots are counted from 00:00 Tashkent time on 29 Oct 2026, the first counted day (D007), to the
    final collection time (D006). A slot is judged 45 minutes after its time, when its run and both
    retries must be over.
- **How it runs.** As a second step of the hand-started `nights` workflow.
- **Tests.** 7 new tests on synthetic data.
- **First run on the real data: 18 Nov 2026, 07:54 UTC** (commit d2ca05b, Actions run 44262516663).
  1,045 slots from 29 Oct 00:00 to 18 Nov 12:07 Tashkent time: **416 with data, 15 run but no data,
  614 with no run**. All 614 missing runs are now in `data_quality_log`.
  - 29 Oct to 10 Nov (GitHub's own timer only, D008): 663 slots, 65 with data, 598 with no run.
  - 11 Nov: 14 with no run, all before the external timer started (D008).
  - 12 to 18 Nov (external timer): 331 slots, 314 with data, 15 run but no data (14 of them on
    13 Nov, before the retry jobs, D009; 1 on 18 Nov), 2 with no run (one on 12 Nov, one on 16 Nov).
  - None of the slots lost since 12 Nov cost a night: nights 12 to 17 Nov are all complete (D010).

## D012 · 2026-11-18 · Collection gap reported to the Module Leader; cut-off question asked

- Email sent on 18 Nov 2026, 13:05 Tashkent time, as a reply in the approval thread of 28 Oct. It
  reports the lost nights (D008), the fixes (D008, D009), the real counts (D010, D011) and asks whether
  the last included night may move from 30 Nov to 2 Dec (final collection 3 Dec, 08:15).
- **Nothing is changed until his written reply.** The cut-off in D006 and `config.FINAL_COLLECTION_UTC`
  stay as they are. If he says no, 30 Nov stays. The date is not moved again after that.
- Reply: **Approved** on 19 Nov 2026, 09:28 Tashkent time. See D013.

## D013 · 2026-11-19 · Data cut-off moved once, with written approval: last night 2 Dec, collection ends 3 Dec 08:15

- **Approval.** Sanjar Bekov, Module Leader, by University email on **19 November 2026, 09:28 Tashkent
  time**, in reply to my request of 18 November (D012). Copied unchanged in
  `docs/approval/2026-11-19-module-leader-cutoff-extension.md`.
- **Original dates (D006, fixed 28 Oct 2026):** last included night 30 November 2026; final collection
  time 1 December 2026, 08:15 Asia/Tashkent.
- **Revised dates:** last included night **2 December 2026** (20:00 on 2 Dec to 07:00 on 3 Dec); final
  collection time **3 December 2026, 08:15 Asia/Tashkent** (03:15 UTC). His words: "This is the final
  collection cutoff." It is not moved again, whatever the results.
- **Reason.** The scheduler fault of 29 Oct to 11 Nov (D008): GitHub's own timer started about one run
  in ten, so those 14 nights cannot be complete. The request was sent before any model was fitted and
  before any evaluation result existed; the nights builder prints counts only (D010).
- **Deadline.** The LMS deadline stays 14 December 2026, 17:00. That leaves 11 days after the cut-off.
- **This entry was written and committed before the cut-off was changed in the code**, as he asked.
  The code change (`config.FINAL_COLLECTION_UTC`, the tests, the protocol and the README) is the next
  commit.
- **His three points and how each is applied:**
  1. *Same eligibility rules for every night.* `nights.py` applies one set of rules to all nights,
     including 1 and 2 Dec: 12 of 12 live night hours, the three daytime features, the snapshot
     received 16:00 to 18:00. Incomplete nights are stored with `is_complete = false` and the reason is
     in `data_quality_log` (rule `night_incomplete`). The builder reads live values only
     (`is_live AND NOT is_backfill`), so nothing from the provider's archive can enter the sample.
  2. *Coverage by schedule slot.* `slots.py` counts every slot once, however many tries it had; every
     try stays in `collection_runs`. Slots with no run are reported apart from slots where a run
     started but stored nothing (D011). **New duty: coverage is checked after every night until
     3 Dec.** The `nights` workflow (builder and slot check) is run each morning after 08:30 Tashkent
     time; its run log is the record. Until an automatic start is added it is started by hand.
     **Automatic since 19 Nov 2026:** the collector workflow runs the same two checks as an extra step
     in the 08:37 and 09:07 Tashkent slots (03:37 and 04:07 UTC), after the night's last live window has
     closed at 08:15. The step is skipped in every other run and cannot fail a collection run. The
     hand-started `nights` workflow stays for extra checks. First check under this rule, by hand:
     19 Nov 2026, 04:37 UTC, Actions run 44459595664: 7 complete calendar nights (12 to 18 Nov);
     18 Nov had 48 slots with data, 3 with a run but no data, 0 with no run.
  3. *Chronological hold-out.* Unchanged from `docs/evaluation_protocol.md` C1: analysis code is built
     and tested on the first 13 complete nights only; the configuration and the procedure are frozen
     (tag `protocol-frozen`) before any held-out outcome is opened. A calendar night counts once
     toward the minimum of 18 (`nights.is_calendar_complete`: at least 8 of 10 points). If fewer than
     18 qualify, the real count is reported and the analysis stays descriptive (C2).
- **Expected counts.** Complete so far: 6 (12 to 17 Nov). Nights 18 Nov to 2 Dec: 15 more, so at most
  21. With k = max(5, round(0.2 × N)), any N from 18 to 21 gives 5 test nights and 13 to 16 training
  nights.

## D014 · 2026-11-21 · Free Actions minutes ran out; repository made public

- **What happened.** From 20 Nov 2026, 19:07 UTC (21 Nov, 00:07 Tashkent) GitHub refused to start every
  job of the private repository: "The job was not started because recent account payments have failed
  or your spending limit needs to be increased." The 2,000 free Actions minutes of the month were used
  up (about 55 timer runs a day, each billed as at least one minute, plus the retry jobs). The external
  timer kept sending its signal at every slot, but no collector started, so nothing reached the
  database and no row was written to `collection_runs`. The missing-run check therefore counts these
  slots as **no run**. Found on 21 Nov at 17:40 UTC, when the student noticed the failed runs.
- **Effect.** No collection for about 22.6 hours (20 Nov 19:07 UTC to 21 Nov 17:43 UTC):
  - night 20 Nov: 4 of 12 night hours (00:00 to 07:00 on 21 Nov missing), not complete;
  - night 21 Nov: no morning hours and no evening snapshot, cannot be complete.
  - Complete calendar nights so far: 8 (12 to 19 Nov). Nights left, 22 Nov to 2 Dec: 11. **At most
    19 complete nights; the approved minimum is 18, so at most one more night may be lost.**
- **Separate from this:** on 20 Nov the slots 05:37 and 07:07 UTC failed on all three tries because the
  provider did not answer (D009); they are "run but no data" and cost no night.
- **Fix.** The student chose to make the repository **public** on 21 Nov 2026, 17:43 UTC: GitHub runs
  jobs of public repositories without using the minute allowance. The secret `DATABASE_URL` and the
  variable `COLLECTION_ENABLED` stay secret and unchanged; the history was scanned with gitleaks first
  (no leaks). The repository holds the student's name and ID and the Module Leader's emails in
  `docs/approval/`; the student accepted that. A store-nothing check run at 17:46 UTC (Actions run
  44931649449) started normally.
- **Collection back:** the next timer run, 21 Nov 18:07 UTC (23:07 Tashkent, database run_id 686),
  stored 10 of 10 points. Night 22 Nov starts counting at 19:00 UTC, so it is not affected.
- **Not changed:** the collector, the rules, the schedule, the cut-off (D013). Nothing is back-filled.
- **Reported to the Module Leader** on 21 Nov 2026, 23:13 Tashkent time, as a reply in the approval
  thread (his point 2 of 19 Nov). It says the repository is now public and that no reply is needed.


## D015 · 2026-11-25 · Modelling code: details fixed inside the approved rules

- **What it is.** The analysis code of proposal v3 section 8 and protocol C1–C2, built and tested on
  synthetic data only. No real outcome was read to build it.
  - `src/nightwatch/features.py`: the feature table;
  - `src/nightwatch/models.py`: P0, P1, M1 (ridge) and M2 (HistGradientBoosting) with the fixed settings;
  - `src/nightwatch/cv.py`: time-ordered cross-validation and the M1/M2 choice rule;
  - `src/nightwatch/stats.py`: d_t, Diebold–Mariano with the HLN correction, the 2-night block
    bootstrap, the "no p-value" rules, MAE/RMSE/bias;
  - `src/nightwatch/develop.py` and the hand-started workflow `develop.yml`: cross-validation on the
    development nights, printing counts and CV MAEs only, writing nothing.
  - Libraries (numpy, pandas, scipy, scikit-learn) are in a separate dependency group `analysis`. The
    hourly collector (`uv sync --no-dev`) does not install them, so collection is not changed.
- **Which nights may be read.** `features.load(conn, "development")` first lists the dates of the
  complete calendar nights (no temperatures), keeps the first 13, and selects rows only up to the 13th.
  Later nights are never selected, so their outcomes cannot be printed or used. `"final"` mode and
  `features.final_split` raise an error before the final collection time (3 Dec 2026, 08:15 Tashkent).
- **Details the proposal leaves open, fixed now and not changed later:**
  - *Features.* Snapshot temperature, relative humidity, wind speed and cloud cover come from the
    current-conditions row of the snapshot run (`current_conditions` joined on `nights.snapshot_run_id`);
    dew-point gap = snapshot temperature − snapshot dew point; the 3-hour trend is
    `nights.snapshot_trend_3h_c` (from the snapshot's raw response, D010); day maximum, morning minimum
    and afternoon cloud cover come from `nights`; the point is `location_id`. The provider forecast is in
    the table only for Q3 and is never a feature.
  - *Primary set.* `is_complete AND calendar_night_complete`. A location-night whose snapshot lacks one
    of the values above is left out with a stated reason, never filled in. The loader refuses (error)
    any snapshot received after 18:00.
  - *P1.* Drop = snapshot temperature − night minimum. Mean drop per point on the training rows only.
    A point with no training rows uses the mean drop of all training rows.
  - *M1.* One indicator column per point (unknown point = all zeros) and standardised numeric features,
    then ridge. *M2.* The point as a native categorical feature; early stopping off; random_state 0.
    Preprocessing is part of each model, so it is fitted on the training rows of every fit only.
  - *CV.* The last 8 training nights in date order form 4 folds of 2 nights; each fold trains on all
    nights with a date before its first night (expanding window). Fold MAE = MAE over the fold's
    location-nights; CV MAE = mean of the 4 fold MAEs. Best setting per model = lowest CV MAE (on an exact
    tie the earlier setting in the fixed list). M2 is chosen only if its CV MAE is more than 0.05 °C below
    M1's; exactly 0.05 counts as "within", so M1.
  - *Bootstrap.* Candidate blocks are each test night with the next one in date order, the last wrapping
    to the first. A block is usable only if its two dates are exactly one day apart, so the wrap is never
    usable and in practice the blocks are the neighbour pairs. Each resample draws ceil(n/2) usable blocks
    with replacement, joins them, keeps the first n values and takes the mean; 10,000 resamples, seed 0;
    interval = 2.5% and 97.5% points. A test night with no neighbour is in no block and is never drawn:
    the report states how many nights the blocks cover.
  - *No p-value / no interval.* If n < 5, V ≤ 0 or fewer than 3 usable blocks, neither is given and the
    reasons are returned (C2). Computer rounding can leave a tiny positive V where the exact value is 0,
    so V ≤ 10⁻¹² counts as V ≤ 0. If some test nights are in no block, the bootstrap result carries a
    note saying so.
  - *Autocorrelation.* Lag 1 and lag 2 use only pairs exactly 1 or 2 calendar days apart, divided by n.
  - *Final split.* k = max(5, round(N / 5)), the last k complete nights are test.
- **Hand-worked test (required before the freeze).** `tests/test_stats.py::test_hand_worked_diebold_mariano`:
  5 test nights on 1, 2, 3, 5 and 6 Dec with d = 1, −1, 2, 0, 3. By hand: mean 1, γ0 = 2, γ1 = −0.8
  (the pair 3–5 Dec crosses the gap and is not used), V = 1.2, DM = 2.041, DM* = √(10/3) = 1.826,
  t with 4 df, p = 0.142. A second test shows that wrongly joining 3 and 5 Dec would give V = 1.0.
- **First development run on the real data: 25 Nov 2026, about 06:15 UTC** (commit 5c93989, Actions
  run 45559042063). It read 11 development nights (12 to 19 and 22 to 24 Nov; 13 are allowed) and 110
  location-nights; none was left out. Fold 1 trains on 3 nights. CV MAE: P0 6.36 °C, P1 1.70 °C, best M1
  (alpha 1) 1.44 °C, best M2 (max_depth 2, learning_rate 0.05, max_iter 100) 1.71 °C, so the rule
  would pick M1. This is provisional, used for development only, and is not the final choice (C1).
- **Not done yet.** Not built: the alert
  metrics, the robustness checks, `model_runs` rows, and the final-evaluation script. The final split,
  the model choice, the `protocol-frozen` tag and the test predictions wait for the cut-off (C1, D013).
- **Tests.** 41 new tests on synthetic data (`tests/test_features.py`, `tests/test_models.py`,
  `tests/test_stats.py`), including the night limit, the cut-off rule, preprocessing inside the fold and
  the hand-worked DM example.

## D016 · 2026-11-25 · Alert scores and robustness checks: details fixed inside the approved rules

- **What it is.** The cold-night alert scores (Q4, objective O4) and the robustness checks of proposal
  v3 section 8, built and tested on made-up data only. No real outcome was read to build them.
  - `src/nightwatch/alerts.py`: confusion matrix, precision, recall and F1 by location-night, the
    count of cold location-nights and of distinct cold calendar nights, the table by calendar night,
    the "descriptive only" rule and the dashboard categories.
  - `src/nightwatch/robustness.py`: the five robustness checks below.
  - `models.make` takes an optional shorter list of numeric features (M1 and M2 only), used only for
    the check without the daytime features. The default models are unchanged.
- **Fixed in the proposal and applied as written.** Event: night minimum ≤ 5 °C. Alert: predicted
  minimum ≤ 5 °C. Categories: Low above 8 °C, Medium above 5 up to 8 °C, High at 5 °C or below. O4
  target: recall ≥ 0.80 with precision next to it. Q4 has no significance test.
- **Details the proposal leaves open, fixed now and not changed later:**
  - *Scores with no denominator* (precision with no alerts, recall with no cold nights) are reported as
    "none", never as 0. F1 = 2 TP / (2 TP + FP + FN), so it is 0 when cold nights exist but no alert was
    right, and "none" only with no cold nights and no alerts.
  - *Descriptive only* when the scored rows have fewer than 10 cold location-nights or fewer than 3
    distinct cold calendar nights; then the O4 target is not judged (neither met nor missed).
  - *Leave one point out.* For each of the ten points in turn, the selected model is refitted with the
    same settings on the training nights without that point, and scored on the test nights of the
    other nine points, next to persistence P0 on the same rows (MAE, MAE reduction, mean d_t).
    It shows whether the result depends on one point.
  - *Back-filled records.* The collector stores live values only and nothing has been back-filled
    (D014), so this check counts back-filled rows in `observations` and back-fill runs in
    `collection_runs` for the analysis period. If both are 0, the set with back-filled records is the primary set and the check is reported as "no
    back-filled records".
  - *Cold-night limit 3 and 8 °C.* Alert scores of the selected model and of P0 at 3, 5 and 8 °C on the
    same test rows; 5 °C stays the primary limit.
  - *Without the daytime features.* The selected model with the same settings, refitted on the same
    training nights without day maximum, morning minimum and afternoon cloud cover, scored on the same
    test rows; the report gives both MAEs and the change. It refuses P0 or P1, which use no daytime
    features (only M1 or M2 can be selected).
  - *Worst nights.* The 3 test nights with the largest model MAE, with bias, P0 MAE, cold points and the
    coldest value.
- **When it runs.** Once, after the protocol freeze, on the final training and test nights, from the
  final-evaluation script (not built yet). Nothing here changes the selected model or its settings.
- **Tests.** 22 new tests (`tests/test_alerts.py`, `tests/test_robustness.py`), including a hand-worked
  confusion matrix (TP 2, FP 2, FN 1, TN 2: precision 0.5, recall 2/3, F1 4/7) and a check that the model
  without the daytime features gives the same predictions when those features are changed.

## D017 · 2026-11-25 · Extra metrics, residual checks and report charts

- **What it is.** The rest of the metrics and the charts listed in proposal v3 section 8, built and
  tested on made-up data only. No real outcome was read to build them.
  - `stats.metrics` now also gives **R-squared** = 1 − (sum of squared errors) / (sum of squared
    deviations of y from its mean). It is "none" when every y is the same, and it can be below 0.
  - `src/nightwatch/diagnostics.py`: errors by night in date order; **bias per calendar week**
    (Monday to Sunday; bias = mean of prediction − outcome); and the **residual checks**
    (residual = outcome − prediction):
    - normality: Shapiro–Wilk on the location-night residuals (at least 3 values);
    - equal variance: Breusch–Pagan in Koenker's form, the squared residual regressed on the
      prediction, LM = n · R², χ² with 1 degree of freedom;
    - independence: lag-1 and lag-2 autocorrelation of the night-mean residual, using only nights
      exactly 1 or 2 calendar days apart (the same rule as the DM test).
    The ten points of one night share that night's weather, so the location-night residuals are not
    independent: these p-values are a rough guide only, and the output says so.
  - `src/nightwatch/charts.py`: eight static PNG charts for the report: (1) distribution of night
    minimums, (2) snapshot dew-point gap against the overnight drop (Q2, training nights only),
    (3) error by point (box plot), (4) predicted against collected, (5) complete points per night
    (collector completeness over time; reads counts only), (6) cold nights by point, (7) d_t in date
    order, (8) nightly MAE of the model and P0 in date order.
  - matplotlib is added to the `analysis` group; the collector's install is unchanged.
- **Chart rules.** Real calendar dates on every time axis, so a missing night shows as a gap (the
  line chart breaks there instead of joining across it). Blue for the model, orange for P0; in the
  d_t chart blue = model better (d < 0), red = P0 better (d > 0). The 5 °C limit is drawn where it
  matters. Text is never in a series colour.
- **When they run.** Charts 5 and the training-night charts (1, 2, 6 on training nights) may be drawn
  during development from the first 13 complete nights only. Charts with test-night outcomes (3, 4,
  7, 8, and 1 and 6 if test nights are included) are drawn only after the protocol freeze, from the
  final-evaluation script (not built yet).
- **Tests.** 12 new tests (`tests/test_diagnostics.py`, `tests/test_charts.py`, one in
  `tests/test_stats.py`), including R-squared and Breusch–Pagan by hand, bias per week across a Monday,
  a check that every chart is drawn and saved as a PNG, and a clear error instead of a crash when
  there is nothing to draw. A night with d = 0 is drawn gray (a tie).

## D018 · 2026-11-27 · Dashboard and API: details fixed inside the approved rules

- **What it is.** The dashboard and small API of proposal v3 section 9 (Checkpoint 4), built and
  tested on made-up data only. No real outcome was read to build them.
  - `src/nightwatch/board.py`: the data for both (no web code). `app/dashboard.py`: the Streamlit
    page. `src/nightwatch/api.py`: FastAPI with `GET /health`, `GET /night`, `GET /field-reports`,
    `POST /field-reports`.
  - `features.feature_frame` is split out of `features.build_table`, so the dashboard builds its
    features with exactly the same code. The feature table itself is unchanged.
- **Provisional model (protocol C1).** Chosen with the same CV rule (`cv.choose`) and fitted on the
  first 13 complete calendar nights only (`features.load(conn, "development")`). The 13th complete
  night was 26 Nov, so this model is now fixed. Later nights' outcomes are never read: the night
  query selects `NULL` instead of `target_min_c`, and a test changes the outcomes of later nights
  and checks the model does not change.
- **Range.** The 10th to 90th percentile of the chosen model's cross-validation errors (outcome minus
  prediction) on the development nights, added to the prediction. It says "80% of the development
  errors fell inside". It is not the final accuracy, and no accuracy figure is shown for any later
  night.
- **Which night.** Night D is shown from 18:10 Tashkent on day D (cut-off 18:00 plus 10 minutes so
  the last snapshot run has finished saving) until 18:10 on D + 1. After the cut-off the page stays
  on the last included night, 2 Dec 2026.
- **Placeholder row.** A prediction needs a `nights` row (foreign key). The nights builder writes a
  row only after the night has ended, so the live page writes a features-only placeholder for night
  D: the snapshot and daytime features, the provider forecast, `target_min_c` NULL, `n_live_hours`
  0, `is_complete` and `calendar_night_complete` false. It is built with
  `nights.build_night(features_only=True)`, which reads live values only up to 16:00 on day D, so
  no night temperature is ever read. It is written only for a counted night (29 Oct to 2 Dec) and
  only from 18:10 on day D by the real clock. It uses `ON CONFLICT DO NOTHING`, so it never changes
  an existing row, and it writes nothing to the quality log. The builder later replaces it with the
  real row by its own rules (D010); the `night_id` stays, so stored predictions stay linked. A
  placeholder is never counted as a complete night, and the completeness chart
  (`charts.completeness_table`) now counts only nights that have ended.
- **Predictions.** Stored once per night and point with purpose `provisional_dashboard` and
  protocol version `provisional-dev13`; the page shows the stored value, rounded to 0.1 °C, and the
  category is taken from that shown value (so 5.04 shows as 5.0 and High). The range is shown only
  when the stored value came from the current provisional model. They are never used in the
  evaluation.
- **Field reports.** Point (1 to 10), night (from 29 Oct 2026 to today), measured low (−50 to
  60 °C, the database check) and a method from a fixed list (thermometer, weather station, other).
  No free text, so no names or contact details can be entered. Shown on the page and in the API,
  never used in the evaluation.
- **Data health.** Last run that stored all 10 points, slots with data in the last 24 hours
  (judged 45 minutes after the slot, as in D011, and never after the final collection time), complete calendar nights so far and nights still
  to collect. Counts only, no temperatures.
- **Wording on the page.** The note from proposal v3 section 9 ("weather-model values for one fixed
  point, not measurements of a farm, and this is not a frost warning"), the provisional wording, and
  the Open-Meteo credit (CC BY 4.0).
- **Demo setting.** `NIGHTWATCH_SHOW_TIME` shows the page as at a given time (for a daytime demo;
  a time with no offset is read as Tashkent time). It only changes which night is shown, and in
  this mode nothing is written (no placeholder, no stored prediction): a night with no row shows
  nothing, and a missing prediction is worked out and shown without storing it. A yellow line on
  the page says the mode is on. Field reports added by hand are still saved.
- **Safety (security check, 27 Nov).** All SQL is parameterised; text that reaches raw HTML is
  escaped; the page listens on this computer only (`server.address = "localhost"`) and never shows
  error details in the browser (`client.showErrorDetails = "none"`), so the database host cannot
  appear on screen; a database error shows a short message instead. The database address lives in
  `DATABASE_URL` or the git-ignored `.streamlit/secrets.toml`. The API runs on 127.0.0.1 only.
- **Look.** Atkinson Hyperlegible font (easy to read), cool light background, one chart: the
  predicted minimum per point with its range, the provider forecast, and the 5 °C and 8 °C lines.
  Category colours green / amber / red always come with the written category.
- **Install.** New `app` dependency group (streamlit 1.67 or newer, fastapi, uvicorn, httpx), part of `dev`. The
  collector install (`uv sync --no-dev`) is unchanged.
- **Tests.** 32 new tests (`tests/test_board.py`, `tests/test_api.py`), including: the night switch
  at 18:10 and the stop at 2 Dec; later nights' outcomes cannot change the model; predictions are
  stored once with purpose `provisional_dashboard`; the placeholder has no outcome and the builder
  replaces it; the features-only build reads no night hours; no placeholder before 18:10 or outside
  the counted nights; demo mode writes nothing; the completeness chart ignores tonight's
  placeholder; a point with no snapshot gets a reason, not a number; field-report checks; the new
  record appears in the API list; the Streamlit page runs.

## D019 · 2026-11-27 · Final-evaluation script: details fixed inside the approved rules

- **What it is.** `src/nightwatch/final.py`, the single script of protocol C1, built and tested on
  made-up data only before the cut-off. No real outcome was read to build it. It has three steps:
  - `python -m nightwatch.final select` (C1 steps 1 and 2): refused before **08:30** Tashkent on
    3 Dec 2026. The last window closes at 08:15, but the nights builder builds a night only 15 minutes
    later, so before 08:30 the last night would be missing from the split. It runs the builder once
    more and checks that 2 Dec was built, counts the complete calendar nights N up to 2 Dec, makes
    the split k = max(5, round(N / 5)) (the last k are test), and cross-validates and chooses the
    model on the training nights only. It loads the new `features.load(conn, "final_training")`, which selects
    rows only up to the last training night, so no test-night outcome is ever loaded. It writes
    `docs/frozen_config.json` (split, selected model and settings, best M1 and M2 with CV MAE, every
    CV result, feature list, alert rule, Q2, and a SHA-256 of the training table) and fills section F
    of `docs/evaluation_protocol.md`. It refuses to run if the frozen file already exists, and
    `nights.split` refuses a different split.
  - By hand (C1 step 3): commit those two files (and this script), tag the commit
    `protocol-frozen` and push. The commit hash is printed in `results/final/report.md` and recorded
    in this log after `evaluate` (a commit cannot hold its own hash, and any later edit before
    `evaluate` would move HEAD off the tag).
  - `python -m nightwatch.final evaluate` (C1 step 4): refused unless HEAD is the `protocol-frozen`
    commit with no changed tracked file, the frozen file, the protocol and this script are in that
    commit and the frozen file equals the committed one, `nights.split` matches the frozen file,
    the complete nights in the database are exactly the frozen training + test nights, the training
    table still has the frozen SHA-256, and no `final_evaluation` prediction exists yet (once only).
    It then fits P0, P1 and the best M1 and M2 on the training nights, predicts the test nights, and
    **stores the predictions** (rounded to 0.01 °C as the column holds them; purpose
    `final_evaluation`, protocol version = the tagged commit) and one `model_runs` row per model
    **before any result is worked out**. The results are then made from the stored rows, so every
    figure can be recomputed from the database. `results/final/` gets `report.md`, `results.json`
    and the CSV tables first, then the eight charts (a chart that fails is listed as not drawn and
    stops nothing).
  - `python -m nightwatch.final report`: remakes `results/final/` from the stored predictions. It
    predicts nothing and writes nothing to the database, so it is the safe way back after a crash
    (for example a lost connection) or a fix to the report code.
  - `select` and `evaluate` print the database name and host (never the password) and ask for
    "yes"; a database whose name contains "test" is refused.
- **What the results hold.** MAE, RMSE, bias and R² for P0, P1, M1 and M2 and for the provider
  forecast; Q1 (selected model against P0: every d_t, DM with HLN, bootstrap, lag-1 and lag-2
  autocorrelation, and the same with squared error as the second check); O3 (MAE reduction against
  the 15% target, with the bootstrap interval); Q2 (Pearson correlation of the dew-point gap and the
  overnight drop, training nights only); Q3 (selected model against the provider forecast, same
  tests); Q4/O4 (confusion matrix, precision, recall, F1, table by night, for the model and P0);
  robustness (D016) and residual checks (D017). The C1 wording and the C2 "exploratory" sentence are
  printed next to every test.
- **Practice mode** (`python -m nightwatch.final practice`, for 1–2 Dec). The same sequence on the first
  13 complete nights only, which development may read (C1). Their last 4 stand in for test nights,
  because cross-validation needs more than 8 training nights. It writes nothing to the database or to
  `docs/`; output goes to `results/practice/` (git-ignored). It is a rehearsal and its numbers are not
  results. With 4 pretend test nights C2 gives no p-value, so the p-value path is exercised by the
  tests instead (5 synthetic test nights).
- **Database address.** `DATABASE_URL`, or the same git-ignored `.streamlit/secrets.toml` as the
  dashboard (D018).
- **One thread for gradient boosting.** The package sets `OMP_NUM_THREADS=1` before scikit-learn
  loads. On this Mac the 8 OpenMP threads mostly waited for each other on these small tables: the
  model grid took 18.4 s with them and 2.6 s with one. The M2 predictions of all 8 settings were
  checked to be exactly identical (difference 0.0), so no result changes.
- **Code review (27 Nov).** The 08:30 rule, the write-nothing-until-checked order, the extra
  freeze checks, the `report` step and the database prompt above came from an independent review.
- **Tests.** 22 new tests (`tests/test_final.py`) on 19 synthetic nights shaped like the real ones
  (12 Nov to 2 Dec without 20 and 21 Nov → 14 training, 5 test): locked before the cut-off; the
  training table stops at the last training night; wild test-night outcomes do not change the
  selection; the split and section F are written; select runs once; a different split is refused;
  evaluate stores 4 × 50 predictions and 4 model runs, writes the report and 8 charts, and refuses a
  second run; evaluate refuses a commit that is not the tag, changed files, changed training data or
  a changed split; practice writes nothing and never reads nights after the 13th; select is refused at 08:20 and
  writes nothing on its own; a missing or changed committed file, or a night complete outside the
  split, stops evaluate; after a crash `report` remakes the results from the kept predictions; the
  report's MAE equals the MAE recomputed from the stored rows; a test database is refused.

## D020 · 2026-12-03 · Data cut-off reached; protocol frozen; final evaluation run once

- **Collection.** Closed at 3 Dec 2026 08:15 Asia/Tashkent (03:15 UTC) as fixed in D013; later
  collector runs print "Collection closed at the data cut-off" and store nothing. The coverage check
  of 3 Dec (collect run 47032812810, 04:07 UTC) reported **19 complete calendar nights** (12–19 Nov and
  22 Nov–2 Dec) of 35 finished nights; the approved minimum is 18. Nights 20 and 21 Nov stay lost (D014).
- **Practice.** `practice` was run once on the real database on 3 Dec before `select` (first 13
  nights only, nothing written). It finished without errors.
- **Select.** Run once on 3 Dec after 08:30 Tashkent. N = 19, k = 5. Training nights 12–19 Nov and
  22–27 Nov (14); test nights 28 Nov–2 Dec (5). Selected on training nights only: M1 (ridge,
  alpha = 10.0); cross-validation MAE M1 1.535 °C, M2 1.731 °C. Written to `docs/frozen_config.json`
  and section F of `docs/evaluation_protocol.md`.
- **Freeze.** Commit `9df1d23b71cac821de24c520a1848a9a0c3598ef`, tagged `protocol-frozen` and pushed
  before any test prediction was made.
- **Evaluate.** Run once from the tagged commit, 3 Dec 2026 05:21 UTC. Test predictions are stored in
  the database (purpose `final_evaluation`); the results in `results/final/` were made from those
  stored rows. They are recorded as they came out; nothing above is changed because of them.

## D021 · 2026-12-03 · Data snapshot, query file and Docker Compose added after the cut-off

- **Why.** The approval of 28 Oct (point 4) asks to keep "the lawful data snapshot ... and local
  database restoration instructions in the assessed repository", and proposal v3 section 7 promised
  at least six queries and a Docker Compose PostgreSQL. A check on 3 Dec found none of the three in
  the repository. They change no data, no model and no result.
- **Snapshot.** `python -m nightwatch.snapshot export` wrote every table of the hosted database to
  `data/snapshot/` (gzip CSV with header, ordered by primary key, `manifest.json` with row counts and
  SHA-256) on 3 Dec 2026 06:21 UTC, after the final evaluation. CSV instead of `pg_dump`, because the
  hosted server runs PostgreSQL 18 and a version-17 `pg_dump` refuses a newer server; CSV loads into
  any recent version. 3.1 MB in all. The last stored run is 3 Dec 03:07 UTC, before the 03:15 UTC
  cut-off. The files were scanned for connection strings and tokens (none). `restore` refuses a
  changed file, refuses a database that already holds collected rows, loads the tables in
  foreign-key order in one transaction, moves the id sequences past the loaded ids and checks every
  count.
- **Queries.** `db/queries.sql` holds seven read-only queries (completeness per point per day,
  missing slots per day, latest reading and alert per point, night minimum per location-night, cold
  nights per point, collector failure rate per day, provider forecast against the collected
  minimum); `python -m nightwatch.queries --markdown docs/query_results.md` writes their results.
- **Docker.** `docker-compose.yml` starts a local PostgreSQL 17 on port 5433 without a password,
  reachable only from the same computer. It was not run here (no Docker engine on this Mac); the
  tested route is a local PostgreSQL 17.
- **Tests.** 11 new tests (`tests/test_snapshot.py`, `tests/test_queries.py`). The freeze of 3 Dec
  filled in section F of `docs/evaluation_protocol.md`, which 13 tests of `final.py` had used as
  their blank template; they now copy `tests/fixtures/evaluation_protocol_draft.md`, the protocol as
  it was at commit a37dc9a. The real protocol file is unchanged.
- **Code review (3 Dec, after the first push).** An independent review found nothing wrong with the
  committed snapshot and eight smaller risks for later use, all fixed: the export now reads every
  table in one read-only REPEATABLE READ transaction; dates are written as ISO in UTC; `restore`
  needs `DATABASE_URL` in the environment and never falls back to `.streamlit/secrets.toml` (the
  hosted database), checks for existing rows before it creates anything, and works in any schema;
  query q1 lists point-days with no data as 0; query q3 reads only final-evaluation predictions;
  README wording fixed. Two more tests (awkward values such as empty text against NULL, commas,
  quotes, new lines and nested JSON; nothing created in a database that already has data).
- **A test record in the hosted database.** While taking a dashboard screenshot for the report on
  3 Dec, a test field report (Tashkent, night of 2 Dec, 5.0 °C) was saved to the hosted database
  at 07:03 UTC, because the dashboard used `.streamlit/secrets.toml` instead of the local database
  it was meant to use. It came after the snapshot, so `data/snapshot/` does not contain it, and
  field reports are never used in the evaluation.

## D022 · 2026-12-03 · Q2 computed with the approved within-point method

- **What was wrong.** Proposal v3 (approved 28 Oct) defines Q2 as the Pearson correlation of the
  18:00 dew-point gap and the overnight drop **after removing each point's own mean**, on training
  nights only, with a 95% moving-block bootstrap interval from blocks of 3 consecutive calendar
  nights. `final.pearson_q2` (D019, frozen with the protocol on 3 Dec) computed a plain pooled
  Pearson r with no interval. A fact-check of the report found the difference on 3 Dec, after the
  final evaluation.
- **Effect.** The pooled r (0.514, `results/final/`) mixes two things: dry points also drop more
  on average. The approved within-point r on the 14 training nights is **0.362**, p = 2.2e-05
  (129 degrees of freedom), 95% interval 0.23 to 0.58 (10 usable blocks; 10,000 resamples, seed 0).
  Same direction, weaker link. Q2 is exploratory and no model uses it, so the selection, the test
  predictions and Q1, Q3 and Q4 are not affected.
- **Change.** New module `src/nightwatch/q2.py` (`python -m nightwatch.q2 --markdown
  docs/q2_within_point.md`), 4 tests on made-up data (`tests/test_q2.py`). `final.py` and
  `results/final/` are left exactly as frozen; the report gives the approved number and says why
  it differs from `results/final/`.
