from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1._utils import require_deleted, require_result, service_call
from app.core.database import get_db
from app.schemas.schema_appointment import AppointmentBase
from app.schemas.schema_response import AppointmentResponse
from app.services import (
    create_appointment,
    delete_appointment,
    get_appointment,
    list_appointments,
    update_appointment,
)

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.get("", response_model=list[AppointmentResponse])
def read_appointments(db: Session = Depends(get_db)):
    return list_appointments(db)


@router.post("", response_model=AppointmentResponse, status_code=status.HTTP_201_CREATED)
def create_appointment_route(payload: AppointmentBase, db: Session = Depends(get_db)):
    return service_call(create_appointment, db, payload)


@router.get("/{appointment_id}", response_model=AppointmentResponse)
def read_appointment(appointment_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_appointment(db, appointment_id))


@router.put("/{appointment_id}", response_model=AppointmentResponse)
def update_appointment_route(
    appointment_id: UUID, payload: AppointmentBase, db: Session = Depends(get_db)
):
    return require_result(service_call(update_appointment, db, appointment_id, payload))


@router.delete("/{appointment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_appointment_route(appointment_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_appointment, db, appointment_id))
