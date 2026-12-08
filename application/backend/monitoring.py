"""Persist and score synthetic equipment readings using the supplied training data."""
import csv
import json
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .db import database

router = APIRouter(prefix="/monitoring")
ROOT = Path(__file__).resolve().parents[2] / "demos" / "predictive-maintenance"


class EquipmentEdit(BaseModel):
    name: str = Field(min_length=2, max_length=80, pattern=r"\S")
    active: bool = Field(strict=True)


class Reading(BaseModel):
    temperature: float = Field(ge=-40, le=200, strict=True)
    vibration: float = Field(ge=0, le=100, strict=True)
    current: float = Field(ge=0, le=300, strict=True)


class Review(BaseModel):
    status: Literal["acknowledged", "investigating", "resolved"]
    findings: str = Field(min_length=3, max_length=300, pattern=r"\S")


@lru_cache(maxsize=1)
def model():
    from sklearn.ensemble import IsolationForest

    metadata = json.loads((ROOT / "13_model_metadata.json").read_text(encoding="utf-8"))
    features = metadata["features"]
    with (ROOT / "04_historical_sensor_data.csv").open(newline="", encoding="utf-8") as source:
        training = [[float(row[key]) for key in features] for row in csv.DictReader(source)]
    return IsolationForest(**metadata["model_parameters"]).fit(training), metadata


def now():
    return datetime.now(timezone.utc).isoformat()


@router.get("")
def monitoring():
    with database() as db:
        return {key: [dict(row) for row in db.execute(query)] for key, query in {
            "equipment": "SELECT * FROM monitoring_equipment ORDER BY id",
            "readings": "SELECT * FROM monitoring_readings ORDER BY id DESC LIMIT 100",
            "alerts": "SELECT * FROM monitoring_alerts ORDER BY id DESC LIMIT 100",
        }.items()}


@router.put("/equipment/{asset}")
def save_equipment(asset: str, request: EquipmentEdit):
    import re

    if not re.fullmatch(r"[A-Z0-9-]{1,24}", asset):
        raise HTTPException(422, "Equipment ID must contain uppercase letters, digits or hyphens.")
    with database() as db:
        db.execute(
            "INSERT INTO monitoring_equipment VALUES (?,?,?) ON CONFLICT(id) DO UPDATE "
            "SET name=excluded.name,active=excluded.active", (asset, request.name, request.active),
        )
    return {"id": asset, **request.model_dump()}


@router.post("/equipment/{asset}/readings", status_code=201)
def ingest(asset: str, reading: Reading):
    forest, metadata = model()
    values = [reading.temperature, reading.vibration, reading.current]
    abnormal = int(forest.predict([values])[0] == -1)
    score = round(float(-forest.decision_function([values])[0]), 5)
    sensors = [key for key, value in zip(metadata["features"], values)
               if abs(value - metadata["sensor_means"][key]) >=
               metadata["recommendation_z_threshold"] * metadata["sensor_standard_deviations"][key]]
    recommendation = ("Inspect " + ", ".join(sensors) + " and confirm the sensor readings." if sensors
                      else "Inspect the conveyor and compare the combined signals with normal operation.")
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        equipment = db.execute("SELECT active FROM monitoring_equipment WHERE id=?", (asset,)).fetchone()
        if equipment is None or not equipment["active"]:
            raise HTTPException(409, "Register and activate the equipment before monitoring.")
        stamp = now()
        observation = db.execute(
            "INSERT INTO monitoring_readings(asset,at,temperature,vibration,current,abnormal,score) "
            "VALUES (?,?,?,?,?,?,?)", (asset, stamp, *values, abnormal, score),
        ).lastrowid
        if abnormal:
            db.execute("INSERT OR IGNORE INTO monitoring_alerts(asset,reading,created,recommendation) VALUES (?,?,?,?)",
                       (asset, observation, stamp, recommendation))
    return {"id": observation, "abnormal": bool(abnormal), "score": score, "source": "simulation"}


@router.post("/alerts/{alert}")
def review_alert(alert: int, review: Review):
    transitions = {"open": {"acknowledged"}, "acknowledged": {"investigating", "resolved"},
                   "investigating": {"resolved"}, "resolved": set()}
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        previous = db.execute("SELECT status FROM monitoring_alerts WHERE id=?", (alert,)).fetchone()
        if previous is None:
            raise HTTPException(404, "Unknown monitoring alert.")
        if review.status not in transitions[previous["status"]]:
            raise HTTPException(409, "This alert transition is unavailable.")
        stamp = now()
        db.execute("UPDATE monitoring_alerts SET status=?,findings=? WHERE id=?",
                   (review.status, review.findings, alert))
        db.execute("INSERT INTO monitoring_reviews(alert,at,status,findings) VALUES (?,?,?,?)",
                   (alert, stamp, review.status, review.findings))
    return {"status": review.status}
