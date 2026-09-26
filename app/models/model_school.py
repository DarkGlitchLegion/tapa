from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Enum as SqlEnum
from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.model_enum import SchoolStatus

if TYPE_CHECKING:
	from app.models.model_appointment import Appointment
	from app.models.model_user import User


class School(Base):
	__tablename__ = "schools"

	id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
	school_name: Mapped[str] = mapped_column(String(255), nullable=False)
	address: Mapped[str] = mapped_column(String(255), nullable=False)
	user_id: Mapped[UUID | None] = mapped_column(
		ForeignKey("users.id", use_alter=True, name="fk_schools_user_id_users")
	)
	created_by: Mapped[str] = mapped_column(String(255), nullable=False)
	status: Mapped[SchoolStatus] = mapped_column(
		SqlEnum(SchoolStatus), nullable=False, default=SchoolStatus.active
	)
	code: Mapped[UUID | None] = mapped_column(Uuid, nullable=True)

	owner: Mapped[User | None] = relationship(
		back_populates="owned_schools", foreign_keys=[user_id]
	)
	users: Mapped[list[User]] = relationship(
		back_populates="school", foreign_keys="User.school_id"
	)
	appointments: Mapped[list[Appointment]] = relationship(back_populates="school")
