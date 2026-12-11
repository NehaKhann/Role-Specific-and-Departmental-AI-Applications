"""Read models and departmental forms used by the Jinja workspace."""

PAGES = {
 "dashboard": ("Executive HR Dashboard","Review synthetic recruitment, workforce and onboarding activity."),
 "planning": ("Workforce Planning","Record aggregate staffing requests and compare historical forecast errors."),
 "jobs": ("Jobs and Vacancies","Draft the requirements, review the description and open or close the vacancy."),
 "portal": ("Candidate Application Portal","Submit only fictional evidence for an open vacancy."),
 "applications": ("Applicant Tracking System","Review the supporting record before choosing the next human-led step."),
 "skills": ("Résumé Screening and Skills Matching","Compare job criteria with literal evidence and advisory passage similarity."),
 "interviews": ("Interview Management","Schedule reviewed applications and record the interview outcome."),
 "offers": ("Offer Management","Prepare a simulated offer and route it for a human hiring decision."),
 "onboarding": ("Employee Onboarding","Track ownership, due dates, simulated reminders and task completion."),
 "employees": ("Employee Management","Create a synthetic employee from a human-approved offer."),
 "leave": ("Attendance and Leave","Record attendance, review past shifts and manage planned leave."),
 "performance": ("Performance Management","Record human-authored feedback and development goals."),
 "learning": ("Learning and Development","Compare documented skills with expectations and choose training for review."),
 "analytics": ("Workforce Analytics","Compare counts by recruitment and onboarding stage."),
 "assistant": ("AI HR Assistant","Find synthetic policy passages or draft editable HR communications."),
}
QUERIES = {
 "planning": ("SELECT id,department,positions,rationale FROM plans ORDER BY id DESC","Number|Department|Requested positions|Business reason"),
 "jobs": ("SELECT id,title,skills,description,status FROM jobs ORDER BY id DESC","Number|Vacancy|Required skills|Reviewed description|Status"),
 "applications": ("SELECT c.id,c.name,j.title,coalesce(d.qualification,'Unrecorded'),coalesce(d.years,'-'),c.status FROM candidates c JOIN jobs j ON j.id=c.job_id LEFT JOIN candidate_details d ON c.id=d.candidate ORDER BY c.id DESC","Number|Synthetic candidate|Vacancy|Qualification|Years of experience|Status"),
 "interviews": ("SELECT i.id,c.name,i.meeting,i.interviewer,i.status FROM interviews i JOIN candidates c ON c.id=i.candidate ORDER BY i.id DESC","Number|Synthetic candidate|Date|Interviewer|Status"),
 "offers": ("SELECT o.id,c.name,o.terms,o.status FROM offers o JOIN candidates c ON c.id=o.candidate ORDER BY o.id DESC","Number|Synthetic candidate|Terms|Status"),
 "employees": ("SELECT e.id,e.name,e.department,e.skills,coalesce(d.job_title,'Unrecorded'),coalesce(d.experience_level,'Unrecorded'),coalesce(d.years,'-'),e.status FROM employees e LEFT JOIN employee_details d ON e.id=d.employee ORDER BY e.id DESC","Number|Synthetic employee|Department|Documented skills|Role|Experience level|Years of experience|Status"),
 "onboarding": ("SELECT t.id,e.name,t.title,t.owner,t.due,t.status,n.message FROM tasks t JOIN employees e ON e.id=t.employee LEFT JOIN notifications n ON n.task=t.id ORDER BY t.due,t.id","Number|Synthetic employee|Task|Role responsible|Due date|Status|Local reminder record"),
 "leave": ("SELECT l.id,e.name,l.start,l.finish,l.status FROM leave_requests l JOIN employees e ON e.id=l.employee ORDER BY l.id DESC","Number|Synthetic employee|Start date|End date|Status"),
 "performance": ("SELECT p.id,e.name,p.feedback,p.goal,p.status FROM performance p JOIN employees e ON e.id=p.employee ORDER BY p.id DESC","Number|Synthetic employee|Human feedback|Development goal|Status"),
 "learning": ("SELECT l.id,e.name,l.skill,l.activity,l.status FROM learning l JOIN employees e ON e.id=l.employee ORDER BY l.id DESC","Number|Synthetic employee|Skill|Training activity|Status"),
}

def select(key, label, values):
    return (key, label, "select", values)


def item(key, label, kind="text"):
    return (key, label, kind, ())


def forms(module, plans, jobs, candidates, employees, offers):
    employee = select("employee", "Active synthetic employee", employees)
    candidate = select("candidate", "Application", candidates)
    return {
      "planning": [("plan","Save staffing requirement",[item("department","Department"),item("positions","Positions requested","number"),item("rationale","Business reason","textarea")])],
      "jobs": [("job","Save draft",[select("plan","Workforce requirement",plans),item("title","Vacancy title"),
                item("skills","Work skills, separated by commas"),item("description","Editable description","textarea")])],
      "portal": [("apply","Submit synthetic application",[select("job","Open vacancy",jobs),item("name","Synthetic name"),
                item("resume","Résumé text (or attach a text-based PDF)","textarea"),item("pdf","Optional text-based PDF or UTF-8 text file","file")])],
      "applications": [("review","Record human review",[select("id","Application reviewed",candidates),item("review_note","Evidence reviewed or clarification needed","textarea")])],
      "skills": [("match","Retrieve skills evidence",[select("candidate","Application",candidates)])],
      "interviews": [("interview","Schedule interview",[candidate,item("meeting","Interview date","date"),item("interviewer","Synthetic interviewer")])],
      "offers": [("offer","Save offer for human decision",[candidate,item("terms","Simulated terms","textarea")])],
      "employees": [("employee","Create employee and onboarding tasks",[select("offer","Approved offer",offers),item("start","Start date","date"),item("department","Department"),item("skills","Human-confirmed work skills")])],
      "leave": [("leave","Record leave request",[employee,item("start","First day","date"),item("finish","Last day","date")])],
      "performance": [("performance","Save development record",[employee,item("feedback","Human-authored feedback","textarea"),item("goal","Development goal","textarea")])],
      "learning": [("gaps","Compare training needs",[employee,item("required","Expected work skills, separated by commas")]),
                   ("learning","Save agreed training",[employee,item("skill","Skill to develop"),item("activity","Training activity")])],
      "assistant": [("ask","Retrieve and answer",[item("question","Synthetic policy question","textarea")])],
    }.get(module, [])
