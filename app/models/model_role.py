from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
	from app.models.model_user import User


class Role(Base):
	__tablename__ = "roles"

	id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
	role_name: Mapped[str] = mapped_column(String(255), nullable=False)
	description: Mapped[str] = mapped_column(String(255), nullable=False)

	users: Mapped[list[User]] = relationship(back_populates="role")
