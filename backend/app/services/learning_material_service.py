from datetime import datetime

from sqlalchemy.orm import Session

from app import models, schemas


def create_learning_material(
    db: Session, lm: schemas.LearningMaterialCreate, author_id: int | None = None
):
    db_obj = models.LearningMaterial(
        title=lm.title,
        description=lm.description,
        content=lm.content,
        author_id=author_id,
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def get_learning_material(db: Session, lm_id: int):
    try:
        from sqlmodel import select as sql_select

        stmt = sql_select(models.LearningMaterial).where(
            models.LearningMaterial.id == int(lm_id)
        )
        return db.exec(stmt).scalars().first()
    except Exception:
        try:
            return (
                db.execute(
                    models.LearningMaterial.__table__.select().where(
                        models.LearningMaterial.id == int(lm_id)
                    )
                )
                .scalars()
                .first()
            )
        except Exception:
            return None


def list_learning_materials(db: Session, skip: int = 0, limit: int = 100):
    try:
        from sqlmodel import select as sql_select

        stmt = sql_select(models.LearningMaterial).offset(skip).limit(limit)
        res = db.exec(stmt).scalars().all()
        return res
    except Exception:
        try:
            return (
                db.execute(
                    models.LearningMaterial.__table__.select().offset(skip).limit(limit)
                )
                .scalars()
                .all()
            )
        except Exception:
            return []


def update_learning_material(db: Session, lm_id: int, data: dict):
    obj = get_learning_material(db, lm_id)
    if not obj:
        return None
    for k, v in data.items():
        if hasattr(obj, k):
            setattr(obj, k, v)
    obj.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(obj)
    return obj


def delete_learning_material(db: Session, lm_id: int):
    obj = get_learning_material(db, lm_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
