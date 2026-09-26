from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_school import School
from app.models.model_user import User
from app.schemas.schema_school import SchoolBase


def create_school(db: Session, school_data: SchoolBase) -> School:
    data = school_data.model_dump()
    if data.get("user_id") is not None and db.get(User, data["user_id"]) is None:
        raise ValueError("user_id references a missing user")
    school = School(**data)
    db.add(school)
    db.commit()
    db.refresh(school)
    return school


def get_school(db: Session, school_id: UUID) -> School | None:
    return db.get(School, school_id)


def list_schools(db: Session, *, active_only: bool = False) -> list[School]:
    statement = select(School).order_by(School.school_name)
    if active_only:
        statement = statement.where(School.status == "active")
    return list(db.scalars(statement).all())


def update_school(db: Session, school_id: UUID, school_data: SchoolBase) -> School | None:
    school = get_school(db, school_id)
    if school is None:
        return None
    data = school_data.model_dump(exclude_unset=True)
    if data.get("user_id") is not None and db.get(User, data["user_id"]) is None:
        raise ValueError("user_id references a missing user")
    for field, value in data.items():
        setattr(school, field, value)
    db.commit()
    db.refresh(school)
    return school


def delete_school(db: Session, school_id: UUID) -> bool:
    school = get_school(db, school_id)
    if school is None:
        return False
    db.delete(school)
    db.commit()
    return True
