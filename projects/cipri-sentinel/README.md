# CIPRI SENTINEL

**Enterprise Cybersecurity & Exposure Intelligence — engineering portfolio project**

Current release: **v0.2.0**

CIPRI SENTINEL is a security-asset inventory and risk-prioritisation demonstrator. It helps a team register technology assets, import an inventory from CSV, and rank assets using a transparent heuristic based on business criticality, vulnerability count, internet exposure, and environment.

> **Important:** this repository is a portfolio MVP, not a production security product. It does not scan networks, exploit systems, verify vulnerabilities, or prove that an asset is compromised. Risk scores are illustrative prioritisation indicators. Authentication, tenant isolation, hardened deployment, and independent security review are required before real enterprise use.

## Technology stack

| Layer | Technologies | Purpose |
|---|---|---|
| Frontend | React, TypeScript, Vite, CSS | Responsive security dashboard and asset workflows |
| Backend | Python 3.12, FastAPI, Pydantic | REST API, validation, CSV ingestion |
| Persistence | SQLAlchemy, PostgreSQL 16 | Relational asset inventory; SQLite supported for local development |
| Quality | Pytest, FastAPI TestClient | Unit and API smoke tests |
| Dev environment | Docker, Docker Compose | Repeatable local environment |
| CI | GitHub Actions | Automated backend test workflow |

## Features in this MVP

- Asset registration, partial updates, deletion, and inventory listing
- Asset search and risk-level filtering API
- CSV import with schema validation and a 2 MB upload limit
- Deterministic risk scoring and severity classification
- Dashboard summary metrics
- React dashboard with demo data when the API is offline
- Docker Compose environment with PostgreSQL
- Backend tests and GitHub Actions workflow

## Run with Docker

Requirements: Docker Desktop.

```bash
git clone https://github.com/YOUR-USERNAME/cipri-sentinel.git
cd cipri-sentinel
docker compose up --build
```

Open:
- Frontend: http://localhost:5173
- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

Stop services with `Ctrl+C`, then `docker compose down`. Add `-v` only if you also want to delete the local PostgreSQL volume.

## Run locally without Docker

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The backend defaults to SQLite at `backend/sentinel.db`.

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The frontend calls `http://localhost:8000` by default.

## CSV format

Required headers:

```csv
name,asset_type,owner,environment,internet_facing,criticality,vulnerability_count,notes
customer-api-prod,API,Platform Team,production,true,5,8,Public customer API
finance-db-01,Database,Finance IT,production,false,5,3,Financial data store
staging-web-02,Web Server,Web Team,staging,true,3,2,Staging web application
```

`internet_facing` accepts `true/false`, `yes/no`, or `1/0`. Criticality must be 1–5 and vulnerability count must be non-negative.

## Risk model

The score is intentionally explainable and deterministic:

- Business criticality: up to 40 points
- Finding volume: up to 35 points (capped at 20 findings)
- Internet-facing exposure: 15 points
- Production environment: 10 points

Severity bands: Critical ≥ 80; High ≥ 60; Medium ≥ 35; otherwise Low. This is a demonstration heuristic, not a recognised vulnerability severity standard such as CVSS.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Service health |
| POST | `/api/assets` | Create an asset |
| GET | `/api/assets` | List assets; optional `q` and `risk_level` filters |
| GET | `/api/assets/{id}` | Retrieve an asset |
| PATCH | `/api/assets/{id}` | Update asset fields and recalculate risk |
| DELETE | `/api/assets/{id}` | Delete an asset |
| GET | `/api/dashboard` | Dashboard metrics |
| POST | `/api/import/csv` | Import CSV inventory |

Interactive OpenAPI documentation is available at `/docs`.

## Test

```bash
cd backend
python -m pytest -q
```

## Suggested repository topics

`cybersecurity` `security-posture` `asset-inventory` `risk-management` `python` `fastapi` `react` `typescript` `postgresql` `docker` `devsecops`

## Roadmap

- [ ] Authentication, MFA, and role-based access control
- [ ] Organization and tenant isolation
- [ ] Audit events and remediation workflows
- [ ] Background import jobs and idempotency
- [ ] Risk model versioning and explainability per asset
- [ ] Vulnerability data connectors with provenance
- [ ] AI-assisted summaries with human review and source citations
- [ ] Observability, rate limiting, backup/restore, and deployment hardening
- [ ] End-to-end and security testing

## License

MIT. See [LICENSE](LICENSE).
