from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.auth import (
    RegisterRequest, LoginRequest, TokenResponse, TelegramLinkRequest
)
from app.services.auth_service import AuthService
from app.core.dependencies import get_db, get_current_user
from app.db.models.models import User

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """Register a new user account."""
    service = AuthService(db)
    return await service.register(payload)


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Authenticate and receive a JWT token."""
    service = AuthService(db)
    return await service.login(payload)


@router.post("/telegram-link", status_code=status.HTTP_200_OK)
async def link_telegram(
    payload: TelegramLinkRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Link an existing account to a Telegram user ID."""
    service = AuthService(db)
    return await service.link_telegram(current_user, payload)


@router.post("/telegram-register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def telegram_register(payload: TelegramLinkRequest, db: AsyncSession = Depends(get_db)):
    """Register a new account initiated from the Telegram bot."""
    service = AuthService(db)
    return await service.telegram_register(payload)
