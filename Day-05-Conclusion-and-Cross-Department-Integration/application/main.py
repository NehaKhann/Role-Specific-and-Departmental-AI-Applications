"""FastAPI entry points. The browser and API use the same case service."""
from contextlib import asynccontextmanager
from datetime import date
import os
from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from starlette.middleware.trustedhost import TrustedHostMiddleware

from . import integrations, service
from .repository import initialise

BASE = Path(__file__).parent
Label = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=80)]
Reason = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]
CaseID = Annotated[str, StringConstraints(pattern=r"^E360-[0-9]{3,8}$")]
Count = Annotated[int, Field(strict=True, ge=0, le=1_000_000)]
PositiveCount = Annotated[int, Field(strict=True, gt=0, le=1_000_000)]
Money = Annotated[int, Field(strict=True, gt=0, le=1_000_000_000_000)]


@asynccontextmanager
async def lifespan(_):
    initialise()
    yield


app = FastAPI(title="Enterprise360 AI", lifespan=lifespan)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "testserver"])
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


class CaseFields(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sku: Label
    quantity: PositiveCount
    order_sen: Money
    cost_sen: Money
    requested_date: date
    contract_ref: Label
    required_staff: PositiveCount
    available_staff: Count | None = None
    mode: Literal["FIXTURE", "LIVE"]
    scenario: Literal["baseline", "stock_short", "staff_missing", "budget_short"] = "baseline"


class Create(CaseFields):
    case_id: CaseID


class Revision(BaseModel):
    revision: PositiveCount


class Assessment(Revision):
    simulate_inventory_outage: bool = False


class Edit(CaseFields, Revision):
    pass


class Review(Revision):
    actor: Label
    outcome: Literal["PASS", "FAIL"]
    reason: Reason


class Decision(Revision):
    actor: Label
    outcome: Literal["APPROVED_SIMULATED", "REJECTED"]
    reason: Reason
    request_id: Label


@app.exception_handler(service.Conflict)
async def conflict(_, exc):
    return JSONResponse({"detail": str(exc)}, status_code=409)


@app.exception_handler(KeyError)
async def missing(_, exc):
    return JSONResponse({"detail": "Case not found."}, status_code=404)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE / "static/index.html")


@app.get("/health")
def health():
    return {"status": "ok", "synthetic": True}


@app.get("/api/cases")
def cases():
    return service.list_cases()


@app.post("/api/cases", status_code=201)
def create(payload: Create):
    return service.save(payload.case_id, payload.model_dump(mode="json", exclude={"case_id"}))


@app.get("/api/cases/{case_id}")
def detail(case_id: CaseID):
    return service.detail(case_id)


@app.patch("/api/cases/{case_id}")
def edit(case_id: CaseID, payload: Edit):
    return service.save(case_id, payload.model_dump(mode="json", exclude={"revision"}), payload.revision)


@app.post("/api/cases/{case_id}/assess")
def assess(case_id: CaseID, payload: Assessment):
    return service.assess(case_id, payload.revision, payload.simulate_inventory_outage)


@app.post("/api/cases/{case_id}/reviews")
def review(case_id: CaseID, payload: Review):
    return service.review(case_id, **payload.model_dump())


@app.post("/api/cases/{case_id}/decision")
def decision(case_id: CaseID, payload: Decision):
    return service.decide(case_id, **payload.model_dump())


@app.get("/api/cases/{case_id}/audit")
def audit(case_id: CaseID):
    return service.detail(case_id)["audit_events"]


@app.get("/api/cases/{case_id}/summary")
def summary(case_id: CaseID):
    snap = service.detail(case_id)
    return integrations.assistant(snap["case"], snap["evidence"], snap["gates"])


@app.get("/api/sources")
def sources():
    endpoints = [
        ("Sales", int(os.environ.get("E360_CRM_PORT", "3103")), "/health"), ("Supply Chain", 8101, "/health"),
        ("Human Resources", 3102, "/health"), ("Finance, Legal and Compliance", 8104, "/api/health"),
    ]
    return [integrations.source(name, port, path, integrations.health) for name, port, path in endpoints]

@app.get("/api/system-health")
def system_health():
    """Probe local dependencies without writing case evidence or running inference."""
    def ollama_health(payload):
        names = {item.get("name") for item in payload["models"]}
        return {
            "model": integrations.ASSISTANT_MODEL,
            "model_installed": integrations.ASSISTANT_MODEL in names,
            "assistant_enabled": os.environ.get("E360_OLLAMA") == "1",
        }

    return [
        *sources(),
        integrations.source("Ollama", 11434, "/api/tags", ollama_health),
        integrations.source("n8n", 5678, "/healthz", integrations.health),
    ]
