import uuid
from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel

# IMPORT SCHEMAS TO BRIDGE TESTS
from app.schemas import (AssessmentCreate, AssessmentOut, AssignmentCreate,
                         AssignmentOut, ItemCreate, ItemOut, ItemUpdate,
                         LearningMaterialCreate, LearningMaterialOut,
                         LearningMaterialUpdate, Msg, StudentProgressCreate,
                         Token, TokenPayload, UserCreate, UserOut, UserUpdate)


class User(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    full_name: Optional[str] = None
    is_active: bool = True
    is_superuser: bool = False
    is_teacher: bool = False


class Item(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    owner_id: str = Field(foreign_key="user.id")


class Assignment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    module_name: Optional[str] = None


class Submission(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    assignment_id: int
    student_id: str
    content_text: Optional[str] = None
    grade: Optional[int] = None
    feedback: Optional[str] = None


class Assessment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    question: str
    level: str
    major: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class LearningMaterial(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: str
    content: str
    author_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class StudentProgress(SQLModel, table=True):
    __tablename__ = "studentprogress"  # FIX MISSING TABLE
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str
    module_name: str
    progress: int
    struggling: bool = False


class KnowledgeItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    topic: str
    content: str
