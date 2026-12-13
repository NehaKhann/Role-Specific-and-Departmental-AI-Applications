"""Atomic human decisions and the connected recruitment workflow."""
from datetime import date, datetime, timedelta, timezone
import sqlite3
from fastapi import HTTPException

from intelligence import extract_pdf, skill_evidence

ADMIN = "Administrator"
MANAGER = "Hiring manager"
RECRUITER = "Recruiter"
STAFF = {ADMIN, MANAGER, RECRUITER}

ACTIONS = {
    "plan": ("planning", {ADMIN, MANAGER}),
    "job": ("jobs", {ADMIN, RECRUITER}),
    "job-edit": ("jobs", {ADMIN, RECRUITER}),
    "job-criteria": ("jobs", {ADMIN, RECRUITER}),
    "candidate-details": ("applications", {ADMIN, RECRUITER}),
    "employee-edit": ("employees", {ADMIN, MANAGER}),
    "job-status": ("jobs", {ADMIN, RECRUITER}),
    "apply": ("portal", {"Applicant"}),
    "review": ("applications", {ADMIN, RECRUITER}),
    "interview": ("interviews", STAFF),
    "interview-status": ("interviews", STAFF),
    "offer": ("offers", STAFF),
    "offer-status": ("offers", {ADMIN, MANAGER}),
    "employee": ("employees", {ADMIN, MANAGER}),
    "task": ("onboarding", {ADMIN, MANAGER}),
    "clock-in": ("leave", {ADMIN, MANAGER, "Employee"}),
    "clock-out": ("leave", {ADMIN, MANAGER, "Employee"}),
    "leave": ("leave", {ADMIN, MANAGER}),
    "leave-status": ("leave", {ADMIN, MANAGER}),
    "performance": ("performance", {ADMIN, MANAGER}),
    "performance-status": ("performance", {ADMIN, MANAGER}),
    "learning": ("learning", {ADMIN, MANAGER}),
    "learning-status": ("learning", {ADMIN, MANAGER}),
    "employee-status": ("employees", {ADMIN, MANAGER}),
}

TRANSITIONS = {
    "job-status": ("jobs", {"Draft": {"Open"}, "Open": {"Closed"}}),
    "interview-status": ("interviews", {"Scheduled": {"Completed", "Cancelled"}}),
    "offer-status": ("offers", {"Pending review": {"Approved","Rejected","Withdrawn"}, "Approved": {"Accepted","Rejected","Withdrawn"}}),
    "task": ("tasks", {"Pending": {"In progress"}, "In progress": {"Completed"}}),
    "leave-status": ("leave_requests", {"Requested": {"Approved","Rejected","Declined"}}),
    "performance-status": ("performance", {"Draft": {"Reviewed"}}),
    "learning-status": ("learning", {"Planned": {"In progress"}, "In progress": {"Completed"}}),
    "employee-status": ("employees", {"Active": {"Inactive"}, "Inactive": {"Active"}}),
}


def number(form, key, minimum=1, maximum=1_000_000):
    try:
        value = int(form.get(key, ""))
        if minimum <= value <= maximum:
            return value
    except (TypeError, ValueError):
        pass
    raise HTTPException(422, f"{key.replace('_',' ').capitalize()} must be a whole number from {minimum} to {maximum}.")


def field(form, key, maximum=200):
    value = str(form.get(key, "")).strip()
    if not 1 <= len(value) <= maximum:
        raise HTTPException(422, f"{key.replace('_',' ').capitalize()} requires 1–{maximum} characters.")
    return value


def day(form, key):
    try:
        return date.fromisoformat(field(form, key, 10))
    except ValueError as error:
        raise HTTPException(422, "Use a valid calendar date.") from error


def get(db, table, key):
    row = db.execute(f"SELECT * FROM {table} WHERE id=?", (key,)).fetchone()
    if not row:
        raise HTTPException(404, "Record not found.")
    return row


def change(db, table, key, status, transitions):
    current = get(db, table, key)
    if status not in transitions.get(current["status"], ()):
        raise HTTPException(409, f"A record in {current['status']} cannot move to {status}.")
    db.execute(f"UPDATE {table} SET status=? WHERE id=?", (status, key))
    return key


