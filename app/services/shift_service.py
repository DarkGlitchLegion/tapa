from __future__ import annotations

from datetime import time
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_shift import Shift
from app.schemas.schema_shift import ShiftBase


def create_shift(db: Session, shift_data: ShiftBase) -> Shift:
    shift = Shift(**shift_data.model_dump())
    db.add(shift)
    db.commit()
    db.refresh(shift)
    return shift


def get_shift(db: Session, shift_id: UUID) -> Shift | None:
    return db.get(Shift, shift_id)


def list_shifts(db: Session, *, active_only: bool = False) -> list[Shift]:
    statement = select(Shift).order_by(Shift.start_time)
    if active_only:
        statement = statement.where(Shift.status == "active")
    return list(db.scalars(statement).all())


def update_shift(db: Session, shift_id: UUID, shift_data: ShiftBase) -> Shift | None:
    shift = get_shift(db, shift_id)
    if shift is None:
        return None

    for field, value in shift_data.model_dump(exclude_unset=True).items():
        setattr(shift, field, value)
    db.commit()
    db.refresh(shift)
    return shift


def delete_shift(db: Session, shift_id: UUID) -> bool:
    shift = get_shift(db, shift_id)
    if shift is None:
        return False
    db.delete(shift)
    db.commit()
    return True
