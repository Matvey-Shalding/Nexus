import hashlib
import secrets
from datetime import UTC, datetime, timedelta
from typing import Any

from app.core.config import settings
from app.core.error import (
    AuthError,
    DuplicateEmailError,
)
from app.core.security import bcrypt_context
from app.modules.auth.models import RefreshToken
from app.modules.auth.repository import RefreshTokenRepository
from app.modules.settings.models import Settings
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import CreateUserRequest
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession


class AuthService:
    def __init__(
        self,
        user_repository: UserRepository,
        refresh_token_repository: RefreshTokenRepository,
        db: AsyncSession,
    ) -> None:
        self.user_repository = user_repository
        self.refresh_token_repository = refresh_token_repository
        self.db = db

    async def register(
        self,
        create_user_request: CreateUserRequest,
    ) -> User:
        user = await self.user_repository.get_user_by_email(
            email=create_user_request.email
        )

        if user:
            raise DuplicateEmailError()

        hashed_password = bcrypt_context.hash(create_user_request.password)

        user = User(
            name=create_user_request.name,
            hashed_password=hashed_password,
            email=create_user_request.email,
            settings=Settings(),
        )

        self.user_repository.add_user(user)

        await self.db.commit()

        await self.db.refresh(user)

        return user

    async def authenticate_user(
        self,
        email: str,
        password: str,
    ) -> User | None:
        user = await self.user_repository.get_user_by_email(email=email)

        if not user:
            return None

        is_same: bool = bcrypt_context.verify(password, user.hashed_password)

        return user if is_same else None

    async def get_user_by_token(
        self,
        token: str,
    ) -> User | None:
        try:
            payload = jwt.decode(
                token,
                settings.AUTH_SECRET_KEY,
                algorithms=[settings.AUTH_ALGORITHM],
            )

            user_id: int | None = payload.get("id")

            if user_id is None:
                raise AuthError()
        except JWTError:
            raise AuthError()

        return await self.user_repository.get_user_by_id(id=user_id)

    def hash_token(self, refresh_token: str) -> str:
        return hashlib.sha256(refresh_token.encode("utf-8")).hexdigest()

    async def create_session(
        self,
        user: User,
    ) -> tuple[str, str]:
        refresh_token = secrets.token_urlsafe(64)

        refresh_token_hashed = self.hash_token(refresh_token)

        await self.refresh_token_repository.delete_by_user_id(user.id)

        expires_at = datetime.now(UTC) + timedelta(
            seconds=settings.REFRESH_TOKEN_EXPIRE_SECONDS
        )

        token_model: RefreshToken = RefreshToken(
            user_id=user.id, expires_at=expires_at, token_hash=refresh_token_hashed
        )

        self.refresh_token_repository.insert(token_model)

        access_token = self.create_access_token(user_id=user.id)

        await self.db.commit()

        return access_token, refresh_token

    def create_access_token(self, user_id: int) -> str:
        encode: dict[str, Any] = {"id": user_id}

        expires = datetime.now(UTC) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINS
        )

        encode.update({"exp": expires})

        return jwt.encode(
            encode, settings.AUTH_SECRET_KEY, algorithm=settings.AUTH_ALGORITHM
        )

    async def refresh(
        self,
        refresh_token: str,
    ) -> str:
        refresh_token_hashed = self.hash_token(refresh_token)

        db_token = await self.refresh_token_repository.get_by_token(
            refresh_token_hashed
        )

        if not db_token:
            raise AuthError()

        if db_token.expires_at < datetime.now(UTC):
            await self.refresh_token_repository.delete_by_user_id(db_token.user_id)

            await self.db.commit()

            raise AuthError()

        return self.create_access_token(user_id=db_token.user_id)

    async def logout(self, refresh_token: str) -> None:
        hashed_token = self.hash_token(refresh_token)

        await self.refresh_token_repository.delete_by_token(hashed_token)

        await self.db.commit()
