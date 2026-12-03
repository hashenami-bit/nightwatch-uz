"""Data snapshot export and restore (D021). All data is synthetic.

Source: the `conn` test database. Target: a second throw-away database, nightwatch_test_restore.
"""
import json
from datetime import datetime, timezone

import psycopg
import pytest

from nightwatch import collector, db, snapshot
from tests.conftest import TEST_DSN
from tests.fixtures.synthetic import FakeResponse, FakeSession, clock_at, make_payload

UTC = timezone.utc


@pytest.fixture()
def target():
    """An empty second database for the restore."""
    name = psycopg.conninfo.conninfo_to_dict(TEST_DSN).get("dbname", "") + "_restore"
    assert "test" in name
    base = TEST_DSN.rsplit("/", 1)[0]
    with psycopg.connect(base + "/postgres", autocommit=True) as a:
        a.execute(f'DROP DATABASE IF EXISTS "{name}"')
        a.execute(f'CREATE DATABASE "{name}"')
    with db.connect(f"{base}/{name}") as c:
        yield c
    with psycopg.connect(base + "/postgres", autocommit=True) as a:
        a.execute(f'DROP DATABASE IF EXISTS "{name}"')


def collect_two_runs(conn):
    for minute in (7, 37):
        sent = datetime(2026, 11, 2, 10, minute, tzinfo=UTC)
        payload = json.dumps(make_payload(sent, temp=8.5 + minute / 100))
        collector.run_once(conn, trigger="test", session=FakeSession(FakeResponse(200, payload)),
                           clock=clock_at(sent))


def table_counts(conn):
    return {t: conn.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in snapshot.TABLES}


def test_restore_gives_back_the_same_rows(conn, target, tmp_path):
    collect_two_runs(conn)
    manifest = snapshot.export(conn, tmp_path)
    loaded = snapshot.restore(target, tmp_path)

    assert loaded == table_counts(conn) == table_counts(target)
    assert loaded["collection_runs"] == 2 and loaded["observations"] > 0
    assert {t: v["rows"] for t, v in manifest["tables"].items()} == loaded
    query = "SELECT sum(temperature_c), max(observed_at) FROM observations"
    assert conn.execute(query).fetchone() == target.execute(query).fetchone()
    query = "SELECT payload_sha256, payload FROM raw_responses ORDER BY run_id"
    assert conn.execute(query).fetchall() == target.execute(query).fetchall()


def test_new_record_after_restore_gets_a_fresh_id(conn, target, tmp_path):
    collect_two_runs(conn)
    snapshot.export(conn, tmp_path)
    snapshot.restore(target, tmp_path)
    before = target.execute("SELECT max(run_id) FROM collection_runs").fetchone()[0]
    new_id = target.execute(
        """INSERT INTO collection_runs (trigger, scheduled_for, request_sent_at, delay_seconds,
                                        request_url, code_version)
           VALUES ('test', now(), now(), 0, 'x', 'x') RETURNING run_id""").fetchone()[0]
    assert new_id == before + 1


def test_export_is_repeatable(conn, tmp_path):
    collect_two_runs(conn)
    first = snapshot.export(conn, tmp_path / "a")
    second = snapshot.export(conn, tmp_path / "b")
    assert {t: v["sha256"] for t, v in first["tables"].items()} == \
           {t: v["sha256"] for t, v in second["tables"].items()}


def test_restore_refuses_a_changed_file(conn, target, tmp_path):
    collect_two_runs(conn)
    snapshot.export(conn, tmp_path)
    path = tmp_path / "observations.csv.gz"
    path.write_bytes(path.read_bytes() + b"x")
    with pytest.raises(snapshot.RestoreRefused, match="SHA-256"):
        snapshot.restore(target, tmp_path)
    assert target.execute("SELECT to_regclass('collection_runs')").fetchone()[0] is None


def test_restore_refuses_a_database_with_data(conn, tmp_path):
    collect_two_runs(conn)
    snapshot.export(conn, tmp_path)
    with pytest.raises(snapshot.RestoreRefused, match="already has rows"):
        snapshot.restore(conn, tmp_path)
    assert table_counts(conn)["collection_runs"] == 2


def test_restore_never_falls_back_to_the_secrets_file(monkeypatch, capsys):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setattr(db, "dsn_from_env_or_secrets", lambda: "postgresql:///must_not_be_used")
    assert snapshot.main(["restore"]) == 2
    assert "DATABASE_URL" in capsys.readouterr().err


def test_awkward_values_survive_the_round_trip(conn, target, tmp_path):
    collect_two_runs(conn)
    conn.execute("INSERT INTO data_quality_log (rule_name, action, detail) VALUES "
                 "('a', 'flagged', ''), ('b', 'flagged', NULL), ('c', 'flagged', %s)",
                 ('comma, "quote" and\nnew line',))
    conn.execute("INSERT INTO model_runs (git_commit, data_snapshot_sha256, model_name, parameters, metrics) "
                 "VALUES ('x', %s, 'M1', %s, NULL)",
                 ("0" * 64, '{"alpha": 10.0, "grid": [0.1, 1, 10], "nested": {"a": null}}'))
    conn.commit()
    snapshot.export(conn, tmp_path)
    snapshot.restore(target, tmp_path)
    q = "SELECT rule_name, detail, detail IS NULL FROM data_quality_log WHERE rule_name IN ('a','b','c') ORDER BY 1"
    assert target.execute(q).fetchall() == conn.execute(q).fetchall() == [
        ("a", "", False), ("b", None, True), ("c", 'comma, "quote" and\nnew line', False)]
    q = "SELECT parameters, metrics FROM model_runs"
    assert target.execute(q).fetchall() == conn.execute(q).fetchall()


def test_restore_into_a_database_with_data_creates_nothing(conn, tmp_path):
    collect_two_runs(conn)
    snapshot.export(conn, tmp_path)
    conn.execute("DROP TABLE predictions")
    conn.commit()
    with pytest.raises(snapshot.RestoreRefused, match="already has rows"):
        snapshot.restore(conn, tmp_path)
    assert conn.execute("SELECT to_regclass('predictions')").fetchone()[0] is None
