"""create initial schema

Revision ID: b76cefa609be
Revises: 
Create Date: 2026-09-27 01:42:16.086022

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision: str = 'b76cefa609be'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    appointment_status = postgresql.ENUM(
        "approved", "pending", "cancelled", name="appointmentstatus", create_type=False
    )
    school_status = postgresql.ENUM(
        "active", "inactive", name="schoolstatus", create_type=False
    )
    shift_status = postgresql.ENUM(
        "active", "inactive", name="shiftstatus", create_type=False
    )

    bind = op.get_bind()
    postgresql.ENUM(
        "approved", "pending", "cancelled", name="appointmentstatus"
    ).create(bind, checkfirst=True)
    postgresql.ENUM("active", "inactive", name="schoolstatus").create(
        bind, checkfirst=True
    )
    postgresql.ENUM("active", "inactive", name="shiftstatus").create(
        bind, checkfirst=True
    )

    op.create_table(
        "roles",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("role_name", sa.String(length=255), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "users",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("first_name", sa.String(length=255), nullable=False),
        sa.Column("middle_name", sa.String(length=255), nullable=False),
        sa.Column("last_name", sa.String(length=255), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("phone", sa.String(length=32), nullable=True),
        sa.Column("role_id", sa.UUID(), nullable=True),
        sa.Column("school_id", sa.UUID(), nullable=True),
        sa.Column("school_coor_id", sa.UUID(), nullable=True),
        sa.Column("hospital_id", sa.UUID(), nullable=True),
        sa.Column("status", sa.Boolean(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )
    op.create_table(
        "schools",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("school_name", sa.String(length=255), nullable=False),
        sa.Column("address", sa.String(length=255), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=True),
        sa.Column("created_by", sa.String(length=255), nullable=False),
        sa.Column("status", school_status, nullable=False),
        sa.Column("code", sa.UUID(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "hospitals",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("hospital_name", sa.String(length=255), nullable=False),
        sa.Column("address", sa.String(length=255), nullable=False),
        sa.Column("latitude", sa.String(length=255), nullable=False),
        sa.Column("longitude", sa.String(length=255), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "shifts",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("start_time", sa.Time(), nullable=False),
        sa.Column("end_time", sa.Time(), nullable=False),
        sa.Column("status", shift_status, nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )
    op.create_table(
        "appointments",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("student_id", sa.UUID(), nullable=True),
        sa.Column("school_id", sa.UUID(), nullable=True),
        sa.Column("hospital_id", sa.UUID(), nullable=True),
        sa.Column("shift_id", sa.UUID(), nullable=True),
        sa.Column("coordinator_id", sa.UUID(), nullable=True),
        sa.Column("status", appointment_status, nullable=False),
        sa.Column("purpose", sa.String(length=255), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_foreign_key("fk_users_role_id_roles", "users", "roles", ["role_id"], ["id"])
    op.create_foreign_key("fk_users_school_id_schools", "users", "schools", ["school_id"], ["id"])
    op.create_foreign_key("fk_users_school_coor_id_users", "users", "users", ["school_coor_id"], ["id"])
    op.create_foreign_key("fk_users_hospital_id_hospitals", "users", "hospitals", ["hospital_id"], ["id"])
    op.create_foreign_key("fk_schools_user_id_users", "schools", "users", ["user_id"], ["id"])
    op.create_foreign_key("fk_hospitals_user_id_users", "hospitals", "users", ["user_id"], ["id"])
    op.create_foreign_key("fk_appointments_student_id_users", "appointments", "users", ["student_id"], ["id"])
    op.create_foreign_key("fk_appointments_school_id_schools", "appointments", "schools", ["school_id"], ["id"])
    op.create_foreign_key("fk_appointments_hospital_id_hospitals", "appointments", "hospitals", ["hospital_id"], ["id"])
    op.create_foreign_key("fk_appointments_shift_id_shifts", "appointments", "shifts", ["shift_id"], ["id"])
    op.create_foreign_key("fk_appointments_coordinator_id_users", "appointments", "users", ["coordinator_id"], ["id"])


def downgrade() -> None:
    for name, table in (
        ("fk_appointments_coordinator_id_users", "appointments"),
        ("fk_appointments_shift_id_shifts", "appointments"),
        ("fk_appointments_hospital_id_hospitals", "appointments"),
        ("fk_appointments_school_id_schools", "appointments"),
        ("fk_appointments_student_id_users", "appointments"),
        ("fk_hospitals_user_id_users", "hospitals"),
        ("fk_schools_user_id_users", "schools"),
        ("fk_users_hospital_id_hospitals", "users"),
        ("fk_users_school_coor_id_users", "users"),
        ("fk_users_school_id_schools", "users"),
        ("fk_users_role_id_roles", "users"),
    ):
        op.drop_constraint(name, table, type_="foreignkey")

    op.drop_table("appointments")
    op.drop_table("shifts")
    op.drop_table("hospitals")
    op.drop_table("schools")
    op.drop_table("users")
    op.drop_table("roles")

    bind = op.get_bind()
    postgresql.ENUM(name="appointmentstatus").drop(bind, checkfirst=True)
    postgresql.ENUM(name="schoolstatus").drop(bind, checkfirst=True)
    postgresql.ENUM(name="shiftstatus").drop(bind, checkfirst=True)
