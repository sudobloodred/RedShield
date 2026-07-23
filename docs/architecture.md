# Architecture

## System context

GhostLock Red Shield separates presentation, API transport, persistence,
explanation, and classification concerns. This makes each component replaceable
and independently testable while the project evolves from mock inputs toward
authorized telemetry sources.

```mermaid
sequenceDiagram
    actor Analyst
    participant UI as React UI
    participant API as FastAPI
    participant Engine as Decision Engine
    participant DB as SQLite
    participant Explain as AI Adapter

    Analyst->>UI: Request scan
    UI->>API: POST /scan
    API->>Engine: Classify normalized features
    Engine-->>API: Security/offense predictions
    API->>Explain: Build analyst explanation
    Explain-->>API: Risks and actions
    API->>DB: Persist result
    API-->>UI: Return report
    UI-->>Analyst: Present prioritized findings
```

The sequence above is the target architecture. In the current prototype,
`POST /scan/mock` returns a fixed result and the other backend modules are
exercised independently.

## Components

### FastAPI service

`backend/main.py` owns HTTP routing and Pydantic response validation. Keeping
transport models at this boundary prevents unvalidated data from flowing into
future collectors and classifiers.

### Persistence layer

`backend/database.py` stores lists and finding dictionaries as JSON text in
SQLite. It assigns UTC timestamps at insertion and deserializes structured fields
when reading the most recent scan.

For production, use per-request connections or a connection pool, migrations,
parameterized repository methods, and an external database when concurrency or
retention requirements outgrow SQLite.

### Explanation adapter

`backend/ai.py` defines the interface for turning a scan result into a summary,
risks, actions, and confidence. Its current output is deterministic. A future
provider integration should validate structured output, enforce timeouts, avoid
sending secrets or personal data, and clearly distinguish model-generated advice
from verified findings.

### Decision engine

`backend/red_shield.py` coordinates two independent classifiers. Shared pipeline
behavior lives in `ThreatClassifier`, while `SecurityModule` and `OffenseModule`
remain distinct extension points for different future data and objectives.

The name “offense” represents adversary-context modeling for defensive decision
support. It does not execute offensive actions.

### React interface

`frontend/my-app` contains the Vite-powered presentation layer. It currently
provides the visual shell; API integration and report rendering remain roadmap
items.

## Trust boundaries

| Boundary | Main risk | Planned control |
| --- | --- | --- |
| Browser to API | Unauthorized or malformed requests | Authentication, authorization, validation, rate limits |
| Collector to API | Hostile or oversized telemetry | Schema limits, normalization, provenance metadata |
| API to model | Feature manipulation and drift | Feature contracts, monitoring, model versioning |
| API to explanation provider | Sensitive-data disclosure | Redaction, allowlists, retention controls |
| API to database | Data exposure or corruption | Least privilege, encryption, backups, migrations |

## Data lifecycle

1. Collect signals from an explicitly authorized source.
2. Normalize signals into a versioned feature schema.
3. Classify the features with versioned models.
4. Generate a bounded analyst-facing explanation.
5. Persist inputs, outputs, timestamps, and model provenance.
6. Present findings for human review and disposition.
7. Retain or delete records according to a documented policy.

No autonomous enforcement or remediation should occur without explicit policy,
authorization, audit logging, and a human-override path.

