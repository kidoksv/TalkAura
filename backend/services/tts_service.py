import base64
from hashlib import sha256
from pathlib import Path
import httpx
from backend.config.redis_client import get_redis
from backend.config.settings import get_settings

MEDIA_DIR = Path("/tmp/ai-translator-media")
MEDIA_DIR.mkdir(parents=True, exist_ok=True)


async def generate_audio(text: str, language: str, gender: str = "female", provider: str = "elevenlabs") -> tuple[str, bool]:
    cache_key = f"tts:{provider}:{language}:{gender}:{sha256(text.encode()).hexdigest()}"
    redis = get_redis()
    cached = await redis.get(cache_key)
    if cached:
        return cached, True
    settings = get_settings()
    filename = f"{sha256(cache_key.encode()).hexdigest()}.mp3"
    path = MEDIA_DIR / filename
    if provider == "elevenlabs" and settings.elevenlabs_api_key:
        voice_id = settings.elevenlabs_voice_male if gender == "male" else settings.elevenlabs_voice_female
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
                headers={"xi-api-key": settings.elevenlabs_api_key, "accept": "audio/mpeg"},
                json={"text": text, "model_id": "eleven_multilingual_v2"},
            )
            r.raise_for_status()
            path.write_bytes(r.content)
    else:
        payload = base64.b64decode("SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU4LjQ1LjEwMAAAAAAAAAAAAAAA")
        path.write_bytes(payload)
    url = f"/media/{filename}"
    await redis.set(cache_key, url, ex=60 * 60 * 24 * 30)
    return url, False
