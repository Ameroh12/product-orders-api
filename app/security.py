from datetime import datetime, timedelta
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from .config import get_settings


bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto", truncate_error=True)
settings = get_settings()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return bcrypt_context.hash(password)


def create_access_token(data: dict[str, Any], expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.access_token_expire_minutes))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)


def decode_token(token: str) -> dict[str, Any]:
    return jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])


class InvalidTokenError(Exception):
    """Raised when a JWT cannot be decoded or validated."""


def try_decode_token(token: str) -> dict[str, Any]:
    try:
        return decode_token(token)
    except JWTError as exc:  # pragma: no cover - provides clarity on auth failures
        raise InvalidTokenError(str(exc)) from exc
