from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime


# ── Users ────────────────────────────────────────────────────────────────────────

class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    full_name: Optional[str]
    telegram_id: Optional[int]
    telegram_username: Optional[str]
    xp: int
    streak_days: int
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    password: Optional[str] = None


# ── Progress ─────────────────────────────────────────────────────────────────────

class ProgressSubmit(BaseModel):
    lesson_id: UUID
    score: float        # 0.0 – 1.0
    completed: bool


class ProgressResponse(BaseModel):
    id: UUID
    lesson_id: UUID
    score: float
    completed: bool
    attempts: int
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True
