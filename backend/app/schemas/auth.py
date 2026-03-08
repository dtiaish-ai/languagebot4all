# ── auth.py ────────────────────────────────────────────────────────────────────
from pydantic import BaseModel, EmailStr
from typing import Optional


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TelegramLinkRequest(BaseModel):
    telegram_id: int
    telegram_username: Optional[str] = None
    # These fields are used only for bot-initiated registration
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
