from __future__ import annotations

from enum import Enum

class Status(str, Enum):
    active = "active"
    inactive = "inactive"

class AppointmentStatus(str, Enum):
    approved = "approved"
    pending = "pending"
    cancelled = "cancelled"


class SchoolStatus(str, Enum):
    active = "active"
    inactive = "inactive"


class ShiftStatus(str, Enum):
    active = "active"
    inactive = "inactive"
