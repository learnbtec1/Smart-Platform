import logging

from sqlmodel import Session, select

logger = logging.getLogger("backend_pre_start")


def init(engine):
    """Attempt a basic DB session exec to validate connectivity.

    Tests patch `sqlmodel.Session` and assert that `exec(select(1))` is called.
    """
    try:
        session = Session(engine)
        session.exec(select(1))
        logger.info("DB connection verified")
        return True
    except Exception as e:
        logger.error("DB init failed: %s", e)
        raise
