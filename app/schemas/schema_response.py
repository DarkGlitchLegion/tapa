from __future__ import annotations

from datetime import time
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.model_enum import AppointmentStatus, SchoolStatus, ShiftStatus


class ORMResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class RoleResponse(ORMResponse):
    id: UUID
    role_name: str
    description: str


class UserResponse(ORMResponse):
    id: UUID
    first_name: str
    middle_name: str
    last_name: str
    email: str
    phone: str | None
    role_id: UUID | None
    school_id: UUID | None
    school_coor_id: UUID | None
    hospital_id: UUID | None
    status: bool


class SchoolResponse(ORMResponse):
    id: UUID
    school_name: str
    address: str
    user_id: UUID | None
    created_by: str
    status: SchoolStatus
    code: UUID | None


class HospitalResponse(ORMResponse):
    id: UUID
    hospital_name: str
    address: str
    latitude: str
    longitude: str
    user_id: UUID | None


class ShiftResponse(ORMResponse):
    id: UUID
    name: str
    start_time: time
    end_time: time
    status: ShiftStatus


class AppointmentResponse(ORMResponse):
    id: UUID
    student_id: UUID | None
    school_id: UUID | None
    hospital_id: UUID | None
    shift_id: UUID | None
    coordinator_id: UUID | None
    status: AppointmentStatus
    purpose: str
