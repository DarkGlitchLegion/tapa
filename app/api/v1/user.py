from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1._utils import require_deleted, require_result, service_call
from app.core.database import get_db
from app.schemas.schema_response import UserResponse
from app.schemas.schema_user import User as UserSchema
from app.services import create_user, delete_user, get_user, list_users, update_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserResponse])
def read_users(active_only: bool = False, db: Session = Depends(get_db)):
    return list_users(db, active_only=active_only)


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user_route(payload: UserSchema, db: Session = Depends(get_db)):
    return service_call(create_user, db, payload)


@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: UUID, db: Session = Depends(get_db)):
    return require_result(get_user(db, user_id))


@router.put("/{user_id}", response_model=UserResponse)
def update_user_route(user_id: UUID, payload: UserSchema, db: Session = Depends(get_db)):
    return require_result(service_call(update_user, db, user_id, payload))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_route(user_id: UUID, db: Session = Depends(get_db)):
    require_deleted(service_call(delete_user, db, user_id))
