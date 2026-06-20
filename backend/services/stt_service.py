import json
import websockets
from backend.config.settings import get_settings


class DeepgramRealtimeClient:
    def __init__(self, language: str = "multi"):
        self.language = language
        self.ws = None

    async def connect(self):
        settings = get_settings()
        if not settings.deepgram_api_key:
            return None
        url = f"wss://api.deepgram.com/v1/listen?model=nova-2&language={self.language}&interim_results=true&smart_format=true"
        self.ws = await websockets.connect(url, extra_headers={"Authorization": f"Token {settings.deepgram_api_key}"})
        return self.ws

    async def send_audio(self, data: bytes) -> None:
        if self.ws:
            await self.ws.send(data)

    async def receive_text(self) -> str | None:
        if not self.ws:
            return None
        message = json.loads(await self.ws.recv())
        if not message.get("is_final"):
            return None
        alternatives = message.get("channel", {}).get("alternatives", [])
        if not alternatives:
            return None
        return alternatives[0].get("transcript") or None

    async def close(self) -> None:
        if self.ws:
            await self.ws.close()
