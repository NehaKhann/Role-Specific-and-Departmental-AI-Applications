# SQLite entity relationship diagram

Keys and relationship cardinalities are generated from the implemented SQLite schema.

~~~mermaid
erDiagram
    users {
        integer id PK
    }
    sessions {
        text token PK
        integer user_id FK
    }
    users ||--o{ sessions : "user_id"
    plans {
        integer id PK
    }
    jobs {
        integer id PK
        integer plan_id FK
    }
    plans |o--o{ jobs : "plan_id"
    candidates {
        integer id PK
        integer job_id FK
        integer owner FK
    }
    jobs ||--o{ candidates : "job_id"
    users ||--o{ candidates : "owner"
    interviews {
        integer id PK
        integer candidate FK
    }
    candidates ||--o| interviews : "candidate"
    offers {
        integer id PK
        integer candidate FK
    }
    candidates ||--o| offers : "candidate"
    employees {
        integer id PK
        integer candidate FK
    }
    candidates |o--o| employees : "candidate"
    employee_accounts {
        integer user_id PK,FK
        integer employee FK,UK
    }
    attendance {
        integer id PK
        integer employee FK
        text clock_in
        text clock_out
    }
    users ||--o| employee_accounts : "user_id"
    employees ||--o| employee_accounts : "employee"
    employees ||--o{ attendance : "employee"
    tasks {
        integer id PK
        integer employee FK
    }
    employees ||--o{ tasks : "employee"
    notifications {
        integer id PK
        integer task FK
    }
    tasks ||--o| notifications : "task"
    leave_requests {
        integer id PK
        integer employee FK
    }
    employees ||--o{ leave_requests : "employee"
    performance {
        integer id PK
        integer employee FK
    }
    employees ||--o{ performance : "employee"
    learning {
        integer id PK
        integer employee FK
    }
    employees ||--o{ learning : "employee"
    audit {
        integer id PK
        integer actor FK
    }
    users ||--o{ audit : "actor"
    demo_datasets {
        integer name PK
    }
    candidate_details {
        integer candidate PK
        integer candidate FK
    }
    candidates |o--o{ candidate_details : "candidate"
    employee_details {
        integer employee PK
        integer employee FK
    }
    employees |o--o{ employee_details : "employee"
    workforce_history {
        integer series PK
        integer month PK
    }
    hr_policies {
        integer code PK
    }
    courses {
        integer id PK
    }
    training_details {
        integer learning_id PK
        integer course FK
        integer learning_id FK
    }
    courses ||--o{ training_details : "course"
    learning |o--o{ training_details : "learning_id"
~~~

Audit entity and record are polymorphic labels. Only audit.actor is a foreign key. The approved offer triggers employee creation, while employees.candidate references the candidate directly.
