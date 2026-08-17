# app/pipeline/llm_service.py
from pipecat.services.openai.llm import OpenAILLMService
from app.core.config import settings

def get_llm_service() -> OpenAILLMService:
    return OpenAILLMService(
        api_key=settings.OPENAI_API_KEY, 
        model="gpt-4o"
    )