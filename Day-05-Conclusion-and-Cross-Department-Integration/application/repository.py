"""SQLite ownership, explicit write transactions and read models."""
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sqlite3
from uuid import uuid4

SCHEMA = Path(__file__).with_name("schema.sql")


def key():
    return uuid4().hex


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@contextmanager
def database(write=False):
    path = Path(os.getenv("E360_DB_PATH", "runtime/enterprise360.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    try:
        with db:
            if write:
                db.execute("BEGIN IMMEDIATE")
            yield db
    finally:
        db.close()


def initialise():
    with database() as db:
        db.executescript(SCHEMA.read_text(encoding="utf-8"))


def rows(db, sql, params=()):
    return [dict(row) for row in db.execute(sql, params)]


def audit(db, case, actor, action, detail):
    db.execute("INSERT INTO audit_events VALUES (?,?,?,?,?,?,?)",
               (key(), case["case_id"], case["revision"], actor, action, now(), json.dumps(detail)))


def related(db, case):
    identity = (case["case_id"], case["revision"])
    result = {"case": case}
    for table in ("gates", "reviews", "evidence"):
        result[table] = rows(db, f"SELECT * FROM {table} WHERE case_id=? AND revision=? ORDER BY rowid", identity)
    for table in ("decisions", "audit_events"):
        result[table] = rows(db, f"SELECT * FROM {table} WHERE case_id=? ORDER BY rowid DESC", identity[:1])
    return result
