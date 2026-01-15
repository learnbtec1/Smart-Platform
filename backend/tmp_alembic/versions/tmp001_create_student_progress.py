"""tmp001_create_student_progress

Revision ID: tmp001_create_student_progress
Revises: 
Create Date: 2026-01-14 00:00:00.000000

"""
import sqlalchemy as sa

from alembic import op

revision = "tmp001_create_student_progress"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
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
