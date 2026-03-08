from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password, create_access_token
from app.db.models.models import User
from app.schemas.auth import RegisterRequest, LoginRequest, TelegramLinkRequest, TokenResponse


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def register(self, payload: RegisterRequest) -> TokenResponse:
        existing = await self.db.execute(select(User).where(User.email == payload.email))
        if existing.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

        user = User(
            email=payload.email,
            hashed_password=hash_password(payload.password),
            full_name=payload.full_name,
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        token = create_access_token(str(user.id))
        return TokenResponse(access_token=token)

    async def login(self, payload: LoginRequest) -> TokenResponse:
        result = await self.db.execute(select(User).where(User.email == payload.email))
        user = result.scalar_one_or_none()

        if not user or not verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        token = create_access_token(str(user.id))
        return TokenResponse(access_token=token)

    async def link_telegram(self, user: User, payload: TelegramLinkRequest):
        # Check if telegram_id is already used by another account
        result = await self.db.execute(select(User).where(User.telegram_id == payload.telegram_id))
        existing = result.scalar_one_or_none()
        if existing and existing.id != user.id:
            raise HTTPException(status_code=400, detail="Telegram account already linked to another user")

        user.telegram_id = payload.telegram_id
        user.telegram_username = payload.telegram_username
        await self.db.commit()
        return {"detail": "Telegram account linked successfully"}

    async def telegram_register(self, payload: TelegramLinkRequest) -> TokenResponse:
        """Create a new user account from a Telegram bot registration flow."""
        if not payload.email:
            raise HTTPException(status_code=400, detail="Email is required for registration")

        existing = await self.db.execute(select(User).where(User.email == payload.email))
        if existing.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="Email already registered")

        import secrets
        user = User(
            email=payload.email,
            hashed_password=hash_password(secrets.token_urlsafe(20)),  # random pw – user sets later
            full_name=payload.full_name,
            telegram_id=payload.telegram_id,
            telegram_username=payload.telegram_username,
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        token = create_access_token(str(user.id))
        return TokenResponse(access_token=token)
