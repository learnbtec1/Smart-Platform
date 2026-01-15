"""create_learning_materials

Revision ID: e5f6g7h9i0
Revises: d4e5f6g7h9
Create Date: 2026-01-14 20:00:00.000000

"""
import sqlalchemy as sa

from alembic import op

revision = "e5f6g7h9i0"
down_revision = "d4e5f6g7h9"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "learning_materials",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False, index=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("content", sa.Text(), nullable=True),
        sa.Column(
            "author_id",
            sa.Integer(),
            sa.ForeignKey("users.id"),
            nullable=True,
            index=True,
        ),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )


def downgrade():
    op.drop_table("learning_materials")
