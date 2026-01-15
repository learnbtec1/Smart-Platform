from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.get("/", response_model=List[schemas.LearningMaterialOut])
def list_learning_materials(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve learning materials.
    """
    # استخدام دالة crud التي تضمن إرجاع كائنات Pydantic صحيحة
    materials = crud.get_learning_materials(db, skip=skip, limit=limit)
    return materials


@router.post(
    "/", response_model=schemas.LearningMaterialOut, status_code=status.HTTP_201_CREATED
)
def create_learning_material(
    *,
    db: Session = Depends(deps.get_db),
    material_in: schemas.LearningMaterialCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new learning material.
    Only teachers or superusers can create.
    """
    if not (current_user.is_superuser or getattr(current_user, "is_teacher", False)):
        raise HTTPException(status_code=403, detail="Not authorized to create")

    # تمرير ID المستخدم كنص
    material = crud.create_learning_material(
        db=db, item_in=material_in, owner_id=str(current_user.id)
    )
    return material


@router.get("/{lm_id}", response_model=schemas.LearningMaterialOut)
def get_learning_material(
    lm_id: str,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get learning material by ID.
    """
    material = crud.get_learning_material(db=db, lm_id=lm_id)
    if not material:
        raise HTTPException(status_code=404, detail="Learning material not found")
    return material


@router.put("/{lm_id}", response_model=schemas.LearningMaterialOut)
def update_learning_material(
    *,
    lm_id: str,
    payload: schemas.LearningMaterialUpdate,  # استخدام Schema التحديث الصحيح
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a learning material.
    Only the author (teacher) or a superuser can update.
    """
    material = crud.get_learning_material(db=db, lm_id=lm_id)
    if not material:
        raise HTTPException(status_code=404, detail="Learning material not found")

    # التحقق من الصلاحيات (المالك أو الأدمن)
    if not current_user.is_superuser:
        # مقارنة النصوص لضمان التوافق
        if material.author_id != str(current_user.id):
            raise HTTPException(status_code=403, detail="Not authorized to update")

    # تحويل البيانات باستخدام model_dump (Pydantic v2 compatible)
    updated_material = crud.update_learning_material(
        session=db,
        db_learning_material=material,  # تأكدنا سابقاً من وجود دالة التحديث في crud
        learning_material_in=payload,
    )
    return updated_material


@router.delete("/{lm_id}", response_model=dict)
def delete_learning_material(
    *,
    lm_id: str,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a learning material.
    Only the author or superuser can delete.
    """
    material = crud.get_learning_material(db=db, lm_id=lm_id)
    if not material:
        raise HTTPException(status_code=404, detail="Learning material not found")

    if not current_user.is_superuser:
        if material.author_id != str(current_user.id):
            raise HTTPException(status_code=403, detail="Not authorized to delete")

    # إرجاع مؤشر حذف بسيط لتطابق الاستجابات في الاختبارات
    crud.delete_learning_material(db=db, db_learning_material=material)
    return {"deleted": True}
