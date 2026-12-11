"""Relational storage for the synthetic local TalentMatch workflow."""
from contextlib import contextmanager
import os
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL,
 password TEXT NOT NULL, role TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users, expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS plans(id INTEGER PRIMARY KEY, department TEXT NOT NULL, positions INTEGER NOT NULL, rationale TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, plan_id INTEGER REFERENCES plans, title TEXT NOT NULL,
 skills TEXT NOT NULL, description TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Draft');
CREATE TABLE IF NOT EXISTS candidates(id INTEGER PRIMARY KEY, name TEXT NOT NULL, owner INTEGER NOT NULL REFERENCES users,
 job_id INTEGER NOT NULL REFERENCES jobs, resume TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Submitted', UNIQUE(owner,job_id));
CREATE TABLE IF NOT EXISTS interviews(id INTEGER PRIMARY KEY, candidate INTEGER NOT NULL UNIQUE REFERENCES candidates,
 meeting TEXT NOT NULL, interviewer TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Scheduled');
CREATE TABLE IF NOT EXISTS offers(id INTEGER PRIMARY KEY, candidate INTEGER NOT NULL UNIQUE REFERENCES candidates,
 terms TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pending review');
CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY, candidate INTEGER UNIQUE REFERENCES candidates, name TEXT NOT NULL,
 department TEXT NOT NULL, skills TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Active');
CREATE TABLE IF NOT EXISTS employee_accounts(
 user_id INTEGER PRIMARY KEY REFERENCES users, employee INTEGER NOT NULL UNIQUE REFERENCES employees);
CREATE TABLE IF NOT EXISTS attendance(
 id INTEGER PRIMARY KEY, employee INTEGER NOT NULL REFERENCES employees,
 clock_in TEXT NOT NULL, clock_out TEXT CHECK(clock_out >= clock_in));
CREATE UNIQUE INDEX IF NOT EXISTS attendance_one_open_shift ON attendance(employee) WHERE clock_out IS NULL;
CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, employee INTEGER NOT NULL REFERENCES employees, title TEXT NOT NULL,
 owner TEXT NOT NULL, due TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pending', UNIQUE(employee,title));
CREATE TABLE IF NOT EXISTS notifications(id INTEGER PRIMARY KEY, task INTEGER NOT NULL UNIQUE REFERENCES tasks, message TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS leave_requests(id INTEGER PRIMARY KEY, employee INTEGER NOT NULL REFERENCES employees,
 start TEXT NOT NULL, finish TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Requested');
CREATE TABLE IF NOT EXISTS performance(id INTEGER PRIMARY KEY, employee INTEGER NOT NULL REFERENCES employees, feedback TEXT NOT NULL,
 goal TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Draft');
CREATE TABLE IF NOT EXISTS learning(id INTEGER PRIMARY KEY, employee INTEGER NOT NULL REFERENCES employees, skill TEXT NOT NULL,
 activity TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Planned', UNIQUE(employee,skill));
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, actor INTEGER NOT NULL REFERENCES users, action TEXT NOT NULL,
 entity TEXT NOT NULL, record INTEGER NOT NULL, created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);

CREATE TABLE IF NOT EXISTS demo_datasets(name TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS candidate_details(candidate INTEGER PRIMARY KEY REFERENCES candidates,
 qualification TEXT NOT NULL, years INTEGER NOT NULL CHECK(years>=0));
CREATE TABLE IF NOT EXISTS employee_details(employee INTEGER PRIMARY KEY REFERENCES employees,
 job_title TEXT NOT NULL, experience_level TEXT NOT NULL, years INTEGER NOT NULL CHECK(years>=0));
CREATE TABLE IF NOT EXISTS workforce_history(series TEXT NOT NULL, month TEXT NOT NULL,
 headcount INTEGER NOT NULL CHECK(headcount>=0), PRIMARY KEY(series,month));
CREATE TABLE IF NOT EXISTS hr_policies(code TEXT PRIMARY KEY, title TEXT NOT NULL, text TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS courses(id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, skill TEXT NOT NULL,
 total_units INTEGER NOT NULL CHECK(total_units>0));
CREATE TABLE IF NOT EXISTS training_details(learning_id INTEGER PRIMARY KEY REFERENCES learning,
 course INTEGER NOT NULL REFERENCES courses, due TEXT NOT NULL, priority TEXT NOT NULL,
 finished_units INTEGER NOT NULL DEFAULT 0 CHECK(finished_units>=0));
"""

@contextmanager
def database(path=None):
    path = Path(path or os.environ.get("TALENT_DB", ROOT / "data" / "talentmatch.sqlite"))
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys=ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialise(path=None):
    from demo_data import base_reference_data
    with database(path) as db:
        db.executescript(SCHEMA)
        base_reference_data(db)
        db.execute("INSERT OR IGNORE INTO plans VALUES (1,'Operational Analytics',2,'Support incoming reporting work')")
        db.execute("INSERT OR IGNORE INTO jobs VALUES (1,1,'Operations Analyst','Python, SQL, reporting',"
                   "'Build recurring reports and review data quality with operations stakeholders.','Open')")
        db.execute("INSERT OR IGNORE INTO employees(id,name,department,skills) VALUES "
                   "(1,'Synthetic Employee 01','Operational Analytics','Python')")
