from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Enum as SqlEnum
from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.model_enum import AppointmentStatus

if TYPE_CHECKING:
	from app.models.model_hospital import Hospital
	from app.models.model_school import School
	from app.models.model_shift import Shift
	from app.models.model_user import User


class Appointment(Base):
	__tablename__ = "appointments"

	id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
	student_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id"))
	school_id: Mapped[UUID | None] = mapped_column(ForeignKey("schools.id"))
	hospital_id: Mapped[UUID | None] = mapped_column(ForeignKey("hospitals.id"))
	shift_id: Mapped[UUID | None] = mapped_column(ForeignKey("shifts.id"))
	coordinator_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id"))
	status: Mapped[AppointmentStatus] = mapped_column(
		SqlEnum(AppointmentStatus), nullable=False, default=AppointmentStatus.pending
	)
	purpose: Mapped[str] = mapped_column(String(255), nullable=False)

	student: Mapped[User | None] = relationship(
		back_populates="student_appointments", foreign_keys=[student_id]
	)
	school: Mapped[School | None] = relationship(back_populates="appointments")
	hospital: Mapped[Hospital | None] = relationship(back_populates="appointments")
	shift: Mapped[Shift | None] = relationship(back_populates="appointments")
	coordinator_user: Mapped[User | None] = relationship(
		back_populates="coordinated_appointments", foreign_keys=[coordinator_id]
	)
