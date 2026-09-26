from fastapi import APIRouter, Depends
from fastapi import HTTPException
from pydantic import EmailStr
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.schema_response import UserResponse
from app.services.auth_service import get_active_user_by_email

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/user", response_model=UserResponse)
def read_active_user(email: EmailStr, db: Session = Depends(get_db)):
    user = get_active_user_by_email(db, str(email))
    if user is None:
        raise HTTPException(status_code=404, detail="Active user not found")
    return user
