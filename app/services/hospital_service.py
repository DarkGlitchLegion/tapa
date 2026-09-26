from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_hospital import Hospital
from app.models.model_user import User
from app.schemas.schema_hospital import HospitalBase


def create_hospital(db: Session, hospital_data: HospitalBase) -> Hospital:
    data = hospital_data.model_dump()
    if data.get("user_id") is not None and db.get(User, data["user_id"]) is None:
        raise ValueError("user_id references a missing user")
    hospital = Hospital(**data)
    db.add(hospital)
    db.commit()
    db.refresh(hospital)
    return hospital


def get_hospital(db: Session, hospital_id: UUID) -> Hospital | None:
    return db.get(Hospital, hospital_id)


def list_hospitals(db: Session) -> list[Hospital]:
    return list(db.scalars(select(Hospital).order_by(Hospital.hospital_name)).all())


def update_hospital(
    db: Session, hospital_id: UUID, hospital_data: HospitalBase
) -> Hospital | None:
    hospital = get_hospital(db, hospital_id)
    if hospital is None:
        return None
    data = hospital_data.model_dump(exclude_unset=True)
    if data.get("user_id") is not None and db.get(User, data["user_id"]) is None:
        raise ValueError("user_id references a missing user")
    for field, value in data.items():
        setattr(hospital, field, value)
    db.commit()
    db.refresh(hospital)
    return hospital


def delete_hospital(db: Session, hospital_id: UUID) -> bool:
    hospital = get_hospital(db, hospital_id)
    if hospital is None:
        return False
    db.delete(hospital)
    db.commit()
    return True
