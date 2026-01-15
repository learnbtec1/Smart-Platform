"""add_module_name_and_last_active_to_student_progress

Revision ID: d4e5f6g7h9
Revises: c3d4e5f6h8
Create Date: 2026-01-14 00:10:00.000000

"""
import sqlalchemy as sa

from alembic import op

revision = "d4e5f6g7h9"
down_revision = "c3d4e5f6h8"
branch_labels = None
depends_on = None


def upgrade():
    # add module_name and last_active columns if they do not exist
    conn = op.get_bind()
    # no-op inspector; rely on add_column try/except for idempotence

    # add module_name
    try:
        op.add_column(
            "student_progress", sa.Column("module_name", sa.Text(), nullable=True)
        )
    except Exception:
        pass

    # add last_active
    try:
        op.add_column(
            "student_progress", sa.Column("last_active", sa.DateTime(), nullable=True)
        )
    except Exception:
        pass


def downgrade():
    try:
        op.drop_column("student_progress", "last_active")
    except Exception:
        pass
    try:
        op.drop_column("student_progress", "module_name")
    except Exception:
        pass
