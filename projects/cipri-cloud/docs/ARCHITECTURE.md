# Architecture

The HTTP layer is implemented with FastAPI. Pydantic request/response models define the API contract and validate inputs. The domain entity is `Task`; the current repository is an in-memory dictionary for a zero-setup demo.

```mermaid
flowchart LR
  Client[Web or mobile client] --> API[FastAPI routes]
  API --> Schema[Pydantic validation]
  Schema --> Repo[In-memory repository]
  Repo --> Entity[Task entity]
```

Replace the repository with PostgreSQL + SQLAlchemy/Alembic before production. Add OAuth2/OIDC and role-based access control before exposing private tasks.
