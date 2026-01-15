from fastapi import APIRouter

from app.api import (assessments, assignments, auth, chat, courses, files,
                     health, items, learning_materials, users, virtual_tutor)
from app.api.api_v1.endpoints import btec

api_router = APIRouter()

# تسجيل المسارات
api_router.include_router(
    assessments.router, prefix="/assessments", tags=["assessments"]
)
# expose assistant under /assistant/query
api_router.include_router(chat.router, prefix="/assistant", tags=["assistant"])
api_router.include_router(
    virtual_tutor.router, prefix="/virtual-tutor", tags=["virtual-tutor"]
)
api_router.include_router(
    learning_materials.router, prefix="/learning-materials", tags=["learning-materials"]
)
api_router.include_router(files.router, prefix="/files", tags=["files"])
# example endpoints used by tests
from app.api import example

api_router.include_router(example.router, prefix="/example", tags=["example"])
# login endpoints expected at /login/*
api_router.include_router(auth.router, prefix="/login", tags=["auth"])
# also expose some auth endpoints at the root of the API (tests expect /reset-password/)
api_router.include_router(auth.router)
api_router.include_router(courses.router, prefix="/courses", tags=["courses"])
api_router.include_router(btec.router, prefix="/btec", tags=["btec"])
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(
    users.private_router, prefix="/private/users", tags=["private-users"]
)
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(
    assignments.router, prefix="/assignments", tags=["assignments"]
)
