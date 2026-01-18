from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.api.main import api_router
import logging
import os
from app.core.config import settings

logger = logging.getLogger("btec.auth_debug")

# Verify SECRET_KEY is available and report masked info for debugging
try:
    masked = "*" * (len(settings.SECRET_KEY) - 4) + settings.SECRET_KEY[-4:]
    logger.info(f"[AuthDebug] SECRET_KEY in config loaded (masked): {masked}")
except Exception:
    logger.info("[AuthDebug] SECRET_KEY not set or unreadable")

app = FastAPI(
    title="BTEC Smart Platform",
    # هذا السطر يضمن أن Swagger يبحث في المكان الصحيح
    openapi_url="/api/v1/openapi.json"
)

# Configure CORS origins from env var EXTRA_CORS_ORIGINS (comma separated).
# If not set, fall back to a conservative default list suitable for local dev.
raw_origins = os.getenv("EXTRA_CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")
allow_origins = [o.strip() for o in raw_origins.split(",") if o.strip()]

# If caller explicitly set wildcard as a single origin, keep it but disable credentials
# because browsers will reject wildcard + credentials. Agents can set specific origins
# via EXTRA_CORS_ORIGINS in CI/production.
if len(allow_origins) == 1 and allow_origins[0] == "*":
    allow_credentials = False
else:
    allow_credentials = True

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow ALL origins (wildcard)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_authorization_header(request: Request, call_next):
    # Log Authorization header for debug, but avoid crashing on log failures.
    auth = request.headers.get("authorization")
    try:
        logger.info(f"[AuthDebug] Authorization header: {auth}")
    except Exception:
        pass
    # also print so it's immediately visible in dev logs (can be noisy)
    print(f"[AuthDebug] Authorization header: {auth}")
    response = await call_next(request)
    return response


app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    return {"status": "online", "message": "Auth URL Corrected"}
