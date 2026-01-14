from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, is_superuser: bool = False):
    hashed = pwd_context.hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed, is_superuser=is_superuser)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not pwd_context.verify(password, user.hashed_password):
        return None
    return user

def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(title=course.title, description=course.description)
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def get_courses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Course).offset(skip).limit(limit).all()


# --- UserFile helpers ---
def create_user_file(db: Session, file_id: str, owner_id: str, original_filename: str, stored_path: str, content_type: str | None = None, size: int | None = None):
    uf = models.UserFile(id=file_id, owner_id=owner_id, original_filename=original_filename, stored_path=stored_path, content_type=content_type, size=size)
    db.add(uf)
    db.commit()
    db.refresh(uf)
    return uf


# --- StudentProgress CRUD helpers ---
def get_student_progress_for_user(db: Session, user_id: str):
    return db.query(models.StudentProgress).filter(models.StudentProgress.user_id == user_id).all()


def get_student_progress_by_lesson(db: Session, user_id: str, lesson_id: str):
    return db.query(models.StudentProgress).filter(models.StudentProgress.user_id == user_id, models.StudentProgress.lesson_id == lesson_id).first()


def create_or_update_student_progress(db: Session, progress_obj: dict):
    """Create or update a StudentProgress record.

    progress_obj must include: id, user_id, lesson_id (optional), progress_percentage, last_score (optional), attempts, struggling
    """
    sp = db.query(models.StudentProgress).filter(models.StudentProgress.id == progress_obj.get("id")).first()
    if not sp:
        sp = models.StudentProgress(**progress_obj)
        db.add(sp)
    else:
        for k, v in progress_obj.items():
            setattr(sp, k, v)
    db.commit()
    db.refresh(sp)
    return sp
