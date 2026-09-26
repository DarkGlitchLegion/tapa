from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_user import User
from app.schemas.schema_auth import RegisterRequest
from app.core.security import create_access_token, hash_password, verify_password


class DuplicateEmailError(ValueError):
    pass


def _validate_references(db: Session, data: dict) -> None:
    from app.models import Hospital, Role, School

    for field, model in (
        ("role_id", Role),
        ("school_id", School),
        ("hospital_id", Hospital),
        ("school_coor_id", User),
    ):
        value = data.get(field)
        if value is not None and db.get(model, value) is None:
            raise ValueError(f"{field} references a missing record")


def register_user(db: Session, registration: RegisterRequest) -> User:
    email = str(registration.email).lower()
    if db.scalar(select(User).where(User.email == email)) is not None:
        raise DuplicateEmailError("Email is already registered")

    data = registration.model_dump(exclude={"password", "email"})
    data["email"] = email
    _validate_references(db, data)
    user = User(password_hash=hash_password(registration.password), **data)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def login_user(db: Session, email: str, password: str) -> str | None:
    user = get_active_user_by_email(db, email.lower())
    if user is None or user.password_hash is None:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return create_access_token(subject=str(user.id), email=user.email)


def get_active_user_by_email(db: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email, User.status.is_(True))
    return db.scalar(statement)


def authenticate_by_email(db: Session, email: str) -> User | None:
    return get_active_user_by_email(db, email)
