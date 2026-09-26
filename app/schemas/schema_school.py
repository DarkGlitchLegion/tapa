from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.schemas.schema_enums import SchoolStatus
from uuid import UUID

class SchoolBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    school_name: str = Field(min_length=1, max_length=255)
    address: str = Field(min_length=1, max_length=255)
    user_id: UUID | None = None
    created_by: str = Field(min_length=1, max_length=255)
    status: SchoolStatus = SchoolStatus.active
    code: UUID | None = None



