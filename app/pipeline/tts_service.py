# app/pipeline/tts_service.py
from pipecat.services.openai.tts import OpenAITTSService
from app.core.config import settings

def get_tts_service() -> OpenAITTSService:
    # OpenAI TTS 'alloy' natively handles multilingual synthesis
    return OpenAITTSService(
        api_key=settings.OPENAI_API_KEY, 
        voice="alloy"
    )