import uuid
from datetime import datetime
from pydantic import BaseModel, Field


class TranslateRequest(BaseModel):
    text: str = Field(min_length=1)
    source_lang: str = "auto"
    target_lang: str
    provider: str = "openai"


class TranslateResponse(BaseModel):
    source_text: str
    translated_text: str
    source_lang: str
    target_lang: str
    latency_ms: int
    char_count: int
    tokens: int


class HistoryOut(TranslateResponse):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True


class FavoriteCreate(BaseModel):
    history_id: uuid.UUID | None = None
    source_text: str
    translated_text: str
    category_id: uuid.UUID | None = None
    tags: list[str] = []


class FavoriteOut(FavoriteCreate):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
