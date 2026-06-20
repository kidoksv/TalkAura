from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.settings import get_settings
from backend.models.auth import RefreshToken
from backend.models.user import LoginProvider, User, UserProfile
from backend.services.security import create_access_token, hash_password, random_token, sha256, verify_password


class AuthError(Exception):
    pass


async def register_user(db: AsyncSession, email: str, password: str, nickname: str | None) -> User:
    exists = await db.scalar(select(User).where(User.email == email))
    if exists:
        raise AuthError("email_already_registered")
    user = User(email=email, password_hash=hash_password(password), is_verified=False)
    db.add(user)
    await db.flush()
    db.add(UserProfile(user_id=user.id, nickname=nickname or email.split("@")[0]))
    await db.commit()
    await db.refresh(user, ["profile"])
    return user


async def authenticate_user(db: AsyncSession, email: str, password: str) -> User:
    user = await db.scalar(select(User).where(User.email == email))
    if not user or not verify_password(password, user.password_hash):
        raise AuthError("invalid_credentials")
    if not user.is_active:
        raise AuthError("user_disabled")
    return user


async def oauth_login(db: AsyncSession, email: str, provider: LoginProvider, subject: str) -> User:
    user = await db.scalar(select(User).where(User.email == email))
    if user is None:
        user = User(email=email, provider=provider, provider_subject=subject, is_verified=True)
        db.add(user)
        await db.flush()
        db.add(UserProfile(user_id=user.id, nickname=email.split("@")[0]))
    else:
        user.provider = provider
        user.provider_subject = subject
        user.is_verified = True
    await db.commit()
    await db.refresh(user, ["profile"])
    return user


async def issue_tokens(db: AsyncSession, user: User) -> dict:
    refresh = random_token()
    settings = get_settings()
    db.add(RefreshToken(
        user_id=user.id,
        token_hash=sha256(refresh),
        expires_at=datetime.now(timezone.utc) + timedelta(days=settings.refresh_token_days),
    ))
    await db.commit()
    return {"access_token": create_access_token(str(user.id), user.is_admin), "refresh_token": refresh, "token_type": "bearer"}
