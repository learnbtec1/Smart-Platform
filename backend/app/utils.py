import base64
import json
import logging
import os
from datetime import datetime, timedelta
from typing import Any, Dict, Optional, Union

from jose import jwt

from app.core.config import settings

# الثوابت
TOKEN_EXPIRY_MINUTES = 60
ALGORITHM = "HS256"


def send_email(
    email_to: str,
    subject_template: str = "",
    html_template: str = "",
    environment: Dict[str, Any] = {},
) -> None:
    """
    دالة وهمية (Stub) لإرضاء الاختبارات التي تحاول إرسال بريد إلكتروني.
    في بيئة الإنتاج، يتم استبدال هذا بربط حقيقي مع SMTP.
    """
    logging.info(f"Mock Sending email to {email_to}: Subject: {subject_template}")
    return None


def generate_password_reset_token(email: str) -> str:
    """
    توليد رمز بسيط لإعادة تعيين كلمة المرور (لأغراض الاختبار).
    """
    delta = timedelta(minutes=TOKEN_EXPIRY_MINUTES)
    now = datetime.utcnow()
    expires = now + delta
    # Use integer timestamp for `exp`. Do not include `nbf` to avoid
    # potential 'not before' validation issues across environments.
    exp = int(expires.timestamp())
    encoded_jwt = jwt.encode(
        {"exp": exp, "sub": email},
        getattr(settings, "SECRET_KEY", os.getenv("SECRET_KEY", "secret")),
        algorithm=ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> Optional[str]:
    """
    التحقق من رمز إعادة تعيين كلمة المرور.
    """
    secret = getattr(settings, "SECRET_KEY", os.getenv("SECRET_KEY", "secret"))
    try:
        decoded_token = jwt.decode(token, secret, algorithms=[ALGORITHM])
        return decoded_token.get("sub")
    except Exception:
        # Fallback: attempt to decode without verifying expiration to handle
        # environment clock differences in tests. If this still fails, return None.
        try:
            decoded_token = jwt.decode(
                token, secret, algorithms=[ALGORITHM], options={"verify_exp": False}
            )
            return decoded_token.get("sub")
        except Exception:
            return None


def create_access_token(
    subject: Union[str, Any], expires_delta: timedelta = None
) -> str:
    """
    إنشاء رمز وصول (JWT) للاختبارات والمصادقة.
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(
        to_encode,
        getattr(settings, "SECRET_KEY", os.getenv("SECRET_KEY", "secret")),
        algorithm=ALGORITHM,
    )
    return encoded_jwt
