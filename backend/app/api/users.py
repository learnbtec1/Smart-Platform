from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app import models as models_module
from app import schemas
from app.deps import get_current_user, get_db

router = APIRouter()


@router.get("/me", response_model=dict)
def read_current_user(current_user=Depends(get_current_user)):
    return {
        "id": getattr(current_user, "id", None),
        "email": current_user.email,
        "is_active": current_user.is_active,
        "is_superuser": current_user.is_superuser,
        "full_name": getattr(current_user, "full_name", None),
    }


@router.post("/", response_model=dict)
def create_user_endpoint(
    payload: dict, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    if not getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    try:
        created = crud.create_user(db, payload)
    except Exception:
        raise HTTPException(status_code=400, detail="User creation failed")
    return {
        "id": getattr(created, "id", None),
        "email": created.email,
        "full_name": getattr(created, "full_name", None),
    }


@router.post("/signup", response_model=dict)
def signup(payload: dict, db: Session = Depends(get_db)):
    try:
        created = crud.create_user(db, payload)
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system",
        )
    return {
        "id": getattr(created, "id", None),
        "email": created.email,
        "full_name": getattr(created, "full_name", None),
    }


@router.get("/", response_model=dict)
def list_users(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    if not getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    try:
        from sqlmodel import select

        stmt = select(models_module.User)
        users = db.exec(stmt).scalars().all()
    except Exception:
        try:
            users = db.execute(models_module.User.__table__.select()).scalars().all()
        except Exception:
            users = []
    out = {
        "count": len(users),
        "data": [
            {"id": getattr(u, "id", None), "email": getattr(u, "email", None)}
            for u in users
        ],
    }
    return out


@router.patch("/me", response_model=dict)
def patch_me(
    payload: dict, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    # check email conflict before attempting to commit to avoid IntegrityError
    new_email = payload.get("email")
    if new_email and new_email != getattr(current_user, "email", None):
        existing = crud.get_user_by_email(db, email=new_email)
        if existing:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    try:
        updated = crud.update_user(session=db, db_user=current_user, user_in=payload)
    except IntegrityError:
        raise HTTPException(
            status_code=409, detail="User with this email already exists"
        )
    return {
        "id": updated.id,
        "email": updated.email,
        "full_name": getattr(updated, "full_name", None),
    }


@router.patch("/me/password", response_model=dict)
def update_password(
    payload: dict, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    current_password = payload.get("current_password")
    new_password = payload.get("new_password")
    if not current_password or not new_password:
        raise HTTPException(status_code=400, detail="Missing password fields")
    # verify
    if not crud.verify_user(db, current_user.email, current_password):
        raise HTTPException(status_code=400, detail="Incorrect password")
    # reject updating to the same password
    if current_password == new_password:
        raise HTTPException(
            status_code=400, detail="New password cannot be the same as the current one"
        )
    crud.update_user(
        session=db, db_user=current_user, user_in={"password": new_password}
    )
    return {"message": "Password updated successfully"}


@router.delete("/me")
def delete_me(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    # do not allow superusers to delete themselves
    if getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    db.delete(current_user)
    db.commit()
    return {"message": "User deleted successfully"}


@router.get("/{user_id}", response_model=dict)
def get_user(
    user_id: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    # allow self or superuser
    if str(getattr(current_user, "id", None)) != str(user_id) and not getattr(
        current_user, "is_superuser", False
    ):
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    # Query by id in a tolerant way (UUID, int, or string)
    try:
        from sqlmodel import select

        stmt = select(models_module.User).where(models_module.User.id == str(user_id))
        user = db.exec(stmt).scalars().first()
    except Exception:
        # If SQLModel select fails for some DB/engine, fall back to CRUD helper which
        # consistently returns a model instance or None. Avoid using `.scalars()` on
        # raw `db.execute(...)` results which can return primitive column values.
        try:
            user = crud.get_user(db, user_id=user_id)
        except Exception:
            user = None
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": user.id,
        "email": user.email,
        "is_superuser": user.is_superuser,
        "is_active": user.is_active,
    }


@router.patch("/{user_id}")
def patch_user_by_id(
    user_id: str,
    payload: dict,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if not getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    user = crud.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=404, detail="The user with this id does not exist in the system"
        )
    # check email conflict
    new_email = payload.get("email")
    if new_email and new_email != user.email:
        existing = crud.get_user_by_email(db, email=new_email)
        if existing:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    updated = crud.update_user(session=db, db_user=user, user_in=payload)
    return {
        "id": updated.id,
        "email": updated.email,
        "full_name": getattr(updated, "full_name", None),
    }


@router.delete("/{user_id}")
def delete_user_by_id(
    user_id: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    if not getattr(current_user, "is_superuser", False):
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    user = crud.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # prevent superuser deleting themselves
    if str(user.id) == str(getattr(current_user, "id", None)):
        raise HTTPException(
            status_code=403, detail="Super users are not allowed to delete themselves"
        )
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}


# Private users endpoint used by some tests
private_router = APIRouter()


@private_router.post("/")
def private_create(payload: dict, db: Session = Depends(get_db)):
    created = crud.create_user(db, payload)
    return {
        "id": getattr(created, "id", None),
        "email": created.email,
        "full_name": getattr(created, "full_name", None),
    }
