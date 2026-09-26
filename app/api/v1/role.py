from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.schema_response import RoleResponse
from app.schemas.schema_role import RoleBase
from app.services import create_role, delete_role, get_role, list_roles, update_role
from app.api.v1._utils import require_deleted, require_result, service_call

router = APIRouter(prefix="/roles", tags=["roles"])


@router.get("", response_model=list[RoleResponse])
def read_roles(db: Session = Depends(get_db)):
    return list_roles(db)


@router.post("", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role_route(payload: RoleBase, db: Session = Depends(get_db)):
    return service_call(create_role, db, payload)


@router.get("/{role_id}", response_model=RoleResponse)
def read_role(role_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_role(db, role_id))


@router.put("/{role_id}", response_model=RoleResponse)
def update_role_route(role_id: UUID, payload: RoleBase, db: Session = Depends(get_db)):
    return require_result(service_call(update_role, db, role_id, payload))


@router.delete("/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role_route(role_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_role, db, role_id))
