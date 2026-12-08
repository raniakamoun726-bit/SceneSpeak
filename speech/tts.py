"""
tts.py - text-to-speech for SceneSpeak with Gemini TTS (Google AI Studio).

Interface used by backend/speech_adapter.py:

    synthesize(text, voice=None)  ->  (wav_bytes, "audio/wav")
    VOICES, DEFAULT_VOICE

Setup (once):
    Put your Gemini API key in a file called .env in the project folder:
        GEMINI_API_KEY=your-key-here
    .env is in .gitignore, so the key never goes to GitHub.

If no key is set, is_ready() is False and the app keeps using the
device's own voice, so nothing breaks.

Every phrase is saved in speech/cache/ the first time it is spoken, so
repeated phrases play instantly and do not use the free daily quota.
"""

import base64
import hashlib
import io
import json
import os
import pathlib
import re
import urllib.error
import urllib.request
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE_DIR = pathlib.Path(__file__).resolve().parent / "cache"

MODEL = os.environ.get("SCENESPEAK_TTS_MODEL", "gemini-3.8-flash-tts")
VOICES = ["Lumi", "Bodi"]          # Lumi: warm and approachable. Bodi: quiet and calm.
DEFAULT_VOICE = "Lumi"
# Only the phrase is sent. A style instruction in the text is read aloud by
# this model, and it does not accept a separate instruction, so the tone
# comes from the voice itself (Lumi is warm, Bodi is calm).
TIMEOUT_SECONDS = 30
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def _load_env_file():
    """Read KEY=value lines from .env (no extra package needed)."""
    env_file = ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file()


def _api_key():
    return os.environ.get("GEMINI_API_KEY", "").strip()


def is_ready():
    """True when an API key is set."""
    return bool(_api_key())


def _to_wav(pcm, rate):
    """Gemini returns raw 16-bit mono PCM. Wrap it in a WAV header so browsers can play it."""
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(pcm)
    return buffer.getvalue()


def _cache_path(text, voice):
    key = hashlib.sha1(f"{MODEL}|{voice}|{text}".encode("utf-8")).hexdigest()
    return CACHE_DIR / f"{key}.wav"


def synthesize(text, voice=None):
    """Return (wav_bytes, "audio/wav") for the text. Raises RuntimeError on failure."""
    text = " ".join(str(text).split())
    if not text:
        raise RuntimeError("Nothing to say.")
    if not is_ready():
        raise RuntimeError("GEMINI_API_KEY is not set.")
    voice = voice if voice in VOICES else DEFAULT_VOICE

    cached = _cache_path(text, voice)
    if cached.exists():
        return cached.read_bytes(), "audio/wav"

    body = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
        },
    }
    request = urllib.request.Request(
        API_URL.format(model=MODEL),
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": _api_key()},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            data = json.loads(response.read())
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"Gemini TTS error {error.code}: {detail}") from None
    except (urllib.error.URLError, TimeoutError) as error:
        raise RuntimeError(f"Could not reach Gemini TTS: {error}") from None

    try:
        part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):
        raise RuntimeError("Gemini TTS returned no audio.") from None

    pcm = base64.b64decode(part["data"])
    match = re.search(r"rate=(\d+)", part.get("mimeType", ""))
    wav = _to_wav(pcm, int(match.group(1)) if match else 24000)

    CACHE_DIR.mkdir(exist_ok=True)
    cached.write_bytes(wav)
    return wav, "audio/wav"


if __name__ == "__main__":
    # Quick test: python -m speech.tts  -> writes test_lumi.wav and test_bodi.wav
    print("Key set:", is_ready(), "| model:", MODEL)
    for v in VOICES:
        audio, _ = synthesize("Could you help me with my laptop, please?", v)
        out = ROOT / f"test_{v.lower()}.wav"
        out.write_bytes(audio)
        print("wrote", out, len(audio), "bytes")
