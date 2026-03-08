from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional


# ── Lessons ─────────────────────────────────────────────────────────────────────

class ExerciseResponse(BaseModel):
    id: UUID
    type: str
    question: str
    options: Optional[str] = None
    xp_reward: int
    order: int

    class Config:
        from_attributes = True


class LessonResponse(BaseModel):
    id: UUID
    language: str
    level: str
    title: str
    description: Optional[str] = None
    order: int

    class Config:
        from_attributes = True


class LessonDetail(LessonResponse):
    exercises: List[ExerciseResponse] = []
