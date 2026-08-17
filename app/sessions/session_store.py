# app/sessions/session_store.py
import json
import os
from typing import Optional

class SessionStore:
    def __init__(self, storage_dir: str = "storage/transcripts"):
        self.storage_dir = storage_dir

    def get_session(self, session_id: str) -> Optional[dict]:
        file_path = os.path.join(self.storage_dir, f"session_{session_id}.json")
        if not os.path.exists(file_path):
            return None
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)