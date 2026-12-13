"""SupplyChain IQ REST API."""

from contextlib import asynccontextmanager
from datetime import datetime
from hmac import compare_digest
import json
import os
import re
from typing import Literal

from fastapi import FastAPI, Header, HTTPException, Query
from pydantic import BaseModel, Field

from .analytics import equipment_score, evaluate_forecast, solve_route
from .db import AS_OF, database, initialise
from .fleet import FleetRequest, Vehicle, compare_fleet
from .operations import inventory, proposals, shipments, suppliers, supersede, warehouse
from .providers import Assistant
from .monitoring import router as monitoring_router


@asynccontextmanager
async def lifespan(_app):
    initialise()
    yield


app = FastAPI(title="SupplyChain IQ API", version="0.1.0", lifespan=lifespan)
app.include_router(monitoring_router)


class StockEdit(BaseModel):
    units: int = Field(ge=0, le=1_000_000, strict=True)
    revision: int = Field(ge=0, strict=True)


class DemandEdit(StockEdit):
    day: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")


class ProposalRequest(BaseModel):
    sku: str = Field(min_length=1, max_length=32)
    revision: int = Field(ge=0, strict=True)


class Decision(BaseModel):
    action: Literal["approved", "rejected"]
    reason: str = Field(min_length=3, max_length=200, pattern=r"\S")


class Event(BaseModel):
    status: Literal["in_transit", "exception", "delivered"]
    detail: str = Field(min_length=3, max_length=200, pattern=r"\S")
    at: datetime


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500, pattern=r"\S")
    sku: str | None = Field(default=None, max_length=32)


def item_or_error(db, sku):
    for item in inventory(db):
        if item["sku"] == sku:
            return item
    raise HTTPException(404, "Unknown SKU.")


def require_revision(item, revision):
    if item["revision"] != revision:
        raise HTTPException(409, "Source data changed. Refresh the record and retry.")


def maintenance(db):
    grouped = {}
    for row in db.execute(
        "SELECT asset,day,vibration,temperature,load,synthetic_anomaly FROM telemetry ORDER BY asset,day"
    ):
        grouped.setdefault(row["asset"], []).append(tuple(row)[1:])
    return [{"asset": asset, **equipment_score(tuple(rows))} for asset, rows in grouped.items()]


@app.get("/health")
def health():
    return {"status": "ok", "synthetic": True}


@app.get("/inventory")
def get_inventory(search: str = Query("", max_length=80), risk: Literal["all", "Shortage", "Stable", "Excess"] = "all"):
    with database() as db:
        return [item for item in inventory(db)
                if search.casefold() in (item["sku"] + " " + item["name"]).casefold()
                and (risk == "all" or item["risk"] == risk)]


@app.patch("/inventory/{sku}")
def edit_stock(sku: str, request: StockEdit):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        item = item_or_error(db, sku)
        require_revision(item, request.revision)
        if item["stock"] != request.units:
            db.execute("UPDATE products SET stock=?,revision=revision+1 WHERE sku=?", (request.units, sku))
            supersede(db, sku)
        return item_or_error(db, sku)


@app.get("/forecast/{sku}")
def forecast(sku: str, horizon: int = Query(12, ge=1, le=28)):
    with database() as db:
        db.execute("BEGIN")
        item = item_or_error(db, sku)
        rows = [dict(row) for row in db.execute(
            "SELECT day,units FROM demand WHERE sku=? ORDER BY day", (sku,)
        )]
    try:
        result = evaluate_forecast(tuple(row["units"] for row in rows), horizon)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    evaluation = [{**sample, "day": rows[sample["origin"]]["day"]} for sample in result["evaluation"]]
    return {"sku": sku, "revision": item["revision"], "as_of": AS_OF, "history": rows,
            **result, "evaluation": evaluation}


