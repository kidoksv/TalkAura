import enum
import uuid
from sqlalchemy import Boolean, Enum, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.models.base import Base, TimestampMixin, UUIDMixin


class UserPlan(str, enum.Enum):
    free = "free"
    premium = "premium"
    enterprise = "enterprise"


class LoginProvider(str, enum.Enum):
    email = "email"
    google = "google"
    apple = "apple"


class User(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str | None] = mapped_column(String(255))
    avatar: Mapped[str | None] = mapped_column(Text)
    plan: Mapped[UserPlan] = mapped_column(Enum(UserPlan), default=UserPlan.free)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)
    provider: Mapped[LoginProvider] = mapped_column(Enum(LoginProvider), default=LoginProvider.email)
    provider_subject: Mapped[str | None] = mapped_column(String(255))
    profile: Mapped["UserProfile"] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan", lazy="selectin")


class UserProfile(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "user_profiles"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    nickname: Mapped[str | None] = mapped_column(String(100))
    source_language: Mapped[str] = mapped_column(String(16), default="auto")
    target_language: Mapped[str] = mapped_column(String(16), default="en")
    voice_gender: Mapped[str] = mapped_column(String(16), default="female")
    user: Mapped[User] = relationship(back_populates="profile")
