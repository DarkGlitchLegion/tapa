from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_user import User


def get_active_user_by_email(db: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email, User.status.is_(True))
    return db.scalar(statement)


def authenticate_by_email(db: Session, email: str) -> User | None:
    return get_active_user_by_email(db, email)
