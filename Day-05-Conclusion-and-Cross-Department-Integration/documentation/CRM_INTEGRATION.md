# Enterprise360 AI integration with the Customer360 CRM

Enterprise360 calls `GET /api/integrations/sales` over HTTP. The Customer360 response reads stored accounts and opportunities in one SQLite transaction. The adapter validates the synthetic-data flag, `crm_sqlite` provenance, stage totals and optional example record. It has no CRM write path. Sales context does not establish that an order was booked.

An isolated Chrome replay captured 13 stored accounts and 13 stored opportunities after the CRM workflow added and updated a deal. All four departmental sources returned LIVE observations. The separate FIXTURE case reached simulated approval after confirmed staffing and human contract review. The LIVE case had 120 gloves available for 100 requested, MYR 12 available against MYR 8,000 required, and unconfirmed staffing. Approval stayed disabled and the case was rejected with a recorded reason. The outage scenario preserved the UNAVAILABLE behaviour.

```mermaid
sequenceDiagram
  participant User
  participant Hub as Enterprise360 AI
  participant CRM as Customer360 API
  participant DB as CRM SQLite
  User->>Hub: Assess readiness for saved order
  Hub->>CRM: GET /api/integrations/sales
  CRM->>DB: Read account count and opportunity stages
  DB-->>CRM: Stored synthetic sales summary
  CRM-->>Hub: crm_sqlite provenance and commercial data
  Hub-->>User: Evidence, gates and decision options
```

The [replay evidence](../evidence/crm-upgrade/) uses an isolated database and separate IDs. Earlier release reports retain their historical counts and screenshots. For local testing set `E360_CRM_PORT` when running the upgraded CRM on an alternate port.
