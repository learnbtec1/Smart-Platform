from datetime import datetime
from typing import List, Optional, Union

from pydantic import BaseModel, ConfigDict, EmailStr


# Shared
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenPayload(BaseModel):
    sub: Optional[str] = None


class Msg(BaseModel):
    msg: str


# Users
class UserBase(BaseModel):
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = True
    is_superuser: bool = False
    full_name: Optional[str] = None


class UserCreate(UserBase):
    email: EmailStr
    password: str


class UserUpdate(UserBase):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None
    is_superuser: Optional[bool] = None


class UserOut(UserBase):
    id: str
    model_config = ConfigDict(from_attributes=True)


# Items
class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None


class ItemCreate(ItemBase):
    pass


class ItemUpdate(ItemBase):
    title: Optional[str] = None
    description: Optional[str] = None


class ItemOut(ItemBase):
    id: str
    owner_id: str
    model_config = ConfigDict(from_attributes=True)


# Assignments
class AssignmentBase(BaseModel):
    title: str
    description: Optional[str] = None
    module_name: Optional[str] = None


class AssignmentCreate(AssignmentBase):
    pass


class AssignmentOut(AssignmentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# Assessments
class AssessmentBase(BaseModel):
    question: str
    level: str
    major: str


class AssessmentCreate(AssessmentBase):
    pass


class AssessmentOut(AssessmentBase):
    id: int
    difficulty_score: int = 0
    advice: str = ""
    model_config = ConfigDict(from_attributes=True)


# Learning Materials
class LearningMaterialBase(BaseModel):
    title: str
    description: Optional[str] = None
    content: Optional[str] = None


class LearningMaterialCreate(LearningMaterialBase):
    pass


class LearningMaterialUpdate(LearningMaterialBase):
    title: Optional[str] = None
    description: Optional[str] = None
    content: Optional[str] = None


class LearningMaterialOut(LearningMaterialBase):
    id: str
    author_id: str
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


# Student Progress
class StudentProgressCreate(BaseModel):
    module_name: str
    progress: int
    struggling: bool = False


# Chat
class ChatIn(BaseModel):
    q: str


class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None


class CourseOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    model_config = ConfigDict(from_attributes=True)
