from sqlmodel import Session, SQLModel, create_engine, select

from app import models

# create in-memory engine
engine = create_engine("sqlite:///:memory:")
# create both SQLModel metadata and SQLAlchemy Base metadata if present
try:
    SQLModel.metadata.create_all(engine)
except Exception as e:
    print("SQLModel.metadata.create_all error", e)

# Also try to create SQLAlchemy Base if models.Base exists
try:
    models.Base.metadata.create_all(engine)
except Exception as e:
    print("Base.metadata.create_all error", e)

with Session(engine) as session:
    # create user using SQLAlchemy model
    user = models.User(email="u@example.com", hashed_password="x")
    session.add(user)
    session.commit()
    session.refresh(user)
    print("user id:", user.id, type(user.id))
    # create StudentProgress via SQLModel class
    SP = models.StudentProgress
    sp = SP.model_validate(
        {"module_name": "Test", "progress": 40}, update={"user_id": user.id}
    )
    print("sp user_id after validate:", sp.user_id, type(sp.user_id))
    session.add(sp)
    session.commit()
    # query back
    stmt = select(SP).where(SP.user_id == str(user.id))
    res = session.exec(stmt).all()
    print("query count for str user id:", len(res))
    for r in res:
        print("row:", r, r.module_name, r.user_id, type(r.user_id))
