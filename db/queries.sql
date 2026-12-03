-- NightWatch UZ: stakeholder and monitoring queries (proposal v3 section 7: "at least six queries").
-- Run them all with:  uv run python -m nightwatch.queries   (needs DATABASE_URL)
-- Each query starts with a "-- name:" line and a "-- why:" line; the runner splits the file on them.
-- Days are calendar days in Asia/Tashkent. Read-only: no query changes data.

-- name: q1_completeness_per_point_per_day
-- why: Is each point's hourly record complete? Live, not back-filled, hourly values out of 24.
--      Every point-day from the first to the last stored day is listed, so a day with no data shows 0.
WITH days AS (
    SELECT generate_series(min((observed_at AT TIME ZONE 'Asia/Tashkent')::date),
                           max((observed_at AT TIME ZONE 'Asia/Tashkent')::date), interval '1 day')::date AS day
      FROM observations
), live AS (
    SELECT location_id, (observed_at AT TIME ZONE 'Asia/Tashkent')::date AS day, count(*) AS n
      FROM observations
     WHERE is_live AND NOT is_backfill
     GROUP BY 1, 2
)
SELECT l.name AS point, d.day,
       COALESCE(live.n, 0) AS live_hours,
       round(100.0 * COALESCE(live.n, 0) / 24, 1) AS pct_of_24
  FROM days d
 CROSS JOIN locations l
  LEFT JOIN live ON live.location_id = l.location_id AND live.day = d.day
 ORDER BY d.day, l.location_id;

-- name: q2_missing_schedule_slots_per_day
-- why: How many timer slots had no run at all? From the missing-run check (rule missing_run, D011).
SELECT ((substring(detail FROM 'slot ([0-9-]+ [0-9:]+)Z')::timestamp AT TIME ZONE 'UTC')
          AT TIME ZONE 'Asia/Tashkent')::date AS day,
       count(*) AS missing_slots
  FROM data_quality_log
 WHERE rule_name = 'missing_run'
 GROUP BY day
 ORDER BY day;

-- name: q3_latest_reading_and_alert_per_point
-- why: Per point, the latest reading and the selected model's latest final-evaluation prediction
--      with its alert level (Low > 8 C, Medium 5-8 C, High <= 5 C = alert).
SELECT l.name AS point,
       to_char(c.valid_time AT TIME ZONE 'Asia/Tashkent', 'YYYY-MM-DD HH24:MI') AS latest_reading_local,
       c.temperature_c,
       p.night_date,
       p.predicted_min_c,
       CASE WHEN p.predicted_min_c IS NULL THEN NULL
            WHEN p.predicted_min_c <= 5 THEN 'High (alert)'
            WHEN p.predicted_min_c <= 8 THEN 'Medium'
            ELSE 'Low' END AS alert_level
  FROM locations l
  LEFT JOIN LATERAL (SELECT valid_time, temperature_c
                       FROM current_conditions
                      WHERE location_id = l.location_id
                      ORDER BY response_received_at DESC
                      LIMIT 1) c ON true
  LEFT JOIN LATERAL (SELECT n.night_date, pr.predicted_min_c
                       FROM predictions pr
                       JOIN nights n USING (night_id)
                      WHERE n.location_id = l.location_id
                        AND pr.purpose = 'final_evaluation'
                        AND pr.model_name LIKE 'M1%'
                      ORDER BY n.night_date DESC, pr.created_at DESC
                      LIMIT 1) p ON true
 ORDER BY l.location_id;

-- name: q4_night_minimum_per_location_night
-- why: The target of the study: the collected night minimum (20:00-07:00) of every complete
--      location-night, with the provider's forecast minimum and the split.
SELECT n.night_date, l.name AS point, n.target_min_c, n.provider_forecast_min_c, n.split
  FROM nights n
  JOIN locations l USING (location_id)
 WHERE n.is_complete AND n.calendar_night_complete
 ORDER BY n.night_date, l.location_id;

-- name: q5_cold_nights_per_point
-- why: Where do cold nights (collected minimum <= 5 C) happen most? Complete location-nights only.
SELECT l.name AS point,
       count(*) AS complete_nights,
       count(*) FILTER (WHERE n.target_min_c <= 5) AS cold_nights,
       round(100.0 * count(*) FILTER (WHERE n.target_min_c <= 5) / count(*), 1) AS pct_cold,
       min(n.target_min_c) AS coldest_c
  FROM nights n
  JOIN locations l USING (location_id)
 WHERE n.is_complete AND n.calendar_night_complete
 GROUP BY l.location_id, l.name
 ORDER BY cold_nights DESC, l.location_id;

-- name: q6_collector_failure_rate_per_day
-- why: How reliable was collection? A run fails when it stored no point (points_ok = 0).
SELECT (request_sent_at AT TIME ZONE 'Asia/Tashkent')::date AS day,
       count(*) AS runs,
       count(*) FILTER (WHERE points_ok = 0) AS failed_runs,
       round(100.0 * count(*) FILTER (WHERE points_ok = 0) / count(*), 1) AS failure_pct
  FROM collection_runs
 GROUP BY day
 ORDER BY day;

-- name: q7_provider_forecast_vs_collected_minimum
-- why: How far was the provider's 18:00 forecast minimum from the minimum collected later?
--      Positive bias = the forecast was too warm. Complete location-nights only.
SELECT l.name AS point,
       count(*) AS nights,
       round(avg(n.provider_forecast_min_c - n.target_min_c), 2) AS mean_bias_c,
       round(avg(abs(n.provider_forecast_min_c - n.target_min_c)), 2) AS mean_abs_diff_c,
       max(abs(n.provider_forecast_min_c - n.target_min_c)) AS worst_abs_diff_c
  FROM nights n
  JOIN locations l USING (location_id)
 WHERE n.is_complete AND n.calendar_night_complete
 GROUP BY l.location_id, l.name
 ORDER BY l.location_id;
