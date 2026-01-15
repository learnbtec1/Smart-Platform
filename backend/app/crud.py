from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password
from app.models import (Assignment, Item, LearningMaterial, StudentProgress,
                        User)
from app.schemas import (AssignmentCreate, ItemCreate, ItemUpdate,
                         LearningMaterialCreate, LearningMaterialUpdate,
                         UserCreate, UserUpdate)


# --- HELPER FOR PASSWORDS ---
def safe_hash(password: str) -> str:
    # normalize at byte-level in security layer; just forward string
    return get_password_hash(password)


def safe_verify(plain: str, hashed: str) -> bool:
    return verify_password(plain, hashed)


# --- USER CRUD ---
def get_user(
    session: Session = None, user_id: str = None, db: Session = None
) -> Optional[User]:
    s = session or db
    if s is None:
        return None
    return s.execute(select(User).where(User.id == str(user_id))).scalars().first()


def get_user_by_email(
    session: Session = None, email: str = None, db: Session = None
) -> Optional[User]:
    s = session or db
    if s is None:
        return None
    return s.execute(select(User).where(User.email == email)).scalars().first()


def create_user(
    session: Session = None,
    user_create: Union[UserCreate, Dict[str, Any]] = None,
    db: Session = None,
) -> User:
    s = session or db
    if s is None:
        raise ValueError("No session provided to create_user")
    if isinstance(user_create, dict):
        email = user_create.get("email")
        password = user_create.get("password")
        full_name = user_create.get("full_name")
        is_superuser = user_create.get("is_superuser", False)
        is_active = user_create.get("is_active", True)
    else:
        email = user_create.email
        password = user_create.password
        full_name = user_create.full_name
        is_superuser = user_create.is_superuser
        is_active = user_create.is_active

    db_obj = User(
        email=email,
        hashed_password=safe_hash(password),
        full_name=full_name,
        is_superuser=is_superuser,
        is_active=is_active,
    )
    s.add(db_obj)
    s.commit()
    s.refresh(db_obj)
    return db_obj


def update_user(
    session: Session = None,
    *,
    db_user: User,
    user_in: Union[UserUpdate, Dict[str, Any]] = None,
    db: Session = None,
) -> User:
    s = session or db
    if isinstance(user_in, dict):
        update_data = user_in
    else:
        update_data = user_in.model_dump(exclude_unset=True)

    if "password" in update_data and update_data["password"]:
        hashed_password = safe_hash(update_data["password"])
        del update_data["password"]
        db_user.hashed_password = hashed_password

    for field, value in update_data.items():
        setattr(db_user, field, value)

    s.add(db_user)
    s.commit()
    s.refresh(db_user)
    return db_user


def authenticate(
    session: Session = None, email: str = None, password: str = None, db: Session = None
) -> Optional[User]:
    s = session or db
    user = get_user_by_email(s, email=email)
    if not user:
        return None
    if not safe_verify(password, user.hashed_password):
        return None
    return user


def verify_user(
    session: Session = None, email: str = None, password: str = None, db: Session = None
) -> Optional[User]:
    return authenticate(session=session, email=email, password=password, db=db)


# --- ITEM CRUD ---
def create_item(
    session: Session = None,
    item_in: ItemCreate = None,
    owner_id: str = None,
    db: Session = None,
) -> Item:
    s = session or db
    db_item = Item(**item_in.model_dump(), owner_id=str(owner_id))
    s.add(db_item)
    s.commit()
    s.refresh(db_item)
    return db_item


def get_item(
    session: Session = None, item_id: str = None, db: Session = None
) -> Optional[Item]:
    s = session or db
    return s.execute(select(Item).where(Item.id == str(item_id))).scalars().first()


def get_items(
    session: Session = None, skip: int = 0, limit: int = 100, db: Session = None
) -> List[Item]:
    s = session or db
    return s.execute(select(Item).offset(skip).limit(limit)).scalars().all()


def update_item(
    session: Session = None,
    db_item: Item = None,
    item_in: Union[ItemUpdate, Dict[str, Any]] = None,
    db: Session = None,
) -> Item:
    s = session or db
    if isinstance(item_in, dict):
        update_data = item_in
    else:
        update_data = item_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_item, field, value)
    s.add(db_item)
    s.commit()
    s.refresh(db_item)
    return db_item


def delete_item(
    session: Session = None, db_item: Item = None, db: Session = None
) -> Item:
    s = session or db
    s.delete(db_item)
    s.commit()
    return db_item


# --- ASSIGNMENT CRUD ---
def create_assignment(
    session: Session = None, obj_in: AssignmentCreate = None, db: Session = None
) -> Assignment:
    s = session or db
    db_obj = Assignment(**obj_in.model_dump())
    s.add(db_obj)
    s.commit()
    s.refresh(db_obj)
    return db_obj


def get_assignments(
    session: Session = None, skip: int = 0, limit: int = 100, db: Session = None
) -> List[Assignment]:
    s = session or db
    return s.execute(select(Assignment).offset(skip).limit(limit)).scalars().all()


# --- LEARNING MATERIALS CRUD ---
def create_learning_material(
    session: Session = None,
    item_in: LearningMaterialCreate = None,
    owner_id: str = None,
    db: Session = None,
) -> LearningMaterial:
    s = session or db
    db_obj = LearningMaterial(**item_in.model_dump(), author_id=str(owner_id))
    s.add(db_obj)
    s.commit()
    s.refresh(db_obj)
    return db_obj


def get_learning_material(
    session: Session = None, lm_id: str = None, db: Session = None
) -> Optional[LearningMaterial]:
    s = session or db
    return (
        s.execute(select(LearningMaterial).where(LearningMaterial.id == str(lm_id)))
        .scalars()
        .first()
    )


def get_learning_materials(
    session: Session = None, skip: int = 0, limit: int = 100, db: Session = None
) -> List[LearningMaterial]:
    s = session or db
    return s.execute(select(LearningMaterial).offset(skip).limit(limit)).scalars().all()


def update_learning_material(
    session: Session = None,
    db_learning_material: LearningMaterial = None,
    learning_material_in: Union[LearningMaterialUpdate, Dict[str, Any]] = None,
    db: Session = None,
) -> LearningMaterial:
    s = session or db
    if isinstance(learning_material_in, dict):
        update_data = learning_material_in
    else:
        update_data = learning_material_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_learning_material, field, value)
    s.add(db_learning_material)
    s.commit()
    s.refresh(db_learning_material)
    return db_learning_material


def delete_learning_material(
    session: Session = None,
    db_learning_material: LearningMaterial = None,
    db: Session = None,
) -> LearningMaterial:
    s = session or db
    s.delete(db_learning_material)
    s.commit()
    return db_learning_material


# --- STUDENT PROGRESS CRUD ---
def get_student_progress_for_user(
    session: Session = None, user_id: str = None, db: Session = None
) -> List[StudentProgress]:
    s = session or db
    if s is None:
        return []
    try:
        return (
            s.execute(
                select(StudentProgress).where(StudentProgress.user_id == str(user_id))
            )
            .scalars()
            .all()
        )
    except Exception:
        try:
            return (
                s.execute(
                    StudentProgress.__table__.select().where(
                        StudentProgress.user_id == str(user_id)
                    )
                )
                .scalars()
                .all()
            )
        except Exception:
            return []