def record_attendance(db, user, action, employee_id):
    if user["role"] == "Employee" and not db.execute(
            "SELECT 1 FROM employee_accounts WHERE user_id=? AND employee=?", (user["id"],employee_id)).fetchone():
        raise HTTPException(403, "You can record attendance only for your linked employee record.")
    employee = get(db, "employees", employee_id)
    shift = db.execute("SELECT id,clock_in FROM attendance WHERE employee=? AND clock_out IS NULL",
                       (employee_id,)).fetchone()
    now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    if action == "clock-in":
        if employee["status"] != "Active":
            raise HTTPException(409, "Only active employees can clock in.")
        if shift:
            raise HTTPException(409, "This employee already has an open shift. Clock out first.")
        today = date.today().isoformat()
        if db.execute("""SELECT 1 FROM leave_requests WHERE employee=? AND status='Approved'
                         AND start<=? AND finish>=?""", (employee_id,today,today)).fetchone():
            raise HTTPException(409, "This employee has approved leave today.")
        return db.execute("INSERT INTO attendance(employee,clock_in) VALUES (?,?)", (employee_id,now)).lastrowid
    if not shift:
        raise HTTPException(409, "There is no open shift to clock out from.")
    if now < shift["clock_in"]:
        raise HTTPException(409, "The system clock is earlier than the recorded clock-in.")
    db.execute("UPDATE attendance SET clock_out=? WHERE id=?", (now,shift["id"]))
    return shift["id"]


