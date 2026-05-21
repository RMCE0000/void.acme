# Architecture bootstrap

## Runtime components

- **API (FastAPI):** source of truth for editorial workflow operations.
- **Postgres:** durable storage for ideas, drafts, publish runs, and analytics aggregates.
- **Redis:** cache and queue substrate for async jobs and lightweight coordination.

## Service boundaries (phase 1)

- `calendar` domain: planning, ownership, due dates, status.
- `drafts` domain: structured draft metadata and progression gates.
- `issues` domain: schedule metadata and publishing state transitions.

## Forward path

- Add migrations + ORM models.
- Add worker service (Celery/RQ) for automation and analytics pipelines.
- Introduce auth and organization-level tenancy controls.
- Split API modules into bounded contexts as complexity grows.
