# Customer360 AI architecture and API

A browser uses Jinja HTML, CSS and vanilla JavaScript. FastAPI validates form and JSON requests. SQLite stores business records, model results and audit events, with foreign keys on every connection. Changes and their audit records commit together. Historical fixtures seed a fresh database once. Ollama runs locally and has no authority to write CRM records.

```mermaid
flowchart LR
  Browser -->|Forms and JSON| API[FastAPI]
  API -->|Transactions and reporting| DB[(SQLite)]
  API -->|Scores and signed feature or term factors| Weights[Learned classifier weights]
  API -->|Draft prompts and retrieved passages| Ollama[Local Qwen and all-minilm]
  Hub[Enterprise360 AI] -->|Read-only sales summary| API
```

```mermaid
erDiagram
  ACCOUNTS ||--o{ CONTACTS : includes
  ACCOUNTS ||--o{ LEADS : relates_to
  ACCOUNTS ||--o{ OPPORTUNITIES : owns
  ACCOUNTS ||--o{ FEEDBACK : receives
  ACCOUNTS ||--o{ TICKETS : has
  ACCOUNTS ||--o{ ACTIVITIES : records
  ACCOUNTS o|--o{ CONVERSATIONS : contextualises
  LEADS o|--o| OPPORTUNITIES : may_convert_to
  FEEDBACK o|--o| TICKETS : may_create
  CAMPAIGNS ||--o{ DRAFTS : contains
```

Every business entity has an `id` primary key. Fields ending in `_id` link records. Opportunities and tickets can additionally carry unique `lead_id` and `feedback_id` references. Conversational citations preserve the retrieved article IDs and passages in the stored result, so later article edits do not rewrite historical answer evidence. Audit rows include the entity, record ID, local action, detail and UTC time.

| Route | Behaviour |
| --- | --- |
| `GET /health` | Reports local application reachability |
| `GET /api/records/{entity}` | Lists mutable synthetic business entities |
| `POST /api/records/{entity}` | Creates a validated record and an audit event |
| `PUT /api/records/{entity}/{id}` | Replaces editable fields and recalculates applicable classifier output |
| `DELETE /api/records/{entity}/{id}` | Deletes an unreferenced record or returns 409 for a foreign-key conflict |
| `GET /api/integrations/sales` | Returns `crm_sqlite` provenance, account count, stage counts and an example opportunity |
| `GET /?module=...`, `POST /?module=...` | Opens module forms and runs business or AI actions |

Malformed data returns 422. Duplicate linked work and foreign-key conflicts return 409. Forms reject a foreign browser origin and keep the app on loopback by default. The optional model server returns a visible availability error when a request cannot complete. Qwen output remains editable and requires review. Retrieval returns at most two sufficiently similar passages and checks generated citations against those IDs. A model citation supports manual review of the underlying policy. Classifiers retain the historical test metrics. Assigned segments and a fitted revenue trend are local business calculations.
