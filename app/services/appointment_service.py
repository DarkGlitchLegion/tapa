from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_appointment import Appointment
from app.models.model_hospital import Hospital
from app.models.model_school import School
from app.models.model_shift import Shift
from app.models.model_user import User
from app.schemas.schema_appointment import AppointmentBase


_REFERENCE_MODELS = {
    "student_id": User,
    "school_id": School,
    "hospital_id": Hospital,
    "shift_id": Shift,
    "coordinator_id": User,
}


def _validate_references(db: Session, data: dict) -> None:
    for field, model in _REFERENCE_MODELS.items():
        value = data.get(field)
        if value is not None and db.get(model, value) is None:
            raise ValueError(f"{field} references a missing record")


def create_appointment(db: Session, appointment_data: AppointmentBase) -> Appointment:
    data = appointment_data.model_dump()
    _validate_references(db, data)
    appointment = Appointment(**data)
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment


def get_appointment(db: Session, appointment_id: UUID) -> Appointment | None:
    return db.get(Appointment, appointment_id)


def list_appointments(db: Session) -> list[Appointment]:
    return list(
        db.scalars(select(Appointment).order_by(Appointment.purpose, Appointment.id)).all()
    )


def update_appointment(
    db: Session, appointment_id: UUID, appointment_data: AppointmentBase
) -> Appointment | None:
    appointment = get_appointment(db, appointment_id)
    if appointment is None:
        return None
    data = appointment_data.model_dump(exclude_unset=True)
    _validate_references(db, data)
    for field, value in data.items():
        setattr(appointment, field, value)
    db.commit()
    db.refresh(appointment)
    return appointment


def delete_appointment(db: Session, appointment_id: UUID) -> bool:
    appointment = get_appointment(db, appointment_id)
    if appointment is None:
        return False
    db.delete(appointment)
    db.commit()
    return True
