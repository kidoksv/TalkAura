import asyncio
import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from backend.services.stt_service import DeepgramRealtimeClient
from backend.services.translation_service import translate

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/voice")
async def voice_translate(websocket: WebSocket):
    await websocket.accept()
    params = websocket.query_params
    source_lang = params.get("source_lang", "multi")
    target_lang = params.get("target_lang", "en")
    stt = DeepgramRealtimeClient(language=source_lang)
    await stt.connect()

    async def receive_audio():
        while True:
            message = await websocket.receive()
            if "bytes" in message:
                await stt.send_audio(message["bytes"])
            elif "text" in message:
                data = json.loads(message["text"])
                if data.get("type") == "text":
                    result = await translate(data["text"], data.get("source_lang", "auto"), target_lang)
                    await websocket.send_json({"type": "translation", **result.__dict__})

    async def send_transcripts():
        while True:
            text = await stt.receive_text()
            if text:
                await websocket.send_json({"type": "transcript", "text": text})
                result = await translate(text, source_lang if source_lang != "multi" else "auto", target_lang)
                await websocket.send_json({"type": "translation", **result.__dict__})
            else:
                await asyncio.sleep(0.05)

    try:
        if stt.ws:
            await asyncio.gather(receive_audio(), send_transcripts())
        else:
            await receive_audio()
    except WebSocketDisconnect:
        await stt.close()


@router.websocket("/ws/conversation")
async def conversation(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            speaker = data.get("speaker", "A")
            text = data.get("text", "")
            source_lang = data.get("source_lang", "auto")
            target_lang = data.get("target_lang", "en")
            result = await translate(text, source_lang, target_lang)
            await websocket.send_json({"type": "conversation_message", "speaker": speaker, **result.__dict__})
    except WebSocketDisconnect:
        return
