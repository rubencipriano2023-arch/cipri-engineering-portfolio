# CIPRI CLOUD

A compact REST service illustrating API design, validation, HTTP semantics, automated tests and containerisation.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive OpenAPI contract.

## API

- `GET /health` — liveness check
- `POST /api/v1/tasks` — create a task
- `GET /api/v1/tasks` — list tasks
- `GET /api/v1/tasks/{id}` — retrieve one task
- `PATCH /api/v1/tasks/{id}` — update its lifecycle status
- `DELETE /api/v1/tasks/{id}` — delete a task

Run tests with `pip install -e '.[dev]' && pytest`.

## Engineering notes

This is an educational MVP. Storage is in-memory and resets on restart; production deployment requires a persistent database, authentication/authorisation, migrations, rate limiting, structured observability and deployment secrets management. The in-memory store is deliberately isolated so a repository implementation can replace it.
