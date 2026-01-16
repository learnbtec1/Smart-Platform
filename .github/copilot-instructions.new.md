# Copilot Instructions — BTEC Smart Platform
Short, actionable guide to get an AI coding agent productive in this repo.

Big picture
- Components: `backend/` (FastAPI microservices), `frontend/` (Next.js), `Flutter/` (mobile/web UI), `gateway/`, and top-level orchestration via `docker-compose*.yml`.
- Pattern: thin routers in `backend/app/api/` delegate to `backend/app/services/`. Models are in `backend/app/models.py` using `SQLModel`; migrations live under `backend/alembic/`.

Quick commands (most useful)
- Start full stack: `docker compose up --build` (see `docker-compose.yml`, `docker-compose-microservices.yml`).
- Backend local dev (repo root):
  - `cd backend`
  - `python -m venv .venv` then activate (`.venv\Scripts\Activate.ps1` on Windows)
  - `uvicorn app.main:app --reload`
- Enter backend container: `docker compose exec backend bash`.
- Run tests (CI-like): `bash backend/scripts/test.sh` or `cd backend && pytest -q`.
- Migrations (from `backend/`): `alembic revision --autogenerate -m "msg"` then `alembic upgrade head`.

Where to edit
- Preferred: `backend/app/services/` (business logic) and `backend/tests/` (unit tests).
- Routers live in `backend/app/api/` and are registered via `backend/app/api/main.py` — keep routers thin.

Repo conventions & examples
- Services: place validation and business rules in `backend/app/services/<feature>.py`; import those functions in tests.
- Models: single source of truth is `backend/app/models.py` (SQLModel). Commit Alembic revisions under `backend/alembic/versions/`.
- Healthchecks: `healthcheck.py` and `auto_healthcheck.py` are used by CI and orchestration.

Integration notes
- CORS configured in `backend/app/main.py` (see `EXTRA_CORS_ORIGINS` env var).
- Use `docker compose` to reproduce service-to-service behavior for integration testing.
- Static simulator assets live in `BTEC-Virtual-World/` (submodule); update via `git submodule update --init --recursive`.

Key files to inspect
- [backend/app/main.py](backend/app/main.py)
- [backend/app/api/main.py](backend/app/api/main.py)
- [backend/app/services/](backend/app/services/)
- [backend/app/models.py](backend/app/models.py)
- [backend/alembic/](backend/alembic/)
- [backend/scripts/test.sh](backend/scripts/test.sh)
- [docker-compose-microservices.yml](docker-compose-microservices.yml)

Practical checklist — add a backend endpoint
1. Update `backend/app/models.py` and generate an Alembic revision if persistent.
2. Add Pydantic input/output models near the router or in `schemas.py`.
3. Implement logic in `backend/app/services/<feature>.py` and add unit tests in `backend/tests/`.
4. Add a thin router at `backend/app/api/<feature>.py` and register it in `backend/app/api/main.py`.
5. Run `backend/scripts/test.sh` and `alembic upgrade head` locally before pushing.

Quick tips for agents
- Keep changes minimal and consistent with existing patterns.
- Run `backend/scripts/test.sh` to reproduce CI setup.
- For DB changes, generate Alembic revisions and test migrations locally.

Offer
- I can scaffold a feature (service + tests + router). Tell me the feature name and I'll implement it.
