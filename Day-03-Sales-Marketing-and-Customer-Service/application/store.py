"""SQLite records, validation and atomic CRM changes."""
import json
import os
import sqlite3
from contextlib import closing, contextmanager
from datetime import date
from pathlib import Path
from uuid import uuid4

from ai import lead, sentiment
from data import CAMPAIGNS, CUSTOMERS, FEEDBACK, LEADS, PIPE, POLICIES, SALES, TICKETS

# Ordered columns also define the business forms.
FIELDS = {
    "accounts": dict(name="text", segment=("Growth","Enterprise","Small business"), value="money",
                     health=("Active","Renewal due","At risk"), next_step="text"),
    "contacts": dict(account_id="accounts", name="text", role="text"),
    "leads": dict(account_id="accounts", channel="text", stage=("Discovery","Qualified","Lost"),
                  engagement=100, visits=100, fit=100, days_idle=365),
    "opportunities": dict(account_id="accounts", name="text", stage=("Discovery","Qualified","Proposal","Negotiation","Won","Lost"),
                          value="money", close_month="month"),
    "campaigns": dict(name="text", channel=("Email","Webinar","Paid search","Organic search","Social update"),
                      status=("Planned","Approved (simulation)","Active","Paused","Completed"), impressions=100000000,
                      clicks=100000000, conversions=100000000, spend="money"),
    "feedback": dict(account_id="accounts", channel=("Chat","Email","Survey"), comment="long"),
    "tickets": dict(account_id="accounts", issue="text", status=("Open","Investigating","Pending customer","Escalated","Resolved"),
                    priority=("Normal","High","Critical"), notes="long_optional"),
    "articles": dict(title="text", body="long"),
    "activities": dict(account_id="accounts", description="long"),
    "sales": dict(period="month", revenue="money"),
}
PREFIX = dict(accounts="C", contacts="CT", leads="L", opportunities="OP", campaigns="CP", feedback="F",
              tickets="T", articles="CS", activities="AC", sales="S", drafts="DR", conversations="CH")

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts(id TEXT PRIMARY KEY, name TEXT UNIQUE NOT NULL, segment TEXT NOT NULL, value REAL NOT NULL, health TEXT NOT NULL, next_step TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS contacts(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), name TEXT NOT NULL, role TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS leads(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), channel TEXT NOT NULL, stage TEXT NOT NULL, engagement INTEGER NOT NULL, visits INTEGER NOT NULL, fit INTEGER NOT NULL, days_idle INTEGER NOT NULL, score TEXT);
CREATE TABLE IF NOT EXISTS opportunities(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), name TEXT NOT NULL, stage TEXT NOT NULL, value REAL NOT NULL, close_month TEXT NOT NULL, lead_id TEXT UNIQUE REFERENCES leads(id));
CREATE TABLE IF NOT EXISTS campaigns(id TEXT PRIMARY KEY, name TEXT NOT NULL, channel TEXT NOT NULL, status TEXT NOT NULL, impressions INTEGER NOT NULL, clicks INTEGER NOT NULL, conversions INTEGER NOT NULL, spend REAL NOT NULL);
CREATE TABLE IF NOT EXISTS feedback(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), channel TEXT NOT NULL, comment TEXT NOT NULL, analysis TEXT);
CREATE TABLE IF NOT EXISTS tickets(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), issue TEXT NOT NULL, status TEXT NOT NULL, priority TEXT NOT NULL, notes TEXT NOT NULL DEFAULT '', age INTEGER NOT NULL DEFAULT 0, feedback_id TEXT UNIQUE REFERENCES feedback(id));
CREATE TABLE IF NOT EXISTS articles(id TEXT PRIMARY KEY, title TEXT NOT NULL, body TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS activities(id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(id), description TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS sales(id TEXT PRIMARY KEY, period TEXT UNIQUE NOT NULL, revenue REAL NOT NULL);
CREATE TABLE IF NOT EXISTS drafts(id TEXT PRIMARY KEY, campaign_id TEXT NOT NULL REFERENCES campaigns(id), channel TEXT NOT NULL, prompt TEXT NOT NULL, body TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Draft');
CREATE TABLE IF NOT EXISTS conversations(id TEXT PRIMARY KEY, account_id TEXT REFERENCES accounts(id), question TEXT NOT NULL, result TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, entity TEXT NOT NULL, record_id TEXT NOT NULL, action TEXT NOT NULL, details TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY);
"""

def db_path():
    return Path(os.environ.get("C360_DB", Path(__file__).resolve().parents[1] / "runtime" / "customer360.sqlite3"))

def insert(db, entity, record):
    names = ", ".join(record)
    params = ", ".join("?" for _ in record)
    db.execute(f"INSERT INTO {entity} ({names}) VALUES ({params})", tuple(record.values()))

def seed(db):
    if db.execute("SELECT 1 FROM metadata WHERE key='seed-v1'").fetchone():
        return
    db.execute("INSERT INTO metadata VALUES ('seed-v1')")
    db.executemany("INSERT INTO accounts VALUES (?,?,?,?,?,?)", CUSTOMERS)
    accounts = {row[1]: row[0] for row in CUSTOMERS}
    for i, (account, name, *_) in enumerate(CUSTOMERS, 1):
        insert(db, "contacts", dict(id=f"CT-{i}",account_id=account,name=f"{name} demo liaison",role="Operations"))
    for key,name,channel,stage,*values in LEADS:
        db.execute("INSERT INTO leads VALUES (?,?,?,?,?,?,?,?,?)",
                   (key,accounts[name],channel,stage,*values,json.dumps(lead(values))))
    for key,name,stage,value,month in PIPE:
        period={"Nov":"2026-11","Dec":"2026-12","Jan":"2027-01"}[month]
        db.execute("INSERT INTO opportunities VALUES (?,?,?,?,?,?,NULL)", (key,accounts[name],f"{name} opportunity",stage,value,period))
    db.executemany("INSERT INTO campaigns VALUES (?,?,?,?,?,?,?,?)", [(f"CP-{i}",*row) for i,row in enumerate(CAMPAIGNS,1)])
    for key,name,channel,comment,_ in FEEDBACK:
        db.execute("INSERT INTO feedback VALUES (?,?,?,?,?)",(key,accounts[name],channel,comment,json.dumps(sentiment(comment))))
    for key,name,issue,status,priority,age in TICKETS:
        db.execute("INSERT INTO tickets(id,account_id,issue,status,priority,age) VALUES (?,?,?,?,?,?)",
                   (key,accounts[name],issue,status,priority,age))
    db.executemany("INSERT INTO articles VALUES (?,?,?)",[(key,*row) for key,row in POLICIES.items()])
    db.executemany("INSERT INTO sales VALUES (?,?,?)",[(f"S-{i}",f"2026-{i:02}",v*1000) for i,v in enumerate(SALES,1)])
    audit(db,"database","seed-v1","Seeded","Loaded fictional accounts, activity and commercial history.")

@contextmanager
def transaction(write=False):
    path=db_path()
    path.parent.mkdir(parents=True,exist_ok=True)
    with closing(sqlite3.connect(path,timeout=10)) as db, db:
        db.row_factory=sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='metadata'").fetchone():
            db.executescript(SCHEMA)
        if write or not db.execute("SELECT 1 FROM metadata WHERE key='seed-v1'").fetchone():
            db.execute("BEGIN IMMEDIATE")
            seed(db)
        yield db

def audit(db, entity, key, action, details):
    db.execute("INSERT INTO audit(entity,record_id,action,details) VALUES (?,?,?,?)",(entity,key,action,details))

def rows(db, sql, params=()):
    return [tuple(row) for row in db.execute(sql,params)]

def find(db, entity, key):
    if entity not in {*FIELDS,"drafts","conversations"}:
        raise ValueError("Unknown record type.")
    record=db.execute(f"SELECT * FROM {entity} WHERE id=?",(key,)).fetchone()
    if not record:
        raise ValueError("The selected record no longer exists.")
    return dict(record)

def tidy(value, label, limit=200, optional=False):
    value="" if value is None else str(value).strip()
    if (not value and not optional) or len(value)>limit:
        raise ValueError(f"{label} must contain up to {limit} characters.")
    return value

def clean(db, entity, inputs):
    record={}
    for field, rule in FIELDS[entity].items():
        label=field.replace("_"," ").capitalize()
        raw=inputs.get(field,"")
        if isinstance(rule,tuple):
            if raw not in rule:
                raise ValueError(f"Select a valid {label.lower()}.")
            value=raw
        elif isinstance(rule,int) or rule=="money":
            try:
                value=float(raw) if rule=="money" else int(raw)
            except (TypeError,ValueError):
                raise ValueError(f"{label} must be numeric.") from None
            if not 0<=value<=(1_000_000_000 if rule=="money" else rule):
                raise ValueError(f"{label} is out of range.")
            if rule=="money":
                value=round(value,2)
        elif rule=="month":
            value=tidy(raw,label,7)
            if len(value)!=7:
                raise ValueError(f"{label} must use YYYY-MM.")
            date.fromisoformat(value+"-01")
        elif rule=="accounts":
            value=tidy(raw,label)
            find(db,"accounts",value)
        else:
            value=tidy(raw,label,1000 if rule.startswith("long") else 200,rule.endswith("optional"))
        record[field]=value
    if entity=="campaigns" and not record["conversions"]<=record["clicks"]<=record["impressions"]:
        raise ValueError("Conversions cannot exceed clicks, and clicks cannot exceed impressions.")
    return record

def new_key(db,entity):
    if entity=="articles":
        number=db.execute("SELECT coalesce(max(CAST(substr(id,4) AS INTEGER)),0)+1 FROM articles").fetchone()[0]
        return f"CS-{number:02}"
    return f"{PREFIX[entity]}-{uuid4().hex[:10]}"


def update(db,entity,key,values):
    assignments=", ".join(f"{field}=?" for field in values)
    db.execute(f"UPDATE {entity} SET {assignments} WHERE id=?",(*values.values(),key))

def save(db, entity, inputs, key=""):
    previous=find(db,entity,key) if key else None
    values=clean(db,entity,inputs)
    if entity=="campaigns" and values["status"]=="Approved (simulation)" and (not previous or previous["status"]!=values["status"]):
        raise ValueError("Approve a reviewed draft using the campaign approval action.")
    if entity=="leads":
        values["score"]=json.dumps(lead([values[k] for k in ("engagement","visits","fit","days_idle")]))
    if entity=="feedback":
        values["analysis"]=json.dumps(sentiment(values["comment"]))
    if key:
        update(db,entity,key,values)
    else:
        key=new_key(db,entity)
        insert(db,entity,dict(id=key,**values))
    audit(db,entity,key,"Updated" if previous else "Created",
          f"Status: {values.get('status',values.get('stage'))}" if "status" in values or "stage" in values else "Saved record.")
    return key

def workflow(db, action, form):
    if action=="convert":
        source=find(db,"leads",form.get("record_id"))
        if source["stage"]!="Qualified":
            raise ValueError("Qualify the lead before creating an opportunity.")
        data={"account_id":source["account_id"],"stage":"Qualified","name":form.get("name"),
              "value":form.get("value"),"close_month":form.get("close_month")}
        key=save(db,"opportunities",data)
        update(db,"opportunities",key,{"lead_id":source["id"]})
        audit(db,"leads",source["id"],"Converted",f"Opportunity {key}.")
        return key
    if action=="ticket":
        source=find(db,"feedback",form.get("record_id"))
        key=save(db,"tickets",dict(account_id=source["account_id"],issue=form.get("issue"),status="Open",priority="High",notes="Created during human feedback review."))
        update(db,"tickets",key,{"feedback_id":source["id"]})
        audit(db,"feedback",source["id"],"Escalated",f"Ticket {key}.")
        return key
    if action=="edit_draft":
        row=find(db,"drafts",form.get("record_id"))
        body=tidy(form.get("body",""),"Draft body",6000)
        status=form.get("status")
        if status not in ("Draft","Reviewed"):
            raise ValueError("Select Draft or Reviewed.")
        update(db,"drafts",row["id"],{"body":body,"status":status})
        audit(db,"drafts",row["id"],"Edited",status)
        return row["id"]
    if action=="approve_campaign":
        draft=find(db,"drafts",form.get("record_id"))
        campaign=find(db,"campaigns",draft["campaign_id"])
        if draft["status"]!="Reviewed" or campaign["status"] not in ("Planned","Paused"):
            raise ValueError("Approval requires a reviewed draft and a planned or paused campaign.")
        update(db,"campaigns",campaign["id"],{"status":"Approved (simulation)"})
        audit(db,"campaigns",campaign["id"],"Approved (simulation)",f"Reviewed draft {draft['id']}. No delivery.")
        return campaign["id"]
    if action=="escalate":
        row=find(db,"conversations",form.get("record_id"))
        if row["status"]=="Escalated":
            raise ValueError("Already in the specialist queue.")
        update(db,"conversations",row["id"],{"status":"Escalated"})
        audit(db,"conversations",row["id"],"Escalated (simulation)","Queued for a human specialist.")
        return row["id"]
    raise ValueError("Unknown workflow action.")
