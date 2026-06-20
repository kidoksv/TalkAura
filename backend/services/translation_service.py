import time
from dataclasses import dataclass
import httpx
from openai import AsyncOpenAI
from backend.config.settings import get_settings

SUPPORTED_LANGUAGES = {
    "auto": "Auto Detect",
    "zh": "Chinese",
    "en": "English",
    "ja": "Japanese",
    "ko": "Korean",
    "ru": "Russian",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "ar": "Arabic",
}


@dataclass
class TranslationResult:
    source_text: str
    translated_text: str
    source_lang: str
    target_lang: str
    latency_ms: int
    char_count: int
    tokens: int


class BaseTranslator:
    async def translate(self, text: str, source_lang: str, target_lang: str) -> TranslationResult:
        raise NotImplementedError


class OpenAITranslator(BaseTranslator):
    async def translate(self, text: str, source_lang: str, target_lang: str) -> TranslationResult:
        settings = get_settings()
        started = time.perf_counter()
        if not settings.openai_api_key:
            translated = f"[demo {target_lang}] {text}"
            return TranslationResult(text, translated, source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), 0)
        client = AsyncOpenAI(api_key=settings.openai_api_key)
        source_name = SUPPORTED_LANGUAGES.get(source_lang, source_lang)
        target_name = SUPPORTED_LANGUAGES.get(target_lang, target_lang)
        response = await client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "You are a low-latency professional translation engine. Return only the translation."},
                {"role": "user", "content": f"Translate from {source_name} to {target_name}:\n{text}"},
            ],
            temperature=0.1,
        )
        translated = response.choices[0].message.content or ""
        tokens = response.usage.total_tokens if response.usage else 0
        return TranslationResult(text, translated.strip(), source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), tokens)


class GeminiTranslator(BaseTranslator):
    async def translate(self, text: str, source_lang: str, target_lang: str) -> TranslationResult:
        settings = get_settings()
        started = time.perf_counter()
        if not settings.gemini_api_key:
            return TranslationResult(text, f"[gemini-demo {target_lang}] {text}", source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), 0)
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={settings.gemini_api_key}"
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.post(url, json={"contents": [{"parts": [{"text": f"Translate to {target_lang}. Return only translation:\n{text}"}]}]})
            r.raise_for_status()
            data = r.json()
        translated = data["candidates"][0]["content"]["parts"][0]["text"]
        return TranslationResult(text, translated.strip(), source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), 0)


class ClaudeTranslator(BaseTranslator):
    async def translate(self, text: str, source_lang: str, target_lang: str) -> TranslationResult:
        settings = get_settings()
        started = time.perf_counter()
        if not settings.claude_api_key:
            return TranslationResult(text, f"[claude-demo {target_lang}] {text}", source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), 0)
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers={"x-api-key": settings.claude_api_key, "anthropic-version": "2023-06-01"},
                json={"model": "claude-3-5-haiku-latest", "max_tokens": 1200, "messages": [{"role": "user", "content": f"Translate to {target_lang}. Return only translation:\n{text}"}]},
            )
            r.raise_for_status()
            data = r.json()
        translated = data["content"][0]["text"]
        return TranslationResult(text, translated.strip(), source_lang, target_lang, int((time.perf_counter() - started) * 1000), len(text), 0)


def get_translator(provider: str = "openai") -> BaseTranslator:
    if provider == "gemini":
        return GeminiTranslator()
    if provider == "claude":
        return ClaudeTranslator()
    return OpenAITranslator()


async def translate(text: str, source_lang: str, target_lang: str, provider: str = "openai") -> TranslationResult:
    return await get_translator(provider).translate(text, source_lang, target_lang)
