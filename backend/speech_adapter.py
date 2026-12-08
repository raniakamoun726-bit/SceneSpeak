"""
speech_adapter.py - connects the server to the text-to-speech module.

Speech is Anis's part (see CONTRIBUTIONS.md). The interface this adapter
expects, still to be confirmed with Anis, is a file speech/tts.py with:

    synthesize(text)  ->  (audio_bytes, mime_type)     e.g. (b"...", "audio/mpeg")

When that file exists, POST /api/speak returns the audio from it.
Until then the frontend uses the browser's built-in voice, so reading
aloud already works in the prototype.
"""

try:
    from speech.tts import synthesize  # added by the speech module later
except ImportError:
    synthesize = None


def is_connected():
    """True when server-side speech is available."""
    return synthesize is not None


def speak(text):
    """Return (audio_bytes, mime_type), or None when speech is not connected."""
    if synthesize is None:
        return None
    return synthesize(text)
