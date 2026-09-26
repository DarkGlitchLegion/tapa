from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import EmailStr
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.schema_auth import LoginRequest, RegisterRequest, TokenResponse
from app.schemas.schema_response import UserResponse
from app.services.auth_service import (
    get_active_user_by_email,
    login_user,
    register_user,
)
from app.services.auth_service import DuplicateEmailError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    try:
        return register_user(db, payload)
    except DuplicateEmailError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    token = login_user(db, str(payload.email), payload.password)
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return TokenResponse(access_token=token)


@router.get("/user", response_model=UserResponse)
def read_active_user(email: EmailStr, db: Session = Depends(get_db)):
    user = get_active_user_by_email(db, str(email))
    if user is None:
        raise HTTPException(status_code=404, detail="Active user not found")
    return user
