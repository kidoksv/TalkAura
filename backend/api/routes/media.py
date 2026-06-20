from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.database import get_db
from backend.models.media import OcrJob
from backend.models.user import User
from backend.schemas.media import OcrResponse, TtsRequest, TtsResponse
from backend.services.dependencies import current_user
from backend.services.ocr_service import recognize_and_translate
from backend.services.tts_service import MEDIA_DIR, generate_audio

router = APIRouter(prefix="/media", tags=["media"])


@router.post("/tts", response_model=TtsResponse)
async def tts(payload: TtsRequest, user: User = Depends(current_user)):
    audio_url, cached = await generate_audio(payload.text, payload.language, payload.gender, payload.provider)
    return TtsResponse(audio_url=audio_url, cached=cached)


@router.get("/{filename}")
async def get_media(filename: str):
    path = MEDIA_DIR / filename
    if not path.exists():
        raise HTTPException(status_code=404, detail="not_found")
    return FileResponse(path)


@router.post("/ocr", response_model=OcrResponse)
async def ocr(file: UploadFile = File(...), source_lang: str = "en", target_lang: str = "zh", user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    try:
        result = await recognize_and_translate(file, source_lang, target_lang)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    db.add(OcrJob(user_id=user.id, **result))
    await db.commit()
    return result
