# Copilot Instructions — BTEC Smart Platform

Purpose
- Short, actionable guide to make AI coding agents productive in this monorepo.

Quick architecture snapshot
- Monorepo: `backend/` (FastAPI), `frontend/` (Next.js), `Flutter/` UI, `gateway/` and orchestration via `docker-compose*.yml`.
- Backend pattern: thin routers in `backend/app/api/` → service functions in `backend/app/services/` or `backend/app/crud.py` → `SQLModel` types in `backend/app/models.py`.

Essential commands
- Full stack (integration): `docker compose up --build`
- Backend local dev (from repo root):
  - `cd backend`
  - `python -m venv .venv`
  - Windows activate: `.
.venv\Scripts\Activate.ps1`
  - `uvicorn app.main:app --reload`
- Run tests (CI-like): `bash backend/scripts/test.sh` or `cd backend && pytest -q`
- Alembic (from `backend/`): `alembic revision --autogenerate -m "msg"` then `alembic upgrade head`
- Enter running backend container: `docker compose exec backend bash`

Where to work (priority)
- Primary: `backend/app/services/`, `backend/app/crud.py`, `backend/tests/` — business logic and unit tests.
- Secondary: `backend/app/api/` — thin routers; register routers in `backend/app/api/main.py`.

Conventions and patterns (concrete)
- Single-model file: Keep persisted models in `backend/app/models.py`; commit Alembic revisions to `backend/alembic/versions/` when changing schema.
- Thin routers only: Routers validate requests and call service functions (no heavy logic in routers).
- Tests import service functions directly; prefer in-memory SQLite fixtures for unit tests (see `backend/tests/`).
- Healthchecks: `healthcheck.py` and `auto_healthcheck.py` are used by CI and containers.

Practical checklist — add an endpoint
1. Add/update `SQLModel` in `backend/app/models.py` (if needed) and create an Alembic revision.
2. Add request/response models near the router or in `schemas.py`.
3. Implement logic in `backend/app/services/<feature>.py` (or `crud.py`) and add focused unit tests in `backend/tests/`.
4. Add thin router `backend/app/api/<feature>.py` and register it in `backend/app/api/main.py`.
5. Run `bash backend/scripts/test.sh` and `alembic upgrade head` locally before opening a PR.

Files to inspect first
- `backend/app/main.py` — app bootstrap, middleware & CORS.
- `backend/app/api/main.py` — router registration.
- `backend/app/models.py` — `SQLModel` types.
- `backend/app/services/` — business logic implementations.
- `backend/scripts/test.sh` — CI-like test wrapper.

Agent rules (specific)
- Keep edits small and focused; prefer adding service functions + tests over large refactors.
- Always include or update unit tests for behavioral changes; run `backend/scripts/test.sh` before PR.
- When changing DB schema, include an Alembic migration and tests exercising the change.

