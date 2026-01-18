from fastapi import APIRouter
from app.api import (
    assessments, assignments, auth, chat, courses, files,
    items, learning_materials, users, virtual_tutor_router
)
from app.api.api_v1.endpoints import btec

api_router = APIRouter()

# ربط المجلدات الأساسية
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(assignments.router, prefix="/assignments", tags=["assignments"])
api_router.include_router(assessments.router, prefix="/assessments", tags=["assessments"])
api_router.include_router(courses.router, prefix="/courses", tags=["courses"])
api_router.include_router(learning_materials.router, prefix="/learning-materials", tags=["learning-materials"])
api_router.include_router(files.router, prefix="/files", tags=["files"])
api_router.include_router(virtual_tutor_router.router, prefix="/virtual-tutor", tags=["virtual-tutor"])

# أي مسارات إضافية (اختيارية)
# api_router.include_router(chat.router, prefix="/chat", tags=["chat"])

# BTEC intelligence endpoints
api_router.include_router(btec.router, prefix="/btec", tags=["btec"])
