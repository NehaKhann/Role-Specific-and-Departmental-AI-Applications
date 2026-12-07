"""Shared operational calculations over the synthetic database."""

import math
from datetime import datetime
from statistics import mean

from .db import AS_OF


def inventory(db):
    result = []
    for row in db.execute(
        """SELECT p.*, (SELECT AVG(units) FROM
        (SELECT units FROM demand WHERE sku = p.sku ORDER BY day DESC LIMIT 28)) AS rate
        FROM products p ORDER BY p.sku"""
    ):
        item = dict(row)
        rate = item["rate"]
        position = item["stock"] + item["inbound"] - item["backorders"]
        trigger = math.ceil(rate * item["lead_days"] + item["safety"])
        target = math.ceil(rate * max(12, item["lead_days"]) + item["safety"])
        item.update(position=position, reorder_point=trigger, target=target,
                    coverage=round(item["stock"] / rate, 2) if rate else None,
                    risk="Shortage" if position <= trigger else "Excess" if position > target else "Stable",
                    suggested=max(0, target-position) if position <= trigger else 0)
        result.append(item)
    return result


def warehouse(db):
    result = []
    for zone in db.execute("SELECT name,capacity FROM zones ORDER BY name"):
        products = [dict(row) for row in db.execute(
            "SELECT sku,name,stock FROM products WHERE zone=? ORDER BY sku", (zone["name"],)
        )]
        picks = [dict(row) for row in db.execute(
            "SELECT minutes,on_time FROM picks WHERE zone=? ORDER BY minutes", (zone["name"],)
        )]
        stock = sum(row["stock"] for row in products)
        utilisation = stock / zone["capacity"]
        p90 = picks[math.ceil(len(picks) * .9) - 1]["minutes"] if picks else None
        result.append({**dict(zone), "products": products, "stock": stock,
                       "utilisation": round(utilisation, 3), "picks": len(picks), "p90": p90,
                       "on_time": round(mean(row["on_time"] for row in picks), 3) if picks else None,
                       "recommendation": "Review pick-wave release and slotting." if p90 and p90 > 25 else
                       "Review storage allocation." if utilisation >= .85 else "Maintain current allocation."})
    return result


def suppliers(db):
    rows = db.execute(
        """SELECT supplier, COUNT(*) samples, AVG(received<=expected AND delivered>=ordered) otif,
           AVG(lead_days) lead_days, SUM(rejected)*1.0/SUM(delivered) reject_rate
           FROM receipts GROUP BY supplier"""
    )
    result = []
    for row in rows:
        score = 100 * (.65 * (1 - row["otif"]) + .25 * min(row["reject_rate"] / .10, 1)
                       + .10 * min(max(row["lead_days"] - 6, 0) / 6, 1))
        result.append({**dict(row), "risk": round(score, 1)})
    return sorted(result, key=lambda row: row["risk"])


def shipments(db):
    result = []
    latest_clock = db.execute("SELECT MAX(at) FROM shipment_events").fetchone()[0]
    clock = max(AS_OF + "T12:00:00", latest_clock or "")
    for row in db.execute("SELECT * FROM shipments ORDER BY id"):
        events = [dict(event) for event in db.execute(
            "SELECT status,at,detail FROM shipment_events WHERE shipment=? ORDER BY at,id", (row["id"],)
        )]
        last = events[-1] if events else None
        status = last["status"] if last else "awaiting_dispatch"
        comparison = last["at"] if status == "delivered" else clock
        delayed = datetime.fromisoformat(comparison) > datetime.fromisoformat(row["promised"])
        result.append({**dict(row), "events": events, "status": status, "delayed": delayed,
                       "as_of": clock, "alert": status == "exception" or delayed})
    return result


def proposals(db):
    return [dict(row) for row in db.execute(
        "SELECT p.*, products.name FROM proposals p JOIN products USING(sku) ORDER BY p.id DESC"
    )]


def supersede(db, sku):
    pending = db.execute(
        "SELECT id FROM proposals WHERE sku=? AND status='pending'", (sku,)
    ).fetchall()
    db.execute("UPDATE proposals SET status='stale' WHERE sku=? AND status='pending'", (sku,))
    db.executemany("INSERT INTO audit(proposal_id,event,actor,reason) VALUES (?,?,?,?)",
                   [(row["id"], "stale", "system", "Inventory or demand source changed.") for row in pending])
