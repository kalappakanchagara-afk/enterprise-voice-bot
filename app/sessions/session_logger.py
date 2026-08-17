# app/sessions/session_logger.py
import json
import os
from datetime import datetime
from pipecat.frames.frames import EndFrame, TextFrame, TranscriptionFrame
from pipecat.processors.frame_processor import FrameProcessor, FrameDirection

class SessionLogger(FrameProcessor):
    def __init__(self, session_id: str, storage_dir: str = "storage/transcripts"):
        super().__init__()
        self.session_id = session_id
        self.storage_dir = storage_dir
        self.transcript = []
        os.makedirs(self.storage_dir, exist_ok=True)

    async def process_frame(self, frame, direction=FrameDirection.DOWNSTREAM):
        if isinstance(frame, TranscriptionFrame):
            self.transcript.append({
                "timestamp": datetime.utcnow().isoformat(),
                "role": "user",
                "text": frame.text
            })
        elif isinstance(frame, TextFrame):
            text = frame.text
            self.transcript.append({
                "timestamp": datetime.utcnow().isoformat(),
                "role": "bot",
                "text": text
            })
            
            # Automatically finish call when domain prompt signals completion
            if "[SESSION_COMPLETE]" in text:
                self._save_session_record()
                await self.push_frame(EndFrame())

        await self.push_frame(frame, direction)

    def _save_session_record(self):
        filename = os.path.join(self.storage_dir, f"session_{self.session_id}.json")
        payload = {
            "session_id": self.session_id,
            "created_at": datetime.utcnow().isoformat(),
            "transcript": self.transcript
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
        print(f"[SessionLogger] Transcript saved successfully to {filename}")