import logging

from sqlmodel import Session, select

logger = logging.getLogger("app.tests_pre_start")


def init(engine) -> bool:
    """Try to open a Session and execute a simple select to verify DB connectivity."""
    try:
        with Session(engine) as session:
            session.exec(select(1))
        logger.info("DB connectivity check passed")
        return True
    except Exception as exc:
        logger.error("DB connectivity check failed: %s", exc)
        raise
