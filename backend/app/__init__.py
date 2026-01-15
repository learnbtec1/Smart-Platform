# package init
from sqlalchemy.orm import Session as SA_Session

# Provide `exec` compatibility on SQLAlchemy Session instances so tests
# that call `db.exec(...)` work whether using SQLModel's Session or
# a plain SQLAlchemy session from `sessionmaker`.
# Ensure `.exec()` returns a ScalarResult-like object so `.first()` and
# `.all()` return model instances (use .scalars() internally).
if not hasattr(SA_Session, "exec"):

    def _exec(self, statement, *args, **kwargs):
        # Use execute(...).scalars() when available so callers doing
        # `db.exec(select(...)).first()` receive model instances.
        res = self.execute(statement, *args, **kwargs)
        try:
            return res.scalars()
        except Exception:
            return res

    SA_Session.exec = _exec

# Register sqlite adapter to convert uuid.UUID -> str when binding params to sqlite
try:
    import sqlite3
    import uuid as _uuid

    sqlite3.register_adapter(_uuid.UUID, lambda u: str(u))
except Exception:
    pass
