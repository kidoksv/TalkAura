import uuid
from datetime import datetime
from pydantic import BaseModel, EmailStr


class ProfileOut(BaseModel):
    nickname: str | None
    source_language: str
    target_language: str
    voice_gender: str

    class Config:
        from_attributes = True


class UserOut(BaseModel):
    id: uuid.UUID
    email: EmailStr
    avatar: str | None
    plan: str
    is_verified: bool
    created_at: datetime
    profile: ProfileOut | None = None

    class Config:
        from_attributes = True


class ProfileUpdate(BaseModel):
    nickname: str | None = None
    source_language: str | None = None
    target_language: str | None = None
    voice_gender: str | None = None
