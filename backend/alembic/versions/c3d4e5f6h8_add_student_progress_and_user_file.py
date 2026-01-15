"""add_student_progress_and_user_file

Revision ID: c3d4e5f6h8
Revises: b2c3d4e5f6g7
Create Date: 2026-01-14 00:00:00.000000

"""
import sqlalchemy as sa

from alembic import op

revision = "c3d4e5f6h8"
down_revision = "b2c3d4e5f6g7"
"""add_student_progress_and_user_file

Revision ID: c3d4e5f6h8
Revises: b2c3d4e5f6g7
Create Date: 2026-01-14 00:00:00.000000

"""
import sqlalchemy as sa

from alembic import op

revision = "c3d4e5f6h8"
down_revision = "b2c3d4e5f6g7"
branch_labels = None
depends_on = None


def upgrade():
    # create user_file if not exists
    op.execute(
        """
        CREATE TABLE IF NOT EXISTS user_file (
            id TEXT PRIMARY KEY,
            owner_id TEXT NOT NULL,
            original_filename TEXT NOT NULL,
            stored_path TEXT NOT NULL,
            content_type TEXT,
            size INTEGER,
            created_at DATETIME NOT NULL
        );
        """
    )

    # create student_progress if not exists
    op.execute(
        """
        CREATE TABLE IF NOT EXISTS student_progress (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            lesson_id TEXT,
            progress_percentage INTEGER NOT NULL DEFAULT 0,
            last_score REAL,
            attempts INTEGER NOT NULL DEFAULT 0,
            struggling BOOLEAN NOT NULL DEFAULT 0,
            updated_at DATETIME NOT NULL
        );
        """
    )


def downgrade():
    op.execute("DROP TABLE IF EXISTS student_progress;")
    op.execute("DROP TABLE IF EXISTS user_file;")
