"""SQLite schema and deterministic synthetic fixtures."""

import math
import os
import random
import sqlite3
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path

AS_OF = "2026-10-01"


@contextmanager
def database():
    default = Path(__file__).resolve().parents[1] / "data" / "supplychain_iq.db"
    target = Path(os.environ.get("SCIQ_DB_PATH", default))
    target.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(target, timeout=5)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()


SCHEMA = """
CREATE TABLE IF NOT EXISTS products(
    sku TEXT PRIMARY KEY, name TEXT NOT NULL, zone TEXT NOT NULL,
    stock INTEGER NOT NULL CHECK(stock >= 0), inbound INTEGER NOT NULL DEFAULT 0,
    backorders INTEGER NOT NULL DEFAULT 0, safety INTEGER NOT NULL,
    lead_days INTEGER NOT NULL, revision INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS demand(
    sku TEXT NOT NULL REFERENCES products, day TEXT NOT NULL, units INTEGER NOT NULL CHECK(units >= 0),
    PRIMARY KEY(sku, day)
);
CREATE TABLE IF NOT EXISTS proposals(
    id INTEGER PRIMARY KEY, sku TEXT NOT NULL REFERENCES products,
    revision INTEGER NOT NULL, horizon INTEGER NOT NULL, quantity INTEGER NOT NULL CHECK(quantity > 0),
    status TEXT NOT NULL CHECK(status IN ('pending','approved','rejected','stale')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(sku, revision, horizon)
);
CREATE TABLE IF NOT EXISTS audit(
    id INTEGER PRIMARY KEY, proposal_id INTEGER NOT NULL REFERENCES proposals,
    event TEXT NOT NULL, actor TEXT NOT NULL, reason TEXT NOT NULL,
    at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS zones(name TEXT PRIMARY KEY, capacity INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS fleet_inputs(
    id INTEGER PRIMARY KEY CHECK(id=1), payload TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS fleet_selections(
    id INTEGER PRIMARY KEY CHECK(id = 1),
    payload TEXT NOT NULL,
    selected_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS picks(
    id INTEGER PRIMARY KEY, zone TEXT NOT NULL REFERENCES zones,
    minutes INTEGER NOT NULL, on_time INTEGER NOT NULL CHECK(on_time IN (0,1))
);
CREATE TABLE IF NOT EXISTS receipts(
    id INTEGER PRIMARY KEY, supplier TEXT NOT NULL, expected TEXT NOT NULL, received TEXT NOT NULL,
    ordered INTEGER NOT NULL, delivered INTEGER NOT NULL, rejected INTEGER NOT NULL,
    lead_days INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS shipments(
    id TEXT PRIMARY KEY, destination TEXT NOT NULL, promised TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS shipment_events(
    id INTEGER PRIMARY KEY, shipment TEXT NOT NULL REFERENCES shipments,
    status TEXT NOT NULL CHECK(status IN ('dispatched','in_transit','exception','delivered')),
    at TEXT NOT NULL, detail TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS monitoring_equipment(
    id TEXT PRIMARY KEY, name TEXT NOT NULL, active INTEGER NOT NULL CHECK(active IN (0,1))
);
CREATE TABLE IF NOT EXISTS monitoring_readings(
    id INTEGER PRIMARY KEY, asset TEXT NOT NULL REFERENCES monitoring_equipment,
    at TEXT NOT NULL, temperature REAL NOT NULL, vibration REAL NOT NULL, current REAL NOT NULL,
    abnormal INTEGER NOT NULL, score REAL NOT NULL,
    source TEXT NOT NULL DEFAULT 'simulation' CHECK(source='simulation')
);
CREATE TABLE IF NOT EXISTS monitoring_alerts(
    id INTEGER PRIMARY KEY, asset TEXT NOT NULL REFERENCES monitoring_equipment,
    reading INTEGER NOT NULL REFERENCES monitoring_readings, created TEXT NOT NULL,
    recommendation TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open', findings TEXT
);
CREATE UNIQUE INDEX IF NOT EXISTS mon_one_open ON monitoring_alerts(asset) WHERE status<>'resolved';
CREATE TABLE IF NOT EXISTS monitoring_reviews(
    id INTEGER PRIMARY KEY, alert INTEGER NOT NULL REFERENCES monitoring_alerts,
    at TEXT NOT NULL, status TEXT NOT NULL, findings TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS telemetry(
    asset TEXT NOT NULL, day TEXT NOT NULL, vibration REAL NOT NULL, temperature REAL NOT NULL,
    load REAL NOT NULL, synthetic_anomaly INTEGER NOT NULL CHECK(synthetic_anomaly IN (0,1)),
    PRIMARY KEY(asset, day)
);
"""


