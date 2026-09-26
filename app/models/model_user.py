from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Boolean, ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
	from app.models.model_appointment import Appointment
	from app.models.model_hospital import Hospital
	from app.models.model_role import Role
	from app.models.model_school import School


class User(Base):
	__tablename__ = "users"

	id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
	first_name: Mapped[str] = mapped_column(String(255), nullable=False)
	middle_name: Mapped[str] = mapped_column(String(255), nullable=False)
	last_name: Mapped[str] = mapped_column(String(255), nullable=False)
	email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
	phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
	password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
	role_id: Mapped[UUID | None] = mapped_column(ForeignKey("roles.id"))
	school_id: Mapped[UUID | None] = mapped_column(ForeignKey("schools.id"))
	school_coor_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id"))
	hospital_id: Mapped[UUID | None] = mapped_column(ForeignKey("hospitals.id"))
	status: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

	role: Mapped[Role | None] = relationship(back_populates="users")
	school: Mapped[School | None] = relationship(
		back_populates="users", foreign_keys=[school_id]
	)
	hospital: Mapped[Hospital | None] = relationship(
		back_populates="users", foreign_keys=[hospital_id]
	)
	coordinator: Mapped[User | None] = relationship(
		remote_side=[id], back_populates="coordinated_users", foreign_keys=[school_coor_id]
	)
	coordinated_users: Mapped[list[User]] = relationship(
		back_populates="coordinator", foreign_keys=[school_coor_id]
	)
	owned_schools: Mapped[list[School]] = relationship(
		back_populates="owner", foreign_keys="School.user_id"
	)
	owned_hospitals: Mapped[list[Hospital]] = relationship(
		back_populates="owner", foreign_keys="Hospital.user_id"
	)
	student_appointments: Mapped[list[Appointment]] = relationship(
		back_populates="student", foreign_keys="Appointment.student_id"
	)
	coordinated_appointments: Mapped[list[Appointment]] = relationship(
		back_populates="coordinator_user", foreign_keys="Appointment.coordinator_id"
	)






