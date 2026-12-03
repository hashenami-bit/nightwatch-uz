"""Run the stakeholder and monitoring queries in db/queries.sql (proposal v3 section 7, D021).

    python -m nightwatch.queries                       # print every query's result
    python -m nightwatch.queries --markdown FILE.md    # also write the results as Markdown tables

Read-only: every query runs inside a transaction that is rolled back.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from . import db

QUERY_FILE = Path(__file__).resolve().parents[2] / "db" / "queries.sql"


@dataclass
class Query:
    name: str
    why: str
    sql: str


def load(path: Path = QUERY_FILE) -> list[Query]:
    parts = re.split(r"^-- name: (\S+)\s*$", path.read_text(), flags=re.M)
    queries = []
    for name, body in zip(parts[1::2], parts[2::2]):
        why = " ".join(m.strip() for m in re.findall(r"^-- (?:why:)?\s*(.*)$", body.split("\nSELECT")[0], flags=re.M))
        queries.append(Query(name, why.strip(), body.strip()))
    return queries


def run(conn, query: Query) -> tuple[list[str], list[tuple]]:
    try:
        cur = conn.execute(query.sql)
        return [c.name for c in cur.description], cur.fetchall()
    finally:
        conn.rollback()


def to_markdown(name: str, why: str, cols: list[str], rows: list[tuple]) -> str:
    def cell(v):
        return "" if v is None else str(v)
    lines = [f"## {name}", "", why, "", f"{len(rows)} rows.", "",
             "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m nightwatch.queries", description=__doc__.splitlines()[0])
    ap.add_argument("--markdown", type=Path, help="also write all results to this Markdown file")
    args = ap.parse_args(argv)
    dsn = db.dsn_from_env_or_secrets()
    if not dsn:
        print("Set DATABASE_URL first.", file=sys.stderr)
        return 2
    sections = []
    with db.connect(dsn) as conn:
        for q in load():
            cols, rows = run(conn, q)
            print(f"\n{q.name}: {len(rows)} rows\n  " + " | ".join(cols))
            for row in rows[:12]:
                print("  " + " | ".join("" if v is None else str(v) for v in row))
            if len(rows) > 12:
                print(f"  ... {len(rows) - 12} more rows")
            sections.append(to_markdown(q.name, q.why, cols, rows))
    if args.markdown:
        args.markdown.write_text("# Query results\n\nMade by `python -m nightwatch.queries --markdown`.\n\n"
                                 + "\n".join(sections))
        print(f"\nWrote {args.markdown}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
