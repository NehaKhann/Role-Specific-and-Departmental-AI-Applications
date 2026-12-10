"""Application service for revision-bound case assessment and human decisions."""
import hashlib
import json

from . import integrations
from .domain import evaluate, state
from .repository import audit, database, key, now, related, rows


class Conflict(Exception):
    pass


def get(db, case_id):
    case = db.execute("SELECT * FROM cases WHERE case_id=?", (case_id,)).fetchone()
    if case is None:
        raise KeyError(case_id)
    return dict(case)


def current(db, case_id, revision):
    case = get(db, case_id)
    if case["revision"] != revision:
        raise Conflict("This case has changed. Reload the current revision.")
    return case


def list_cases():
    with database() as db:
        return rows(db, "SELECT * FROM cases ORDER BY updated_at DESC, case_id")


def detail(case_id):
    with database() as db:
        return related(db, get(db, case_id))


def save(case_id, fields, revision=None):
    with database(write=True) as db:
        if revision is None:
            if db.execute("SELECT 1 FROM cases WHERE case_id=?", (case_id,)).fetchone():
                raise Conflict("The case ID already exists.")
            values = {"case_id": case_id, "revision": 1, "state": "DRAFT", "updated_at": now(), **fields}
            columns = ", ".join(values)
            bindings = ", ".join(":" + field for field in values)
            db.execute(f"INSERT INTO cases ({columns}) VALUES ({bindings})", values)
        else:
            current(db, case_id, revision)
            updates = {**fields, "case_id": case_id, "updated_at": now()}
            assignments = ", ".join(f"{field}=:{field}" for field in fields)
            db.execute(f"""UPDATE cases SET {assignments}, revision=revision+1,
                        state='DRAFT', updated_at=:updated_at WHERE case_id=:case_id""", updates)
        case = get(db, case_id)
        audit(db, case, "Case operator", "CREATED" if revision is None else "EDITED", {})
        return related(db, case)


def assess(case_id, revision, simulate_inventory_outage=False):
    with database() as db:
        case = current(db, case_id, revision)
    if simulate_inventory_outage and case["mode"] != "FIXTURE":
        raise Conflict("Use a practice case to simulate an inventory outage.")
    observations = integrations.collect(case)
    if simulate_inventory_outage:
        observations[1] = integrations.Observation(
            "Supply Chain", "UNAVAILABLE", {}, error="Simulated inventory outage (practice only)"
        )
    results = evaluate(case, observations)
    with database(write=True) as db:
        current(db, case_id, revision)
        new_revision = revision + 1
        db.execute("UPDATE cases SET revision=?,state=?,updated_at=? WHERE case_id=?",
                   (new_revision, state([v[0] for v in results.values()]), now(), case_id))
        for item in observations:
            payload = json.dumps(item.payload, sort_keys=True)
            db.execute("INSERT INTO evidence VALUES (?,?,?,?,?,?,?,?,?,?)", (
                key(), case_id, new_revision, item.source, item.endpoint, item.mode,
                now(), payload, hashlib.sha256(payload.encode()).hexdigest(), item.error))
        for gate, (result, reason) in results.items():
            db.execute("INSERT INTO gates VALUES (?,?,?,?,?,?)",
                       (key(), case_id, new_revision, gate, result, reason))
        case = get(db, case_id)
        audit(db, case, "Case operator", "ASSESSED", {"sources": [o.mode for o in observations]})
        return related(db, case)


def review(case_id, revision, actor, outcome, reason):
    with database(write=True) as db:
        case = current(db, case_id, revision)
        snapshot = related(db, case)
        if not snapshot["gates"] or snapshot["reviews"] or case["state"] in ("APPROVED_SIMULATED", "REJECTED"):
            raise Conflict("Assess an open revision before recording its one contract review.")
        if not case["contract_ref"]:
            raise Conflict("A contract reference is required for review.")
        db.execute("INSERT INTO reviews VALUES (?,?,?,?,?,?,?,?)",
                   (key(), case_id, revision, "Contract", actor, outcome, reason, now()))
        db.execute("UPDATE gates SET result=?,reason=? WHERE case_id=? AND revision=? AND gate_name='Contract'",
                   (outcome, reason, case_id, revision))
        results = rows(db, "SELECT result FROM gates WHERE case_id=? AND revision=?", (case_id, revision))
        db.execute("UPDATE cases SET state=?,updated_at=? WHERE case_id=?",
                   (state([r["result"] for r in results]), now(), case_id))
        audit(db, case, actor, "CONTRACT_REVIEWED", {"outcome": outcome, "reason": reason})
        return related(db, get(db, case_id))


def decide(case_id, revision, actor, outcome, reason, request_id):
    with database(write=True) as db:
        case = current(db, case_id, revision)
        already = db.execute("SELECT 1 FROM decisions WHERE idempotency_key=? OR (case_id=? AND revision=?)",
                             (request_id, case_id, revision)).fetchone()
        if already:
            raise Conflict("A decision or request with this identity already exists.")
        snapshot = related(db, case)
        if not snapshot["gates"]:
            raise Conflict("Assess the case first.")
        if outcome == "APPROVED_SIMULATED" and (case["state"] != "READY_FOR_APPROVAL" or not snapshot["reviews"]):
            raise Conflict("Approval requires every gate to pass and a recorded contract review.")
        db.execute("INSERT INTO decisions VALUES (?,?,?,?,?,?,?,?)",
                   (key(), case_id, revision, actor, outcome, reason, now(), request_id))
        db.execute("UPDATE cases SET state=?,updated_at=? WHERE case_id=?", (outcome, now(), case_id))
        audit(db, case, actor, outcome, {"reason": reason, "simulated": True})
        return related(db, get(db, case_id))
