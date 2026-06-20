from datetime import datetime, timezone
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.billing import UsageLog
from backend.models.user import User, UserPlan


class UsageLimitExceeded(Exception):
    pass


async def assert_translation_allowed(db: AsyncSession, user: User) -> None:
    if user.plan in (UserPlan.premium, UserPlan.enterprise):
        return
    today = datetime.now(timezone.utc).date()
    count = await db.scalar(
        select(func.coalesce(func.sum(UsageLog.units), 0)).where(
            UsageLog.user_id == user.id,
            UsageLog.feature == "translation",
            func.date(UsageLog.created_at) == today,
        )
    )
    if count >= 100:
        raise UsageLimitExceeded("free_daily_limit_reached")


async def log_usage(db: AsyncSession, user: User | None, feature: str, units: int = 1, tokens: int = 0, metadata: dict | None = None) -> None:
    db.add(UsageLog(user_id=user.id if user else None, feature=feature, units=units, tokens=tokens, metadata_json=metadata or {}))
