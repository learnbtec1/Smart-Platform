from __future__ import with_statement

import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
fileConfig(config.config_file_name)

# Pull the database URL from the environment or fallback to default used by app
db_url = (
    os.environ.get("DATABASE_URL_INTERNAL")
    or os.environ.get("DATABASE_URL")
    or "sqlite:///./dev.db"
)
config.set_main_option("sqlalchemy.url", db_url)


def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    raise RuntimeError("tmp_alembic env requires online mode")
else:
    run_migrations_online()
