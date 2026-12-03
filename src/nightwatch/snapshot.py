"""Data snapshot of the collected database: export to gzipped CSV, restore into an empty database (D021).

The assessed repository must hold a lawful snapshot of the data the collector stored, so that a
marker can rebuild the database without access to the hosted one (approval of 28 Oct, point 4).
CSV is used instead of pg_dump so the snapshot does not depend on the server's PostgreSQL version.

    python -m nightwatch.snapshot export   [--out data/snapshot]   # reads DATABASE_URL / secrets.toml
    python -m nightwatch.snapshot restore  [--from data/snapshot]  # needs DATABASE_URL of an EMPTY database

`restore` applies db/schema.sql, refuses a database that already holds collected rows, checks every
file against the SHA-256 in manifest.json, loads the tables in foreign-key order, moves the id
sequences past the loaded ids and checks the row counts.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import psycopg
from psycopg import sql

from . import db

REPO = Path(__file__).resolve().parents[2]
DEFAULT_DIR = REPO / "data" / "snapshot"
# Foreign-key order: every table comes after the tables it points to.
TABLES = ("locations", "collection_runs", "raw_responses", "observations", "current_conditions",
          "provider_forecasts", "nights", "field_reports", "data_quality_log", "model_runs",
          "predictions")
CHUNK = 1 << 16


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def _primary_key(conn, table: str) -> list[str]:
    rows = conn.execute(
        """SELECT a.attname FROM pg_index i
             JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attnum = ANY(i.indkey)
            WHERE i.indrelid = %s::regclass AND i.indisprimary ORDER BY a.attnum""", (table,)).fetchall()
    return [r[0] for r in rows]


def _pin_formats(conn) -> None:
    """ISO dates and UTC, so the text in the files never depends on a session setting."""
    conn.execute("SET DateStyle = ISO")
    conn.execute("SET TimeZone = 'UTC'")


def export(conn, out_dir: Path) -> dict:
    """Write one <table>.csv.gz per table (ordered by primary key) and manifest.json.

    All tables are read in one read-only REPEATABLE READ transaction, so the files and the counts
    show the same moment even if something writes to the database during the export.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {}
    conn.rollback()
    old_level, old_ro = conn.isolation_level, conn.read_only
    conn.isolation_level, conn.read_only = psycopg.IsolationLevel.REPEATABLE_READ, True
    try:
        _pin_formats(conn)
        return _export_tables(conn, out_dir, files)
    finally:
        conn.rollback()
        conn.isolation_level, conn.read_only = old_level, old_ro


