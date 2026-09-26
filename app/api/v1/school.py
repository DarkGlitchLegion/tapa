from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1._utils import require_deleted, require_result, service_call
from app.core.database import get_db
from app.schemas.schema_response import SchoolResponse
from app.schemas.schema_school import SchoolBase
from app.services import create_school, delete_school, get_school, list_schools, update_school

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("", response_model=list[SchoolResponse])
def read_schools(active_only: bool = False, db: Session = Depends(get_db)):
    return list_schools(db, active_only=active_only)


@router.post("", response_model=SchoolResponse, status_code=status.HTTP_201_CREATED)
def create_school_route(payload: SchoolBase, db: Session = Depends(get_db)):
    return service_call(create_school, db, payload)


@router.get("/{school_id}", response_model=SchoolResponse)
def read_school(school_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_school(db, school_id))


@router.put("/{school_id}", response_model=SchoolResponse)
def update_school_route(school_id: UUID, payload: SchoolBase, db: Session = Depends(get_db)):
    return require_result(service_call(update_school, db, school_id, payload))


@router.delete("/{school_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_school_route(school_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_school, db, school_id))
