# Architecture overview

## Context

The MVP uses a small modular monolith: one FastAPI application exposes the REST API, one React application provides the user interface, and PostgreSQL stores asset records. This is deliberately simpler to operate than premature microservices while leaving clear boundaries for future extraction.

## Request flow

1. A user creates an asset or uploads an inventory CSV in the React client.
2. The client sends an HTTP request to FastAPI.
3. Pydantic validates and normalises input.
4. The risk module calculates a deterministic prioritisation score.
5. SQLAlchemy persists the asset in PostgreSQL (or SQLite for local development).
6. Dashboard endpoints aggregate the stored asset records.

## Trust and security boundaries

- CSV uploads are limited to 2 MB and validated against required columns.
- Inputs have length and numeric bounds through Pydantic.
- The current MVP has no authentication or tenant boundary; do not expose it to the public internet with real data.
- Production deployment must add authentication, authorisation, tenant-scoped database access, secrets management, rate limits, audit logging, backups, and security testing.

## Architecture decision: modular monolith first

A modular monolith keeps deployment and debugging approachable for a small team. Separate services should be introduced only when scaling, isolation, or ownership needs justify the operational cost.
