from typing import List, Optional

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app import deps
from app.virtual_tutor import recommend_remediation

router = APIRouter()


@router.get("/recommendations", response_model=List[dict])
def get_recommendations(
    module_name: Optional[str] = None,
    threshold: int = 60,
    db: Session = Depends(deps.get_db),
    current_user=Depends(deps.get_current_user),
):
    """Return remediation recommendations for the current authenticated user."""
    return recommend_remediation(
        session=db, user=current_user, threshold=threshold, module_name=module_name
    )