If you want a scaffold (service + tests + router), tell me the feature name and I will implement it and run tests.
# Copilot Instructions — BTEC Smart Platform & Backend
Short, actionable guide to get an AI coding agent productive in this repo.
"""
🧠 Copilot Instructions — BTEC Smart Platform & Backend

Concise, actionable guidance for AI coding agents working in this repository.

Core architecture
- Backend: FastAPI under `backend/app/`.
  - Routers: `backend/app/api/` (thin routers only).
  - Business logic: `backend/app/services/` or `backend/app/crud.py`.
  - Models: `backend/app/models.py` (SQLModel); Alembic migrations in `backend/alembic/versions/`.
- Orchestration: `docker-compose.yml` / `docker-compose-microservices.yml`.

Quick commands
- Full stack (integration): `docker compose up --build`.
- Local backend (repo root):
  - `cd backend`
  - `python -m venv .venv`
  - Windows: `.\.venv\Scripts\Activate.ps1`
  - `uvicorn app.main:app --reload`
- Tests: `bash backend/scripts/test.sh` or `cd backend && pytest -q`.
- Alembic: `alembic revision --autogenerate -m "<msg>"` then `alembic upgrade head` (run from `backend/`).

Conventions (follow exactly)
- Thin routers: route code in `backend/app/api/*`; call service functions for logic and DB access.
- Single-model file: keep SQLModel classes in `backend/app/models.py`; add Alembic revisions for schema changes.
- Tests import service-level functions (see `backend/tests/`); use in-memory SQLite for unit tests when practical.
- Healthchecks: use `healthcheck.py` and `auto_healthcheck.py` for CI/container checks.

Integration notes
- Services talk HTTP; use `docker compose` to replicate service interactions.
- CORS is configured in `backend/app/main.py` (use `EXTRA_CORS_ORIGINS` to add origins).
- Submodule assets: `git submodule update --init --recursive`.

Where to start (file pointers)
- App bootstrap: [backend/app/main.py](backend/app/main.py#L1)
- Router registration: [backend/app/api/main.py](backend/app/api/main.py#L1)
- Models: [backend/app/models.py](backend/app/models.py#L1)
- Services: [backend/app/services/](backend/app/services/)
- Tests: [backend/tests/](backend/tests/)

Practical checklist — add an API endpoint
1. Add/modify `SQLModel` in `backend/app/models.py` + create Alembic revision.
2. Add request/response Pydantic models (near the router or in `schemas.py`).
3. Implement behavior in `backend/app/services/<feature>.py` (or `crud.py`) and add unit tests in `backend/tests/`.
4. Create thin router `backend/app/api/<feature>.py` and register it in `backend/app/api/main.py`.
5. Run `bash backend/scripts/test.sh` and `alembic upgrade head` locally before PR.

Agent rules
- Keep changes small and scoped; prefer adding services + tests over wide refactors.
- Always add/update unit tests when changing behavior and run `backend/scripts/test.sh`.
- When changing DB schema, include an Alembic migration and tests that exercise the change.

If anything is missing or you want a scaffold (service + tests + router), tell me the feature name and I will implement it and run tests.
"""
- Make AI coding agents productive quickly by documenting repository-specific architecture, commands, and conventions.

Big picture (quick)
- Components: `backend/` (FastAPI services), `Flutter/` (UI), `frontend/` (Next.js), `gateway/`, plus orchestration via `docker-compose*.yml`.
- Data flow: HTTP APIs between services; persistent models use `SQLModel` (`backend/app/models.py`) and Alembic migrations (`backend/alembic/`).
- Pattern: thin HTTP routers in `backend/app/api/` delegate to service functions in `backend/app/services/` or helpers in `backend/app/crud.py` so logic is unit-testable.

Essential quick commands
- Start full stack (integration): `docker compose up --build`
- Backend local dev (repo root):
  - `cd backend`
  - `python -m venv .venv` then activate (`.venv\Scripts\Activate.ps1` on Windows)
  - `uvicorn app.main:app --reload`
- Enter backend container: `docker compose exec backend bash`
- Run tests (CI-like): `bash backend/scripts/test.sh` or `cd backend && pytest -q`
- Migrations (from `backend/`): `alembic revision --autogenerate -m "<msg>"` then `alembic upgrade head`
- Update submodule assets: `git submodule update --init --recursive`

Where to work (priority)
- Primary: `backend/app/services/`, `backend/app/crud.py`, `backend/tests/` — business logic and unit tests live here.
- Secondary: `backend/app/api/` (thin routers) — register routes in `backend/app/api/main.py`.
- Avoid broad edits to `backend/app/main.py` unless changing app composition, middleware, or CORS.

Conventions & patterns (do this exactly)
- Thin routers: keep request validation and routing in `backend/app/api/*`; call services for logic.
- Single model file: `backend/app/models.py` holds `SQLModel` definitions; commit Alembic revisions to `backend/alembic/versions/` when models change.
- Tests import service functions directly (see `backend/tests/`); prefer unit tests against services and small integration tests using `docker compose`.
- Healthchecks: use `healthcheck.py` and `auto_healthcheck.py` for CI and orchestration checks.

Key files to inspect
- `backend/app/main.py` — app bootstrap, CORS, middleware
- `backend/app/api/main.py` — router registration
- `backend/app/models.py` — `SQLModel` definitions
- `backend/app/services/` — business logic implementations
- `backend/crud.py`, `backend/deps.py` — DB helpers and dependency wiring
- `backend/scripts/test.sh` — CI-like test wrapper
- `docker-compose.yml`, `docker-compose-microservices.yml` — local integration topology

