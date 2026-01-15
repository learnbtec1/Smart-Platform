from typing import Any, List, Union

from pydantic import AnyHttpUrl, EmailStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"

    # REQUIRED FIELDS (Now with defaults to fix ValidationError)
    PROJECT_NAME: str = "BTEC Smart Platform"

    # Database (Default to SQLite for local/tests if Postgres envs are missing)
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_DB: str = "btec_db"

    # Auth Defaults
    FIRST_SUPERUSER: str = "admin@example.com"
    FIRST_SUPERUSER_PASSWORD: str = "password123"

    # Logic to build DATABASE_URL
    DATABASE_URL: Union[str, None] = None

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def assemble_db_connection(cls, v: Union[str, None], info: Any) -> Any:
        if isinstance(v, str):
            return v
        # FALLBACK: Use SQLite for tests so we don't need a real Postgres connection
        return "sqlite:///./btec_platform.db"

    # Security
    SECRET_KEY: str = "TEST_SECRET_KEY_FOR_DEV_ENV_ONLY_123"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8

    # CORS
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    # Email / SMTP (Defaults to avoid errors)
    SMTP_HOST: Union[str, None] = None
    SMTP_USER: Union[str, None] = None
    SMTP_PASSWORD: Union[str, None] = None
    EMAILS_FROM_EMAIL: Union[str, None] = "info@btec.com"
    EMAIL_TEST_USER: str = "test@example.com"

    model_config = SettingsConfigDict(
        case_sensitive=True,
        env_file=".env",
        extra="ignore",  # Ignore extra env vars to prevent errors
    )


settings = Settings()
