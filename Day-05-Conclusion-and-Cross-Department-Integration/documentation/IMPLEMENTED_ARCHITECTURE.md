# Implemented architecture and decisions

The single loopback process serves the browser and REST API. The browser uses native HTML, CSS and JavaScript to render case and audit data. This replaces the Phase 1 proposal to use Jinja and allows the hub to reuse the existing FastAPI/Uvicorn runtime without another optional dependency. The application is a modular monolith.

| Layer | Implemented source |
| --- | --- |
| Presentation | [Browser workspace](../application/static/workspace.js) and [API routes](../application/main.py) |
| Workflow and approvals | [Case service](../application/service.py) |
| Readiness logic | [Domain rules](../application/domain.py) |
| Source adapters and assistant | [Integrations](../application/integrations.py) |
| Persistence | [SQLite repository](../application/repository.py) and [physical schema](../application/schema.sql) |

The browser requests assessment of a case revision. The service reads departmental endpoints outside its SQLite write transaction, then reacquires the case and checks that its revision still matches. It persists evidence and gates atomically and advances the revision. Network or input errors cannot silently switch to fixture data. The contract review is limited to the assessed revision. Decisions enforce one outcome per revision and store the decision, state and audit event in one transaction. Changes advance the revision and clear current readiness. Prior evidence and decisions remain in SQLite.

The case has one-to-many relationships with evidence, gates, reviews, decisions and audit events. Every child links to the case by foreign key. Evidence and gates are grouped by revision. The physical schema defines positive quantities, source-mode and status constraints, a unique gate name per revision, a unique decision per revision and globally unique request IDs. There are indexes for evidence and reviews by revision and audit by time. Monetary fields are integer sen. Departmental databases are independent and the hub owns its own synthetic cases only.

## API

| Method and route | Contract |
| --- | --- |
| GET /health | Health and synthetic scope |
| GET, POST /api/cases | List stored cases or create a validated case |
| GET, PATCH /api/cases/{case_id} | Current case snapshot or replace its fields, with revision guard |
| POST /api/cases/{case_id}/assess | Revision in, new evidence and gate snapshot out |
| POST /api/cases/{case_id}/reviews | Revision, actor, PASS or FAIL, and reason |
| POST /api/cases/{case_id}/decision | Revision, actor, simulated outcome, reason and unique request ID |
| GET /api/cases/{case_id}/audit | Stored audit events |
| GET /api/cases/{case_id}/summary | Evidence-linked deterministic or bounded Ollama summary |
| GET /api/sources | Actual departmental reachability probes |

Invalid inputs receive 422. Stale revisions and duplicate or blocked decisions receive 409. Source observations expose endpoint, mode, normalised payload, timestamp, hash and error type. Live and fixture cases stay separate. Demonstration actor labels are functional inputs and are not authenticated enterprise identities.

## Implementation traceability

| Requirement | Implemented module | Actual verification | Slides |
| --- | --- | --- | --- |
| R01 Create/edit and persist | Case service and cases table | API validation, stale edit protection, Chrome create and process restart | 238–239, 244 |
| R02 Department evidence | Source adapters and evidence table | Real stock and monthly budget responses, explicit unavailable Sales and HR observations | 226–227, 240–242 |
| R03 Five independent gates | Domain rules and gates table | Low stock, short budget, missing staffing and pending contract scenarios | 233, 239–242 |
| R04 Human approvals and audit | Case service and reviews, decisions, audit tables | Chrome approval, API rejection, duplicate and rollback checks | 229–230, 243–244 |
| R05 Exceptions and recovery | Source adapters and revision guard | Mocked malformed responses and timeout, real unavailable services | 235, 246–247 |
| R06 Command centre | Browser workspace and case API | Chrome case, evidence, decision and responsive width smoke | 238–244 |
| R07 Assistant | Source-aware summary | Deterministic fallback with four recorded evidence IDs | 232, 246 |
| R08 Verification | Unit and browser tests | Ten tests plus real HTTP, Chrome and restart | 245–246 |
