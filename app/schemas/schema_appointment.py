from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.schemas.schema_enums import AppointmentStatus
from uuid import UUID

class AppointmentBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    student_id: UUID | None = None
    school_id: UUID | None = None
    hospital_id: UUID | None = None
    shift_id: UUID | None = None
    coordinator_id: UUID | None = None
    status: AppointmentStatus = AppointmentStatus.pending
    purpose: str = Field(min_length=1, max_length=255)