@app.patch("/forecast/{sku}/history")
def edit_demand(sku: str, request: DemandEdit):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        item = item_or_error(db, sku)
        require_revision(item, request.revision)
        row = db.execute("SELECT units FROM demand WHERE sku=? AND day=?", (sku, request.day)).fetchone()
        if not row:
            raise HTTPException(404, "No demand reading exists for that day.")
        if row["units"] != request.units:
            db.execute("UPDATE demand SET units=? WHERE sku=? AND day=?", (request.units, sku, request.day))
            db.execute("UPDATE products SET revision=revision+1 WHERE sku=?", (sku,))
            supersede(db, sku)
        return item_or_error(db, sku)


@app.get("/proposals")
def get_proposals():
    with database() as db:
        return {"items": proposals(db), "audit": [dict(row) for row in db.execute(
            "SELECT * FROM audit ORDER BY id DESC")]}


@app.post("/proposals", status_code=201)
def create_proposal(request: ProposalRequest):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        item = item_or_error(db, request.sku)
        require_revision(item, request.revision)
        if not item["suggested"]:
            raise HTTPException(409, "Stock policy does not call for a reorder.")
        previous = db.execute(
            "SELECT * FROM proposals WHERE sku=? AND revision=? AND horizon=12",
            (item["sku"], item["revision"]),
        ).fetchone()
        if previous:
            return dict(previous)
        proposal_id = db.execute(
            "INSERT INTO proposals(sku,revision,horizon,quantity,status) VALUES (?,?,12,?,'pending')",
            (item["sku"], item["revision"], item["suggested"]),
        ).lastrowid
        db.execute("INSERT INTO audit(proposal_id,event,actor,reason) VALUES (?,'created','demo planner',?)",
                   (proposal_id, "12-day historical-average stock policy."))
        return dict(db.execute("SELECT * FROM proposals WHERE id=?", (proposal_id,)).fetchone())


@app.post("/proposals/{proposal_id}/decision")
def decide(proposal_id: int, request: Decision):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        proposal = db.execute("SELECT * FROM proposals WHERE id=?", (proposal_id,)).fetchone()
        if not proposal:
            raise HTTPException(404, "Unknown proposal.")
        if proposal["status"] != "pending":
            raise HTTPException(409, "Only pending proposals can be reviewed.")
        require_revision(item_or_error(db, proposal["sku"]), proposal["revision"])
        db.execute("UPDATE proposals SET status=? WHERE id=?", (request.action, proposal_id))
        db.execute("INSERT INTO audit(proposal_id,event,actor,reason) VALUES (?,?,?,?)",
                   (proposal_id, request.action, "demo approver", request.reason.strip()))
        return {"id": proposal_id, "status": request.action, "simulated": True}


@app.get("/integrations/n8n/proposals/{proposal_id}")
def proposal_event(proposal_id: int):
    with database() as db:
        proposal = db.execute("SELECT * FROM proposals WHERE id=?", (proposal_id,)).fetchone()
        if not proposal:
            raise HTTPException(404, "Unknown proposal.")
        return {"event": f"reorder.{proposal['status']}", "idempotency_key":
                f"proposal:{proposal_id}:{proposal['revision']}:{proposal['status']}",
                "proposal": dict(proposal), "simulated": True, "delivery": "manual_preview"}


@app.get("/integrations/n8n/feed/{proposal_id}")
def n8n_proposal_feed(proposal_id: int, authorization: str | None = Header(None)):
    token = os.environ.get("SCIQ_N8N_TOKEN", "")
    if len(token) < 32:
        raise HTTPException(503, "n8n feed is disabled.")
    if not compare_digest((authorization or "").encode(), ("Bearer " + token).encode()):
        raise HTTPException(401, "Bearer credential required.")
    return {**proposal_event(proposal_id), "delivery": "authenticated_pull"}


@app.get("/warehouse")
def get_warehouse():
    with database() as db:
        return warehouse(db)


@app.get("/routes")
def get_route(capacity: int = Query(10, ge=1, le=999), shift_minutes: int = Query(120, ge=1, le=720)):
    return solve_route(capacity, shift_minutes)


