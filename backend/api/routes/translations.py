import csv
import io
import pandas as pd
from fastapi import APIRouter, Depends, HTTPException, Response
from reportlab.pdfgen import canvas
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.config.database import get_db
from backend.models.translation import Favorite, TranslationHistory
from backend.models.user import User
from backend.schemas.translation import FavoriteCreate, FavoriteOut, HistoryOut, TranslateRequest, TranslateResponse
from backend.services.dependencies import current_user
from backend.services.translation_service import translate
from backend.services.usage_service import UsageLimitExceeded, assert_translation_allowed, log_usage

router = APIRouter(prefix="/translations", tags=["translations"])


@router.post("", response_model=TranslateResponse)
async def create_translation(payload: TranslateRequest, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    try:
        await assert_translation_allowed(db, user)
    except UsageLimitExceeded as exc:
        raise HTTPException(status_code=429, detail=str(exc))
    result = await translate(payload.text, payload.source_lang, payload.target_lang, payload.provider)
    history = TranslationHistory(
        user_id=user.id,
        source_text=result.source_text,
        translated_text=result.translated_text,
        source_lang=result.source_lang,
        target_lang=result.target_lang,
        latency_ms=result.latency_ms,
        char_count=result.char_count,
        tokens=result.tokens,
    )
    db.add(history)
    await log_usage(db, user, "translation", tokens=result.tokens, metadata={"target_lang": payload.target_lang})
    await db.commit()
    return TranslateResponse(**result.__dict__)


@router.get("/history", response_model=list[HistoryOut])
async def history(source_lang: str | None = None, target_lang: str | None = None, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    stmt = select(TranslationHistory).where(TranslationHistory.user_id == user.id).order_by(TranslationHistory.created_at.desc()).limit(200)
    if source_lang:
        stmt = stmt.where(TranslationHistory.source_lang == source_lang)
    if target_lang:
        stmt = stmt.where(TranslationHistory.target_lang == target_lang)
    return (await db.scalars(stmt)).all()


@router.delete("/history/{history_id}")
async def delete_history(history_id: str, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    await db.execute(delete(TranslationHistory).where(TranslationHistory.id == history_id, TranslationHistory.user_id == user.id))
    await db.commit()
    return {"ok": True}


@router.get("/history/export.csv")
async def export_history_csv(user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    rows = (await db.scalars(select(TranslationHistory).where(TranslationHistory.user_id == user.id))).all()
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "source_text", "translated_text", "source_lang", "target_lang", "tokens", "created_at"])
    for row in rows:
        writer.writerow([row.id, row.source_text, row.translated_text, row.source_lang, row.target_lang, row.tokens, row.created_at])
    return Response(buffer.getvalue(), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=translation_history.csv"})


@router.get("/history/export.xlsx")
async def export_history_xlsx(user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    rows = (await db.scalars(select(TranslationHistory).where(TranslationHistory.user_id == user.id))).all()
    data = [{
        "id": str(row.id),
        "source_text": row.source_text,
        "translated_text": row.translated_text,
        "source_lang": row.source_lang,
        "target_lang": row.target_lang,
        "tokens": row.tokens,
        "created_at": row.created_at.isoformat(),
    } for row in rows]
    buffer = io.BytesIO()
    pd.DataFrame(data).to_excel(buffer, index=False)
    return Response(buffer.getvalue(), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=translation_history.xlsx"})


@router.get("/history/export.pdf")
async def export_history_pdf(user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    rows = (await db.scalars(select(TranslationHistory).where(TranslationHistory.user_id == user.id).limit(200))).all()
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer)
    pdf.setTitle("Translation History")
    y = 800
    pdf.drawString(40, y, "AI Translator - Translation History")
    y -= 30
    for row in rows:
        line = f"{row.created_at:%Y-%m-%d %H:%M} [{row.source_lang}->{row.target_lang}] {row.source_text[:40]} => {row.translated_text[:40]}"
        pdf.drawString(40, y, line)
        y -= 18
        if y < 40:
            pdf.showPage()
            y = 800
    pdf.save()
    return Response(buffer.getvalue(), media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=translation_history.pdf"})


@router.post("/favorites", response_model=FavoriteOut)
async def add_favorite(payload: FavoriteCreate, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    fav = Favorite(user_id=user.id, **payload.model_dump())
    db.add(fav)
    await db.commit()
    await db.refresh(fav)
    return fav


@router.get("/favorites", response_model=list[FavoriteOut])
async def favorites(q: str | None = None, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)):
    stmt = select(Favorite).where(Favorite.user_id == user.id).order_by(Favorite.created_at.desc())
    if q:
        stmt = stmt.where(Favorite.source_text.ilike(f"%{q}%") | Favorite.translated_text.ilike(f"%{q}%"))
    return (await db.scalars(stmt)).all()
