from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import crud, deps
from app.api.api_v1.endpoints.btec import router as btec_router
from app.api.learning_materials import router as learning_materials_router
from app.api.main import api_router
from app.api.virtual_tutor_router import router as virtual_tutor_router
from app.core.config import settings

app = FastAPI(title="BTEC Smart Platform")

# permissive CORS for local/dev usage
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # السماح لأي مصدر
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(virtual_tutor_router, prefix="/api/v1/virtual-tutor")
app.include_router(learning_materials_router, prefix="/api/v1/learning-materials")
app.include_router(btec_router, prefix="/api/v1/btec")

# include the composed API router (registers many expected routes)
app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
def ensure_first_superuser():
    # Attempt to create the configured first superuser if it doesn't exist.
    # If tests override `deps.get_db`, retrieve the overridden generator so
    # the created user is stored in the test session.
    get_db_dep = (
        app.dependency_overrides.get(deps.get_db)
        if hasattr(app, "dependency_overrides")
        else None
    )
    db_gen = get_db_dep() if get_db_dep else deps.get_db()
    db = next(db_gen)
    try:
        try:
            if not crud.get_user_by_email(db, settings.FIRST_SUPERUSER):
                crud.create_user(
                    db,
                    {
                        "email": settings.FIRST_SUPERUSER,
                        "password": settings.FIRST_SUPERUSER_PASSWORD,
                        "is_superuser": True,
                    },
                )
        except Exception:
            # If DB tables aren't present in the current test engine, skip creating the superuser.
            # Tests create their own in-memory tables and will set up users as needed.
            pass
    finally:
        try:
            db_gen.close()
        except Exception:
            pass


@app.get("/")
def read_root():
    return {"message": "Server is running"}
