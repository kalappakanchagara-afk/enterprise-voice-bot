# app/telephony/stream_handler.py
from pipecat.serializers.twilio import TwilioFrameSerializer

def get_twilio_serializer(stream_sid: str = "") -> TwilioFrameSerializer:
    """
    Returns the configured Twilio frame serializer to handle raw audio bytes.
    """
    return TwilioFrameSerializer(stream_sid=stream_sid)