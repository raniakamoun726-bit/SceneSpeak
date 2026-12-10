"""Gemini text-to-speech for SceneSpeak.

The public interface is ``synthesize(text, voice=None) -> (wav_bytes, mime)``.
Gemini calls are made only on a cache miss. Cached audio is checked and repaired
in place when it contains the nested WAV header produced by older code.
"""

import base64
import binascii
import hashlib
import io
import json
import os
import pathlib
import threading
import urllib.error
import urllib.request
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE_DIR = pathlib.Path(__file__).resolve().parent / "cache"
MODEL = os.environ.get("SCENESPEAK_TTS_MODEL", "gemini-3.8-flash-tts")
# Both voices are in the Gemini 3.8 extended voice library.
VOICES = ["Lumi", "Bodi"]
DEFAULT_VOICE = "Lumi"
TIMEOUT_SECONDS = 30
API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"


def _load_env_file():
    """Load local .env for normal app startup; tests can disable file access."""
    if os.environ.get("SCENESPEAK_SKIP_DOTENV") == "1":
        return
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
    return bool(_api_key())


def _to_wav(audio, rate=24000):
    """Wrap PCM samples as WAV, or validate and normalize an existing WAV.

    Gemini audio is base64-decoded before it reaches this helper. This keeps
    the API response in one predictable mono, 16-bit PCM WAV format.
    """
    if isinstance(audio, bytearray):
        audio = bytes(audio)
    if not isinstance(audio, bytes) or not audio:
        raise RuntimeError("Gemini TTS returned empty or invalid audio.")

    if audio[:4] == b"RIFF" and audio[8:12] == b"WAVE":
        try:
            with wave.open(io.BytesIO(audio), "rb") as source:
                if source.getnchannels() != 1 or source.getsampwidth() != 2:
                    raise RuntimeError("Unsupported Gemini audio format; expected mono 16-bit PCM.")
                expected_bytes = source.getnframes() * 2
                rate = source.getframerate()
                audio = source.readframes(source.getnframes())
        except (wave.Error, EOFError) as error:
            raise RuntimeError("Gemini returned an invalid WAV file.") from error
        if len(audio) != expected_bytes:
            raise RuntimeError("Gemini returned a truncated WAV file.")

    if rate < 8000 or rate > 192000:
        raise RuntimeError("Gemini returned an unsupported audio sample rate.")
    if len(audio) < 2 or len(audio) % 2:
        raise RuntimeError("Gemini returned incomplete 16-bit PCM audio.")

    out = io.BytesIO()
    with wave.open(out, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(audio)
    return out.getvalue()


def _cache_path(text, voice):
    """Give each phrase and voice a stable cache file for the selected model."""
    digest = hashlib.sha1(f"{MODEL}|{voice}|{text}".encode("utf-8")).hexdigest()
    return CACHE_DIR / f"{digest}.wav"


def _validate_cached(data):
    """Validate cached WAV data and return clean bytes, repairing nested WAVs."""
    try:
        with wave.open(io.BytesIO(data), "rb") as cached:
            if cached.getnchannels() != 1 or cached.getsampwidth() != 2:
                raise RuntimeError("Cached speech has an unsupported audio format.")
            expected_bytes = cached.getnframes() * 2
            rate = cached.getframerate()
            frames = cached.readframes(cached.getnframes())
    except (wave.Error, EOFError) as error:
        raise RuntimeError("Cached speech is not a valid WAV recording.") from error
    if (rate < 8000 or rate > 192000 or len(frames) < 2 or len(frames) % 2
            or len(frames) != expected_bytes):
        raise RuntimeError("Cached speech is incomplete or has an invalid sample rate.")
    # Old files wrapped a complete WAV inside another WAV's PCM frame section.
    if frames[:4] == b"RIFF" and frames[8:12] == b"WAVE":
        return _to_wav(frames, rate)
    return data


def _extract_audio(data):
    """Read audio bytes from the current Interactions response (or legacy shape)."""
    try:
        # Current Interactions API: steps[].content[] contains audio data.
        for step in data.get("steps", []):
            if step.get("type") == "model_output":
                for content in step.get("content", []):
                    if content.get("type") == "audio" and content.get("data"):
                        return base64.b64decode(content["data"], validate=True)
        # Tolerate cached/test fixtures or older generateContent responses.
        part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
        return base64.b64decode(part["data"], validate=True)
    except (KeyError, IndexError, TypeError, ValueError, binascii.Error):
        raise RuntimeError("Gemini TTS returned no valid audio.") from None


def _request_body(text, voice):
    """Build the Gemini Interactions request for audio in the selected voice.

    Request fields follow Google's speech generation API:
    https://ai.google.dev/gemini-api/docs/speech-generation
    """
    return {
        "model": MODEL,
        "input": [{"type": "user_input", "content": [{"type": "text", "text": text}]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }


_LOCKS_GUARD = threading.Lock()
_CACHE_LOCKS = {}


def _lock_for(path):
    key = str(path)
    with _LOCKS_GUARD:
        return _CACHE_LOCKS.setdefault(key, threading.Lock())


def _friendly_http_error(error):
    if error.code == 429:
        return "Gemini TTS quota reached (HTTP 429)."
    detail = error.read().decode("utf-8", "replace")
    try:
        api_error = json.loads(detail).get("error", {})
        message = api_error.get("message", "")
        status = api_error.get("status", "")
    except (ValueError, AttributeError):
        message, status = "", ""
    if status == "RESOURCE_EXHAUSTED" or "quota" in message.lower():
        return "Gemini TTS quota reached."
    return f"Gemini TTS request failed (HTTP {error.code})."


def synthesize(text, voice=None):
    """Return (valid WAV bytes, 'audio/wav'); raise RuntimeError on failure.

    Inputs are checked before work starts. A cache hit avoids an API call;
    a miss requests audio, validates it, then atomically stores the WAV so a
    partial cache file is not left behind if writing is interrupted.
    """
    text = " ".join(str(text).split())
    if not text:
        raise RuntimeError("Nothing to say.")
    if len(text) > 300:
        raise RuntimeError("The phrase is too long to read aloud.")
    if not is_ready():
        raise RuntimeError("GEMINI_API_KEY is not set.")
    voice = voice if voice in VOICES else DEFAULT_VOICE
    cached = _cache_path(text, voice)

    # The per-cache lock prevents simultaneous prefetch/play requests from
    # generating and charging for the same phrase twice in this server process.
    with _lock_for(cached):
        if cached.exists():
            old_data = cached.read_bytes()
            clean = _validate_cached(old_data)
            if clean != old_data:
                temporary = cached.with_suffix(".wav.tmp")
                temporary.write_bytes(clean)
                temporary.replace(cached)
            return clean, "audio/wav"

        request = urllib.request.Request(
            API_URL,
            data=json.dumps(_request_body(text, voice)).encode("utf-8"),
            headers={"Content-Type": "application/json", "x-goog-api-key": _api_key()},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                response_data = json.loads(response.read())
        except urllib.error.HTTPError as error:
            # Convert provider errors into short messages the API can map to
            # quota or general-unavailable responses for the browser fallback.
            raise RuntimeError(_friendly_http_error(error)) from None
        except (urllib.error.URLError, TimeoutError) as error:
            raise RuntimeError(f"Could not reach Gemini TTS: {error}") from None
        except (ValueError, TypeError) as error:
            raise RuntimeError("Gemini TTS returned an invalid response.") from error

        wav_data = _to_wav(_extract_audio(response_data))
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        temporary = cached.with_suffix(".wav.tmp")
        temporary.write_bytes(wav_data)
        temporary.replace(cached)
        return wav_data, "audio/wav"


if __name__ == "__main__":
    print("Gemini TTS configured:", is_ready())
    for selected_voice in VOICES:
        audio, _ = synthesize("Could you help me with my laptop, please?", selected_voice)
        out = ROOT / f"test_{selected_voice.lower()}.wav"
        out.write_bytes(audio)
        print("wrote", out.name, len(audio), "bytes")
