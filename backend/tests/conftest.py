import os
import sys
from typing import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

# ensure backend `app` package is importable
repo_backend = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if repo_backend not in sys.path:
    sys.path.insert(0, repo_backend)

from app import deps, models
from app.database import Base as SA_Base
from app.main import app

# Create a single in-memory engine for the test session and create all tables
TEST_SQLITE_URL = "sqlite:///:memory:"
engine = create_engine(TEST_SQLITE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def db_engine() -> Generator:
    # create both SQLAlchemy and SQLModel tables
    SA_Base.metadata.create_all(bind=engine)
    SQLModel.metadata.create_all(bind=engine)
    yield engine
    SA_Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def db(db_engine) -> Generator:
    """Provide a SQLAlchemy session for tests. Rolls back changes after each test."""
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture(scope="function")
def client(db) -> Generator[TestClient, None, None]:
    """Test client with dependency override for `get_db` to use the test session."""

    def get_db_override():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[deps.get_db] = get_db_override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


from app.core.config import settings
# --- token header fixtures used across API tests ---
from tests.utils.utils import (get_superuser_token_headers, random_email,
                               random_lower_string)


@pytest.fixture(scope="function")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="function")
def normal_user_token_headers(client: TestClient) -> dict[str, str]:
    # Create a normal user via signup and return auth headers
    # Use the fixed test email so tests that expect EMAIL_TEST_USER pass
    email = settings.EMAIL_TEST_USER
    password = random_lower_string()
    payload = {"email": email, "password": password, "full_name": "Test User"}
    r = client.post(f"{settings.API_V1_STR}/users/signup", json=payload)
    if r.status_code not in (200, 201):
        raise RuntimeError(
            f"Failed to create normal user for tests: {r.status_code} {r.text}"
        )
    r2 = client.post(
        f"{settings.API_V1_STR}/login/access-token",
        data={"username": email, "password": password},
    )
    if r2.status_code != 200:
        raise RuntimeError(f"Failed to login normal user: {r2.status_code} {r2.text}")
    tokens = r2.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}
