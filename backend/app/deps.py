from collections.abc import Mapping
from types import SimpleNamespace
from typing import Generator, Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from jose.exceptions import ExpiredSignatureError
import logging
from sqlalchemy.orm import Session

from app.core.config import settings

from . import crud, models
from .database import SessionLocal

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/login/access-token")
SECRET_KEY = settings.SECRET_KEY
# use the same ALGORITHM source as in core.security to avoid drift
from app.core import security as _security
ALGORITHM = getattr(_security, "ALGORITHM", "HS256")

logger = logging.getLogger("btec.deps")


def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        if not token:
            logger.info("get_current_user: missing token")
            raise credentials_exception
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            logger.info("get_current_user: token missing subject 'sub'")
            raise credentials_exception
    except ExpiredSignatureError as ex:
        logger.info(f"get_current_user: token expired: {ex}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except JWTError as ex:
        logger.info(f"get_current_user: JWT error decoding token: {ex}")
        raise credentials_exception
    user = crud.get_user_by_email(db, email=email)
    if user is None:
        raise credentials_exception
    # If tests or overrides return a dict-like user, coerce to attribute-style object
    if isinstance(user, Mapping):
        return SimpleNamespace(**user)
    return user


def get_current_active_user(current_user: models.User = Depends(get_current_user)):
    # allow dict-like overrides from tests by coercing to SimpleNamespace
    if isinstance(current_user, Mapping):
        current_user = SimpleNamespace(**current_user)
    if not getattr(current_user, "is_active", True):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user"
        )
    return current_user


def get_current_active_superuser(current_user: models.User = Depends(get_current_user)):
    if isinstance(current_user, Mapping):
        current_user = SimpleNamespace(**current_user)
    if not getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="The user doesn't have enough privileges",
        )
    return current_user
