from fastapi import APIRouter, Request
from fastapi.responses import Response
from app.core.config import settings

router = APIRouter()

@router.post("/incoming-call")
async def handle_incoming_call(request: Request):
    """
    Twilio Webhook: Returns TwiML instructing Twilio to connect the call audio 
    via a WebSocket stream to our backend.
    """
    # Use the configured SERVER_URL (e.g., ngrok) or fallback to the request host
    server_url = settings.SERVER_URL or request.headers.get("host")
    server_url = server_url.replace("https://", "").replace("http://", "")
    
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Connect>
        <Stream url="wss://{server_url}/ws" />
    </Connect>
</Response>"""
    
    return Response(content=twiml, media_type="application/xml")