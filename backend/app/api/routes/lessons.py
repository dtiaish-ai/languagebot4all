from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.lessons import LessonResponse, LessonDetail
from app.services.lesson_service import LessonService
from app.core.dependencies import get_db, get_current_user
from app.db.models.models import User

router = APIRouter()


@router.get("", response_model=List[LessonResponse])
async def list_lessons(
    language: str = Query(default="de", description="Language code (ISO 639-1)"),
    level: str = Query(default=None, description="CEFR level: A1, A2, B1, B2, C1"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return all published lessons, optionally filtered by language and level."""
    service = LessonService(db)
    return await service.list_lessons(language=language, level=level)


@router.get("/{lesson_id}", response_model=LessonDetail)
async def get_lesson(
    lesson_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return full lesson content including exercises."""
    service = LessonService(db)
    return await service.get_lesson(lesson_id)