def initialise():
    with database() as db:
        db.executescript(SCHEMA)
        db.execute("BEGIN IMMEDIATE")
        db.execute("INSERT OR IGNORE INTO monitoring_equipment VALUES ('CV-001','Synthetic conveyor',1)")
        if db.execute("SELECT 1 FROM products LIMIT 1").fetchone():
            return
        db.executemany("INSERT INTO zones VALUES (?,?)", [("A", 360), ("B", 500), ("C", 200)])
        products = [
            ("GLV-101", "Industrial Safety Gloves", "A", 120, 0, 0, 60, 8),
            ("HLM-204", "Safety Helmets", "B", 285, 50, 0, 30, 7),
            ("TAP-307", "Packaging Tape", "B", 110, 0, 40, 70, 9),
            ("MSK-415", "Dust Masks", "C", 78, 0, 0, 45, 7),
        ]
        db.executemany(
            "INSERT INTO products(sku,name,zone,stock,inbound,backorders,safety,lead_days) "
            "VALUES (?,?,?,?,?,?,?,?)", products,
        )
        randomizer = random.Random(41)
        anchor = date.fromisoformat(AS_OF)
        for index, product in enumerate(products):
            values = []
            for i in range(196):
                day = anchor - timedelta(days=196 - i)
                units = max(0, round([17.5, 8, 34, 13][index] + 3 * math.sin(i * 2 * math.pi / 7)
                                     + randomizer.uniform(-4, 4)))
                values.append([product[0], day.isoformat(), units])
            if index == 0:
                # Set the final 28-day baseline to exactly 17.5 units/day.
                adjustment = 490 - sum(row[2] for row in values[-28:])
                signs = 1 if adjustment > 0 else -1
                for offset in range(abs(adjustment)):
                    values[-28 + offset % 28][2] += signs
            db.executemany("INSERT INTO demand VALUES (?,?,?)", values)
        for zone, base in [("A", 11), ("B", 20), ("C", 8)]:
            db.executemany(
                "INSERT INTO picks(zone,minutes,on_time) VALUES (?,?,?)",
                [(zone, elapsed, int(elapsed <= 24)) for elapsed in
                 [base + randomizer.randint(0, 15) for _ in range(24)]],
            )
        for supplier, delay in [("Meridian Safety", 1), ("Harbour Industrial", 3), ("Atlas Packaging", 0)]:
            for i in range(12):
                due = anchor - timedelta(days=32-i*2)
                late = max(0, delay - i % 4)
                db.execute(
                    "INSERT INTO receipts(supplier,expected,received,ordered,delivered,rejected,lead_days) "
                    "VALUES (?,?,?,?,?,?,?)",
                    (supplier, due.isoformat(), (due + timedelta(days=late)).isoformat(),
                     100, 95 if i % 5 == 0 else 100, (i + delay) % 5, 6 + late),
                )
        shipments = [
            ("SHP-410", "North Distribution Hub", "2026-09-29T16:00:00"),
            ("SHP-411", "Harbour Trade Centre", "2026-10-01T16:00:00"),
            ("SHP-412", "Central Service Depot", "2026-09-30T16:00:00"),
        ]
        db.executemany("INSERT INTO shipments VALUES (?,?,?)", shipments)
        db.executemany(
            "INSERT INTO shipment_events(shipment,status,at,detail) VALUES (?,?,?,?)",
            [
                ("SHP-410", "dispatched", "2026-09-29T08:00:00", "Left distribution centre"),
                ("SHP-410", "exception", "2026-09-29T14:30:00", "Simulated gate congestion"),
                ("SHP-411", "dispatched", "2026-09-30T10:00:00", "Left distribution centre"),
                ("SHP-411", "in_transit", "2026-09-30T15:00:00", "Simulated linehaul scan"),
                ("SHP-412", "dispatched", "2026-09-30T08:00:00", "Left distribution centre"),
                ("SHP-412", "delivered", "2026-09-30T14:26:00", "Synthetic proof of delivery"),
            ],
        )
        for asset_index, asset in enumerate(["Conveyor CV-12", "Forklift FL-04", "Dock motor DM-07"]):
            readings = []
            for i in range(70):
                anomalous = int(i >= 45 and ((i + asset_index) % 11 == 0 or (i == 69 and asset_index == 0)))
                readings.append((
                    asset, (anchor - timedelta(days=70-i)).isoformat(),
                    round(1.8 + asset_index * 0.4 + randomizer.uniform(-0.35, 0.35) + 2.2 * anomalous, 3),
                    round(42 + asset_index * 3 + randomizer.uniform(-4, 4) + 15 * anomalous, 2),
                    round(60 + randomizer.uniform(-15, 15), 1), anomalous,
                ))
            db.executemany("INSERT INTO telemetry VALUES (?,?,?,?,?,?)", readings)


if __name__ == "__main__":
    initialise()
    print("SupplyChain IQ synthetic database initialised.")
