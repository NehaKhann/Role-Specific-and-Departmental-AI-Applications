"""Versioned fictional walkthrough records. Existing rows are never replaced."""
from datetime import date, timedelta
import secrets
import sqlite3

VERSION = "department-workforce-v1"
MONTHLY = (32, 33, 35, 36, 36, 38, 39, 38, 40, 41, 42, 44,
           43, 45, 46, 47, 46, 48, 49, 48, 50, 49, 51, 52)
BASE_HEADCOUNT = (40, 42, 43, 45, 46, 48, 49, 51, 50, 52, 54, 55, 56, 58, 57, 60)
BASE_POLICIES = {
    "P01": ("Security onboarding", "New hires must complete security training within seven days. Account access follows manager approval."),
    "P02": ("Leave", "Employees should submit planned leave at least five working days before the requested start. The hiring manager reviews and records a decision."),
    "P03": ("Recruitment", "Hiring decisions require documented human review. Skills evidence and model suggestions alone cannot determine an outcome."),
    "P04": ("Learning", "Managers and employees may agree skills-development goals and record course completion. Human review is required before treating a record as evidence of proficiency."),
    "P05": ("Data handling", "Recruitment records are available only to authorised staff. Use fictional candidate and employee data in this demonstration."),
}
EXTENDED_POLICIES = {
    "P06": ("Mandatory course escalation", "When a required course is overdue, the manager should confirm access and agree a revised deadline. Course activity alone does not prove competency."),
    "P07": ("Interview cancellation", "If a panel member cancels, record the change and confirm availability with the candidate before arranging a new review."),
    "P08": ("Offer acceptance", "Record the candidate's acceptance before confirming a start date. If the candidate declines, document the decision and stop onboarding."),
    "P09": ("Workforce planning", "Staffing forecasts support aggregate planning. Managers should review workload changes and validate any hiring request against actual staffing needs."),
}
JOBS = (
    ("Operations","Workforce Analyst",("Excel","SQL","workforce planning"),"Open"),
    ("Technology","Data Quality Analyst",("Python","SQL","data validation"),"Open"),
    ("Customer Experience","Service Team Lead",("coaching","service recovery","reporting"),"Open"),
    ("People Operations","Recruitment Coordinator",("interview scheduling","candidate communication","data privacy"),"Open"),
    ("Finance","Finance Operations Associate",("Excel","reconciliation","accounts payable"),"Open"),
    ("Warehouse","Inventory Control Specialist",("cycle counting","Excel","inventory control"),"Open"),
    ("Technology","IT Support Technician",("incident triage","access management","documentation"),"Open"),
    ("Operations","Site Operations Coordinator",("shift scheduling","process mapping","reporting"),"Closed"),
    ("Warehouse","Warehouse Team Lead",("coaching","inventory control","safety training"),"Closed"),
    ("People Operations","Learning Programme Coordinator",("course planning","coaching","reporting"),"Closed"),
    ("Finance","Planning and Reporting Analyst",("Excel","financial planning","reporting"),"Draft"),
    ("Customer Experience","Customer Insights Analyst",("SQL","reporting","service analytics"),"Draft"),
)
COURSES = (
    ("SQL Foundations","SQL",5), ("Spreadsheet Controls","Excel",4),
    ("Data Validation Workshop","data validation",6), ("People Manager Coaching","coaching",6),
    ("Privacy in Recruitment","data privacy",5), ("Warehouse Safety Refresher","safety training",4),
    ("Incident Triage Essentials","incident triage",6), ("Service Recovery Practicum","service recovery",5),
    ("Month-end Reconciliation","reconciliation",4), ("Inventory Accuracy Lab","cycle counting",5),
    ("Operational Reporting","reporting",5), ("Workforce Capacity Planning","workforce planning",4),
)
FIRST = ("Avery","Blair","Casey","Devin","Ellis","Finley","Harper","Jamie","Jordan","Kai",
         "Morgan","Quinn","Reese","Riley","Robin","Sam","Taylor")
LAST = ("Alder","Fenwick","Hartwell","Marsh","Vale","Whitlock","Pierce")
PROFILES = ("Associate","Practitioner","Senior","Lead")
QUALIFICATIONS = ("Vocational certificate","Diploma","Bachelor programme","Professional certificate",
                  "Apprenticeship","Relevant work portfolio")

def name(i):
    return f"{FIRST[i % len(FIRST)]} {LAST[(i // len(FIRST)) % len(LAST)]}"

