"""Read models for the synthetic walkthrough and its learning catalogue."""
from datetime import date

from intelligence import skill_evidence

def counts_by(db, query):
    return [tuple(row) for row in db.execute(query)]

def walkthrough_charts(db, module):
    configs = {
        "dashboard": (
            ("Active headcount by department",
             "SELECT department,count(*) FROM employees WHERE status='Active' GROUP BY department ORDER BY count(*) DESC,department"),
            ("Vacancy pipeline",
             "SELECT status,count(*) FROM jobs GROUP BY status ORDER BY status"),
        ),
        "analytics": (
            ("Applications by review status",
             "SELECT status,count(*) FROM candidates GROUP BY status ORDER BY status"),
            ("Offers by recorded decision",
             "SELECT status,count(*) FROM offers GROUP BY status ORDER BY status"),
        ),
        "onboarding": (
            ("Onboarding tasks by stage",
             "SELECT status,count(*) FROM tasks GROUP BY status ORDER BY status"),
        ),
    }
    return [(title, counts_by(db,sql)) for title,sql in configs.get(module,())]

def onboarding_checklist(db):
    return db.execute("""
        SELECT e.name,count(t.id) assigned,sum(t.status='Completed') completed,
               sum(t.status<>'Completed' AND t.due < ?) overdue
        FROM tasks t JOIN employees e ON e.id=t.employee
        GROUP BY e.id ORDER BY overdue DESC,e.name
    """,(date.today().isoformat(),)).fetchall()

def learning_view(db, query=""):
    today=date.today().isoformat()
    rows=db.execute("""
        SELECT e.name,e.department,e.skills,l.skill,l.activity,l.status,d.due,d.priority,
               d.finished_units,c.total_units
        FROM learning l JOIN employees e ON l.employee=e.id
        LEFT JOIN training_details d ON d.learning_id=l.id
        LEFT JOIN courses c ON c.id=d.course
        ORDER BY l.status='Completed',
                 CASE d.priority WHEN 'Required' THEN 0 WHEN 'High' THEN 1 ELSE 2 END,
                 d.due IS NULL,d.due,e.name
    """).fetchall()
    result=[]
    for row in rows:
        data=dict(row)
        status=row["status"]
        due=row["due"]
        data["timing"]=("Completed" if status=="Completed" else
                        "Overdue" if due and due<today else
                        "Upcoming" if due else "No due date")
        data["progress"]=(100 if status=="Completed" else
                          round(100*row["finished_units"]/row["total_units"]) if row["total_units"] else None)
        data["gap"]="Documented skill" if any(passage for _,passage in skill_evidence(row["skill"],row["skills"])) else "Evidence gap"
        result.append(data)
    filtered=[item for item in result if not query or query.casefold() in " ".join(str(x) for x in item.values()).casefold()]
    summary={
        "Assignments":len(result),
        "Completed":sum(item["status"]=="Completed" for item in result),
        "Overdue":sum(item["timing"]=="Overdue" for item in result),
        "Upcoming":sum(item["timing"]=="Upcoming" for item in result),
    }
    summary["Completion rate"]=round(100*summary["Completed"]/len(result)) if result else 0
    return summary, filtered, db.execute("SELECT title,skill,total_units FROM courses ORDER BY title").fetchall()

def recommended_courses(db, evidence):
    missing={skill.casefold() for skill, passage in evidence if not passage}
    return [(title,skill,units) for title,skill,units in db.execute(
        "SELECT title,skill,total_units FROM courses ORDER BY title") if skill.casefold() in missing]
