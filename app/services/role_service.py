from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.model_role import Role
from app.schemas.schema_role import RoleBase


def create_role(db: Session, role_data: RoleBase) -> Role:
    role = Role(**role_data.model_dump())
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def get_role(db: Session, role_id: UUID) -> Role | None:
    return db.get(Role, role_id)


def list_roles(db: Session) -> list[Role]:
    return list(db.scalars(select(Role).order_by(Role.role_name)).all())


def update_role(db: Session, role_id: UUID, role_data: RoleBase) -> Role | None:
    role = get_role(db, role_id)
    if role is None:
        return None
    for field, value in role_data.model_dump(exclude_unset=True).items():
        setattr(role, field, value)
    db.commit()
    db.refresh(role)
    return role


def delete_role(db: Session, role_id: UUID) -> bool:
    role = get_role(db, role_id)
    if role is None:
        return False
    db.delete(role)
    db.commit()
    return True
