from sqlmodel import Session, SQLModel, create_engine

from app.models import StudentProgress, User
from app.virtual_tutor import recommend_remediation

engine = create_engine("sqlite:///:memory:", echo=False)
SQLModel.metadata.create_all(engine)
with Session(engine) as session:
    user = User(email="test@example.com", hashed_password="x")
    session.add(user)
    session.commit()
    session.refresh(user)
    s1 = StudentProgress(
        module_name="Electrical Basics", progress=50, struggling=False, user_id=user.id
    )
    s2 = StudentProgress(
        module_name="Advanced Circuits", progress=30, struggling=True, user_id=user.id
    )
    session.add(s1)
    session.add(s2)
    session.commit()
    recs = recommend_remediation(session=session, user=user, threshold=60)
    print([r["module_name"] for r in recs])
