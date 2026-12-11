# Architecture and AI methods

## Data flow and access

See the [final architecture diagrams](DAY_04_ARCHITECTURE.md) for the ERD, process and sequence views.

```mermaid
flowchart LR
  B[Browser terminal 3104] --> F[FastAPI 8104]
  F --> D[(SQLite records and document blobs)]
  F --> P[PDF text parser or image OCR]
  F --> M[Trend and Isolation Forest]
  F --> O[Local Ollama Qwen 2.5 3B]
  F --> C[Deterministic internal controls]
```

The browser is a static HTML, CSS and JavaScript client with interactive SVG charts and a separately bound API. FastAPI, Pydantic and SQLite replace a larger frontend stack and an object-relational mapper. The implementation reuses working Python 3.12 and scikit-learn dependencies. NumPy linear regression and scikit-learn Isolation Forest are the tested alternatives to Prophet and PyOD. The latter remain planned independent experiments.

The app binds only to loopback. The API restricts the host and browser origin and caps uploads at 8 MB. PDF uploads have a 25-page limit. Native OCR applies the Windows image limit, and the offline fallback has a 35-second execution timeout. Documents are stored as SQLite BLOBs under numeric IDs. User-provided names are sanitised for display. There is no authentication service or identity proofing. The synthetic reviewer dropdowns exercise business rules and do not provide real authorisation. Keep the service local and use fictional data.

Text and document excerpts are sent as untrusted data to the local model. The model receives no tools or mutation access. Browser rendering escapes returned text. Citation checks confirm retrieved identifiers rather than proving semantic entailment. A reviewer checks facts, clauses and model suggestions against the supplied sources.

## Data model

The implemented SQLite foreign keys connect invoice, expense and contract records to their source documents; findings to contracts; exceptions to policies; and purchase orders to suppliers. Ledger rows enforce uniqueness on source type and source record ID. Approval uses an immediate transaction so the ledger write, decision and audit event commit together. Approval rationale and timestamps remain queryable in the audit table. SQLite file access is outside the application's audit boundary. The log is not tamper-proof.

The seeded dataset uses seed 404, three fictional departments, 36 months between January 2024 and December 2026, departmental budgets, approved and unapproved suppliers, and 126 transaction feature rows. The synthetic scenario reference date is **2026-12-09**. Applications persist corrections, decisions, exceptions and postings in the chosen local database. Amounts are integer cents.

## Implemented routes

| Route | Behaviour |
|---|---|
| GET /api/records | Reporting period records, invoice controls, budget views and recent audit |
| POST /api/upload/{kind} | Size and type checks, extract digital text, or perform image OCR using Windows OCR or offline Tesseract.js, persist original |
| PUT /api/invoices/{id} | Correct pending invoice fields using the current revision |
| POST /api/invoices/{id}/decision | Human decision and controlled ledgers; 409 prevents repeated final decisions |
| POST /api/expenses and PUT /api/expenses/{id} | Create or edit a pending departmental expense |
| POST /api/expenses/categorise | Request a local category suggestion and verify it is a supported label |
| POST /api/contracts/{id}/analysis | Generate a cited observation on bounded numbered clauses |
| POST /api/findings/{id}/decision | Record acknowledgment, dismissal or escalation; escalation can create P07 |
| PUT /api/budgets and PUT /api/policies/{code} | Update the fictional budget or internal policy configuration |
| POST /api/{entity}/{id}/review | Investigate or resolve an exception or held-out transaction |
| GET /api/forecast and GET /api/anomalies | Chronological projection or separate unsupervised evaluation |
| POST /api/assistant | Retrieve by topic and record ID and request a grounded response |

## Evaluation and methods

- **Forecasting:** Each of the final six monthly observations is predicted using only prior months. The baseline reuses the previous observed month. The challenger fits a straight line against month index. Mean absolute error averages absolute misses. Root mean squared error is the square root of average squared misses. The separately fitted future projection has no confidence intervals and no real-data validity claim.
- **Anomalies:** Isolation Forest uses log amount, frequency, distance in hours from 13:00 and repeat flag. Train on 90 ordinary records. Evaluate on 36 separate rows with 11 injected unusual cases. Only the evaluation computes label comparisons. Precision is correctly flagged anomalies divided by all flags. Recall is correctly flagged anomalies divided by all labelled anomalies. The obvious injected anomalies produce favourable scores and do not measure fraud detection.
- **Contracts:** Deterministic patterns check listed provisions and selected absences. The model returns an advisory observation with actual cited passages. Contract title, parties and expiry are parsed from the documented synthetic format and raw clauses remain visible. The app does not determine legal compliance or enforceability.
- **Compliance:** Seven fictional policy entries control secondary approval, duplicate inspection, evidence, supplier status, expiry, budget tolerance and finding escalation. The configured budget check scans the synthetic reference month. A resolved exception preserves the investigative outcome; rerunning the same policy does not recreate an identical case.

See the [executed test evidence](TEST_EVIDENCE.json).

## Official references

[Ollama local API](https://docs.ollama.com/api/introduction) · [FastAPI](https://fastapi.tiangolo.com/) · [Windows OCR](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine) · [Isolation Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

[Nanonets Trail](https://trail.nanonets.com/) and [GO Review](https://go.law/review/) were exercised in independent workspaces. [Evidence and limitations](commercial-ai-tools/README.md). [The Prophet Colab run](commercial-ai-tools/03-prophet/README.md) is also complete. [PyOD](https://pyod.readthedocs.io/en/latest/) and [Dify](https://docs.dify.ai/en/home) are now documented as standalone experiments. None of these external tools are integrated into FinGuard.

## Scanned-image extraction

```mermaid
flowchart LR
    Upload[Validated PNG or JPEG] --> Win[Try Windows OCR]
    Win -->|Native runtime unavailable| Offline[Offline Tesseract.js English model]
    Win -->|Recognised text| Fields[Parse and persist editable fields]
    Offline -->|Recognised text| Fields
    Fields --> Review[Human compares fields with source image]
```

The extraction result identifies the actual engine. The Tesseract.js runtime uses locally installed English model data and makes no OCR network requests. It does not alter Windows Application Control.
