from pydantic import BaseModel


class TtsRequest(BaseModel):
    text: str
    language: str = "en"
    gender: str = "female"
    provider: str = "elevenlabs"


class TtsResponse(BaseModel):
    audio_url: str
    cached: bool


class OcrResponse(BaseModel):
    recognized_text: str
    translated_text: str
    source_lang: str
    target_lang: str