def month_series(values):
    start=2026*12+11-len(values)
    return [(f"{i//12:04d}-{i%12+1:02d}",value) for i,value in enumerate(values,start)]

def base_reference_data(db):
    db.executemany("INSERT OR IGNORE INTO hr_policies VALUES(?,?,?)",
                   [(code,*policy) for code,policy in BASE_POLICIES.items()])
    db.executemany("INSERT OR IGNORE INTO workforce_history VALUES(?,?,?)",
                   [("baseline",month,n) for month,n in month_series(BASE_HEADCOUNT)])

def install_demo(path=None):
    from storage import database, initialise
    initialise(path)
    with database(path) as db:
        db.execute("BEGIN IMMEDIATE")
        if not db.execute("INSERT OR IGNORE INTO demo_datasets(name) VALUES(?)",(VERSION,)).rowcount:
            return False
        populate(db)
    return True

def populate(db):
    def add(sql, *values):
        return db.execute(sql,values).lastrowid

    def account(email, role):
        salt, digest = secrets.token_hex(16), secrets.token_hex(32)
        return add("INSERT INTO users(email,password,role) VALUES(?,?,?)",email,salt+":"+digest,role)

    def audit(action, area, key, stamp):
        add("INSERT INTO audit(actor,action,entity,record,created) VALUES(?,?,?,?,?)",
            actor,action,area,key,stamp+" 09:00:00")

    anchor=date(2026,12,9)
    actor=account("workforce-v1-audit@example.test","Administrator")
    known=db.execute("SELECT id FROM users WHERE email='applicant@example.test' AND role='Applicant'").fetchone()
    plans={}
    for department,_,_,_ in JOBS:
        if department not in plans:
            plans[department]=add("INSERT INTO plans(department,positions,rationale) VALUES(?,?,?)",
                department,2+len(plans)%4,"Synthetic coverage request for workload growth and shift continuity.")
    vacancies=[]
    for department,title,skills,status in JOBS:
        key=add("INSERT INTO jobs(plan_id,title,skills,description,status) VALUES(?,?,?,?,?)",
                plans[department],title,", ".join(skills),f"Support the {department} team. Apply {', '.join(skills)} to measurable work outcomes. Hiring requires panel review.",status)
        vacancies.append(key)
        audit("Synthetic vacancy entered","jobs",key,"2026-11-06")

    hires=[]
    for i in range(48):
        j=i%10
        department,title,skills,_=JOBS[j]
        owner=known[0] if known and i in (0,1,2) and not db.execute(
            "SELECT 1 FROM candidates WHERE owner=? AND job_id=?",(known[0],vacancies[j])).fetchone() else account(
            f"workforce-v1-candidate-{i+1:02d}@example.test","Applicant")
        given=name(i)
        strength=(3,2,1,0,2,3)[i%6]
        shown=skills[:strength]
        level=1+(i*3)%13
        qualification=QUALIFICATIONS[i%len(QUALIFICATIONS)]
        evidence="; ".join(f"{skill}: applied in an independently reviewed synthetic project" for skill in shown) or "General project support. No direct evidence for the vacancy criteria was supplied."
        resume=f"Fictional applicant {given}. {qualification}. {level} years in comparable environments. {evidence}."
        reviewed=i<37
        candidate=add("INSERT INTO candidates(name,owner,job_id,resume,status) VALUES(?,?,?,?,?)",
                      given,owner,vacancies[j],resume,"Human reviewed" if reviewed else "Submitted")
        add("INSERT INTO candidate_details VALUES(?,?,?)",candidate,qualification,level)
        if reviewed:
            audit("Evidence reviewed" if strength else "Clarification requested on missing evidence","applications",candidate,"2026-11-18")
        if i>=33:
            continue
        interview_state="Completed" if i<25 else ("Cancelled" if i%3==0 else "Scheduled")
        interview_day=(anchor+timedelta(days=(-24+i if i<25 else 4+i%9))).isoformat()
        interview=add("INSERT INTO interviews(candidate,meeting,interviewer,status) VALUES(?,?,?,?)",
                      candidate,interview_day,f"{department} interview panel",interview_state)
        audit("Interview "+interview_state.lower(),"interviews",interview,interview_day)
        if i<20:
            state=("Accepted","Approved","Pending review","Rejected","Withdrawn")[i%5]
            offer=add("INSERT INTO offers(candidate,terms,status) VALUES(?,?,?)",candidate,
                      f"Simulated {title.lower()} appointment. Human confirmation required before any external action.",state)
            audit("Offer "+state.lower(),"offers",offer,"2026-11-27")
            if state=="Accepted":
                hires.append((candidate,given,department,title,skills))

    employees=[]
    for i in range(51):
        if i<len(hires):
            candidate,given,department,title,skills=hires[i]
        else:
            department,title,skills,_=JOBS[i%len(JOBS)]
            candidate,given=None,name(48+i)
        held=skills[:1+i%3]
        status="Inactive" if i in (29,46,50) else "Active"
        employee=add("INSERT INTO employees(candidate,name,department,skills,status) VALUES(?,?,?,?,?)",
                     candidate,given,department,", ".join(held),status)
        add("INSERT INTO employee_details VALUES(?,?,?,?)",employee,title,PROFILES[(i//4)%4],1+(i*7)%16)
        employees.append((employee,held))
        if i<12:
            start=anchor+timedelta(days=-16+i*2)
            for index,(task,owner,offset) in enumerate((
                ("Account setup","IT",0),("Manager orientation","Hiring manager",1),("Security training","Employee",7))):
                state=("Completed","In progress","Pending")[(i//3+index)%3]
                key=add("INSERT INTO tasks(employee,title,owner,due,status) VALUES(?,?,?,?,?)",
                        employee,task,owner,(start+timedelta(days=offset)).isoformat(),state)
                add("INSERT INTO notifications(task,message) VALUES(?,?)",key,f"Simulated reminder to {owner}")
                if index==2:
                    audit("Onboarding stage recorded","onboarding",key,"2026-12-03")
        if i<34:
            start=anchor+timedelta(days=2+i)
            state=("Requested","Approved","Rejected")[i%3]
            leave=add("INSERT INTO leave_requests(employee,start,finish,status) VALUES(?,?,?,?)",
                      employee,start.isoformat(),(start+timedelta(days=i%5)).isoformat(),state)
            if i<9:
                audit("Leave "+state.lower(),"leave",leave,"2026-12-04")
        if i<45:
            feedback=("Accurate handovers and timely follow-up.","Documentation varies across shifts.",
                      "Exceeded the agreed quality target.","Reports require closer review.",
                      "Good peer support during peak demand.")[i%5]
            add("INSERT INTO performance(employee,feedback,goal,status) VALUES(?,?,?,?)",employee,feedback,
                ("Improve reporting accuracy.","Lead a peer learning session.","Agree measures with the manager.",
                 "Review quality issues weekly.")[i%4],"Reviewed" if i%4 else "Draft")

    course_ids={}
    for title,skill,units in COURSES:
        cid=add("INSERT INTO courses(title,skill,total_units) VALUES(?,?,?)",title,skill,units)
        course_ids[skill]=(cid,title,units)
    catalog=set(course_ids)
    for i,(employee,held) in enumerate(employees):
        gaps=sorted(catalog-set(held))
        for n in range(2 if i<27 else 1):
            skill=gaps[(i*3+n)%len(gaps)]
            cid,title,total=course_ids[skill]
            state=("Completed","In progress","Planned","Planned","In progress")[(i+n)%5]
            due=anchor+timedelta(days=((i*7+n*3)%45)-17)
            priority=("Required","High","Standard")[(i+n)%3]
            units=total if state=="Completed" else (1+i%(total-1) if state=="In progress" else 0)
            key=add("INSERT INTO learning(employee,skill,activity,status) VALUES(?,?,?,?)",
                    employee,skill,title,state)
            add("INSERT INTO training_details VALUES(?,?,?,?,?)",key,cid,due.isoformat(),priority,units)
            if i<9:
                audit("Training assignment "+state.lower(),"learning",key,"2026-12-07")

    db.executemany("INSERT INTO workforce_history VALUES(?,?,?)",
                   [(VERSION,month,n) for month,n in month_series(MONTHLY)])
    db.executemany("INSERT OR IGNORE INTO hr_policies VALUES(?,?,?)",
                   [(code,*policy) for code,policy in EXTENDED_POLICIES.items()])
    audit("Installed versioned synthetic walkthrough","analytics",0,anchor.isoformat())

if __name__=="__main__":
    print("Synthetic walkthrough added." if install_demo() else "Synthetic walkthrough already installed.")
