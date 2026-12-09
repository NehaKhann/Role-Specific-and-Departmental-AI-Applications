"""Editable presentation exhibits derived from the implemented application."""
from pathlib import Path
import ast
import sqlite3
import sys

APP=Path(__file__).resolve().parents[2]/"application"
sys.path.insert(0,str(APP))
from storage import SCHEMA

def literal_setting(file, variable):
    tree=ast.parse((APP/file).read_text(encoding="utf-8-sig"))
    for statement in tree.body:
        if isinstance(statement,ast.Assign) and any(isinstance(target,ast.Name) and target.id==variable for target in statement.targets):
            return ast.literal_eval(statement.value)
    raise ValueError(f"{variable} missing from {file}")

ROLES=literal_setting("auth.py","ROLES")
PAGES=literal_setting("workspace.py","PAGES")

MODULE_GROUPS = (
    ("Plan and attract", ("dashboard","planning","jobs","portal","applications","skills")),
    ("Select and onboard", ("interviews","offers","employees","onboarding")),
    ("Develop and support", ("leave","performance","learning","analytics","assistant")),
)

PIPELINES = (
    ("Document NLP","PDF or text > extracted passages > job-related evidence"),
    ("Semantic matching","Job criteria and passages > all-minilm > cosine similarity"),
    ("Generative AI","Role brief > local Qwen > editable draft"),
    ("Policy retrieval","Synthetic policies > chunks > embeddings > grounded answer or abstention"),
    ("Aggregate forecasting","Earlier staffing periods > linear regression > chronological comparison"),
    ("Workflow automation","Approved offer > transaction creates employee, tasks and reminders"),
)

def schema_rows():
    db=sqlite3.connect(":memory:")
    try:
        db.executescript(SCHEMA)
        tables=[row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY rowid")]
        records={}
        for table in tables:
            columns=list(db.execute(f'PRAGMA table_info("{table}")'))
            nullable={row[1] for row in columns if not row[3]}
            unique=set()
            for index in db.execute(f'PRAGMA index_list("{table}")'):
                if index[2]:
                    fields=list(db.execute(f'PRAGMA index_info("{index[1]}")'))
                    if len(fields)==1:
                        unique.add(fields[0][2])
            links=[]
            for fk in db.execute(f'PRAGMA foreign_key_list("{table}")'):
                parent_cardinality="0..1" if fk[3] in nullable else "1"
                child_cardinality="0..1" if fk[3] in unique else "0..*"
                links.append((fk[3],fk[2],parent_cardinality,child_cardinality))
            records[table]=([row[1] for row in columns if row[5]],links)
        return records
    finally:
        db.close()

def write_schema(path):
    lines=["# SQLite entity relationship diagram","","Keys and relationship cardinalities are generated from the implemented SQLite schema.","","~~~mermaid","erDiagram"]
    for table,(keys,links) in schema_rows().items():
        lines.append(f"    {table} {{")
        for key in keys:
            lines.append(f"        {'text' if key=='token' else 'integer'} {key} PK")
        for key,*_ in links:
            lines.append(f"        integer {key} FK")
        lines.append("    }")
        for key,parent,parents,children in links:
            start="|o" if parents=="0..1" else "||"
            end="o|" if children=="0..1" else "o{"
            lines.append(f'    {parent} {start}--{end} {table} : "{key}"')
    lines += ["~~~","","Audit entity and record are polymorphic labels. Only audit.actor is a foreign key. The approved offer triggers employee creation, while employees.candidate references the candidate directly.",""]
    path.write_text("\n".join(lines),encoding="utf8")
