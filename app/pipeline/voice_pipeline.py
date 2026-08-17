# app/pipeline/voice_pipeline.py
import uuid
from pipecat.pipeline.pipeline import Pipeline
from pipecat.pipeline.task import PipelineParams, PipelineTask
from pipecat.pipeline.runner import PipelineRunner
from pipecat.services.deepgram.stt import DeepgramSTTService
from pipecat.services.openai.llm import OpenAILLMService
from pipecat.services.openai.tts import OpenAITTSService
from pipecat.transports.websocket.fastapi import FastAPIWebsocketTransport, FastAPIWebsocketParams
from pipecat.serializers.twilio import TwilioFrameSerializer

from app.core.config import settings
from app.domain.prompts import MOTOR_INSURANCE_PROMPT
from app.sessions.session_logger import SessionLogger

async def run_voice_pipeline(websocket):
    session_id = str(uuid.uuid4())[:8]

    # 1. Twilio Transport Configuration (Updated for Pipecat 1.7)
    transport = FastAPIWebsocketTransport(
        websocket=websocket,
        params=FastAPIWebsocketParams(
            audio_out_enabled=True,
            audio_in_enabled=True,
            add_wav_header=False,
            serializer=TwilioFrameSerializer(stream_sid="")
        )
    )

    # 2. Multilingual AI Services Setup
    stt = DeepgramSTTService(
        api_key=settings.DEEPGRAM_API_KEY,
        model="nova-2-general",
        language="multi"
    )

    llm = OpenAILLMService(
        api_key=settings.OPENAI_API_KEY,
        model="gpt-4o"
    )

    tts = OpenAITTSService(
        api_key=settings.OPENAI_API_KEY,
        voice="alloy"
    )

    logger = SessionLogger(session_id=session_id)

    # 3. Build Audio Pipeline Graph
    pipeline = Pipeline([
        transport.input(),
        stt,
        logger,
        llm,
        tts,
        transport.output()
    ])

    task = PipelineTask(pipeline, PipelineParams(allow_interruptions=True))
    context = llm.create_context([{"role": "system", "content": MOTOR_INSURANCE_PROMPT}])

    @transport.event_handler("on_client_connected")
    async def on_client_connected(transport, client):
        messages = context.get_messages()
        messages.append({"role": "user", "content": "Hello."})
        await task.queue_frames([llm.create_context_frame(messages)])

    runner = PipelineRunner()
    await runner.run(task)