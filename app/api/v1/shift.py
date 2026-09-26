from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1._utils import require_deleted, require_result, service_call
from app.core.database import get_db
from app.schemas.schema_response import ShiftResponse
from app.schemas.schema_shift import ShiftBase
from app.services import create_shift, delete_shift, get_shift, list_shifts, update_shift

router = APIRouter(prefix="/shifts", tags=["shifts"])


@router.get("", response_model=list[ShiftResponse])
def read_shifts(active_only: bool = False, db: Session = Depends(get_db)):
    return list_shifts(db, active_only=active_only)


@router.post("", response_model=ShiftResponse, status_code=status.HTTP_201_CREATED)
def create_shift_route(payload: ShiftBase, db: Session = Depends(get_db)):
    return service_call(create_shift, db, payload)


@router.get("/{shift_id}", response_model=ShiftResponse)
def read_shift(shift_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_shift(db, shift_id))


@router.put("/{shift_id}", response_model=ShiftResponse)
def update_shift_route(shift_id: UUID, payload: ShiftBase, db: Session = Depends(get_db)):
    return require_result(service_call(update_shift, db, shift_id, payload))


@router.delete("/{shift_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shift_route(shift_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_shift, db, shift_id))
