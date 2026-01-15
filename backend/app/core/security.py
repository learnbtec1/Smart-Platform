import binascii
import hashlib
import hmac
from datetime import datetime, timedelta
from typing import Any, Union

from jose import jwt

from app.core.config import settings

# Use a simple PBKDF2 implementation for tests to avoid bcrypt/backends issues in CI
ALGORITHM = "HS256"


def create_access_token(
    subject: Union[str, Any], expires_delta: timedelta = None
) -> str:
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def _normalize_password(password: str) -> bytes:
    if not isinstance(password, str):
        password = str(password)
    b = password.encode("utf-8")
    # bcrypt historically limits to 72 bytes; normalize by truncating bytes to 72
    if len(b) > 72:
        b = b[:72]
    return b


def get_password_hash(password: str) -> str:
    """Return a hex-encoded PBKDF2-HMAC-SHA256 hash for the given password.

    This avoids passlib/bcrypt backend detection problems in test environments.
    """
    pwd = _normalize_password(password)
    salt = settings.SECRET_KEY.encode("utf-8")[:16]
    dk = hashlib.pbkdf2_hmac("sha256", pwd, salt, 100_000)
    return binascii.hexlify(dk).decode()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        pwd = _normalize_password(plain_password)
        salt = settings.SECRET_KEY.encode("utf-8")[:16]
        dk = hashlib.pbkdf2_hmac("sha256", pwd, salt, 100_000)
        calc = binascii.hexlify(dk).decode()
        return hmac.compare_digest(calc, hashed_password)
    except Exception:
        return False
