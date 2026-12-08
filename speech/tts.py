"""Text-to-Speech module for SceneSpeak."""

import tempfile
import threading
import wave
from pathlib import Path

import pyttsx3

MIME_TYPE = "audio/wav"
MAX_CHARACTERS = 200
_ENGINE_LOCK = threading.Lock()


def synthesize(text):
    """Convert a selected phrase into WAV audio."""

    # Step 1: Check the input
    if not isinstance(text, str):
        raise TypeError("Speech text must be a string.")

    text = " ".join(text.split())

    if not text:
        raise ValueError("Please select a phrase.")

    if len(text) > MAX_CHARACTERS:
        raise ValueError("The phrase is too long.")

    # Step 2: Create a temporary audio file
    with tempfile.TemporaryDirectory() as directory:

        output = Path(directory) / "speech.wav"

        # Step 3: Generate the speech
        with _ENGINE_LOCK:
            engine = None

            try:
                engine = pyttsx3.init()
                engine.setProperty("rate", 165)
                engine.setProperty("volume", 1.0)

                engine.save_to_file(text, str(output))
                engine.runAndWait()

            except Exception as error:
                raise RuntimeError(
                    "Speech generation failed."
                ) from error

            finally:
                if engine is not None:
                    try:
                        engine.stop()
                    except Exception:
                        pass

        # Step 4: Verify that audio was generated
        if not output.is_file() or output.stat().st_size < 44:
            raise RuntimeError("No audio file was generated.")

        with wave.open(str(output), "rb") as audio:
            if audio.getnframes() <= 0:
                raise RuntimeError("The audio file is empty.")

        # Step 5: Return the audio to SceneSpeak
        audio_bytes = output.read_bytes()

        return audio_bytes, MIME_TYPE