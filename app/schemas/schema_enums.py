from __future__ import annotation
from enum import Enum
from sqlalchemy import Enum

class Status(str, Enum):
    active = "active"
    inactive = "inactive"

class AppointmentStatus(str, Enum):
    approved = "approved"
    pending = "pending"
    cancelled = "cancelled"