DEFAULT_FLEET = FleetRequest(
    demands=[3, 2, 4], shift_minutes=120,
    fleet=[
        Vehicle(id="APP-01", capacity=4, status="assigned"),
        Vehicle(id="APP-02", capacity=4, status="assigned"),
        Vehicle(id="APP-03", capacity=6, status="available"),
        Vehicle(id="APP-04", capacity=9, status="maintenance"),
    ],
)


@app.get("/fleet-plans/inputs")
def fleet_inputs():
    with database() as db:
        row = db.execute("SELECT payload FROM fleet_inputs WHERE id=1").fetchone()
    return DEFAULT_FLEET.model_dump(exclude={"select"}) if row is None else json.loads(row["payload"])


@app.put("/fleet-plans/inputs")
def save_fleet_inputs(request: FleetRequest):
    inputs = request.model_dump(exclude={"select"})
    with database() as db:
        db.execute("INSERT INTO fleet_inputs VALUES (1,?) ON CONFLICT(id) DO UPDATE SET payload=excluded.payload",
                   (json.dumps(inputs),))
    return inputs


@app.get("/fleet-plans/selection")
def selected_fleet_plan():
    with database() as db:
        row = db.execute("SELECT payload, selected_at FROM fleet_selections WHERE id=1").fetchone()
    return None if row is None else {**json.loads(row["payload"]), "selected_at": row["selected_at"]}


@app.post("/fleet-plans")
def fleet_plans(request: FleetRequest):
    plans = compare_fleet(request)
    if request.select is not None:
        selected = next((plan for plan in plans if plan["id"] == request.select and plan["status"] == "feasible"), None)
        if selected is None:
            raise HTTPException(409, "Only a feasible proposed plan can be selected.")
        payload = {"plan": selected, "inputs": request.model_dump(exclude={"select"}), "simulated": True}
        with database() as db:
            db.execute(
                "INSERT INTO fleet_selections(id,payload) VALUES (1,?) "
                "ON CONFLICT(id) DO UPDATE SET payload=excluded.payload, selected_at=CURRENT_TIMESTAMP",
                (json.dumps(payload),),
            )
    return {"plans": plans, "selected": selected_fleet_plan()}


@app.get("/maintenance")
def get_maintenance():
    with database() as db:
        return maintenance(db)


@app.get("/suppliers")
def get_suppliers():
    with database() as db:
        return suppliers(db)


@app.get("/shipments")
def get_shipments():
    with database() as db:
        return shipments(db)


@app.post("/shipments/{shipment}/events", status_code=201)
def add_event(shipment: str, request: Event):
    if request.at.tzinfo is not None:
        raise HTTPException(422, "Use the simulated local clock without a time-zone offset.")
    timestamp = request.at.isoformat(timespec="seconds")
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        row = next((row for row in shipments(db) if row["id"] == shipment), None)
        if not row:
            raise HTTPException(404, "Unknown shipment.")
        if row["status"] == "delivered" or (row["events"] and timestamp <= row["events"][-1]["at"]):
            raise HTTPException(409, "A new event must follow the latest event and precede delivery closure.")
        db.execute("INSERT INTO shipment_events(shipment,status,at,detail) VALUES (?,?,?,?)",
                   (shipment, request.status, timestamp, request.detail.strip()))
    return {"shipment": shipment, "status": request.status, "simulated": True}


@app.get("/dashboard")
def dashboard():
    with database() as db:
        db.execute("BEGIN")
        items, deliveries, vendors, equipment = inventory(db), shipments(db), suppliers(db), maintenance(db)
        demand = [dict(row) for row in db.execute(
            "SELECT day,SUM(units) units FROM demand GROUP BY day ORDER BY day DESC LIMIT 28"
        )][::-1]
        return {"as_of": AS_OF, "inventory": items, "shipments": deliveries, "suppliers": vendors,
                "maintenance": [{"asset": row["asset"], "risk": row["risk"]} for row in equipment],
                "pending": sum(row["status"] == "pending" for row in proposals(db)), "demand": demand}


@app.get("/assistant/status")
def assistant_status():
    return Assistant().status()


