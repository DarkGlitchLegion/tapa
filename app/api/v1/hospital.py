from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1._utils import require_deleted, require_result, service_call
from app.core.database import get_db
from app.schemas.schema_hospital import HospitalBase
from app.schemas.schema_response import HospitalResponse
from app.services import (
    create_hospital,
    delete_hospital,
    get_hospital,
    list_hospitals,
    update_hospital,
)

router = APIRouter(prefix="/hospitals", tags=["hospitals"])


@router.get("", response_model=list[HospitalResponse])
def read_hospitals(db: Session = Depends(get_db)):
    return list_hospitals(db)


@router.post("", response_model=HospitalResponse, status_code=status.HTTP_201_CREATED)
def create_hospital_route(payload: HospitalBase, db: Session = Depends(get_db)):
    return service_call(create_hospital, db, payload)


@router.get("/{hospital_id}", response_model=HospitalResponse)
def read_hospital(hospital_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_hospital(db, hospital_id))


@router.put("/{hospital_id}", response_model=HospitalResponse)
def update_hospital_route(hospital_id: UUID, payload: HospitalBase, db: Session = Depends(get_db)):
    return require_result(service_call(update_hospital, db, hospital_id, payload))


@router.delete("/{hospital_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hospital_route(hospital_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_hospital, db, hospital_id))
