from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
	from app.models.model_appointment import Appointment
	from app.models.model_user import User


class Hospital(Base):
	__tablename__ = "hospitals"

	id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
	hospital_name: Mapped[str] = mapped_column(String(255), nullable=False)
	address: Mapped[str] = mapped_column(String(255), nullable=False)
	latitude: Mapped[str] = mapped_column(String(255), nullable=False)
	longitude: Mapped[str] = mapped_column(String(255), nullable=False)
	user_id: Mapped[UUID | None] = mapped_column(
		ForeignKey("users.id", use_alter=True, name="fk_hospitals_user_id_users")
	)

	owner: Mapped[User | None] = relationship(
		back_populates="owned_hospitals", foreign_keys=[user_id]
	)
	users: Mapped[list[User]] = relationship(
		back_populates="hospital", foreign_keys="User.hospital_id"
	)
	appointments: Mapped[list[Appointment]] = relationship(back_populates="hospital")
