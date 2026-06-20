import cv2
import numpy as np
import pytesseract
from fastapi import UploadFile
from backend.services.translation_service import translate


async def recognize_and_translate(file: UploadFile, source_lang: str, target_lang: str) -> dict:
    data = await file.read()
    np_arr = np.frombuffer(data, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("invalid_image")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
    lang_map = {"zh": "chi_sim", "en": "eng", "ja": "jpn", "ko": "kor"}
    tess_lang = lang_map.get(source_lang, "eng")
    text = pytesseract.image_to_string(gray, lang=tess_lang).strip()
    result = await translate(text or "", source_lang, target_lang)
    return {"recognized_text": text, "translated_text": result.translated_text, "source_lang": source_lang, "target_lang": target_lang}