def _export_tables(conn, out_dir: Path, files: dict) -> dict:
    for table in TABLES:
        order = sql.SQL(", ").join(sql.Identifier(c) for c in _primary_key(conn, table))
        query = sql.SQL("COPY (SELECT * FROM {} ORDER BY {}) TO STDOUT WITH (FORMAT csv, HEADER true)").format(
            sql.Identifier(table), order)
        path = out_dir / f"{table}.csv.gz"
        # mtime=0 keeps the gzip bytes identical when the data are identical.
        with gzip.GzipFile(path, "wb", mtime=0) as gz, conn.cursor().copy(query) as copy:
            for data in copy:
                gz.write(data)
        rows = conn.execute(sql.SQL("SELECT count(*) FROM {}").format(sql.Identifier(table))).fetchone()[0]
        files[table] = {"file": path.name, "rows": rows, "sha256": _sha256(path)}
    manifest = {
        "what": "NightWatch UZ collected data, all tables, as stored by the collector and the pipeline",
        "exported_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_server": conn.execute("SHOW server_version").fetchone()[0],
        "format": "gzip-compressed CSV with a header row, one file per table, ordered by primary key",
        "licence": "Weather data: Open-Meteo (open-meteo.com), CC BY 4.0. Collected by this project's collector.",
        "tables": files,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


class RestoreRefused(RuntimeError):
    pass


def restore(conn, in_dir: Path) -> dict:
    """Load a snapshot into an empty database. Returns {table: rows loaded}."""
    manifest = json.loads((in_dir / "manifest.json").read_text())
    for table in TABLES:
        info = manifest["tables"][table]
        if _sha256(in_dir / info["file"]) != info["sha256"]:
            raise RestoreRefused(f"{info['file']} does not match the SHA-256 in manifest.json")
    # The empty check comes before anything is created, so a wrong target is left untouched.
    for table in TABLES:
        if table == "locations" or conn.execute("SELECT to_regclass(%s)", (table,)).fetchone()[0] is None:
            continue
        if conn.execute(sql.SQL("SELECT EXISTS (SELECT 1 FROM {})").format(sql.Identifier(table))).fetchone()[0]:
            conn.rollback()
            raise RestoreRefused(f"table {table} already has rows: restore only into an empty database")
    conn.rollback()
    db.apply_schema(conn)
    _pin_formats(conn)
    conn.commit()  # end the checks, so the load below is one real transaction
    loaded = {}
    with conn.transaction():
        # The schema seeds the ten points; the snapshot's own rows replace them.
        conn.execute("DELETE FROM locations")
        for table in TABLES:
            path = in_dir / manifest["tables"][table]["file"]
            with gzip.open(path, "rb") as gz:
                header = gz.readline().decode().strip().split(",")
                query = sql.SQL("COPY {} ({}) FROM STDIN WITH (FORMAT csv)").format(
                    sql.Identifier(table), sql.SQL(", ").join(sql.Identifier(c) for c in header))
                with conn.cursor().copy(query) as copy:
                    for block in iter(lambda: gz.read(CHUNK), b""):
                        copy.write(block)
            rows = conn.execute(sql.SQL("SELECT count(*) FROM {}").format(sql.Identifier(table))).fetchone()[0]
            if rows != manifest["tables"][table]["rows"]:
                raise RestoreRefused(f"{table}: loaded {rows} rows, manifest says {manifest['tables'][table]['rows']}")
            loaded[table] = rows
        # Move each id sequence past the loaded ids, so new rows (a new field report) get fresh ids.
        serials = conn.execute(
            """SELECT table_name, column_name FROM information_schema.columns
                WHERE table_schema = current_schema() AND column_default LIKE 'nextval(%%'""").fetchall()
        if not serials:
            raise RestoreRefused("no id sequences found in the current schema; nothing was loaded")
        for table, column in serials:
            conn.execute(
                sql.SQL("SELECT setval(pg_get_serial_sequence(%s, %s), COALESCE((SELECT max({}) FROM {}), 0) + 1, false)")
                .format(sql.Identifier(column), sql.Identifier(table)), (table, column))
    return loaded


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m nightwatch.snapshot", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    ex = sub.add_parser("export", help="write the snapshot from DATABASE_URL (or .streamlit/secrets.toml)")
    ex.add_argument("--out", type=Path, default=DEFAULT_DIR)
    re_ = sub.add_parser("restore", help="load the snapshot into the EMPTY database at DATABASE_URL")
    re_.add_argument("--from", dest="src", type=Path, default=DEFAULT_DIR)
    args = ap.parse_args(argv)

    # restore never falls back to .streamlit/secrets.toml: that file points at the hosted database.
    dsn = os.environ.get("DATABASE_URL") if args.cmd == "restore" else db.dsn_from_env_or_secrets()
    if not dsn:
        print("Set DATABASE_URL first (README, 'Rebuild the database from the data snapshot').", file=sys.stderr)
        return 2
    target = psycopg.conninfo.conninfo_to_dict(dsn)
    print(f"Database: {target.get('dbname', '?')} on {target.get('host') or 'this computer'}")
    with db.connect(dsn) as conn:
        if args.cmd == "export":
            m = export(conn, args.out)
            print(f"Snapshot written to {args.out} at {m['exported_at_utc']}:")
            for t, info in m["tables"].items():
                print(f"  {t:20s} {info['rows']:>8,} rows")
        else:
            try:
                loaded = restore(conn, args.src)
            except RestoreRefused as exc:
                print(f"Restore refused: {exc}", file=sys.stderr)
                return 1
            print("Snapshot restored and checked:")
            for t, n in loaded.items():
                print(f"  {t:20s} {n:>8,} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
