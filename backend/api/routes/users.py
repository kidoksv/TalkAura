from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.database import get_db
from backend.models.user import User
from backend.schemas.user import ProfileUpdate, UserOut
from backend.services.dependencies import current_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(current_user)):
    return user


@router.patch("/me", response_model=UserOut)
async def update_me(payload: ProfileUpdate, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    if payload.nickname is not None:
        user.profile.nickname = payload.nickname
    if payload.source_language is not None:
        user.profile.source_language = payload.source_language
    if payload.target_language is not None:
        user.profile.target_language = payload.target_language
    if payload.voice_gender is not None:
        user.profile.voice_gender = payload.voice_gender
    await db.commit()
    await db.refresh(user, ["profile"])
    return user
