"""app.api
A tiny FastAPI-based server exposing a friendly REST endpoint and a WebSocket stub.

Endpoints:
- POST /process_offline/ : accepts form-data files 'mixture' and 'target' and returns JSON.
- WebSocket /ws/stream/ : a simple echo/acknowledge WebSocket for streaming demos.
"""
from fastapi import FastAPI, UploadFile, File, WebSocket, WebSocketDisconnect
import asyncio
from .audio_io import load_audio
from .diarizer import process_offline

app = FastAPI(title='Target Speaker Diarization - Humanized Scaffold')

@app.post('/process_offline/')
async def process_offline_endpoint(mixture: UploadFile = File(...), target: UploadFile = File(...)):
    """Process uploaded mixture and target audio files and return diarization JSON.

    This endpoint runs the offline pipeline in a background thread so the server stays responsive.
    For heavy model integrations you might want to run those models in a dedicated worker process.
    """
    mixture_bytes = await mixture.read()
    target_bytes = await target.read()
    mix, sr = load_audio(mixture_bytes)
    target_audio, tsr = load_audio(target_bytes)
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, process_offline, mix, sr, target_audio, tsr)
    return {'segments': result}

@app.websocket('/ws/stream/')
async def websocket_stream(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            data = await ws.receive_text()
            # In a real implementation we would expect base64 frames or raw bytes.
            await ws.send_json({'event': 'ack', 'received_text_len': len(data)})
    except WebSocketDisconnect:
        return
