"""
server.py - SceneSpeak FastAPI server.

Serves the frontend (frontend/index.html and frontend/static/) and the API
the frontend calls. All endpoints are listed in frontend/README.md.

Run it with:  python main.py   then open http://127.0.0.1:8000
"""

from pathlib import Path
from typing import Optional

import uvicorn
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from communication import phrases
from backend import model_adapter, speech_adapter

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
MAX_IMAGE_BYTES = 8 * 1024 * 1024  # 8 MB is plenty for a cropped photo

app = FastAPI(title="SceneSpeak")
app.mount("/static", StaticFiles(directory=FRONTEND / "static"), name="static")


@app.get("/")
def index():
    """The whole app is one page; JavaScript switches between screens."""
    return FileResponse(FRONTEND / "index.html")


# ---------------------------------------------------------------------------
# Labels and contexts (from Zeng Xuan's phrase module)
# ---------------------------------------------------------------------------

@app.get("/api/labels")
def labels():
    return {"labels": phrases.get_supported_labels()}


@app.get("/api/contexts")
def contexts():
    return {"contexts": phrases.get_supported_contexts(), "default": phrases.DEFAULT_CONTEXT}


# ---------------------------------------------------------------------------
# Object recognition (TensorFlow model, through model_adapter.py)
# ---------------------------------------------------------------------------

@app.post("/api/predict")
async def predict(image: UploadFile = File(...)):
    """Receive the cropped area as an image file and return the object label."""
    data = await image.read()
    if not data:
        raise HTTPException(status_code=400, detail="No image received.")
    if len(data) > MAX_IMAGE_BYTES:
        raise HTTPException(status_code=413, detail="The image is too large.")
    try:
        return model_adapter.predict(data)
    except Exception as error:  # keep the app usable even if the model fails
        print(f"[predict] model error: {error}")
        return {"label": model_adapter.TEMPORARY_LABEL, "confidence": None, "placeholder": True,
                "error": "The model could not read this image."}


# ---------------------------------------------------------------------------
# Phrases
# ---------------------------------------------------------------------------

class PhraseRequest(BaseModel):
    label: str = ""
    context: str = phrases.DEFAULT_CONTEXT
    limit: int = 6


class CustomPhrase(BaseModel):
    phrase: str
    label: Optional[str] = None


@app.post("/api/phrases")
def suggest(body: PhraseRequest):
    """Suggested phrases for an object. 'custom' lists the user's own phrases for it."""
    limit = max(1, min(body.limit, 20))
    return {
        "phrases": phrases.suggest_phrases(body.label, body.context, limit),
        "custom": phrases.get_custom_phrases(body.label) if body.label else [],
    }


@app.get("/api/custom-phrases")
def list_custom(label: Optional[str] = None):
    """label missing = the general "My phrases" list."""
    return {"phrases": phrases.get_custom_phrases(label)}


@app.post("/api/custom-phrases")
def add_custom(body: CustomPhrase):
    return {"added": phrases.add_custom_phrase(body.phrase, body.label)}


@app.post("/api/custom-phrases/remove")
def remove_custom(body: CustomPhrase):
    return {"removed": phrases.remove_custom_phrase(body.phrase, body.label)}


# ---------------------------------------------------------------------------
# Text-to-speech (through speech_adapter.py)
# ---------------------------------------------------------------------------

class SpeakRequest(BaseModel):
    text: str
    voice: Optional[str] = None


@app.get("/api/speech/status")
def speech_status():
    """server: False means the frontend uses the browser's own voice."""
    voices, default = speech_adapter.voices()
    return {"server": speech_adapter.is_connected(), "voices": voices, "default": default}


@app.post("/api/speak")
def speak(body: SpeakRequest):
    # Keep the phrase limit aligned with the speech module, then translate
    # provider failures into HTTP errors the frontend can use for fallback.
    if len(body.text) > 300:
        raise HTTPException(status_code=413, detail="The phrase is too long to read aloud.")
    try:
        result = speech_adapter.speak(body.text, body.voice)
    except RuntimeError as error:
        print(f"[speak] {error}")
        message = str(error)
        if "quota" in message.lower() or "429" in message or "resource_exhausted" in message.lower():
            raise HTTPException(status_code=429, detail="Gemini speech quota reached. The device voice is used instead.")
        raise HTTPException(status_code=502, detail="Gemini speech is unavailable. The device voice is used instead.")
    if result is None:
        raise HTTPException(status_code=501, detail="Server speech is not connected yet.")
    audio, mime_type = result
    # FastAPI Response sends the WAV bytes directly instead of JSON encoding.
    # https://fastapi.tiangolo.com/advanced/custom-response/
    return Response(content=audio, media_type=mime_type)


# ---------------------------------------------------------------------------

def run(host="127.0.0.1", port=8000):
    print(f"SceneSpeak is running: open http://{host}:{port} in your browser")
    print("Model connected:", model_adapter.is_connected(), "| Server speech connected:", speech_adapter.is_connected())
    uvicorn.run(app, host=host, port=port)
