# Implemented architecture

The browser submits local HTTP requests to FastAPI and displays server-rendered Jinja views. The service checks the session, role, form token and transition, then writes related records and audit entries to SQLite. FastAPI exposes the runtime API reference at /docs. The database is initialized by application/storage.py. The model server listens on a separate loopback port.

```mermaid
flowchart LR
  Browser --> FastAPI
  FastAPI --> Session[Cookie, role and request validation]
  Session --> SQLite[SQLite records and audit entries]
  Session --> Ollama[Local Ollama]
  Ollama --> Embeddings[all-minilm embeddings]
  Ollama --> Draft[Qwen text generation]
  FastAPI --> Jinja[Server-rendered views]
```

```mermaid
flowchart LR
  Requirement --> Vacancy --> Application
  Application --> Interview --> Offer --> Employee --> Onboarding
  Employee --> Leave
  Employee --> Performance
  Employee --> Learning
  Application --> Evidence[Extracted text and human review]
  Offer --> Decision[Manager or administrator approval]
```

- Résumé pipeline. Validate file type and size, extract text from text PDFs with pypdf or decode text, then display job-related passages and label missing evidence. There is no OCR.
- Semantic matching. Compare job skills and résumé passages with cosine similarity over local all-minilm vectors. Similarity is neither a calibrated probability nor a qualification decision.
- Policy assistant. Load synthetic policies, chunk passages, embed and retrieve relevant passages, prompt Qwen with that evidence and check citation IDs. Abstain when retrieval evidence or valid citations are insufficient. Citation checks do not validate every factual claim.
- Drafting. Qwen assistance covers job descriptions, HR communications, interviews and onboarding. Drafts require review. Templates are labelled separately.
- Workforce planning. Fit a lightweight linear model to aggregate synthetic staffing. Compare chronological held-out errors with the immediately preceding observation. Mean absolute error averages the absolute differences between observations and model estimates.
- Onboarding. An approved simulated offer creates at most one employee. A single transaction creates tasks and local reminder records. No external messaging or n8n integration is claimed.
- Access. The backend enforces permissions for five account roles. SQLite stores password hashes and session records. The local prototype assumes loopback access. Production deployment would need managed identity, transport security, least-privilege accounts, policy review and independent auditing.

The [generated SQLite ERD](DATABASE_ERD.md) lists every implemented primary key, foreign key and cardinality. The presentation derives its permission matrix directly from application/auth.py and its keys from SQLite metadata.
