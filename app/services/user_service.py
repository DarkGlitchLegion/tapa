from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_user import User
from app.schemas.schema_user import User as UserSchema


def _validate_references(db: Session, data: dict) -> None:
    for field, model in (
        ("role_id", "role"),
        ("school_id", "school"),
        ("hospital_id", "hospital"),
        ("school_coor_id", "coordinator"),
    ):
        value = data.get(field)
        if value is not None:
            from app.models import Hospital, Role, School

            models = {
                "role": Role,
                "school": School,
                "hospital": Hospital,
                "coordinator": User,
            }
            if db.get(models[model], value) is None:
                raise ValueError(f"{field} references a missing record")


def create_user(db: Session, user_data: UserSchema) -> User:
    data = user_data.model_dump()
    _validate_references(db, data)
    user = User(**data)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, user_id: UUID) -> User | None:
    return db.get(User, user_id)


def list_users(db: Session, *, active_only: bool = False) -> list[User]:
    statement = select(User).order_by(User.last_name, User.first_name)
    if active_only:
        statement = statement.where(User.status.is_(True))
    return list(db.scalars(statement).all())


def update_user(db: Session, user_id: UUID, user_data: UserSchema) -> User | None:
    user = get_user(db, user_id)
    if user is None:
        return None
    data = user_data.model_dump(exclude_unset=True)
    _validate_references(db, data)
    for field, value in data.items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: UUID) -> bool:
    user = get_user(db, user_id)
    if user is None:
        return False
    db.delete(user)
    db.commit()
    return True
