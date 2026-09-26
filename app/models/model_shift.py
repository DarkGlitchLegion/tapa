from __future__ import annotations

from datetime import time
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Enum as SqlEnum
from sqlalchemy import String, Time, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.model_enum import ShiftStatus

if TYPE_CHECKING:
    from app.models.model_appointment import Appointment


class Shift(Base):
    __tablename__ = "shifts"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    start_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time] = mapped_column(Time, nullable=False)
    status: Mapped[ShiftStatus] = mapped_column(
        SqlEnum(ShiftStatus), nullable=False, default=ShiftStatus.active
    )

    appointments: Mapped[list[Appointment]] = relationship(back_populates="shift")

    @property
    def is_overnight(self) -> bool:
        return self.end_time <= self.start_time
