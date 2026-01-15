from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import deps
from app.services.example import create_example, get_example

router = APIRouter()

# simple in-memory store for created examples during tests
_EXAMPLES: list[dict] = []


@router.post("/", response_model=dict)
def create_example_endpoint(payload: dict, db: Session = Depends(deps.get_db)) -> Any:
    res = create_example(payload)
    # maintain a list for list endpoint
    _EXAMPLES.append(
        {
            "id": res.get("id"),
            "title": res.get("title"),
            "description": res.get("description"),
        }
    )
    return res


@router.get("/", response_model=list)
def list_examples(db: Session = Depends(deps.get_db)) -> Any:
    return _EXAMPLES
