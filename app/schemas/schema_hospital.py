from __future__ import annotations
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class HospitalBase(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    hospital_name: str = Field(min_length=1, max_length=255)
    address: str = Field(min_length=1, max_length=255)
    latitude: str = Field(min_length=1, max_length=255)
    longitude: str = Field(min_length=1, max_length=255)
    user_id: UUID | None = None
