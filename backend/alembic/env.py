from __future__ import with_statement

import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# ensure backend package is importable
repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name:
    fileConfig(config.config_file_name)

# import the project's metadata object for 'autogenerate'
try:
    from app.database import DATABASE_URL, Base

    target_metadata = Base.metadata
except Exception:
    # fallback: attempt to import app.models to register models
    try:
        import importlib

        importlib.import_module("app.models")
        from app.database import DATABASE_URL, Base

        target_metadata = Base.metadata
    except Exception:
        target_metadata = None

# If DATABASE_URL is not available via import, try env var
sqlalchemy_url = (
    os.getenv("DATABASE_URL_INTERNAL")
    or os.getenv("DATABASE_URL")
    or "sqlite:///./dev.db"
)
config.set_main_option("sqlalchemy.url", sqlalchemy_url)


def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
