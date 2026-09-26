from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from uuid import UUID

class User(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    first_name: str = Field(min_length=1, max_length=255)
    middle_name: str = Field(min_length=1, max_length=255)
    last_name: str = Field(min_length=1, max_length=255)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=32)
    role_id: UUID | None = None
    school_id: UUID | None = None
    school_coor_id: UUID | None = None
    hospital_id: UUID | None = None
    status: bool = True
