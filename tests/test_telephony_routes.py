# tests/test_telephony_routes.py
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings

client = TestClient(app)

def test_twilio_webhook():
    response = client.post("/incoming-call")
    
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/xml"
    
    expected_host = settings.SERVER_URL or "localhost:8000"
    assert f'<Stream url="wss://{expected_host}/ws" />' in response.text