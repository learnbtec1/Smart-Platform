from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, DateTime, Float, BigInteger
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text, nullable=True)


class Lesson(Base):
    __tablename__ = "lessons"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"))
    title = Column(String)
    content = Column(Text, nullable=True)
    course = relationship("Course", backref="lessons")


class Submission(Base):
    __tablename__ = "submissions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    lesson_id = Column(Integer, ForeignKey("lessons.id"))
    filename = Column(String)


# Optional user file metadata table (matches existing migrations)
class UserFile(Base):
    __tablename__ = "user_file"
    id = Column(String, primary_key=True)
    owner_id = Column(String, nullable=False)
    original_filename = Column(String, nullable=False)
    stored_path = Column(String, nullable=False)
    content_type = Column(String, nullable=True)
    size = Column(BigInteger, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


# Student progress model used by the virtual tutor
class StudentProgress(Base):
    __tablename__ = "student_progress"
    id = Column(String, primary_key=True)
    user_id = Column(String, nullable=False)
    lesson_id = Column(String, nullable=True)
    progress_percentage = Column(Integer, nullable=False, default=0)
    last_score = Column(Float, nullable=True)
    attempts = Column(Integer, nullable=False, default=0)
    struggling = Column(Boolean, nullable=False, default=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
