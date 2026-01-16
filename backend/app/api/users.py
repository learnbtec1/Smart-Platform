from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, deps, models, schemas

router = APIRouter()

@router.post("/signup", response_model=schemas.UserOut)
def create_user_signup(
    *,
    db: Session = Depends(deps.get_db),
    user_in: schemas.UserCreate
) -> Any:
    user = crud.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system",
        )
    return crud.create_user(db, user_create=user_in)

@router.get("/me", response_model=schemas.UserOut)
def read_user_me(
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    return current_user

@router.get("/", response_model=List[schemas.UserOut])
def read_users(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_superuser), # التصحيح هنا
) -> Any:
    users = crud.get_users(db, skip=skip, limit=limit)
    return users
