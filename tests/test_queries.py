"""The stakeholder and monitoring queries in db/queries.sql (D021). All data is synthetic."""
import json
from datetime import date, datetime, timedelta, timezone

from nightwatch import collector, queries
from tests.fixtures.synthetic import (FakeResponse, FakeSession, clock_at, make_payload,
                                      store_synthetic_nights, synthetic_nights)

UTC = timezone.utc
DATES = [date(2026, 11, 12) + timedelta(days=i) for i in range(3)]


def by_name(conn):
    return {q.name: queries.run(conn, q) for q in queries.load()}


def test_the_file_has_at_least_six_named_queries_with_a_reason():
    qs = queries.load()
    assert len(qs) >= 6
    assert [q.name for q in qs] == sorted(q.name for q in qs)
    assert all(q.why and q.sql.lstrip().upper().startswith(("SELECT", "--")) for q in qs)
    assert all(not any(w in q.sql.upper() for w in ("INSERT ", "UPDATE ", "DELETE ", "DROP ")) for q in qs)


def test_every_query_runs_on_an_empty_database(conn):
    for name, (cols, rows) in by_name(conn).items():
        assert cols, name
    # q3 lists every point even before any reading exists.
    assert len(by_name(conn)["q3_latest_reading_and_alert_per_point"][1]) == 10


def test_failure_rate_and_missing_slots(conn, monkeypatch):
    monkeypatch.setattr(collector.config, "RETRY_WAIT_S", 0)
    sent = datetime(2026, 11, 2, 10, 7, tzinfo=UTC)          # 15:07 Tashkent, 2 Nov
    collector.run_once(conn, trigger="test", session=FakeSession(FakeResponse(200, json.dumps(make_payload(sent)))),
                       clock=clock_at(sent))
    collector.run_once(conn, trigger="test", session=FakeSession(FakeResponse(503, "busy"), FakeResponse(503, "busy")),
                       clock=clock_at(sent + timedelta(minutes=30)))
    conn.execute("INSERT INTO data_quality_log (rule_name, action, detail) VALUES "
                 "('missing_run', 'flagged', 'slot 2026-11-02 20:07Z: no run started')")   # 01:07 on 3 Nov
    conn.commit()
    res = by_name(conn)
    assert res["q6_collector_failure_rate_per_day"][1] == [(date(2026, 11, 2), 2, 1, 50.0)]
    assert res["q2_missing_schedule_slots_per_day"][1] == [(date(2026, 11, 3), 1)]
    cols, rows = res["q1_completeness_per_point_per_day"]
    assert cols == ["point", "day", "live_hours", "pct_of_24"] and len({r[0] for r in rows}) == 10


def test_night_queries_use_complete_nights_only(conn):
    rows = synthetic_nights(DATES, seed=3)
    store_synthetic_nights(conn, rows, incomplete=[(DATES[0], 1)])
    conn.commit()
    res = by_name(conn)
    assert len(res["q4_night_minimum_per_location_night"][1]) == 3 * 10 - 1
    cold = {r[0]: r for r in res["q5_cold_nights_per_point"][1]}
    assert sum(r[1] for r in cold.values()) == 29
    expected_cold = sum(1 for r in rows if (r["night_date"], r["location_id"]) != (DATES[0], 1)
                        and r["target_min_c"] <= 5)
    assert sum(r[2] for r in cold.values()) == expected_cold
    assert len(res["q7_provider_forecast_vs_collected_minimum"][1]) == 10


def test_markdown_output_has_one_table_per_query(conn):
    text = "".join(queries.to_markdown(q.name, q.why, *queries.run(conn, q)) for q in queries.load())
    assert text.count("## q") == len(queries.load())
