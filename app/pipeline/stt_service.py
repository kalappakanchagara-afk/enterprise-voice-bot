# app/pipeline/stt_service.py
from pipecat.services.deepgram.stt import DeepgramSTTService
from app.core.config import settings

def get_stt_service() -> DeepgramSTTService:
    # Deepgram's multi-language setting enables auto-detection seamlessly
    return DeepgramSTTService(
        api_key=settings.DEEPGRAM_API_KEY,
        model="nova-2-general",
        language="multi"
    )