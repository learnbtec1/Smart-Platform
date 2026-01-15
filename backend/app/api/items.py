from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter(tags=["items"])


@router.get("/", response_model=dict)
def read_items(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    # Tests expect a dict with a `data` list
    items = crud.get_items(db, skip=skip, limit=limit)
    return {"data": items}


@router.post("/", response_model=schemas.ItemOut)
def create_item(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.ItemCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    item = crud.create_item(db=db, item_in=item_in, owner_id=current_user.id)
    return item


@router.get("/{item_id}", response_model=schemas.ItemOut)
def read_item(
    *,
    db: Session = Depends(deps.get_db),
    item_id: str,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    item = crud.get_item(db=db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != str(current_user.id)):
        # tests expect 400 for permission denied on items
        raise HTTPException(status_code=400, detail="Not enough permissions")
    return item


@router.put("/{item_id}", response_model=schemas.ItemOut)
def update_item(
    *,
    db: Session = Depends(deps.get_db),
    item_id: str,
    item_in: schemas.ItemUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    item = crud.get_item(db=db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != str(current_user.id)):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    item = crud.update_item(db=db, db_item=item, item_in=item_in)
    return item


@router.delete("/{item_id}")
def delete_item(
    *,
    db: Session = Depends(deps.get_db),
    item_id: str,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    item = crud.get_item(db=db, item_id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != str(current_user.id)):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    crud.delete_item(db=db, db_item=item)
    return {"message": "Item deleted successfully"}
