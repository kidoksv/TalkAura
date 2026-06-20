from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.database import get_db
from backend.models.billing import UsageLog
from backend.models.translation import TranslationHistory
from backend.models.user import User
from backend.services.dependencies import current_admin

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(current_admin)])


@router.get("/stats")
async def stats(db: AsyncSession = Depends(get_db)):
    users = await db.scalar(select(func.count(User.id)))
    translations = await db.scalar(select(func.count(TranslationHistory.id)))
    tokens = await db.scalar(select(func.coalesce(func.sum(UsageLog.tokens), 0)))
    return {"users": users, "translations": translations, "tokens": tokens, "revenue_cents": 0}


@router.get("/users")
async def users(db: AsyncSession = Depends(get_db)):
    rows = (await db.scalars(select(User).order_by(User.created_at.desc()).limit(500))).all()
    return [{"id": str(u.id), "email": u.email, "plan": u.plan, "is_active": u.is_active, "created_at": u.created_at} for u in rows]
