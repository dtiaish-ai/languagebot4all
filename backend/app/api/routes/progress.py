from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.progress import ProgressSubmit, ProgressResponse
from app.services.progress_service import ProgressService
from app.core.dependencies import get_db, get_current_user
from app.db.models.models import User

router = APIRouter()


@router.post("", response_model=ProgressResponse, status_code=status.HTTP_201_CREATED)
async def submit_progress(
    payload: ProgressSubmit,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Record the result of a completed lesson or exercise."""
    service = ProgressService(db)
    return await service.record(current_user, payload)


@router.get("/me", response_model=list[ProgressResponse])
async def my_progress(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Return the current user's learning history."""
    service = ProgressService(db)
    return await service.get_user_progress(current_user.id)
