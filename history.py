"""Single-user SQLite history. Store only review summaries and optional totals."""
from contextlib import contextmanager
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

from flask import current_app, g


@contextmanager
def connection():
    if current_app.config.get("AUTHENTICATED"):
        path = current_app.config["WORKSPACES"] / (g.workspace + ".sqlite3")
    else:
        path = Path(current_app.config["DATABASE"])
    path.parent.mkdir(mode=0o700, exist_ok=True, parents=True)
    db = sqlite3.connect(path)
    try:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("""CREATE TABLE IF NOT EXISTS runs (
            id TEXT PRIMARY KEY, completed TEXT NOT NULL, decision TEXT NOT NULL,
            name TEXT NOT NULL, summary TEXT NOT NULL)""")
        db.execute("""CREATE TABLE IF NOT EXISTS metrics (
            id TEXT PRIMARY KEY REFERENCES runs(id),
            old_m INTEGER NOT NULL CHECK(old_m>=0), old_f INTEGER NOT NULL CHECK(old_f>=0),
            new_m INTEGER NOT NULL CHECK(new_m>=0), new_f INTEGER NOT NULL CHECK(new_f>=0))""")
        with db:
            yield db
    finally:
        db.close()


def save_review(*, run_id, info, decision, status, reported, reason, action, counts, slug):
    summary = dict(schema=1, synthetic=True, mode="Simulated verification",
                   info=info, status=status, reported=reported, reason=reason,
                   action=action, slug=slug)
    with connection() as db:
        db.execute("INSERT INTO runs VALUES (?,?,?,?,?)",
                   (run_id, datetime.now(timezone.utc).isoformat(), decision,
                    info["name"], json.dumps(summary)))
        if status == "Match" and counts is not None:
            values = [counts[side][field] for side in ("baseline", "requested")
                      for field in ("misses", "false_alarms")]
            db.execute("INSERT INTO metrics VALUES (?,?,?,?,?)", (run_id, *values))


def get_review(run_id):
    with connection() as db:
        row = db.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
        if row is None:
            return None
        record = json.loads(row["summary"])
        m = db.execute("SELECT * FROM metrics WHERE id=?", (run_id,)).fetchone()
        counts = None
        if m and record["status"] == "Match":
            counts = dict(baseline=dict(misses=m["old_m"], false_alarms=m["old_f"]),
                          requested=dict(misses=m["new_m"], false_alarms=m["new_f"]))
        return dict(record, counts=counts, decision=row["decision"], run_id=run_id,
                    completed=row["completed"])


def overview(limit):
    with connection() as db:
        db.execute("BEGIN")
        totals = dict(db.execute("SELECT decision, count(*) FROM runs GROUP BY decision"))
        rows = db.execute("SELECT id, completed, decision, name FROM runs ORDER BY completed DESC LIMIT ?",
                          (limit,)).fetchall()
        return dict(rows=rows, totals=totals, total=sum(totals.values()))
