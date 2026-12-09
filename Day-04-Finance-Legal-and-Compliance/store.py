"""SQLite schema and deterministic fictional portfolio."""
import os
import random
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path

HOME = Path(__file__).resolve().parent
MONTH = "2026-12"
AS_OF = date(2026, 12, 9)
DEPTS = {"Finance": "FIN-01", "Operations": "OPS-01", "Technology": "TEC-01"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS suppliers(code TEXT PRIMARY KEY,name TEXT NOT NULL,approved INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS orders(code TEXT PRIMARY KEY,supplier TEXT REFERENCES suppliers(code),department TEXT,total INTEGER);
CREATE TABLE IF NOT EXISTS documents(id INTEGER PRIMARY KEY,name TEXT,kind TEXT,mime TEXT,content BLOB,body TEXT,method TEXT);
CREATE TABLE IF NOT EXISTS invoices(id INTEGER PRIMARY KEY,document_id INTEGER REFERENCES documents(id),number TEXT,supplier TEXT,po TEXT,issued TEXT,due TEXT,currency TEXT,lines TEXT,subtotal INTEGER,tax INTEGER,total INTEGER,department TEXT,status TEXT DEFAULT 'Pending',revision INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY,description TEXT,department TEXT,category TEXT,total INTEGER,period TEXT,document_id INTEGER REFERENCES documents(id),status TEXT DEFAULT 'Pending');
CREATE TABLE IF NOT EXISTS ledger(id INTEGER PRIMARY KEY,period TEXT,department TEXT,kind TEXT,amount INTEGER,source TEXT,source_id INTEGER,UNIQUE(source,source_id));
CREATE TABLE IF NOT EXISTS contracts(id INTEGER PRIMARY KEY,document_id INTEGER REFERENCES documents(id),title TEXT,parties TEXT,expires TEXT,clauses TEXT);
CREATE TABLE IF NOT EXISTS findings(id INTEGER PRIMARY KEY,contract_id INTEGER REFERENCES contracts(id),rule TEXT,severity TEXT,passage TEXT,action TEXT,status TEXT DEFAULT 'Open');
CREATE TABLE IF NOT EXISTS budgets(period TEXT,department TEXT,amount INTEGER,threshold INTEGER,PRIMARY KEY(period,department));
CREATE TABLE IF NOT EXISTS policies(code TEXT PRIMARY KEY,title TEXT,threshold INTEGER,enabled INTEGER,description TEXT);
CREATE TABLE IF NOT EXISTS exceptions(id INTEGER PRIMARY KEY,policy TEXT REFERENCES policies(code),entity TEXT,record_id TEXT,severity TEXT,detail TEXT,status TEXT DEFAULT 'Open',comment TEXT DEFAULT '',UNIQUE(policy,entity,record_id));
CREATE TABLE IF NOT EXISTS transactions(id INTEGER PRIMARY KEY,amount INTEGER,hour INTEGER,frequency INTEGER,repeated INTEGER,label INTEGER,split TEXT,status TEXT DEFAULT 'Open',comment TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY,ts TEXT,actor TEXT,action TEXT,entity TEXT,record_id TEXT,detail TEXT);
"""


def connect():
    path = Path(os.environ.get("FG_DATABASE", HOME / "runtime/finguard.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def rows(db, query, values=()):
    return [dict(row) for row in db.execute(query, values)]


def audit(db, actor, action, entity, record, detail=""):
    db.execute("INSERT INTO audit(ts,actor,action,entity,record_id,detail) VALUES(?,?,?,?,?,?)",
               (datetime.now(timezone.utc).isoformat(timespec="seconds"), actor, action, entity, str(record), detail))


def initialise():
    with connect() as db:
        db.executescript(SCHEMA)
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM suppliers LIMIT 1").fetchone():
            return
        db.executemany("INSERT INTO suppliers VALUES(?,?,?)", [
            ("S100","Meridian Office Systems",1),("S200","Selat Cloud Services",1),("S300","Puncak Pilot Trading",0)])
        db.executemany("INSERT INTO orders VALUES(?,?,?,?)", [
            ("PO4401","S100","Operations",118800),("PO4402","S200","Technology",850000),("PO4403","S300","Finance",360000)])
        db.executemany("INSERT INTO policies VALUES(?,?,?,?,?)", [
            ("P01","Secondary invoice approval",500000,1,"Invoices above this amount in MYR cents require a second distinct synthetic reviewer."),
            ("P02","Duplicate invoice",0,1,"Investigate reused invoice numbers for the same supplier."),
            ("P03","Expense attachment",0,1,"Every submitted expense requires a supporting document."),
            ("P04","Approved supplier",0,1,"Invoice supplier must be approved."),
            ("P05","Contract expiry review",30,1,"Review contracts with expiry within this number of days or already expired."),
            ("P06","Budget escalation",0,1,"Investigate posted spend above the configured budget threshold."),
            ("P07","Escalated contract clause",0,1,"Track a contract finding escalated by a reviewer.")])
        rng = random.Random(404)
        for i in range(36):
            period = f"{2024+i//12}-{i%12+1:02}"
            for j, department in enumerate(DEPTS):
                revenue = 5700000 + i*95000 + j*780000 + rng.randint(-410000,410000)
                spend = 3900000 + i*46000 + j*440000 + rng.randint(-250000,250000)
                for kind, amount in (("Revenue", revenue),("Expense",spend)):
                    db.execute("INSERT INTO ledger(period,department,kind,amount,source) VALUES(?,?,?,?,?)",
                               (period,department,kind,amount,"Synthetic history"))
                db.execute("INSERT INTO budgets VALUES(?,?,?,?)",(period,department,spend+120000,5))
        for i in range(126):
            anomaly = i >= 115
            features = (rng.randint(870000,2100000), rng.choice([1,2,3,23]), rng.randint(9,18),1) if anomaly else (
                rng.randint(9000,165000),rng.randint(7,19),rng.randint(1,5),int(i%29==0))
            db.execute("INSERT INTO transactions(amount,hour,frequency,repeated,label,split) VALUES(?,?,?,?,?,?)",
                       (*features,int(anomaly),"Train" if i<90 else "Evaluation"))
        audit(db,"Seeder","Initialised synthetic records","System","404")
