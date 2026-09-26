from __future__ import annotations

import os
from datetime import UTC, datetime, timedelta
from typing import Any

from jose import jwt
from pwdlib.hashers.bcrypt import BcryptHasher


password_hash = BcryptHasher()
AUTH_SECRET_KEY = os.getenv("AUTH_SECRET_KEY", "local-development-secret-change-me")
AUTH_ALGORITHM = os.getenv("AUTH_ALGORITHM", "HS256")
AUTH_ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("AUTH_ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)


def create_access_token(*, subject: str, email: str) -> str:
    expires_at = datetime.now(UTC) + timedelta(minutes=AUTH_ACCESS_TOKEN_EXPIRE_MINUTES)
    payload: dict[str, Any] = {"sub": subject, "email": email, "exp": expires_at}
    return jwt.encode(payload, AUTH_SECRET_KEY, algorithm=AUTH_ALGORITHM)