def execute(db, user, form, resume=None):
    action = form.get("action", "")
    if action not in ACTIONS or user["role"] not in ACTIONS[action][1]:
        raise HTTPException(403, "The signed-in role cannot perform this action.")
    db.execute("BEGIN IMMEDIATE")
    insert = lambda sql, values: db.execute(sql, values).lastrowid
    try:
        if action in TRANSITIONS:
            table, transitions = TRANSITIONS[action]
            key = number(form,"id")
            status = field(form,"status")
            if action == "offer-status" and status in {"Rejected","Withdrawn"} and db.execute(
                    "SELECT 1 FROM employees WHERE candidate=(SELECT candidate FROM offers WHERE id=?)",(key,)).fetchone():
                raise HTTPException(409,"An employee record already exists for this offer.")
            change(db,table,key,status,transitions)
        elif action in {"clock-in", "clock-out"}:
            key = record_attendance(db,user,action,number(form,"employee"))
        elif action == "plan":
            key = insert("INSERT INTO plans(department,positions,rationale) VALUES(?,?,?)",
                         (field(form,"department"),number(form,"positions",1,200),field(form,"rationale",1000)))
        elif action == "job":
            plan = number(form,"plan")
            get(db,"plans",plan)
            key = insert("INSERT INTO jobs(plan_id,title,skills,description) VALUES(?,?,?,?)",
                         (plan,field(form,"title"),field(form,"skills"),field(form,"description",5000)))
        elif action == "job-edit":
            key = number(form,"id")
            if get(db,"jobs",key)["status"] != "Draft":
                raise HTTPException(409,"Only draft vacancies can be edited.")
            db.execute("UPDATE jobs SET title=?,skills=?,description=? WHERE id=?",
                       (field(form,"title"),field(form,"skills"),field(form,"description",5000),key))
        elif action == "job-criteria":
            key = number(form,"id")
            if get(db,"jobs",key)["status"] != "Open":
                raise HTTPException(409,"Only open vacancies can use the criteria correction form.")
            db.execute("UPDATE jobs SET skills=? WHERE id=?", (field(form,"skills"),key))
        elif action == "candidate-details":
            key = number(form,"id")
            get(db,"candidates",key)
            db.execute("""INSERT INTO candidate_details(candidate,qualification,years) VALUES(?,?,?)
                          ON CONFLICT(candidate) DO UPDATE SET
                              qualification=excluded.qualification,years=excluded.years""",
                       (key,field(form,"qualification"),number(form,"years",0,80)))
        elif action == "employee-edit":
            key = number(form,"id")
            if get(db,"employees",key)["status"] != "Active":
                raise HTTPException(409,"Reactivate the employee before editing work details.")
            db.execute("UPDATE employees SET department=?,skills=? WHERE id=?",
                       (field(form,"department"),field(form,"skills"),key))
        elif action == "apply":
            job = get(db,"jobs",number(form,"job"))
            if job["status"] != "Open":
                raise HTTPException(409, "This vacancy is closed to applications.")
            key = insert("INSERT INTO candidates(name,owner,job_id,resume) VALUES(?,?,?,?)",
                         (field(form,"name"),user["id"],job["id"],resume or field(form,"resume",12000)))
        elif action == "review":
            note = field(form,"review_note",500)
            key = change(db,"candidates",number(form,"id"),"Human reviewed",{"Submitted":{"Human reviewed"}})
            db.execute("INSERT INTO audit(actor,action,entity,record) VALUES(?,?,?,?)",(user["id"],note,"screening note",key))
        elif action == "interview":
            candidate = get(db,"candidates",number(form,"candidate"))
            if candidate["status"] != "Human reviewed":
                raise HTTPException(409, "A recruiter must review the application before scheduling.")
            meeting = day(form,"meeting")
            key = insert("INSERT INTO interviews(candidate,meeting,interviewer) VALUES(?,?,?)",
                         (candidate["id"],meeting.isoformat(),field(form,"interviewer")))
        elif action == "offer":
            candidate = get(db,"candidates",number(form,"candidate"))
            if not db.execute("SELECT 1 FROM interviews WHERE candidate=? AND status='Completed'", (candidate["id"],)).fetchone():
                raise HTTPException(409, "A completed interview is required.")
            key = insert("INSERT INTO offers(candidate,terms) VALUES(?,?)",(candidate["id"],field(form,"terms",1000)))
        elif action == "employee":
            offer = get(db,"offers",number(form,"offer"))
            if offer["status"] not in ("Approved","Accepted"):
                raise HTTPException(409, "A human manager must approve the offer before employee creation.")
            candidate = get(db,"candidates",offer["candidate"])
            start = day(form,"start")
            key = insert("INSERT INTO employees(candidate,name,department,skills) VALUES(?,?,?,?)",
                         (candidate["id"],candidate["name"],field(form,"department"),field(form,"skills")))
            for title, owner, due in (("Account setup","IT",0),("Manager orientation","Hiring manager",1),("Security training","Employee",7)):
                task = insert("INSERT INTO tasks(employee,title,owner,due) VALUES(?,?,?,?)",
                              (key,title,owner,(start+timedelta(days=due)).isoformat()))
                insert("INSERT INTO notifications(task,message) VALUES(?,?)",(task,"Simulated reminder to "+owner))
        elif action in {"leave","performance","learning"}:
            employee = get(db,"employees",number(form,"employee"))
            if employee["status"] != "Active":
                raise HTTPException(409, "Select an active synthetic employee.")
            if action == "leave":
                start, finish = day(form,"start"), day(form,"finish")
                if finish < start:
                    raise HTTPException(422,"The end date must be on or after the start.")
                key = insert("INSERT INTO leave_requests(employee,start,finish) VALUES(?,?,?)",
                             (employee["id"],start.isoformat(),finish.isoformat()))
            elif action == "performance":
                key = insert("INSERT INTO performance(employee,feedback,goal) VALUES(?,?,?)",
                             (employee["id"],field(form,"feedback",1000),field(form,"goal",1000)))
            else:
                key = insert("INSERT INTO learning(employee,skill,activity) VALUES(?,?,?)",
                             (employee["id"],field(form,"skill"),field(form,"activity")))
        db.execute("INSERT INTO audit(actor,action,entity,record) VALUES(?,?,?,?)",
                   (user["id"],action,"attendance" if action in {"clock-in","clock-out"} else ACTIONS[action][0],key))
        return key
    except sqlite3.IntegrityError as error:
        raise HTTPException(409, "This record already exists or conflicts with another record.") from error
