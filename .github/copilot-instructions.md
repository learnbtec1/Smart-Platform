# Copilot Instructions — BTEC Smart Platform & Backend
Short, actionable guide to get an AI coding agent productive in this repo.

Project Context & Architecture
- Project: **BTEC Smart Platform** — an educational platform with a Flutter frontend and microservices backend orchestrated via `docker-compose*.yml`.
- Goals: Enable smart assessments, a virtual AI tutor, and integrated educational simulations.
- Core Stack: FastAPI backend (code under `backend/app/`), `SQLModel` for DB models (`backend/app/models.py`), and Alembic for migrations (`backend/alembic/`).
- Key Features: API endpoints in `backend/app/api/`; business & persistence logic in `backend/app/crud.py` and `backend/app/deps.py`; comprehensive tests in `backend/tests/`; management and helper scripts in `backend/scripts/`.
- Extras: Optional `BTEC-Virtual-World/` submodule for simulation assets; healthchecks via `auto_healthcheck.py` / `healthcheck.py`.
- Dev Workflow: Full stack: `docker compose up --build`. Local backend: `cd backend` → `uvicorn app.main:app --reload`. CI/tests: `bash backend/scripts/test.sh`.
- Design Philosophy: Microservices with "thin routers" (keep business logic in helpers/CRUD), strong emphasis on unit/integration testing, and CI compliance.
- Significance: A containerized, scalable solution prepared for AI and simulation integration.

Quick dev & debug commands
- Start full stack (recommended for integration): `docker compose up --build` (see `docker-compose.yml` and `docker-compose-microservices.yml`).
- Backend local dev (repo root):
  - `cd backend`
  - `python -m venv .venv` then activate (`.venv\Scripts\Activate.ps1` on Windows or `source .venv/bin/activate` on *nix)
  - `uvicorn app.main:app --reload`
- Enter running backend container: `docker compose exec backend bash` (inspect env, run migrations/tests).
- Run tests (match CI): `bash backend/scripts/test.sh` or `cd backend && pytest -q`.

Conventions & project-specific patterns
- Routing: add thin routers to `backend/app/api/` and register them in `backend/app/api/main.py`. App composition occurs in `backend/app/main.py`.
-- Services/logic: this repo places business & persistence helpers in `backend/app/crud.py`, `backend/app/deps.py`, and small modules under `backend/app/`. Unit tests import those functions directly (see `backend/tests/`).
- Models & migrations: keep models in `backend/app/models.py` (SQLModel). When changing persistent models, add an Alembic revision and commit it under `backend/alembic/versions/`.
- Healthchecks & helpers: use `healthcheck.py`, `auto_healthcheck.py`, and scripts in `backend/scripts/` for CI-friendly flows.
 # Copilot Instructions — BTEC Smart Platform

Purpose
- Short, actionable guidance to make an AI coding agent productive in this repository.

Big picture (what to know first)
- Architecture: multi-repo monorepo with a FastAPI backend (`backend/`), Next.js/Flutter frontends, and orchestration via `docker-compose*.yml`.
- Backend core: `backend/app/` contains routers, services, and models. `SQLModel` is used for DB models (`backend/app/models.py`) and Alembic for migrations (`backend/alembic/`).
- Design: thin HTTP routers under `backend/app/api/`; business logic lives in `backend/app/services/` or `backend/app/crud.py`/`backend/app/deps.py` so functions are easily unit-testable.

Where to work (priorities)
- Primary: `backend/app/services/`, `backend/app/crud.py`, `backend/app/deps.py`, and `backend/tests/` — tests import service functions directly.
- Secondary: `backend/app/api/` for thin router changes (register in `backend/app/api/main.py`). Avoid wide app-composition edits in `backend/app/main.py` unless necessary.

Key files to inspect
- `backend/app/main.py` — app bootstrap, middleware, CORS
- `backend/app/api/main.py` — router registration
- `backend/app/models.py` — `SQLModel` definitions
- `backend/app/services/` and `backend/app/crud.py` — business logic
## Copilot Instructions — BTEC Smart Platform

Purpose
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

Questions for maintainers (quick feedback items)
- Which DB host/URL should tests use in CI (if not the default docker compose setup)?
- Any privileged env vars or secrets that an agent should not attempt to create in PRs?