How to add a backend endpoint (practical checklist)
1. Update or add `SQLModel` in `backend/app/models.py` if persistence is required; generate an Alembic revision and commit it under `backend/alembic/versions/`.
2. Add Pydantic request/response models near the router (or in `schemas.py`).
3. Implement business logic in `backend/app/services/<feature>.py` and add focused unit tests in `backend/tests/` (import the service function, use test DB/session fixtures).
4. Add a thin router in `backend/app/api/<feature>.py` and register it in `backend/app/api/main.py`.
5. Run `bash backend/scripts/test.sh` and (locally) `alembic upgrade head` against a dev DB before opening a PR.

Testing & CI notes
- `backend/scripts/test.sh` reproduces CI test steps — run it before submitting changes.
- For unit tests, prefer using an in-memory SQLite engine or the repo's test fixtures to isolate DB state (see `backend/tests/` for examples).

Integration notes
- Services communicate over HTTP; use `docker compose` to reproduce service-to-service behavior for integration testing.
- CORS origins are configured in `backend/app/main.py`; add extra origins via `EXTRA_CORS_ORIGINS` env var.
- Optional simulation assets live in `BTEC-Virtual-World/` (submodule).

Agent rules (practical)
- Make minimal, well-scoped edits: prefer adding service functions and tests over large router or infra changes.
- Always update or add unit tests when changing behavior and run `backend/scripts/test.sh` locally.
- When adding DB fields, include an Alembic revision and a test that verifies migrations where practical.

If you want me to scaffold a feature (service + tests + router), tell me the feature name and I will implement it and run tests.

# Copilot Instructions — BTEC Smart Platform

Purpose
- Quick, actionable orientation so an AI coding agent is productive immediately.

Big picture
- Architecture: monorepo with a FastAPI backend (`backend/`), Next.js/Flutter frontends, and orchestration via `docker-compose*.yml`.
- Backend pattern: thin HTTP routers in `backend/app/api/` → service functions in `backend/app/services/` or `backend/app/crud.py` → `SQLModel` models in `backend/app/models.py`.

Quick start (most common flows)
- Full stack (integration): `docker compose up --build` (see `docker-compose.yml`).
- Backend local dev: `cd backend` → `python -m venv .venv` → activate → `uvicorn app.main:app --reload`.
- Tests / CI: `bash backend/scripts/test.sh` or `cd backend && pytest -q`.
- Migrations: from `backend/`: `alembic revision --autogenerate -m "msg"` then `alembic upgrade head`.

Where to work (priority)
- Primary: `backend/app/services/`, `backend/app/crud.py`, `backend/tests/` (tests import services directly).
- Secondary: `backend/app/api/` (thin routers). Avoid broad changes to `backend/app/main.py` unless altering middleware/CORS.

Project conventions (do this in PRs)
- Thin routers only: keep request parsing & routing in `backend/app/api/*`; put business logic in `services` or `crud.py`.
- Single-model file: persist models in `backend/app/models.py`; add Alembic revisions under `backend/alembic/versions/` for any schema change.
- Tests import service functions (use in-memory SQLite fixtures where possible); run `backend/scripts/test.sh` before PRs.

How to add a backend endpoint (checklist)
1. Add/update `SQLModel` in `backend/app/models.py` (if needed) and create an Alembic revision.
2. Add request/response Pydantic models (near router or in `schemas.py`).
3. Implement logic in `backend/app/services/<feature>.py` or `backend/app/crud.py` and add unit tests in `backend/tests/`.
4. Add a thin router `backend/app/api/<feature>.py` and register it in `backend/app/api/main.py`.
5. Run `bash backend/scripts/test.sh` and `alembic upgrade head` locally; include tests for migrations where practical.

Key files to inspect
- `backend/app/main.py`, `backend/app/api/main.py`, `backend/app/models.py`, `backend/app/services/`, `backend/app/crud.py`, `backend/scripts/test.sh`.

Agent rules
- Make minimal, well-scoped edits and include unit tests for behavior changes.
- When changing data models, add an Alembic migration and tests that exercise migrations if possible.

If anything is unclear or you want a scaffold (service + tests + router), tell me the feature name and I'll implement it and run tests.
