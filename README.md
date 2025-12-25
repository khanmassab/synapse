Synapse is a small FastAPI service that accepts pull request metadata and verifies connectivity to Postgres and Redis.

## Requirements
- Python 3.13
- [uv](https://docs.astral.sh/uv/) for dependency management
- Docker (optional) for local containers

## Environment
- Copy `environment/local/.env.local` to `.env` or adjust the values to point at your own services.
- Required variables:
  - `POSTGRES_URL` (e.g. `postgresql+asyncpg://user:password@db:5432/synapse_db`)
  - `REDIS_URL` (e.g. `redis://redis:6379/0`)

## Run locally (uv)
```bash
uv sync --locked
uv run uvicorn synapse.main:app --host 0.0.0.0 --port 8000 --reload
```
The API will be available at `http://localhost:8000`.

## Run with Docker Compose
- Start: `make up`
- Stop: `make down`
- Logs (follow): `make logs-f`
This uses `docker-compose.yml` plus `environment/local/docker-compose.local.yml` to run the app, Postgres, and Redis.

## API
- `GET /` → Simple hello message.
- `GET /health` → Checks connectivity to Postgres and Redis using the configured URLs.
- `POST /pull_request` → Echoes pull request metadata.

Example payload:
```json
{
  "title": "Add authentication middleware",
  "description": "Implements JWT validation for all routes.",
  "url": "https://github.com/org/repo/pull/123"
}
```

## Project layout
- `src/synapse/main.py` — FastAPI application with routes.
- `src/synapse/config/` — Settings, Postgres, and Redis clients.
- `src/synapse/models/` — Pydantic models for request validation.
