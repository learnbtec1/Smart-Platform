from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

# تأكد من وجود prefix و tags لتوثيق API
router = APIRouter(tags=["assignments"])


@router.get("/", response_model=List[schemas.AssignmentOut])
def list_assignments(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve assignments.
    Public for tests.
    """
    assignments = crud.get_assignments(db, skip=skip, limit=limit)
    return assignments


@router.post("/", response_model=schemas.AssignmentOut)
def create_assignment(
    *,
    db: Session = Depends(deps.get_db),
    assignment_in: schemas.AssignmentCreate,
) -> Any:
    """
    Create new assignment (teacher/superuser in real app).
    """
    assignment = crud.create_assignment(db, obj_in=assignment_in)
    return assignment


@router.post("/{assignment_id}/submit", response_model=dict)
def submit_assignment(
    assignment_id: int,
    payload: dict,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    # create a Submission record
    sub = models.Submission(
        assignment_id=assignment_id,
        student_id=str(current_user.id),
        content_text=payload.get("content_text"),
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return {
        "id": sub.id,
        "assignment_id": sub.assignment_id,
        "student_id": sub.student_id,
    }


@router.post("/{assignment_id}/grade", response_model=dict)
def grade_submission(
    assignment_id: int,
    payload: dict,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    # teacher grades a submission
    sub_id = payload.get("id")
    grade = payload.get("grade")
    feedback = payload.get("feedback")
    sub = db.get(models.Submission, sub_id)
    if not sub:
        raise HTTPException(status_code=404, detail="Submission not found")
    sub.grade = grade
    sub.feedback = feedback
    db.add(sub)
    db.commit()
    db.refresh(sub)
    return {"id": sub.id, "grade": sub.grade, "feedback": sub.feedback}
