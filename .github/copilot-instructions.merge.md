# Copilot Instructions — BTEC Smart Platform & Backend (merged draft)
Short, actionable guide to get an AI coding agent productive in this repo.

Overview
- Monorepo: FastAPI backend (`backend/`), frontends (`frontend/` Next.js, `Flutter/`), and orchestration via `docker-compose*.yml`.
- Backend pattern: thin HTTP routers in `backend/app/api/` → service functions in `backend/app/services/` → `SQLModel` models in `backend/app/models.py` with Alembic under `backend/alembic/versions/`.

Quick commands
- Start full stack (integration): `docker compose up --build` (see [docker-compose.yml](../docker-compose.yml)).
- Backend local dev (repo root):
  - `cd backend`
  - `python -m venv .venv` then activate (`.venv\\Scripts\\Activate.ps1` on Windows)
  - `uvicorn app.main:app --reload`
- Run tests / CI locally: `bash backend/scripts/test.sh` or `cd backend && pytest -q`.
- Alembic migrations (from `backend/`): `alembic revision --autogenerate -m "msg"` then `alembic upgrade head`.
- Update submodule assets: `git submodule update --init --recursive`.

Where to work (priority)
- Primary: `backend/app/services/`, `backend/app/crud.py`, `backend/tests/` — business logic and unit tests.
- Secondary: `backend/app/api/` — thin routers registered in [backend/app/api/main.py](../backend/app/api/main.py#L1).

Conventions & patterns (concrete)
- Routers: keep them thin; validation + OpenAPI in route, call services in `backend/app/services/`.
- Models: single source is `backend/app/models.py` (SQLModel). Add Alembic revisions under `backend/alembic/versions/` for schema changes.
- Tests: import service functions directly and use in-memory SQLite fixtures where appropriate (see `backend/tests/`).
- Healthchecks: `healthcheck.py` and `auto_healthcheck.py` are used by CI and containers.

Integration notes
- Services communicate via HTTP; use `docker compose` for integration testing.
- CORS configured in `backend/app/main.py` (use `EXTRA_CORS_ORIGINS` env var).

Practical checklist — add a backend endpoint
1. Update or add `SQLModel` in `backend/app/models.py` (create Alembic revision if persistent).
2. Add Pydantic input/output models near the route or in `schemas.py`.
3. Implement logic in `backend/app/services/<feature>.py` and add unit tests in `backend/tests/`.
4. Add a thin router in `backend/app/api/<feature>.py` and register it in [backend/app/api/main.py](../backend/app/api/main.py#L1).
5. Run `bash backend/scripts/test.sh` locally and apply `alembic upgrade head` before PR.

Agent rules
- Keep changes small and focused; prefer adding services + tests over large refactors.
- Always run `backend/scripts/test.sh` after changes affecting behavior.
- When changing DB schema, include an Alembic migration and tests.

Next step
- If this draft looks good I will replace `.github/copilot-instructions.md` with the merged content. Otherwise tell me edits and I'll revise.
