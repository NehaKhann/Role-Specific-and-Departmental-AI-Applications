# FinGuard architecture and decision flows

## Business requirements and process change

Finance must detect mismatches before posting, preserve review reasons, reconcile spend with budget and trace each ledger number to an auditable source. Procurement must record contract findings and track unresolved internal policy exceptions. The desktop walkthrough uses fictional records, validates uploads and remains local. Production identity, authorisation, legal approval and payment integration are separate future requirements.

```mermaid
flowchart LR
    A[AS-IS: retype invoice] --> B[Manually check PO and totals] --> C[Email decision] --> D[Reconcile separate workbook]
    E[TO-BE: upload digital PDF] --> F[Review extracted fields and PO checks] --> G[Record human decision] --> H[Post once and update budget and audit locally]
```

## Implemented solution

```mermaid
flowchart LR
    UI[HTML CSS JS browser on 3104] <-->|REST JSON or multipart upload| API[FastAPI on 8104]
    API <-->|Transactional reads and writes| DB[(SQLite)]
    API --> DOC[pypdf extraction]
    API --> STAT[NumPy trend and scikit-learn Isolation Forest]
    API <-->|selected sources and advisory response| LLM[Ollama on 11434]
```

Native browser code fits the existing local runtime. FastAPI validates typed requests. SQLite gives a repeatable local database and a transaction boundary for approving and posting once. NumPy and Isolation Forest fit the scoped statistical experiments, while Ollama keeps selected text snippets local. The five standalone tools do not run in this architecture.

## Database ERD

Implemented foreign keys from `store.py`. Optional parents below indicate the SQL columns are nullable. The ledger source pair is unique. Audit and exception references to different record types are logical links, with no polymorphic SQL foreign key.

```mermaid
erDiagram
  SUPPLIERS |o--o{ ORDERS : supplier
  DOCUMENTS |o--o{ INVOICES : document_id
  DOCUMENTS |o--o{ EXPENSES : document_id
  DOCUMENTS |o--o{ CONTRACTS : document_id
  CONTRACTS |o--o{ FINDINGS : contract_id
  POLICIES |o--o{ EXCEPTIONS : policy
  SUPPLIERS { string code PK }
  ORDERS { string code PK
    string supplier FK }
  DOCUMENTS { int id PK }
  INVOICES { int id PK
    int document_id FK
    string status }
  EXPENSES { int id PK
    int document_id FK }
  CONTRACTS { int id PK
    int document_id FK }
  FINDINGS { int id PK
    int contract_id FK }
  POLICIES { string code PK }
  EXCEPTIONS { int id PK
    string policy FK }
  LEDGER { int id PK
    string source
    int source_id }
  BUDGETS { string period PK
    string department PK }
  TRANSACTIONS { int id PK }
  AUDIT { int id PK }
```

## Invoice approval sequence

```mermaid
sequenceDiagram
    actor Human
    participant UI as Browser
    participant API as FastAPI
    participant DB as SQLite
    Human->>UI: Upload and inspect invoice
    UI->>API: Upload PDF and submit corrected fields
    API->>DB: Save document; match PO and check duplicates
    Human->>UI: Approve with reason
    UI->>API: Submit approval decision
    alt mismatch or duplicate
        API-->>UI: Return validation issue
    else second separate reviewer required
        API->>DB: Mark second review and record decision
    else eligible final approval
        API->>DB: Commit approval, unique ledger posting and audit
        API-->>UI: Updated approval and reporting state
    end
    UI->>API: Repeat final decision
    API-->>UI: HTTP 409, no second posting
```

## Compliance and financial risk

```mermaid
flowchart LR
    Evidence[Invoice, contract or transaction evidence] --> Rules[Deterministic policy checks]
    Evidence --> AI[Advisory scores or cited observation]
    Rules --> Review[Human reviews exception or routine decision]
    AI --> Review
    Review --> Decision{Approve, reject, investigate or resolve}
    Decision --> Audit[Store state and audit events]
    Decision -->|Approved invoice only| Ledger[Post once]
```
