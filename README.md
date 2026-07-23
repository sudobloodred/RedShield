# GhostLock Red Shield

GhostLock Red Shield is a defensive cybersecurity prototype that combines a
FastAPI service, a React dashboard, SQLite persistence utilities, and a
machine-learning decision engine. It demonstrates how network observations can
move through collection, classification, and analyst-facing reporting in a
small, testable system.

> **Project status:** Portfolio prototype. Scan results, threat intelligence,
> and AI explanations are currently deterministic mock data. This project does
> not perform live wireless discovery, Bluetooth enumeration, vulnerability
> exploitation, or autonomous response.

## Why this project exists

Security teams often need to combine signals from different sources before
deciding what deserves attention. GhostLock Red Shield explores that workflow
through four separable components:

- A REST API for scan and service-health operations
- A lightweight SQLite persistence layer
- Security and offense-aware classifiers coordinated by a decision engine
- A web interface intended to present findings and recommended actions

The project emphasizes modular design, input validation, repeatable tests, and
containerized deployment rather than production threat-detection accuracy.

## Architecture

```mermaid
flowchart LR
    User[Analyst] --> UI[React dashboard]
    UI --> API[FastAPI service]
    API --> Scan[Scan workflow]
    Scan --> DB[(SQLite)]
    Scan --> AI[Explanation adapter]
    Scan --> Engine[Decision engine]
    Engine --> Security[Security classifier]
    Engine --> Offense[Offense classifier]
```

The current API exposes mock scan data. The database, explanation adapter, and
ML engine are implemented as backend modules but are not yet connected to an
end-to-end API workflow. See [Architecture](docs/architecture.md) for details.

## Technology stack

| Layer | Technology |
| --- | --- |
| API | Python, FastAPI, Pydantic, Uvicorn |
| Data | SQLite, pandas |
| ML | scikit-learn pipelines and random forests |
| Frontend | React, Vite, CSS |
| Testing | pytest, FastAPI TestClient |
| Deployment | Docker, Docker Compose |

## Repository layout

```text
.
├── backend/
│   ├── main.py              # FastAPI routes and scan schema
│   ├── database.py          # SQLite scan repository
│   ├── ai.py                # Explanation adapter placeholder
│   ├── red_shield.py        # ML modules and decision engine
│   ├── test_main.py         # API and explanation tests
│   ├── test_red_shield.py   # ML workflow and validation tests
│   ├── Dockerfile
│   └── docker-compose.yml
├── frontend/my-app/
│   ├── src/main.jsx
│   └── src/styles.css
├── docs/architecture.md
└── SECURITY.md
```

## Quick start with Docker

Prerequisites: Docker Desktop or Docker Engine with Compose.

```bash
cd backend
docker compose up --build -d
```

Then open:

- API root: <http://localhost:8000>
- Interactive API documentation: <http://localhost:8000/docs>
- Health endpoint: <http://localhost:8000/health>

Stop the service with:

```bash
docker compose down
```

## Local development

### Backend

Python 3.9 or newer is required.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```

If you start Uvicorn from inside `backend/`, use `main:app` instead.

### Frontend

```bash
cd frontend/my-app
npm install
npm run dev
```

Vite normally serves the interface at <http://localhost:5173>.

## API reference

### `GET /`

Returns the project welcome message.

```json
{"message": "Welcome to GhostLock red Shield"}
```

### `GET /health`

Provides a simple liveness check.

```json
{"status": "ok", "project": "GhostLock red Shield"}
```

### `POST /scan/mock`

Returns a deterministic demonstration scan. The endpoint currently accepts no
request body and performs no device-level collection.

```bash
curl -X POST http://localhost:8000/scan/mock
```

Example response:

```json
{
  "wifi_networks": ["Network 1", "Network 2"],
  "bluetooth_devices": ["Device 1", "Device 2"],
  "permission_findings": {"location": "high"}
}
```

## Machine-learning workflow

The decision engine trains independent security and offense-context classifiers
using the same pipeline shape:

1. Validate the feature set and binary/multiclass target.
2. Split data into training and held-out test sets.
3. Standardize numeric features.
4. Train a seeded random-forest classifier.
5. Return held-out accuracy and predictions.

Run the demonstration:

```bash
cd backend
../.venv/bin/python red_shield.py
```

Use it programmatically:

```python
import pandas as pd

from red_shield import RedShield, fetch_data

shield = RedShield()
training_data = fetch_data()
metrics = shield.train(training_data, training_data.copy())

traffic = pd.DataFrame({
    "feature1": [1, 5, 9],
    "feature2": [10, 6, 2],
})
security_predictions, offense_predictions = (
    shield.analyze_network_traffic(traffic)
)
```

The included dataset is synthetic and only proves that the pipeline works. Its
accuracy must not be interpreted as real-world detection performance.

## Testing

```bash
cd backend
../.venv/bin/pytest -q
```

The current suite covers:

- Health and mock-scan API behavior
- Explanation-adapter output
- ML training and prediction
- Prediction-before-training protection
- Invalid training-data rejection

Build the frontend for production verification:

```bash
cd frontend/my-app
npm run build
```

## Security and ethical scope

GhostLock Red Shield is designed for defensive learning and authorized testing.
It does not include exploit delivery, credential access, persistence, evasion,
or destructive functionality. Use only data and systems you own or have explicit
permission to assess. See [Security Policy](SECURITY.md).

## Current limitations

- Scans and AI explanations are placeholders.
- The frontend scan button is not yet connected to the backend.
- Classifiers are trained in memory and are not persisted between runs.
- The API does not yet invoke the database or decision engine.
- There is no authentication, authorization, rate limiting, or TLS termination.
- No real threat feed, telemetry collector, or production evaluation dataset is
  connected.

## Portfolio talking points

- Designed a modular security-analysis pipeline with testable boundaries.
- Built and validated REST endpoints with typed response models.
- Implemented safe ML lifecycle checks and reproducible random-forest training.
- Added structured SQLite serialization and containerized deployment.
- Documented operational limitations and responsible-use boundaries.

## Suggested roadmap

1. Connect the React scan action to the API and render loading/error states.
2. Add authenticated scan creation and result retrieval endpoints.
3. Persist scans and model metadata through a repository/service layer.
4. Replace synthetic data with an approved, versioned security dataset.
5. Add precision, recall, F1, confusion matrices, drift checks, and model cards.
6. Add API authorization, rate limits, structured logs, and secret management.
7. Introduce CI for tests, dependency scanning, and container-image scanning.

