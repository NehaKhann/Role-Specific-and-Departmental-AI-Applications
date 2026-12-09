# Architecture and proposed data design

Customer360 AI binds to 127.0.0.1. FastAPI returns Jinja HTML and validates the four model forms. The browser handles table filtering and previews simulated actions. The prototype ships with deterministic Python fixtures, versionable JSON weights and a synthetic lead-training CSV. It has no transactional database.

~~~mermaid
flowchart LR
  Browser --> FastAPI
  FastAPI --> Views[Jinja HTML and synthetic fixtures]
  FastAPI --> Weights[Portable local classification weights]
  FastAPI --> Ollama[Loopback Ollama]
  Ollama --> Qwen[Qwen text generation]
  Ollama --> MiniLM[all-minilm embeddings]
~~~

## Working inference

- Lead scoring uses Scikit-learn logistic regression fitted on 360 synthetic examples and evaluated on 120 held-out examples. The application applies the same scaler and linear weights at inference. A signed feature contribution is relative to the training mean and in log-odds units. The synthetic generator defines the outcome relationship, so the metrics do not establish real-world calibration.
- Sentiment uses a compact TF-IDF logistic classifier trained before deployment. The model was trained on licensed [UCI Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences), Kotzias et al., 2015, CC BY 4.0. Duplicate and conflicting normalized rows were removed. The artifact contains vocabulary, IDF and coefficients, and the public review corpus is kept separate from fictional CRM data. The scorer routes uncertain inputs for review. To retrain using the same source, supply the original UCI ZIP to application/train.py. The package does not need the ZIP at runtime.
- Content generation sends an approved brief to local Qwen and displays an editable response and its prompt. Human review is necessary because generated copy can add unsupported details.
- The support assistant embeds questions and six policies, selects up to two passages using cosine similarity, and asks local Qwen to respond from those passages. Returned citation IDs must be among the retrieved IDs. References do not guarantee factual correctness.

## Proposed transactional data model

~~~mermaid
erDiagram
  ACCOUNT ||--o{ LEAD : supplies
  ACCOUNT ||--o{ OPPORTUNITY : holds
  ACCOUNT ||--o{ TICKET : reports
  ACCOUNT ||--o{ FEEDBACK : submits
  CAMPAIGN ||--o{ CAMPAIGN_EVENT : records
  POLICY_ARTICLE ||--o{ RETRIEVAL_TRACE : grounds
~~~

Suggested fields include an account ID and segment, a lead ID with activity and fit signals, opportunity stage and value, campaign event type and timestamp, ticket priority and status, feedback comment, and policy version. Access controls, writes, audit storage and integrations would be part of a later transactional implementation.

## Proposed primary and foreign keys

All entities below are future design. The deployed prototype reads fixture and model files. Each non-null child foreign key references exactly one parent row; a parent can have zero or more associated rows.

| Entity | Primary key | Foreign key |
|---|---|---|
| Account | account_id | None |
| Lead | lead_id | account_id to Account |
| Opportunity | opportunity_id | account_id to Account |
| Ticket | ticket_id | account_id to Account |
| Feedback | feedback_id | account_id to Account |
| Campaign | campaign_id | None |
| Campaign Event | event_id | campaign_id to Campaign |
| Policy Article | policy_id | None |
| Retrieval Trace | trace_id | policy_id to Policy Article |

The final ERD depicts one row per retrieved article in a trace. The prototype does not persist these records. The verified HTTP examples include GET /health returning 200 JSON, POST /?module=scoring returning 200 HTML, invalid scoring input returning 422, and POST to the simulated pipeline returning 405.
