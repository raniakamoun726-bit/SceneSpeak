"""
speech_adapter.py - connects the server to the text-to-speech module.

The speech module is speech/tts.py (Gemini TTS). It provides:

    synthesize(text, voice=None)  ->  (audio_bytes, mime_type)
    VOICES, DEFAULT_VOICE, is_ready()

When the module is missing, or no API key is set, is_connected() is False
and the frontend uses the device's built-in voice instead.
"""

try:
    from speech import tts
except ImportError:
    tts = None


def is_connected():
    """True when server-side speech can be used right now."""
    return tts is not None and (not hasattr(tts, "is_ready") or tts.is_ready())


def voices():
    """The voices the user can choose from, and the default one."""
    if not is_connected():
        return [], None
    return list(getattr(tts, "VOICES", [])), getattr(tts, "DEFAULT_VOICE", None)


def speak(text, voice=None):
    """Return (audio_bytes, mime_type), or None when speech is not connected.
    Raises RuntimeError if the speech service fails."""
    if not is_connected():
        return None
    # Keep provider details inside speech/tts.py; the server only needs audio
    # bytes and a MIME type to return to the browser.
    return tts.synthesize(text, voice)