@app.post("/assistant")
def ask(request: Question):
    question = request.question.casefold()
    if re.search(r"\b(approve|place|submit|send|execute)\b", question) and re.search(
        r"\b(order|orders|replenishment|proposal)\b", question
    ):
        return {"mode": "advisory_boundary", "facts": [], "recommendation": None,
                "message": "The assistant is read-only. A person must review and decide on proposals in "
                           "Reorder Recommendations. That workflow is simulated and sends no purchase orders."}
    if re.search(r"\b(price|pricing|market value)\b", question):
        return {"mode": "missing_data", "facts": [], "recommendation": None,
                "message": "The assistant has no market pricing or future price data. An exact future "
                           "price cannot be established from application inventory records."}
    with database() as db:
        db.execute("BEGIN")
        inventory_rows = inventory(db)
        matched = [item for item in inventory_rows
                   if (item["sku"] == request.sku if request.sku else
                       item["sku"].casefold() in question or item["name"].casefold() in question)]
        if not matched and not request.sku and any(word in question for word in ("running out", "stock risk", "shortage")):
            matched = [item for item in inventory_rows if item["risk"] == "Shortage"]
        facts = [{"id": f"inventory:{item['sku']}:{item['revision']}", "as_of": AS_OF,
                  "sku": item["sku"], "name": item["name"], "stock": item["stock"],
                  "trigger": item["reorder_point"], "coverage_days": item["coverage"],
                  "risk": item["risk"], "suggested_units": item["suggested"],
                  "position": item["position"], "incoming": item["inbound"],
                  "backorders": item["backorders"], "daily_demand": item["rate"],
                  "lead_days": item["lead_days"], "safety_stock": item["safety"], "target": item["target"]} for item in matched]
        if not facts and request.sku is None:
            if ("warehouse" in question or "utilisation" in question) and not any(
                term in question for term in ("equipment", "maintenance", "inspect")
            ):
                facts = [{"id": f"warehouse:{row['name']}", "name": f"Zone {row['name']}",
                          "stock_units": row["stock"], "capacity_units": row["capacity"],
                          "utilisation": row["utilisation"]} for row in warehouse(db)]
            elif "supplier" in question:
                facts = [{"id": f"supplier:{row['supplier']}", "name": row["supplier"],
                          "risk_score": row["risk"], "on_time_in_full": row["otif"]}
                         for row in sorted(suppliers(db), key=lambda item: item["risk"], reverse=True)]
            elif "vehicle" in question or "fleet" in question:
                row = db.execute("SELECT payload FROM fleet_inputs WHERE id=1").fetchone()
                inputs = DEFAULT_FLEET.model_dump() if row is None else json.loads(row["payload"])
                facts = [{"id": f"vehicle:{item['id']}", "name": item["id"], "capacity_crates": item["capacity"],
                          "status": item["status"]} for item in inputs["fleet"]]
            elif "delivery" in question or "route" in question or "shipment" in question:
                facts = [{"id": f"shipment:{row['id']}", "name": row["destination"], "status": row["status"],
                          "delayed": row["delayed"], "alert": row["alert"]} for row in shipments(db)]
                facts.sort(key=lambda row: (row["alert"], row["delayed"]), reverse=True)
            elif any(term in question for term in ("equipment", "maintenance", "inspect")):
                facts = [{"id": f"alert:{row['id']}", "name": row["asset"], "status": row["status"],
                          "recommendation": row["recommendation"]} for row in db.execute(
                    "SELECT * FROM monitoring_alerts WHERE status<>'resolved' ORDER BY id DESC LIMIT 4"
                )]
                if not facts:
                    facts = [{"id": f"equipment:{row['asset']}", "name": row["asset"], "risk": row["risk"],
                              "recommendation": row["recommendation"]} for row in maintenance(db)
                             if "inspect" not in question or row["risk"] == "Inspect"]
                if not facts and "inspect" in question:
                    return {"mode": "missing_data", "facts": [], "recommendation": None,
                            "message": "No equipment is flagged for inspection in the available records."}
    return Assistant().answer(request.question, facts[:4])
