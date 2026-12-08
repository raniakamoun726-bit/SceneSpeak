# Frontend and FastAPI backend

Responsible member: Sodiq.

## How to run

```
pip install -r requirements.txt
python main.py
```

Open **http://127.0.0.1:8000**. Without a camera, press **Try with a sample photo**.

## User flow

1. **Home**: take a photo or choose one. Optionally pick where you are: General (default), Classroom, Library, Cafeteria or Home, or press **Somewhere else** and type a place (for example "hospital"). Typed places are remembered on the device (last 3). `phrases.py` has no phrases for typed places yet, so they use the General list and the screen says so.
2. **Circle it**: draw a circle around the object with a finger or the mouse. The user can circle **up to 3 things** (numbered 1, 2, 3); **Undo** removes the last circle, and **Use the whole photo** selects everything. The area outside is darkened.
3. **What is it?**: each circled area is cropped and sent to `POST /api/predict` (one request per area). With several things, number tabs switch between them. The answer is shown, and the user can always change it. Until the TensorFlow model is ready, the server returns a temporary prediction ("laptop", marked "Temporary prediction").
4. **What to say**: phrases from `communication/phrases.py` for that object and place. With several things, the same tabs switch between their phrases. The user's own phrases appear first, marked "Mine". The user can also write a new phrase and save it.
5. **Say it**: the phrase in large text, with the speech controls: Play, Stop, Speed (Slow, Normal, Fast) and Volume. Speed and volume are remembered on the device.
6. **My phrases**: general phrases the user can use any time, without a photo.

The user always chooses the object and the phrase. The app never chooses for them.

## Files

```
main.py                      Starts the server (python main.py)
backend/
  server.py                  FastAPI app: serves the frontend and the API below
  model_adapter.py           Connects to ml/predict.py -> predict_object() (Diyor, Yassin)
  speech_adapter.py          Connects to speech/tts.py -> synthesize(text, voice)
speech/
  tts.py                     Gemini TTS (Lumi, Bodi), audio cache in speech/cache/
frontend/
  index.html                 All screens, one <section> per screen
  static/css/                tokens (colours, fonts), base, components, screens
  static/js/
    labels.js                Icon and display name for each object label
    api.js                   Every call to the backend, in one place
    speech.js                Speech.speak(): server speech if connected, else the browser voice
    lasso.js                 Drawing the circle and cropping the photo
    ui.js                    Screen switching and messages
    app.js                   The screens and the flow
  static/img/                Logo and the sample photo (a drawing, not a real photo)
  static/fonts/              Lexend and Atkinson Hyperlegible Next (SIL Open Font Licence)
```

## API

| Method | URL | Sends | Returns |
|---|---|---|---|
| GET | `/api/labels` | | `{ "labels": ["backpack", "book", ...] }` |
| GET | `/api/contexts` | | `{ "contexts": [...], "default": "general" }` |
| POST | `/api/predict` | form field `image` (JPEG of the cropped area) | `{ "label": "laptop", "confidence": 0.91 \| null, "placeholder": bool }` (placeholder true = temporary prediction) |
| POST | `/api/phrases` | `{ "label", "context", "limit" }` | `{ "phrases": [...], "custom": [...] }` |
| GET | `/api/custom-phrases?label=` | | `{ "phrases": [...] }` (no label = My phrases) |
| POST | `/api/custom-phrases` | `{ "phrase", "label" }` | `{ "added": bool }` |
| POST | `/api/custom-phrases/remove` | `{ "phrase", "label" }` | `{ "removed": bool }` |
| GET | `/api/speech/status` | | `{ "server": bool }` |
| POST | `/api/speak` | `{ "text" }` | audio file, or 501 while speech is not connected |

Interactive docs: **http://127.0.0.1:8000/docs**

## Connecting the other modules

**TensorFlow model (Diyor, Yassin).** Add `ml/predict.py` with:

```python
def predict_object(cropped_image):
    # cropped_image: a Pillow RGB image of the circled area
    return "laptop", 0.91          # or just "laptop"
```

Nothing else needs to change: `backend/model_adapter.py` finds it automatically and the screen shows the model's answer. If you need a different input (for example a NumPy array of 224 x 224), change only `_to_model_input()` in `model_adapter.py`. Labels must match `ml/class_list.py`.

**Text-to-speech.** `speech/tts.py` uses Gemini TTS from Google AI Studio (model `gemini-3.8-flash-tts`, voices **Lumi** and **Bodi**). Setup on the computer that runs the server:

1. Create a Gemini API key in Google AI Studio.
2. Make a file `.env` in the project folder with one line: `GEMINI_API_KEY=your-key`. `.env` is in `.gitignore`, so the key never goes to GitHub.
3. Run `python main.py`. Test with `python -m speech.tts` (writes `test_lumi.wav` and `test_bodi.wav`).

The Say it screen then shows a Voice switch (Lumi or Bodi), and Speed and Volume still work. Each phrase is saved in `speech/cache/` the first time it is spoken, so repeats are instant and do not use the free quota; the Say it screen also starts making the audio as soon as it opens. Without a key, or if Gemini cannot be reached, the device's own voice is used. Note: style instructions are not sent, because this model reads them aloud; the voice choice sets the tone.

**Phrases (Zeng Xuan).** Already connected through `communication/phrases.py`; no change needed.

## Not done yet

* The prediction is a temporary "laptop" until `ml/predict.py` exists (`TEMPORARY_LABEL` in `backend/model_adapter.py`).
* Each circled shape is cropped as its bounding box (a rectangle around the shape).
* Places typed by the user fall back to General phrases until `phrases.py` supports them.
