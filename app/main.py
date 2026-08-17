# app/main.py
from fastapi import FastAPI, WebSocket
from app.telephony.twilio_router import router as twilio_router
from app.pipeline.voice_pipeline import run_voice_pipeline

app = FastAPI(
    title="Multilingual Insurance Voice Bot",
    description="Real-time Twilio voice bot for motor insurance with auto-language switching."
)

app.include_router(twilio_router)

@app.get("/")
def health_check():
    return {"status": "ok", "service": "enterprise-voice-bot active"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await run_voice_pipeline(websocket)