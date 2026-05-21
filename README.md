# void.acme

Starter development environment for **void acme**, a media company building a suite of tools for writing and managing a Substack publication.

## What is included

- Docker Compose stack with:
  - `api` (FastAPI service)
  - `postgres` (publication and workflow data)
  - `redis` (queues/cache/session primitives)
- Initial API endpoints for:
  - health checks
  - editorial calendar management
  - draft management
  - issue scheduling
- Product and architecture notes under `docs/`

## Quick start

1. Copy environment file:

   ```bash
   cp .env.example .env
   ```

2. Start the local environment:

   ```bash
   make up
   ```

3. Open docs and API:

- API docs: <http://localhost:8000/docs>
- Health endpoint: <http://localhost:8000/health>

4. Tail API logs:

   ```bash
   make logs
   ```

5. Stop the stack:

   ```bash
   make down
   ```

## Repository layout

```
.
├── apps
│   └── api
│       ├── app
│       │   ├── config.py
│       │   ├── main.py
│       │   ├── schemas.py
│       │   └── store.py
│       ├── Dockerfile
│       └── requirements.txt
├── docs
│   ├── architecture.md
│   └── product-vision.md
├── docker-compose.yml
└── Makefile
```

## Next build targets

- Persist editorial and draft data to Postgres (SQLModel/Alembic).
- Add role-based auth for editor/writer/operator workflows.
- Create a background worker for newsletter analytics ingestion and automations.
- Add a web UI for editorial calendar, draft review, and publish queue.
